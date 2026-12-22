"""Gera eventos-ficticios.jsonl com dados fixos (Modulo 4).

19 linhas: 14 eventos unicos validos (1 fora do periodo), 1 duplicata
exata e 4 linhas que devem ser rejeitadas. O embaralhamento usa semente
constante: a saida e sempre a mesma. Nenhum dado real ou credencial.
"""
import json
import random
from pathlib import Path

SERVICO = "pedidos-api"


def ev(n, hora, kind, subject, ip):
    return {"event_id": f"ev-{n:03d}", "timestamp": f"2026-10-22T{hora}Z",
            "service": SERVICO, "kind": kind, "subject": subject, "source_ip": ip}


F, S = "authentication_failure", "authentication_success"
validos = [
    ev(1, "09:55:00", F, "conta-a", "198.51.100.10"),   # antes do recorte
    ev(2, "10:01:00", F, "conta-a", "198.51.100.10"),
    ev(3, "10:01:30", F, "conta-a", "198.51.100.10"),
    ev(4, "10:02:00", F, "conta-a", "198.51.100.10"),
    ev(5, "10:02:30", F, "conta-a", "198.51.100.10"),
    ev(6, "10:03:00", F, "conta-a", "198.51.100.10"),   # gatilho conta-a
    ev(7, "10:03:30", S, "conta-a", "198.51.100.10"),   # sucesso posterior -> P1
    ev(8, "10:04:30", F, "conta-c", "203.0.113.7"),
    ev(9, "10:05:00", S, "conta-c", "203.0.113.7"),
    ev(10, "10:10:00", F, "conta-b", "192.0.2.44"),
    ev(11, "10:10:30", F, "conta-b", "192.0.2.44"),
    ev(12, "10:11:00", F, "conta-b", "192.0.2.44"),
    ev(13, "10:11:30", F, "conta-b", "192.0.2.44"),
    ev(14, "10:12:00", F, "conta-b", "192.0.2.44"),    # gatilho conta-b -> P2
]
linhas = [json.dumps(e, separators=(",", ":")) for e in validos]
linhas.append(json.dumps(validos[3], separators=(",", ":")))            # duplicata exata
conflito = dict(validos[8], subject="conta-z")                           # mesmo ID, outro conteudo
linhas.append(json.dumps(conflito, separators=(",", ":")))
linhas.append('{"event_id":"ev-090","timestamp":')                      # JSON invalido
extra = dict(ev(91, "10:06:00", S, "conta-d", "203.0.113.8"), senha="nao-registrar")
linhas.append(json.dumps(extra, separators=(",", ":")))                  # campo desconhecido
linhas.append(json.dumps(ev(92, "10:07:00", F, "conta-d", "999.1.1.1"),  # IP invalido
                         separators=(",", ":")))

random.Random(2026).shuffle(linhas)
Path("eventos-ficticios.jsonl").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print(f"{len(linhas)} linhas gravadas em eventos-ficticios.jsonl")
