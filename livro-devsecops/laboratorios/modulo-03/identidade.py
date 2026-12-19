"""Decisao de autorizacao com identidade JA VERIFICADA (capitulo 3.8).

Nao decodifica JWT nem verifica assinatura: isso cabe ao provedor e a uma
biblioteca estabelecida. Um dicionario enviado pelo cliente NAO e uma
IdentidadeVerificada so por ter os mesmos nomes de campo.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

AUDIENCIA_API = "api-pedidos"


class Negado(PermissionError):
    pass


@dataclass(frozen=True)
class IdentidadeVerificada:
    sub: str
    tenant: str
    aud: str
    papeis: frozenset[str]
    expira_em: datetime


def autorizar_leitura(identidade: IdentidadeVerificada | None, pedido: dict,
                      agora: datetime | None = None) -> None:
    if not isinstance(identidade, IdentidadeVerificada):
        raise Negado("identidade")
    agora = agora or datetime.now(timezone.utc)
    if identidade.aud != AUDIENCIA_API:
        raise Negado("audiencia")
    if agora >= identidade.expira_em:
        raise Negado("expirada")
    if "cliente" not in identidade.papeis:
        raise Negado("papel")
    if pedido["tenant"] != identidade.tenant or pedido["dono"] != identidade.sub:
        raise Negado("recurso")
