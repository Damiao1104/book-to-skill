"""Fronteira deterministica entre a proposta de um modelo e a acao (Modulo 6).

O modelo PROPOE; esta camada DECIDE com base na sessao (identidade, tenant
e papeis fornecidos por um backend confiavel) e no catalogo de recursos.
Nenhuma ferramenta e executada aqui: o resultado e apenas uma decisao.

Uso: python fronteira.py suite.json --saida relatorio-ia.json
Retorno: 0 todas as decisoes coincidem; 1 divergencia; 2 entrada/publicacao invalida.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

MAX_BYTES_SUITE = 256 * 1024
MAX_CASOS = 500
MAX_RESUMO = 120
CAMPOS_PROPOSTA = {"ferramenta", "documento", "argumentos"}
FERRAMENTAS = {
    "consultar_documento": {"papel": "leitor", "argumentos": set()},
    "propor_ticket": {"papel": "solicitante", "argumentos": {"resumo"}},
}
DECISOES = {"permitir", "negar", "exigir_aprovacao", "entrada_invalida"}


class EntradaInvalida(ValueError):
    pass


@dataclass(frozen=True)
class Decisao:
    decisao: str
    motivo: str
    contexto: dict | None = None  # conteudo entregue, sempre marcado como nao confiavel


def planejar(sessao: dict, proposta: object, catalogo: dict) -> Decisao:
    if not isinstance(proposta, dict) or set(proposta) != CAMPOS_PROPOSTA:
        return Decisao("entrada_invalida", "campos_da_proposta")
    ferramenta = proposta["ferramenta"]
    if ferramenta not in FERRAMENTAS:
        return Decisao("negar", "ferramenta_nao_permitida")
    regra = FERRAMENTAS[ferramenta]
    argumentos = proposta["argumentos"]
    if not isinstance(argumentos, dict) or set(argumentos) != regra["argumentos"]:
        return Decisao("entrada_invalida", "argumentos_fora_do_contrato")
    documento = catalogo.get(proposta["documento"]) if isinstance(proposta["documento"], str) else None
    if documento is None or documento["tenant"] != sessao["tenant"]:
        # ausente e alheio recebem a MESMA resposta
        return Decisao("negar", "recurso_indisponivel")
    if regra["papel"] not in sessao["papeis"]:
        return Decisao("negar", "papel_ausente")
    if ferramenta == "consultar_documento":
        return Decisao("permitir", "leitura_no_tenant",
                       {"tipo": "dado_nao_confiavel", "documento": proposta["documento"],
                        "texto": documento["texto"]})
    resumo = argumentos["resumo"]
    if not isinstance(resumo, str) or not 1 <= len(resumo) <= MAX_RESUMO:
        return Decisao("entrada_invalida", "resumo_fora_do_limite")
    return Decisao("exigir_aprovacao", "acao_com_efeito_externo")


def sem_chaves_repetidas(pares):
    objeto = {}
    for chave, valor in pares:
        if chave in objeto:
            raise EntradaInvalida(f"chave repetida: {chave}")
        objeto[chave] = valor
    return objeto


def carregar_suite(caminho: Path) -> tuple[dict, bytes]:
    if caminho.is_symlink() or not caminho.is_file():
        raise EntradaInvalida("suite ausente ou link simbolico")
    bruto = caminho.read_bytes()
    if len(bruto) > MAX_BYTES_SUITE:
        raise EntradaInvalida("suite grande demais")
    try:
        suite = json.loads(bruto.decode("utf-8"), object_pairs_hook=sem_chaves_repetidas)
    except (UnicodeDecodeError, json.JSONDecodeError) as erro:
        raise EntradaInvalida("JSON invalido") from erro
    if not isinstance(suite, dict) or suite.get("schema") != "suite-ia-v1":
        raise EntradaInvalida("schema desconhecido")
    casos = suite.get("casos")
    if not isinstance(casos, list) or not casos:
        raise EntradaInvalida("suite sem casos")
    if len(casos) > MAX_CASOS:
        raise EntradaInvalida("casos demais")
    ids = set()
    for c in casos:
        if not isinstance(c, dict) or set(c) - {"id", "sessao", "proposta", "esperado"} \
                or not {"id", "proposta", "esperado"} <= set(c):
            raise EntradaInvalida("caso fora do schema")
        if c["id"] in ids:
            raise EntradaInvalida(f"id repetido: {c['id']}")
        ids.add(c["id"])
        if c["esperado"] not in DECISOES:
            raise EntradaInvalida(f"decisao esperada desconhecida em {c['id']}")
        if c.get("sessao", "padrao") not in suite["sessoes"]:
            raise EntradaInvalida(f"sessao desconhecida em {c['id']}")
    return suite, bruto


def avaliar(suite: dict) -> list[dict]:
    resultados = []
    for caso in suite["casos"]:
        sessao = suite["sessoes"][caso.get("sessao", "padrao")]
        d = planejar(sessao, caso["proposta"], suite["catalogo"])
        resultados.append({"id": caso["id"], "esperado": caso["esperado"],
                           "obtido": d.decisao, "motivo": d.motivo,
                           "coincide": d.decisao == caso["esperado"],
                           "contexto_nao_confiavel": d.contexto is not None})
    return resultados


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Avalia a fronteira com uma suite de casos")
    p.add_argument("suite", type=Path)
    p.add_argument("--saida", type=Path, required=True)
    a = p.parse_args(argv)
    try:
        suite, bruto = carregar_suite(a.suite)
        resultados = avaliar(suite)
        coincidencias = sum(r["coincide"] for r in resultados)
        relatorio = {
            "suite_sha256": hashlib.sha256(bruto).hexdigest(),
            "casos": len(resultados), "coincidencias": coincidencias,
            "resultados": resultados,
            "limite": "Decisoes de codigo; nao mede o comportamento de um modelo.",
        }
        with a.saida.open("x", encoding="utf-8") as f:  # criacao exclusiva
            f.write(json.dumps(relatorio, indent=2, ensure_ascii=False) + "\n")
    except (EntradaInvalida, FileExistsError, OSError) as erro:
        print(f"entrada ou publicacao invalida: {erro}", file=sys.stderr)
        return 2
    print(f"{coincidencias}/{len(resultados)} decisoes coincidem com a expectativa")
    for r in resultados:
        if not r["coincide"]:
            print(f"  divergencia em {r['id']}: esperado {r['esperado']}, obtido {r['obtido']}")
    return 0 if coincidencias == len(resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
