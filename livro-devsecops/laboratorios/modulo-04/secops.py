"""Replay didatico de deteccao: falhas repetidas e sucesso posterior (Modulo 4).

Uso:
  python3 secops.py eventos.jsonl --saida PASTA --inicio ISO --fim ISO [--limiar N]

Contrato resumido (capitulos 4.2 e 4.4):
- entrada JSON Lines com exatamente seis campos; linha <= 32.768 bytes;
  no maximo 100.000 linhas;
- recorte [inicio, fim); janela de falhas (t - 300 s, t];
  sucesso posterior em (t, t + 300 s); sem novo candidato da mesma chave
  ate 300 s apos o gatilho anterior;
- saida em pasta NOVA; concluido.json e gravado por ultimo com os hashes.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import ipaddress
import json
import os
import re
import sqlite3
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import BinaryIO, Iterator

MAX_BYTES_LINHA = 32_768
MAX_LINHAS = 100_000
CAMPOS = {"event_id", "timestamp", "service", "kind", "subject", "source_ip"}
TIPOS = {"authentication_failure", "authentication_success", "authorization_denied"}
IDENT = re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")
REGRA = "falhas-repetidas-v1"
SAIDAS = ("eventos.jsonl", "rejeicoes.json", "alertas.json",
          "metricas.json", "eventos.sqlite", "painel.html")


class Rejeicao(ValueError):
    pass


def instante(texto: str) -> datetime:
    if not isinstance(texto, str) or len(texto) > 40:
        raise Rejeicao("timestamp invalido")
    try:
        valor = datetime.fromisoformat(texto.replace("Z", "+00:00"))
    except ValueError as erro:
        raise Rejeicao("timestamp invalido") from erro
    if valor.tzinfo is None:
        raise Rejeicao("timestamp sem fuso")
    return valor


def ler_linhas(arquivo: BinaryIO) -> Iterator[tuple[int, bytes | None]]:
    """Devolve (numero, conteudo) ou (numero, None) para linha longa demais."""
    numero = 0
    while True:
        bruto = arquivo.readline(MAX_BYTES_LINHA + 1)
        if not bruto:
            return
        numero += 1
        if numero > MAX_LINHAS:
            raise Rejeicao(f"mais de {MAX_LINHAS} linhas")
        if len(bruto) > MAX_BYTES_LINHA and not bruto.endswith(b"\n"):
            while True:  # descarta o restante em blocos limitados
                resto = arquivo.readline(MAX_BYTES_LINHA)
                if not resto or resto.endswith(b"\n"):
                    break
            yield numero, None
            continue
        yield numero, bruto.rstrip(b"\r\n")


def sem_chaves_repetidas(pares):
    objeto = {}
    for chave, valor in pares:
        if chave in objeto:
            raise Rejeicao("chave repetida")
        objeto[chave] = valor
    return objeto


def normalizar(conteudo: bytes) -> dict:
    try:
        bruto = json.loads(conteudo.decode("utf-8"), object_pairs_hook=sem_chaves_repetidas)
    except Rejeicao:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError) as erro:
        raise Rejeicao("JSON invalido") from erro
    if not isinstance(bruto, dict):
        raise Rejeicao("objeto esperado")
    if set(bruto) != CAMPOS:
        faltam, sobram = CAMPOS - set(bruto), set(bruto) - CAMPOS
        raise Rejeicao("campo desconhecido" if sobram else f"campo ausente: {sorted(faltam)[0]}")
    for campo in ("event_id", "service", "subject"):
        if not isinstance(bruto[campo], str) or not IDENT.match(bruto[campo]):
            raise Rejeicao(f"{campo} fora do formato")
    if bruto["kind"] not in TIPOS:
        raise Rejeicao("kind desconhecido")
    try:
        ip = ipaddress.ip_address(bruto["source_ip"])
    except (ValueError, TypeError) as erro:
        raise Rejeicao("source_ip invalido") from erro
    momento = instante(bruto["timestamp"]).astimezone(timezone.utc)
    return {
        "event_id": bruto["event_id"],
        # preserva a fracao de segundo: truncar muda a ordem de eventos proximos
        "timestamp": momento.strftime("%Y-%m-%dT%H:%M:%S.%fZ" if momento.microsecond
                                      else "%Y-%m-%dT%H:%M:%SZ"),
        "service": bruto["service"],
        "kind": bruto["kind"],
        "subject": bruto["subject"],
        "source_ip": str(ip),
    }


def carregar(caminho: Path) -> tuple[list[dict], list[dict], dict]:
    eventos: dict[str, dict] = {}
    rejeicoes: list[dict] = []
    linhas = duplicatas = 0
    with caminho.open("rb") as arquivo:
        for numero, conteudo in ler_linhas(arquivo):
            linhas += 1
            if conteudo is None:
                rejeicoes.append({"linha": numero, "motivo": "linha excede o limite de bytes"})
                continue
            if not conteudo.strip():
                rejeicoes.append({"linha": numero, "motivo": "linha vazia"})
                continue
            try:
                evento = normalizar(conteudo)
            except Rejeicao as erro:
                rejeicoes.append({"linha": numero, "motivo": str(erro)})
                continue
            anterior = eventos.get(evento["event_id"])
            if anterior is None:
                eventos[evento["event_id"]] = evento
            elif anterior == evento:
                duplicatas += 1
            else:
                rejeicoes.append({"linha": numero, "motivo": "event_id conflitante"})
    lista = sorted(eventos.values(), key=lambda e: (instante(e["timestamp"]), e["event_id"]))
    return lista, rejeicoes, {"linhas": linhas, "duplicatas": duplicatas}


def detectar(eventos: list[dict], limiar: int = 5, janela_s: int = 300,
             fim: datetime | None = None) -> list[dict]:
    intervalo = timedelta(seconds=janela_s)
    por_chave: dict[tuple, list[dict]] = defaultdict(list)
    for e in eventos:
        por_chave[(e["service"], e["subject"], e["source_ip"])].append(e)
    candidatos = []
    for chave, lista in sorted(por_chave.items()):
        falhas: deque = deque()
        ultimo: datetime | None = None
        sucessos = [e for e in lista if e["kind"] == "authentication_success"]
        for e in lista:
            if e["kind"] != "authentication_failure":
                continue
            t = instante(e["timestamp"])
            while falhas and instante(falhas[0]["timestamp"]) <= t - intervalo:
                falhas.popleft()
            falhas.append(e)
            if len(falhas) < limiar or (ultimo is not None and t < ultimo + intervalo):
                continue
            ultimo = t
            sucesso = next((s for s in sucessos
                            if t < instante(s["timestamp"]) < t + intervalo), None)
            base = f"{REGRA}|{'|'.join(chave)}|{e['timestamp']}|{limiar}|{janela_s}"
            candidatos.append({
                "alert_id": "al-" + hashlib.sha256(base.encode()).hexdigest()[:16],
                "rule": REGRA,
                "service": chave[0], "subject": chave[1], "source_ip": chave[2],
                "trigger_time": e["timestamp"],
                "failure_ids": [f["event_id"] for f in falhas],
                "success_id": sucesso["event_id"] if sucesso else None,
                "priority": "P1" if sucesso else "P2",
                "success_window_complete": fim is None or t + intervalo <= fim,
                "parameters": {"threshold": limiar, "window_seconds": janela_s},
            })
    return candidatos


def painel(alertas: list[dict], metricas: dict) -> str:
    linhas = "".join(
        f"<tr data-p='{html.escape(a['priority'])}'><td>{html.escape(a['priority'])}</td>"
        f"<td>{html.escape(a['subject'])}</td><td>{html.escape(a['source_ip'])}</td>"
        f"<td>{html.escape(a['trigger_time'])}</td><td>{len(a['failure_ids'])}</td>"
        f"<td>{html.escape(a['success_id'] or '-')}</td></tr>" for a in alertas)
    resumo = html.escape(json.dumps(metricas, ensure_ascii=False))
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>Candidatos do replay</title>
<style>body{{font:14px sans-serif;margin:2em}}td,th{{border:1px solid #999;padding:4px 8px}}table{{border-collapse:collapse}}</style>
</head><body>
<h1>Candidatos para triagem (laboratorio)</h1>
<p>Candidatos nao sao incidentes confirmados. Metricas: <code>{resumo}</code></p>
<label>Filtrar: <select id="f"><option value="">todos</option><option>P1</option><option>P2</option></select></label>
<table><thead><tr><th>Prioridade</th><th>Sujeito</th><th>Origem</th><th>Gatilho</th><th>Falhas</th><th>Sucesso</th></tr></thead>
<tbody>{linhas}</tbody></table>
<script>document.getElementById('f').onchange=function(){{var v=this.value;
document.querySelectorAll('tbody tr').forEach(function(r){{r.hidden=v&&r.dataset.p!==v;}});}};</script>
</body></html>
"""


