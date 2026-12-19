"""Do evento real ao candidato (capitulo 7.3).

Sobe o servico em loopback, gera cinco falhas atribuidas a cliente-a
(identidade ALEGADA), cinco sucessos e uma negacao de autorizacao,
captura os eventos emitidos e os entrega ao detector do Modulo 4
com limiar 5 e com limiar 6.
"""
import io
import json
import secrets
import sys
import tempfile
import threading
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "modulo-04"))
import secops  # noqa: E402

import servico  # noqa: E402


def chamar(porta, caminho, token=None, alegada=None):
    r = urllib.request.Request(f"http://127.0.0.1:{porta}{caminho}")
    if token:
        r.add_header("Authorization", f"Bearer {token}")
    if alegada:
        r.add_header("X-Lab-Usuario", alegada)
    try:
        return urllib.request.urlopen(r, timeout=5).status
    except urllib.error.HTTPError as e:
        return e.code


def main() -> int:
    token_a, token_b = secrets.token_urlsafe(24), secrets.token_urlsafe(24)
    buffer = io.StringIO()
    servico.SAIDA_EVENTOS = buffer
    srv = servico.criar_servidor({token_a: "cliente-a", token_b: "cliente-b"}, porta=0)
    porta = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        respostas = [chamar(porta, "/pedidos/p-001", secrets.token_urlsafe(24), "cliente-a")
                     for _ in range(5)]
        respostas += [chamar(porta, "/pedidos/p-001", token_a) for _ in range(4)]
        respostas.append(chamar(porta, "/pedidos/p-001", token_b))  # alheio
    finally:
        srv.shutdown()
    print("respostas HTTP:", respostas)
    linhas = buffer.getvalue().splitlines()
    kinds = [json.loads(x)["kind"] for x in linhas]
    print(f"eventos emitidos: {len(linhas)} -> "
          + ", ".join(f"{k}={kinds.count(k)}" for k in sorted(set(kinds))))
    with tempfile.TemporaryDirectory() as tmp:
        entrada = Path(tmp) / "eventos.jsonl"
        entrada.write_text("\n".join(linhas) + "\n")
        agora = datetime.now(timezone.utc)
        inicio, fim = agora - timedelta(minutes=10), agora + timedelta(minutes=10)
        for limiar in (5, 6):
            m = secops.executar(entrada, Path(tmp) / f"l{limiar}", inicio, fim, limiar)
            print(f"limiar {limiar}: aceitos={m['eventos_no_recorte']} rejeicoes={m['rejeicoes']} "
                  f"candidatos={m['candidatos']} (P1={m['p1']}, P2={m['p2']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
