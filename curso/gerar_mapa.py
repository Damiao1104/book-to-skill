#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o mapa .mmap do curso a partir dos textos em curso/disciplinas/.

    python3 curso/gerar_mapa.py                  # curso completo -> curso.mmap
    python3 curso/gerar_mapa.py --disciplina 3   # so a 3 -> disciplina-03.mmap
    python3 curso/gerar_mapa.py --separados      # um mapa por disciplina

Formato dos textos (para acrescentar uma disciplina basta criar o ficheiro):

    # 08 Titulo da disciplina
    > Nota de abertura, lida no no da disciplina.
    ## Seccao
    - Topico
      Explicacao narrada (a nota do no), indentada.
"""

from __future__ import annotations

import argparse
import glob
import os
import re
import sys
import zipfile
from dataclasses import dataclass, field
from xml.sax.saxutils import escape, quoteattr

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "disciplinas")
NS = "http://schemas.mindjet.com/MindManager/Application/2003"
TITULO = "Engenharia de Software com IA"


@dataclass
class Topico:
    texto: str
    nota: str = ""
    filhos: list["Topico"] = field(default_factory=list)
    numero: int = 0


def ler_disciplina(caminho: str) -> Topico:
    """Le um texto. Uma linha fora do formato e erro: nada se perde calado."""
    disciplina = seccao = topico = None
    with open(caminho, encoding="utf-8") as f:
        for n, linha in enumerate(f, 1):
            linha = linha.rstrip()
            conteudo = linha.strip()
            if not conteudo:
                continue
            if disciplina is None:
                achado = re.fullmatch(r"# (\d+) (.+)", linha)
                if achado:
                    numero = int(achado[1])
                    disciplina = Topico(
                        f"Disciplina {numero}: {achado[2]}", numero=numero
                    )
                    continue
            elif linha.startswith("> ") and seccao is None:
                disciplina.nota = f"{disciplina.nota} {linha[2:]}".strip()
                continue
            elif linha.startswith("## "):
                seccao, topico = Topico(linha[3:].strip()), None
                disciplina.filhos.append(seccao)
                continue
            elif linha.startswith("- ") and seccao is not None:
                topico = Topico(linha[2:].strip())
                seccao.filhos.append(topico)
                continue
            elif linha.startswith("  ") and topico is not None:
                topico.nota = f"{topico.nota} {conteudo}".strip()
                continue
            raise SystemExit(f"{caminho}:{n}: linha fora do formato: {linha}")
    if disciplina is None:
        raise SystemExit(f"{caminho}: ficheiro vazio")
    return disciplina


def xml_do_topico(t: Topico) -> str:
    # A ordem SubTopics, Text, NotesGroup e a que o MindManager grava.
    partes = []
    if t.filhos:
        filhos = "".join(xml_do_topico(f) for f in t.filhos)
        partes.append(f"<ap:SubTopics>{filhos}</ap:SubTopics>")
    partes.append(f"<ap:Text PlainText={quoteattr(t.texto)}/>")
    if t.nota:
        partes.append(
            f"<ap:NotesGroup><ap:NotesXhtmlData PreviewPlainText={quoteattr(t.nota)}>"
            '<html xmlns="http://www.w3.org/1999/xhtml"><body>'
            f"<p>{escape(t.nota)}</p></body></html>"
            "</ap:NotesXhtmlData></ap:NotesGroup>"
        )
    return "<ap:Topic>" + "".join(partes) + "</ap:Topic>"


def escrever_mmap(raiz: Topico, destino: str) -> None:
    documento = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<ap:Map xmlns:ap="{NS}"><ap:OneTopic>{xml_do_topico(raiz)}'
        "</ap:OneTopic></ap:Map>"
    )
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("Document.xml", documento)


def contar(t: Topico) -> int:
    return 1 + sum(contar(f) for f in t.filhos)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Gera o mapa .mmap do curso.")
    quais = p.add_mutually_exclusive_group()
    quais.add_argument("--disciplina", type=int, help="gerar so a disciplina N")
    quais.add_argument(
        "--separados", action="store_true", help="gerar um mapa por disciplina"
    )
    p.add_argument("--saida", help="ficheiro a escrever (com --separados, a pasta)")
    cfg = p.parse_args(argv)

    disciplinas = [
        ler_disciplina(c) for c in sorted(glob.glob(os.path.join(PASTA, "*.md")))
    ]
    if cfg.separados:
        pasta = cfg.saida or "."
        os.makedirs(pasta, exist_ok=True)
        for d in disciplinas:
            destino = os.path.join(pasta, f"disciplina-{d.numero:02d}.mmap")
            escrever_mmap(d, destino)
            print(f"Escrito {destino} — {contar(d)} nos.")
        return 0

    if cfg.disciplina is not None:
        raiz = next((d for d in disciplinas if d.numero == cfg.disciplina), None)
        if raiz is None:
            tem = ", ".join(str(d.numero) for d in disciplinas)
            raise SystemExit(f"Nao ha disciplina {cfg.disciplina}. Existem: {tem}")
        destino = cfg.saida or f"disciplina-{cfg.disciplina:02d}.mmap"
    else:
        raiz = Topico(TITULO, filhos=disciplinas)
        destino = cfg.saida or "curso.mmap"

    escrever_mmap(raiz, destino)
    print(f"Escrito {destino} — {contar(raiz)} nos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
