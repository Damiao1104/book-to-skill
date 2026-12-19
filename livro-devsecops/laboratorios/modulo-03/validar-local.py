"""Testes + mutacao dirigida em copia temporaria (Modulo 3).

1. Executa a suite original (deve passar).
2. Copia o projeto para um diretorio temporario, remove a condicao de
   proprietario da consulta e executa de novo (deve FALHAR).
O arquivo original nunca e alterado.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ORIGINAL = "WHERE id = ? AND proprietario = ?"
MUTANTE = "WHERE id = ? AND ? IS NOT NULL"


def rodar(diretorio: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=diretorio, capture_output=True, text=True,
    )


def main() -> int:
    base = rodar(RAIZ)
    print("suite original:", base.stderr.strip().splitlines()[-1])
    if base.returncode != 0:
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp) / "mutante"
        shutil.copytree(RAIZ, copia, ignore=shutil.ignore_patterns(
            ".venv*", "__pycache__", "evidencias", ".cache", "*.sqlite3"))
        codigo = (copia / "app.py").read_text()
        if codigo.count(ORIGINAL) != 1:
            print("mutacao nao aplicavel: trecho esperado nao encontrado")
            return 1
        (copia / "app.py").write_text(codigo.replace(ORIGINAL, MUTANTE))
        mutante = rodar(copia)
        print("suite no mutante:", mutante.stderr.strip().splitlines()[-1])
        if mutante.returncode == 0:
            print("ALERTA: a mutacao sobreviveu; os testes nao protegem a propriedade")
            return 1
    print("mutacao detectada: os testes protegem a verificacao de proprietario")
    return 0


if __name__ == "__main__":
    sys.exit(main())
