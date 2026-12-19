"""Simulador didatico de rotacao de credencial (capitulo 2.8).

Tudo acontece em memoria, com valores ficticios. Nao e um cofre
profissional: nao ha emissao dinamica, TLS nem revogacao distribuida.
"""
from __future__ import annotations

import hmac
import secrets
from dataclasses import dataclass, field


class CredencialRecusada(PermissionError):
    pass


@dataclass
class CofreDidatico:
    _ativas: dict[str, str] = field(default_factory=dict)  # versao -> valor
    _atual: str | None = None
    _contador: int = 0
    eventos: list[str] = field(default_factory=list)  # nunca guarda valores

    def emitir(self) -> str:
        """Cria uma nova versao; a anterior continua aceita (sobreposicao)."""
        self._contador += 1
        versao = f"v{self._contador}"
        self._ativas[versao] = secrets.token_urlsafe(24)
        self._atual = versao
        self.eventos.append(f"emitida {versao}")
        return versao

    def ler(self, versao: str | None = None) -> str:
        """Entrega o valor ao consumidor (por padrao, a versao atual)."""
        alvo = versao or self._atual
        if alvo not in self._ativas:
            raise CredencialRecusada("versao indisponivel")
        return self._ativas[alvo]

    def revogar(self, versao: str) -> None:
        if versao == self._atual:
            raise ValueError("emita a nova versao antes de revogar a atual")
        self._ativas.pop(versao, None)
        self.eventos.append(f"revogada {versao}")

    def validar(self, valor: str) -> str:
        """Devolve a versao correspondente ou recusa."""
        for versao, esperado in self._ativas.items():
            if hmac.compare_digest(valor, esperado):
                return versao
        raise CredencialRecusada("credencial recusada")


@dataclass
class Consumidor:
    cofre: CofreDidatico
    _credencial: str | None = None

    def recarregar(self) -> None:
        self._credencial = self.cofre.ler()

    def operar(self) -> str:
        """Operacao que realmente usa a credencial (nao so um teste de saude)."""
        if self._credencial is None:
            raise CredencialRecusada("consumidor sem credencial")
        return self.cofre.validar(self._credencial)
