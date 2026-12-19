"""Verificador documental de mudancas (capitulo 5.4).

Codigos de saida:
  0  todos os itens do escopo atendem ao criterio local (nao e certificacao)
  1  relatorio concluido com desvios, inconclusivos ou escopo vazio
  2  execucao nao concluida (entrada, integridade, caminho ou destino)
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

MAX_BYTES = 256 * 1024
MAX_REGISTROS = 1000
CAMPOS_MUDANCA = {"change_id", "servico", "commit", "autor", "implantado_em"}
CAMPOS_EVIDENCIA = {"schema", "change_id", "servico", "commit", "revisor",
                    "aprovado_em", "checks", "coletado_em"}
CAMPOS_EXCECAO = {"change_id", "desvio", "motivo", "autoridade",
                  "controle_compensatorio", "valida_de", "valida_ate"}


class FalhaExecucao(Exception):
    """Problema que impede concluir o relatorio (retorno 2)."""


def instante(texto) -> datetime:
    try:
        valor = datetime.fromisoformat(str(texto).replace("Z", "+00:00"))
    except ValueError as erro:
        raise FalhaExecucao(f"data invalida: {texto!r}") from erro
    if valor.tzinfo is None:
        raise FalhaExecucao(f"data sem fuso: {texto!r}")
    return valor.astimezone(timezone.utc)


def ler_json(caminho: Path, schema: str | None = None):
    if caminho.is_symlink():
        raise FalhaExecucao(f"link simbolico recusado: {caminho.name}")
    if not caminho.is_file():
        raise FalhaExecucao(f"arquivo ausente: {caminho.name}")
    if caminho.stat().st_size > MAX_BYTES:
        raise FalhaExecucao(f"arquivo grande demais: {caminho.name}")
    try:
        dado = json.loads(caminho.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as erro:
        raise FalhaExecucao(f"JSON invalido: {caminho.name}") from erro
    if schema and (not isinstance(dado, dict) or dado.get("schema") != schema):
        raise FalhaExecucao(f"schema desconhecido em {caminho.name}")
    return dado


def resolver(base: Path, relativo: str) -> Path:
    if not isinstance(relativo, str) or "\\" in relativo:
        raise FalhaExecucao("caminho com barra invertida recusado")
    puro = PurePosixPath(relativo)
    if puro.is_absolute() or ".." in puro.parts or not puro.parts:
        raise FalhaExecucao(f"caminho recusado: {relativo}")
    atual = base
    for parte in puro.parts:
        atual = atual / parte
        if atual.is_symlink():
            raise FalhaExecucao(f"link simbolico recusado: {relativo}")
    final = atual.resolve()
    if base.resolve() not in final.parents:
        raise FalhaExecucao(f"caminho fora da pasta de dados: {relativo}")
    return final


def registros(dado: dict, chave: str, campos: set[str]) -> list[dict]:
    lista = dado.get(chave)
    if not isinstance(lista, list) or len(lista) > MAX_REGISTROS:
        raise FalhaExecucao(f"lista {chave} ausente ou grande demais")
    vistos = set()
    for r in lista:
        if not isinstance(r, dict) or set(r) != campos:
            raise FalhaExecucao(f"registro fora do schema em {chave}")
        if chave != "excecoes":
            if r["change_id"] in vistos:
                raise FalhaExecucao(f"change_id duplicado: {r['change_id']}")
            vistos.add(r["change_id"])
    return lista


def carregar(pasta: Path) -> tuple[list[dict], dict[str, dict], list[dict]]:
    populacao = registros(ler_json(pasta / "populacao.json", "populacao-v1"),
                          "mudancas", CAMPOS_MUDANCA)
    manifesto = registros(ler_json(pasta / "manifesto.json", "manifesto-v1"),
                          "evidencias", {"change_id", "caminho", "sha256"})
    excecoes = registros(ler_json(pasta / "excecoes.json", "excecoes-v1"),
                         "excecoes", CAMPOS_EXCECAO)
    evidencias: dict[str, dict] = {}
    for item in manifesto:  # confere TODO o manifesto antes de avaliar
        arquivo = resolver(pasta, item["caminho"])
        if arquivo.is_symlink() or not arquivo.is_file():
            raise FalhaExecucao(f"evidencia ausente: {item['caminho']}")
        if hashlib.sha256(arquivo.read_bytes()).hexdigest() != item["sha256"]:
            raise FalhaExecucao(f"hash divergente: {item['caminho']}")
        dado = ler_json(arquivo, "revisao-v1")
        if set(dado) != CAMPOS_EVIDENCIA or dado["change_id"] != item["change_id"]:
            raise FalhaExecucao(f"evidencia fora do schema: {item['caminho']}")
        evidencias[item["change_id"]] = dado
    return populacao, evidencias, excecoes


def avaliar_item(mudanca: dict, ev: dict | None) -> tuple[str, str]:
    if ev is None:
        return "inconclusivo", "ausencia_de_evidencia"
    if ev["servico"] != mudanca["servico"] or ev["commit"] != mudanca["commit"]:
        return "inconclusivo", "vinculo_divergente"
    implantado, aprovado = instante(mudanca["implantado_em"]), instante(ev["aprovado_em"])
    if instante(ev["coletado_em"]) < implantado:
        return "inconclusivo", "coleta_anterior_a_implantacao"
    if not isinstance(ev["checks"], dict) or not ev["checks"]:
        return "inconclusivo", "checks_ausentes"
    if ev["revisor"] == mudanca["autor"]:
        return "desvio", "autoaprovacao"
    if aprovado >= implantado:
        return "desvio", "ordem_temporal"
    if any(v != "success" for v in ev["checks"].values()):
        return "desvio", "check_falho_ou_ignorado"
    return "atende", "criterio_local_atendido"


def situacao_excecao(exc: dict, evento: datetime, avaliado_em: datetime) -> dict:
    de, ate = instante(exc["valida_de"]), instante(exc["valida_ate"])
    return {"autoridade": exc["autoridade"], "motivo": exc["motivo"],
            "controle_compensatorio": exc["controle_compensatorio"],
            "valida_no_evento": de <= evento < ate,
            "vigente_na_avaliacao": de <= avaliado_em < ate}


def avaliar(populacao, evidencias, excecoes, servico, inicio, fim, avaliado_em) -> dict:
    itens, fora = [], []
    for m in populacao:
        momento = instante(m["implantado_em"])
        if m["servico"] != servico or not inicio <= momento < fim:
            fora.append(m["change_id"])
            continue
        estado, motivo = avaliar_item(m, evidencias.get(m["change_id"]))
        item = {"change_id": m["change_id"], "estado": estado, "motivo": motivo}
        aplicaveis = [e for e in excecoes if e["change_id"] == m["change_id"]
                      and e["desvio"] == motivo]
        if estado == "desvio" and aplicaveis:
            # a excecao e registrada AO LADO do desvio; nao o apaga
            item["excecao"] = situacao_excecao(aplicaveis[0], momento, avaliado_em)
        itens.append(item)
    contagem = {e: sum(i["estado"] == e for i in itens)
                for e in ("atende", "desvio", "inconclusivo")}
    avaliaveis = contagem["atende"] + contagem["desvio"]
    return {
        "servico": servico, "periodo": [inicio.isoformat(), fim.isoformat()],
        "avaliado_em": avaliado_em.isoformat(),
        "populacao_declarada": len(populacao), "no_escopo": len(itens),
        "fora_do_escopo": fora, "avaliaveis": avaliaveis, "contagem": contagem,
        "proporcao_atende_entre_avaliaveis": (contagem["atende"] / avaliaveis) if avaliaveis else None,
        "itens": itens,
        "limites": "Criterio documental local; nao autentica origem nem prova completude.",
    }


def painel(relatorio: dict) -> str:
    linhas = "".join(
        f"<tr data-e='{html.escape(i['estado'])}'><td>{html.escape(i['change_id'])}</td>"
        f"<td>{html.escape(i['estado'])}</td><td>{html.escape(i['motivo'])}</td>"
        f"<td>{'sim' if 'excecao' in i else '-'}</td></tr>" for i in relatorio["itens"])
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>Governanca de mudancas</title>
<style>body{{font:14px sans-serif;margin:2em}}td,th{{border:1px solid #999;padding:4px 8px}}table{{border-collapse:collapse}}</style>
</head><body><h1>Verificacao documental (laboratorio)</h1>
<p>{html.escape(relatorio['limites'])}</p>
<label>Filtrar: <select id="f"><option value="">todos</option><option>atende</option><option>desvio</option><option>inconclusivo</option></select></label>
<table><thead><tr><th>Mudanca</th><th>Estado</th><th>Motivo</th><th>Excecao</th></tr></thead>
<tbody>{linhas}</tbody></table>
<script>document.getElementById('f').onchange=function(){{var v=this.value;
document.querySelectorAll('tbody tr').forEach(function(r){{r.hidden=v&&r.dataset.e!==v;}});}};</script>
</body></html>
"""


