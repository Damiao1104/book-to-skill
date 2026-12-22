"""Autorizacao de chamadas de ferramenta em um servidor MCP (capitulo 6.9).

Nao implementa o transporte MCP nem a troca de tokens: recebe uma
identidade JA VERIFICADA e decide se a chamada pode prosseguir. Inclui uma
aprovacao vinculada a acao, alvo e argumentos, com prazo e uso unico.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import secrets
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

AUDIENCIA = "mcp-pedidos"
CATALOGO_FERRAMENTAS = {
    "ler_pedido": {"escopo": "pedidos:ler", "argumentos": {"pedido_id"}, "efeito": False},
    "abrir_chamado": {"escopo": "chamados:criar", "argumentos": {"pedido_id", "resumo"}, "efeito": True},
}


class Negado(PermissionError):
    pass


@dataclass(frozen=True)
class Identidade:  # produzida pelo servidor de autorizacao, nunca pelo modelo
    sub: str
    tenant: str
    aud: str
    escopos: frozenset[str]


def autorizar_ferramenta(identidade: Identidade, nome: str, argumentos: dict,
                         pedidos: dict[str, dict]) -> dict:
    if identidade.aud != AUDIENCIA:
        raise Negado("audiencia")
    regra = CATALOGO_FERRAMENTAS.get(nome)
    if regra is None:
        raise Negado("ferramenta")
    if not isinstance(argumentos, dict) or set(argumentos) != regra["argumentos"]:
        raise Negado("argumentos")
    if regra["escopo"] not in identidade.escopos:
        raise Negado("escopo")
    pedido = pedidos.get(argumentos["pedido_id"])
    if pedido is None or pedido["tenant"] != identidade.tenant or pedido["dono"] != identidade.sub:
        raise Negado("recurso")  # mesmo motivo para ausente, outro tenant e outro dono
    return {"ferramenta": nome, "requer_aprovacao": regra["efeito"]}


def _vinculo(nome: str, argumentos: dict, sub: str) -> str:
    canonico = json.dumps({"f": nome, "a": argumentos, "s": sub}, sort_keys=True,
                          separators=(",", ":"))
    return hashlib.sha256(canonico.encode()).hexdigest()


@dataclass
class Aprovacoes:
    validade: timedelta = timedelta(minutes=10)
    _pendentes: dict[str, tuple[str, datetime]] = field(default_factory=dict)

    def emitir(self, identidade: Identidade, nome: str, argumentos: dict,
               agora: datetime | None = None) -> str:
        agora = agora or datetime.now(timezone.utc)
        token = secrets.token_urlsafe(16)
        self._pendentes[token] = (_vinculo(nome, argumentos, identidade.sub), agora + self.validade)
        return token

    def consumir(self, token: str, identidade: Identidade, nome: str, argumentos: dict,
                 agora: datetime | None = None) -> None:
        agora = agora or datetime.now(timezone.utc)
        registro = self._pendentes.pop(token, None)  # uso unico
        if registro is None:
            raise Negado("aprovacao_inexistente_ou_usada")
        vinculo, expira = registro
        if agora >= expira:
            raise Negado("aprovacao_expirada")
        if not hmac.compare_digest(vinculo, _vinculo(nome, argumentos, identidade.sub)):
            raise Negado("aprovacao_de_outra_operacao")
