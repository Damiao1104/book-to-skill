"""API didatica de pedidos (Modulo 3).

Autenticacao de LABORATORIO: dois tokens temporarios, recebidos por
variavel de ambiente, mapeados para identidades fixas. Em um servico real,
use um provedor de identidade com validacao de emissor, audiencia,
validade e revogacao.
"""
from __future__ import annotations

import hmac
import logging
import os
import sqlite3
from pathlib import Path

from flask import Flask, g, jsonify, request

log = logging.getLogger("pedidos")

CSP = (
    "default-src 'none'; frame-ancestors 'none'; "
    "base-uri 'none'; form-action 'none'"
)

PEDIDOS_FICTICIOS = [
    (1, "cliente-a", "Caderno pautado"),
    (2, "cliente-a", "Caneta azul"),
    (3, "cliente-b", "Mochila"),
]


def criar_banco(caminho: Path) -> None:
    with sqlite3.connect(caminho) as conexao:
        conexao.execute(
            "CREATE TABLE IF NOT EXISTS pedidos ("
            "id INTEGER PRIMARY KEY, proprietario TEXT NOT NULL, "
            "descricao TEXT NOT NULL)"
        )
        conexao.executemany(
            "INSERT OR IGNORE INTO pedidos VALUES (?, ?, ?)", PEDIDOS_FICTICIOS
        )


def criar_app(tokens: dict[str, str], banco: Path) -> Flask:
    """tokens: valor do token -> identidade."""
    if not tokens or any(len(t) < 16 for t in tokens):
        raise ValueError("tokens de laboratorio ausentes ou curtos demais")
    app = Flask(__name__)
    app.config.update(DEBUG=False, PROPAGATE_EXCEPTIONS=False)

    def identidade() -> str | None:
        cabecalho = request.headers.get("Authorization", "")
        if not cabecalho.startswith("Bearer "):
            return None
        recebido = cabecalho.removeprefix("Bearer ")
        if not recebido.isascii():
            return None
        for valor, usuario in tokens.items():
            if hmac.compare_digest(recebido.encode(), valor.encode()):
                return usuario
        return None

    @app.before_request
    def autenticar():
        if request.path == "/saude":
            return None
        g.usuario = identidade()
        if g.usuario is None:
            return jsonify(erro="nao_autenticado"), 401
        return None

    @app.after_request
    def cabecalhos(resposta):
        resposta.headers["Content-Security-Policy"] = CSP
        resposta.headers["X-Content-Type-Options"] = "nosniff"
        resposta.headers["Referrer-Policy"] = "no-referrer"
        resposta.headers["Cache-Control"] = "no-store"
        return resposta

    @app.errorhandler(sqlite3.Error)
    def falha_banco(erro):
        log.error("falha_banco tipo=%s", type(erro).__name__)
        return jsonify(erro="indisponivel"), 503

    @app.get("/saude")
    def saude():
        return jsonify(status="ok")

    @app.get("/pedidos/<int:pedido_id>")
    def pedido(pedido_id: int):
        with sqlite3.connect(banco) as conexao:
            linha = conexao.execute(
                "SELECT id, descricao FROM pedidos WHERE id = ? AND proprietario = ?",
                (pedido_id, g.usuario),
            ).fetchone()
        if linha is None:
            return jsonify(erro="recurso_indisponivel"), 404
        return jsonify(id=linha[0], descricao=linha[1])

    @app.get("/pedidos")
    def buscar():
        termo = request.args.get("termo", "")
        if not 1 <= len(termo) <= 40:
            return jsonify(erro="termo_invalido"), 400
        with sqlite3.connect(banco) as conexao:
            linhas = conexao.execute(
                "SELECT id, descricao FROM pedidos "
                "WHERE proprietario = ? AND descricao LIKE ? ORDER BY id",
                (g.usuario, f"%{termo}%"),
            ).fetchall()
        return jsonify(pedidos=[{"id": i, "descricao": d} for i, d in linhas])

    return app


def app_do_ambiente() -> Flask:
    banco = Path(os.environ.get("LAB_BANCO", "pedidos-lab.sqlite3"))
    criar_banco(banco)
    tokens = {
        os.environ["LAB_TOKEN_A"]: "cliente-a",
        os.environ["LAB_TOKEN_B"]: "cliente-b",
    }
    return criar_app(tokens, banco)
