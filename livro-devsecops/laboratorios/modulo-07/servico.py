"""Servico integrado de pedidos (Modulo 7): uma aplicacao, todos os contratos.

- Autorizacao (M1/M3): so a identidade VERIFICADA (token) entra no predicado.
- Execucao contida (M2): roda como 10001, raiz somente leitura.
- Telemetria (M4): eventos JSON de seis campos no stdout.
- Identidade ALEGADA (X-Lab-Usuario): apenas para atribuir falhas na telemetria.
Tokens de laboratorio vem de LAB_TOKEN_A / LAB_TOKEN_B.
"""
from __future__ import annotations

import ipaddress
import itertools
import json
import os
import sqlite3
import sys
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SERVICO = "pedidos-api"
_contador = itertools.count(1)
_trava = threading.Lock()
SAIDA_EVENTOS = sys.stdout


def evento(kind: str, sujeito: str, origem: str) -> None:
    with _trava:
        n = next(_contador)
    registro = {"event_id": f"svc-{os.getpid()}-{n:06d}",
                "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
                "service": SERVICO, "kind": kind,
                "subject": sujeito, "source_ip": origem}
    print(json.dumps(registro, separators=(",", ":")), file=SAIDA_EVENTOS, flush=True)


def normalizar_alegada(valor: str) -> str:
    """Texto limitado ao formato do contrato de telemetria; nunca autoriza."""
    limpo = "".join(c for c in valor.lower() if c.isascii() and (c.isalnum() or c in "._-"))[:40]
    return limpo if limpo and limpo[0].isalnum() else "nao-informado"


def criar_servidor(tokens: dict[str, str], porta: int = 18083,
                   host: str = "127.0.0.1") -> ThreadingHTTPServer:
    con = sqlite3.connect(":memory:", check_same_thread=False)
    con.execute("CREATE TABLE pedidos (id TEXT PRIMARY KEY, proprietario TEXT, descricao TEXT)")
    con.executemany("INSERT INTO pedidos VALUES (?, ?, ?)", [
        ("p-001", "cliente-a", "Caderno pautado"), ("p-002", "cliente-b", "Mochila")])
    trava_db = threading.Lock()

    class Pedidos(BaseHTTPRequestHandler):
        def log_message(self, *args):  # sem log de acesso com cabecalhos
            pass

        def _origem(self) -> str:
            return str(ipaddress.ip_address(self.client_address[0]))

        def _alegada(self) -> str:
            """Identidade ALEGADA pelo cliente. Serve a telemetria, nunca a autorizacao."""
            return normalizar_alegada(self.headers.get("X-Lab-Usuario", ""))

        def _identidade(self) -> str | None:
            """Identidade VERIFICADA. E esta, e somente esta, que autoriza."""
            cab = self.headers.get("Authorization", "")
            token = cab[7:] if cab.startswith("Bearer ") else ""
            return tokens.get(token)

        def _responder(self, codigo: int, corpo: dict) -> None:
            dados = json.dumps(corpo).encode()
            self.send_response(codigo)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Length", str(len(dados)))
            self.end_headers()
            self.wfile.write(dados)

        def do_GET(self):
            if self.path == "/saude":
                return self._responder(200, {"status": "ok"})
            if not self.path.startswith("/pedidos/"):
                return self._responder(404, {"erro": "rota_inexistente"})
            origem = self._origem()
            sujeito = self._identidade()
            if sujeito is None:
                evento("authentication_failure", self._alegada(), origem)
                return self._responder(401, {"erro": "nao_autenticado"})
            evento("authentication_success", sujeito, origem)
            pedido_id = self.path.removeprefix("/pedidos/")[:20]
            with trava_db:
                linha = con.execute(
                    "SELECT id, descricao FROM pedidos WHERE id = ? AND proprietario = ?",
                    (pedido_id, sujeito),
                ).fetchone()
            if linha is None:
                evento("authorization_denied", sujeito, origem)
                return self._responder(404, {"erro": "recurso_indisponivel"})
            return self._responder(200, {"id": linha[0], "descricao": linha[1]})

    return ThreadingHTTPServer((host, porta), Pedidos)


if __name__ == "__main__":
    tokens = {os.environ["LAB_TOKEN_A"]: "cliente-a", os.environ["LAB_TOKEN_B"]: "cliente-b"}
    host = os.environ.get("LAB_HOST", "127.0.0.1")
    criar_servidor(tokens, host=host).serve_forever()