def publicar(destino: Path, relatorio: dict) -> None:
    destino.mkdir(parents=False, exist_ok=False)
    if os.name == "posix":
        destino.chmod(0o700)
    (destino / "relatorio.json").write_text(json.dumps(relatorio, indent=2, ensure_ascii=False) + "\n",
                                            encoding="utf-8")
    (destino / "painel.html").write_text(painel(relatorio), encoding="utf-8")
    manifesto = {n: hashlib.sha256((destino / n).read_bytes()).hexdigest()
                 for n in ("relatorio.json", "painel.html")}
    (destino / "concluido.json").write_text(json.dumps(manifesto, indent=2) + "\n", encoding="utf-8")


def executar(dados: Path, saida: Path, servico: str, inicio: str, fim: str, avaliado_em: str) -> int:
    if saida.exists():
        raise FalhaExecucao(f"pasta de saida ja existe: {saida}")
    t0, t1, ta = instante(inicio), instante(fim), instante(avaliado_em)
    if not t1 > t0:
        raise FalhaExecucao("fim deve ser posterior ao inicio")
    relatorio = avaliar(*carregar(dados), servico, t0, t1, ta)
    publicar(saida, relatorio)
    c = relatorio["contagem"]
    print(f"no escopo: {relatorio['no_escopo']}; atende: {c['atende']}; "
          f"desvio: {c['desvio']}; inconclusivo: {c['inconclusivo']}")
    for i in relatorio["itens"]:
        extra = ""
        if "excecao" in i:
            e = i["excecao"]
            extra = (f" | excecao valida no evento: {e['valida_no_evento']}, "
                     f"vigente na avaliacao: {e['vigente_na_avaliacao']}")
        print(f"  {i['change_id']}: {i['estado']} ({i['motivo']}){extra}")
    tudo_ok = relatorio["no_escopo"] > 0 and c["atende"] == relatorio["no_escopo"]
    return 0 if tudo_ok else 1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Verificador documental de mudancas")
    p.add_argument("dados", type=Path)
    p.add_argument("--saida", type=Path, required=True)
    p.add_argument("--servico", required=True)
    p.add_argument("--inicio", required=True)
    p.add_argument("--fim", required=True)
    p.add_argument("--avaliado-em", required=True)
    a = p.parse_args(argv)
    try:
        return executar(a.dados, a.saida, a.servico, a.inicio, a.fim, a.avaliado_em)
    except FalhaExecucao as erro:
        print(f"execucao nao concluida: {erro}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