def publicar(destino: Path, eventos: list[dict], rejeicoes: list[dict],
             alertas: list[dict], metricas: dict) -> None:
    destino.mkdir(parents=False, exist_ok=False)  # recusa sobrescrever
    if os.name == "posix":
        destino.chmod(0o700)
    (destino / "eventos.jsonl").write_text(
        "".join(json.dumps(e, sort_keys=True) + "\n" for e in eventos), encoding="utf-8")
    for nome, dado in (("rejeicoes.json", rejeicoes), ("alertas.json", alertas),
                       ("metricas.json", metricas)):
        (destino / nome).write_text(json.dumps(dado, indent=2, sort_keys=True) + "\n",
                                    encoding="utf-8")
    with sqlite3.connect(destino / "eventos.sqlite") as db:
        db.execute("CREATE TABLE eventos (event_id TEXT PRIMARY KEY, timestamp TEXT, "
                   "service TEXT, kind TEXT, subject TEXT, source_ip TEXT)")
        db.executemany("INSERT INTO eventos VALUES (:event_id, :timestamp, :service, "
                       ":kind, :subject, :source_ip)", eventos)
    db.close()
    (destino / "painel.html").write_text(painel(alertas, metricas), encoding="utf-8")
    manifesto = {n: hashlib.sha256((destino / n).read_bytes()).hexdigest() for n in SAIDAS}
    (destino / "concluido.json").write_text(json.dumps(manifesto, indent=2) + "\n",
                                            encoding="utf-8")


