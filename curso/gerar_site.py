#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o site do curso (slides narrados, jogos, resumo e treino).

    python3 curso/gerar_site.py                 # -> site-curso/
    python3 curso/gerar_site.py --saida PASTA

O texto vem de curso/disciplinas/; figuras, jogos e questoes, de curso/site/.
Se PASTA/audio/tempos.json existir (ver curso/gravar.py), usa a voz gravada;
sem ele, o site fala com a voz em portugues do navegador.
Se PASTA/acervo.json existir ({"5": [["Titulo", "por que ler", "https://..."]]}),
cada disciplina mostra a lista em "Do seu acervo". O ficheiro e pessoal: nao vai
para o repositorio.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, "site")]

from extras import EXTRAS, PARES  # noqa: E402
from gerar_mapa import PASTA, ler_disciplina  # noqa: E402

CORES = {1: 1, 2: 1, 3: 3, 4: 3, 5: 2, 6: 2, 7: 2, 8: 4, 9: 4, 10: 5, 11: 5}


def frases(texto: str) -> list[str]:
    return [p for p in re.split(r"(?<=[.?!])\s+(?=[A-ZÀ-Ý0-9])", texto) if p]


def slides_da(disciplina, titulo: str) -> list[dict]:
    objetivos, *seccoes = disciplina.filhos
    slides = [
        {"k": "capa", "h": f"Disciplina {disciplina.numero}. {titulo}.", "f": frases(disciplina.nota)},
        {"k": "obj", "h": "Objetivos", "f": [o.texto for o in objetivos.filhos]},
    ]
    for sec in seccoes:
        slides.append({"k": "sec", "h": sec.texto, "f": [], "l": [t.texto for t in sec.filhos]})
        for t in sec.filhos:
            pergunta = t.texto.startswith("Pergunta: ")
            cabeca = t.texto[len("Pergunta: "):] if pergunta else t.texto
            cabeca = cabeca[0].upper() + cabeca[1:]
            slides.append({"k": "per" if pergunta else "top", "s": sec.texto, "h": cabeca, "f": frases(t.nota)})
    return slides


def montar() -> dict:
    disciplinas, questoes = [], []
    for caminho in sorted(glob.glob(os.path.join(PASTA, "*.md"))):
        d = ler_disciplina(caminho)
        titulo = d.texto.split(": ", 1)[1]
        x = EXTRAS[d.numero]
        t, botoes, itens = x["jogo"]
        disciplinas.append({
            "titulo": titulo, "cor": CORES[d.numero], "intro": d.nota,
            "objetivos": [f"{o.texto}. {o.nota}" if o.nota else o.texto for o in d.filhos[0].filhos],
            "legenda": x["legenda"], "dica": x["dica"], "resumo": x["resumo"],
            "jogo": {"t": t, "b": botoes, "i": itens},
            "secoes": [{"h": s.texto, "t": [[n.texto, n.nota] for n in s.filhos]} for s in d.filhos[1:]],
            "slides": slides_da(d, titulo),
        })
        for n, (gabarito, enunciado, comentario) in enumerate(x["questoes"], 1):
            q = {"id": f"{d.numero}-{n}", "d": d.numero, "s": enunciado, "c": comentario}
            q["g" if isinstance(gabarito, str) else "o"] = gabarito
            questoes.append(q)
    return {"disciplinas": disciplinas, "questoes": questoes, "pares": PARES}


def gerar(saida: str) -> dict:
    curso = montar()
    tempos = os.path.join(saida, "audio", "tempos.json")
    if os.path.exists(tempos):
        with open(tempos, encoding="utf-8") as f:
            curso["audio"] = json.load(f)
    capitulos = os.path.join(saida, "videos", "capitulos.json")
    if os.path.exists(capitulos):
        with open(capitulos, encoding="utf-8") as f:
            curso["videos"] = json.load(f)
    acervo = os.path.join(saida, "acervo.json")
    if os.path.exists(acervo):
        with open(acervo, encoding="utf-8") as f:
            curso["acervo"] = json.load(f)
    os.makedirs(saida, exist_ok=True)
    for nome in ("index.html", "app.js", "figuras.js", "gerador.js", "mapa.js", "videos.js", "capa.png"):
        shutil.copy(os.path.join(AQUI, "site", nome), os.path.join(saida, nome))
    with open(os.path.join(saida, "dados.js"), "w", encoding="utf-8") as f:
        f.write("window.CURSO=" + json.dumps(curso, ensure_ascii=False, indent=0) + ";\n")
    return curso


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Gera o site do curso.")
    p.add_argument("--saida", default="site-curso")
    a = p.parse_args()
    c = gerar(a.saida)
    n = sum(len(d["slides"]) for d in c["disciplinas"])
    print(f"{a.saida}/index.html: {len(c['disciplinas'])} disciplinas, {n} slides, {len(c['questoes'])} questoes")
