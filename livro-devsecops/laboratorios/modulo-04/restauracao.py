"""Ensaio local de backup e restauracao com SQLite (capitulo 4.9).

Cria uma base com dois pedidos ficticios, faz backup consistente pela API
do sqlite3, restaura em outro arquivo e confere: integrity_check,
registros e SHA-256 do backup e do restaurado. Nao mede RTO/RPO reais.
"""
from __future__ import annotations

import hashlib
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path

PEDIDOS = [(1, "cliente-a", "Caderno pautado"), (2, "cliente-b", "Mochila")]


@dataclass(frozen=True)
class ResultadoEnsaio:
    integridade: str
    registros_conferem: bool
    hash_backup: str
    hash_restaurado: str
    duracao_s: float

    @property
    def aprovado(self) -> bool:
        return (self.integridade == "ok" and self.registros_conferem
                and self.hash_backup == self.hash_restaurado)


def sha256(caminho: Path) -> str:
    return hashlib.sha256(caminho.read_bytes()).hexdigest()


def copiar(origem: Path, destino: Path) -> None:
    with sqlite3.connect(origem) as fonte, sqlite3.connect(destino) as alvo:
        fonte.backup(alvo)
    fonte.close()
    alvo.close()


def ler(caminho: Path) -> list[tuple]:
    with sqlite3.connect(caminho) as db:
        linhas = db.execute("SELECT id, proprietario, descricao FROM pedidos ORDER BY id").fetchall()
    db.close()
    return linhas


def ensaiar_restauracao(diretorio: Path) -> ResultadoEnsaio:
    diretorio.mkdir(parents=True, exist_ok=False)  # nao reaproveita ensaio anterior
    producao = diretorio / "producao.sqlite3"
    backup = diretorio / "backup.sqlite3"
    restaurado = diretorio / "restaurado.sqlite3"
    with sqlite3.connect(producao) as db:
        db.execute("CREATE TABLE pedidos (id INTEGER PRIMARY KEY, proprietario TEXT, descricao TEXT)")
        db.executemany("INSERT INTO pedidos VALUES (?, ?, ?)", PEDIDOS)
    db.close()
    inicio = time.monotonic()
    copiar(producao, backup)
    copiar(backup, restaurado)
    with sqlite3.connect(restaurado) as db:
        integridade = db.execute("PRAGMA integrity_check").fetchone()[0]
    db.close()
    duracao = time.monotonic() - inicio
    return ResultadoEnsaio(
        integridade=integridade,
        registros_conferem=ler(restaurado) == PEDIDOS,
        hash_backup=sha256(backup),
        hash_restaurado=sha256(restaurado),
        duracao_s=round(duracao, 4),
    )