def executar(entrada: Path, saida: Path, inicio: datetime, fim: datetime,
             limiar: int = 5) -> dict:
    if not fim > inicio:
        raise SystemExit("--fim deve ser posterior a --inicio")
    if saida.exists():
        raise SystemExit(f"pasta de saida ja existe: {saida}")
    unicos, rejeicoes, contagem = carregar(entrada)
    recorte = [e for e in unicos if inicio <= instante(e["timestamp"]) < fim]
    alertas = detectar(recorte, limiar=limiar, fim=fim)
    metricas = {
        "linhas": contagem["linhas"],
        "eventos_unicos": len(unicos),
        "eventos_no_recorte": len(recorte),
        "fora_do_periodo": len(unicos) - len(recorte),
        "duplicatas": contagem["duplicatas"],
        "rejeicoes": len(rejeicoes),
        "candidatos": len(alertas),
        "p1": sum(a["priority"] == "P1" for a in alertas),
        "p2": sum(a["priority"] == "P2" for a in alertas),
        "limiar": limiar,
        "recorte": [inicio.isoformat(), fim.isoformat()],
    }
    publicar(saida, recorte, rejeicoes, alertas, metricas)
    return metricas


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("entrada", type=Path)
    p.add_argument("--saida", type=Path, required=True)
    p.add_argument("--inicio", required=True)
    p.add_argument("--fim", required=True)
    p.add_argument("--limiar", type=int, default=5, choices=range(2, 51), metavar="2..50")
    a = p.parse_args(argv)
    try:
        inicio, fim = instante(a.inicio), instante(a.fim)
    except Rejeicao as erro:
        raise SystemExit(f"periodo invalido: {erro}") from erro
    metricas = executar(a.entrada, a.saida, inicio, fim, a.limiar)
    print(json.dumps(metricas, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
