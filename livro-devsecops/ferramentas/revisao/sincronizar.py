"""Sincroniza blocos de codigo do manuscrito com o repositorio de laboratorios.

Um bloco precedido pela linha `<!-- lab: modulo-01/pedidos.py -->` tem seu
conteudo substituido pelo arquivo correspondente em laboratorios/.
Opcional: `<!-- lab: caminho linhas=10-20 -->` para um trecho.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PADRAO = re.compile(r"(<!-- lab: (\S+?)(?: linhas=(\d+)-(\d+))? -->\n```[^\n]*\n)(.*?)(```)", re.S)
alterados = faltando = 0
for md in sorted((RAIZ / "manuscrito").glob("*.md")):
    texto = md.read_text(encoding="utf-8")

    def trocar(m):
        global faltando
        arq = RAIZ / "laboratorios" / m.group(2)
        if not arq.is_file():
            print(f"{md.name}: arquivo ausente {m.group(2)}")
            faltando += 1
            return m.group(0)
        linhas = arq.read_text(encoding="utf-8").splitlines(keepends=True)
        if m.group(3):
            linhas = linhas[int(m.group(3)) - 1:int(m.group(4))]
        corpo = "".join(linhas)
        if not corpo.endswith("\n"):
            corpo += "\n"
        return m.group(1) + corpo + m.group(6)

    novo = PADRAO.sub(trocar, texto)
    if novo != texto:
        md.write_text(novo, encoding="utf-8")
        alterados += 1
print(f"arquivos sincronizados: {alterados}; ausentes: {faltando}")
sys.exit(1 if faltando else 0)
