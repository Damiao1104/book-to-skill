"""Procura caracteres invisiveis ou de controle de direcao em arquivos de texto
(capitulo 6.10). Arquivos de instrucao para assistentes de codigo (regras,
AGENTS.md, prompts) podem esconder texto que o revisor nao ve, mas o modelo le.

Uso: python3 caracteres_ocultos.py ARQUIVO_OU_PASTA...
Retorno: 0 nada encontrado; 1 achados; 2 erro de leitura.
"""
from __future__ import annotations

import sys
import unicodedata
from pathlib import Path

# Controles de direcao (Trojan Source, CVE-2021-42574), espacos de largura
# zero e o bloco Unicode "Tags" (U+E0000-U+E007F), que codifica ASCII invisivel.
SUSPEITOS = set(range(0x202A, 0x202F)) | set(range(0x2066, 0x206A)) | {
    0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0x2060, 0xFEFF, 0x00AD}
TAGS = range(0xE0000, 0xE0080)


def achados_no_texto(texto: str) -> list[tuple[int, int, str]]:
    """Lista (linha, coluna, nome) de cada caractere suspeito."""
    saida = []
    for n_linha, linha in enumerate(texto.splitlines(), start=1):
        for n_col, ch in enumerate(linha, start=1):
            cp = ord(ch)
            if cp in SUSPEITOS or cp in TAGS:
                nome = unicodedata.name(ch, f"U+{cp:04X}")
                saida.append((n_linha, n_col, f"U+{cp:04X} {nome}"))
    return saida


def arquivos(alvos: list[str]):
    for alvo in alvos:
        p = Path(alvo)
        if p.is_dir():
            yield from (f for f in sorted(p.rglob("*"))
                        if f.is_file() and not any(
                            x == ".git" or x.startswith(".venv") for x in f.parts))
        else:
            yield p


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip())
        return 2
    total, erro = 0, False
    for arq in arquivos(argv):
        try:
            texto = arq.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # binario: fora do escopo
        except OSError as e:
            print(f"erro: {arq}: {e.strerror}", file=sys.stderr)
            erro = True
            continue
        for linha, col, nome in achados_no_texto(texto):
            print(f"{arq}:{linha}:{col}: {nome}")
            total += 1
    print(f"caracteres suspeitos: {total}")
    if erro:
        return 2
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
