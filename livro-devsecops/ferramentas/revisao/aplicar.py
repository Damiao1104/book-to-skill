"""Aplica edicoes exatas ao manuscrito: python3 aplicar.py lote.py [...]
Cada lote define E = [(arquivo, antigo, novo), ...]. Cada 'antigo' precisa
ocorrer exatamente uma vez; senao, nada daquele arquivo e gravado."""
import runpy
import sys
from collections import defaultdict
from pathlib import Path

M = Path(__file__).resolve().parents[2] / "manuscrito"
erros = 0
for lote in sys.argv[1:]:
    por_arquivo = defaultdict(list)
    dados = runpy.run_path(lote)
    for arq, antigo, novo in dados.get("E", []):
        por_arquivo[arq].append((antigo, novo))
    # M: marca um bloco de codigo (pela primeira linha) como copia de um arquivo do lab
    for arq, primeira, caminho in dados.get("M", []):
        antigo = "```\n" + primeira
        por_arquivo[arq].append((antigo, f"<!-- lab: {caminho} -->\n```\n" + primeira))
    for arq, edicoes in por_arquivo.items():
        caminho = M / arq
        texto = caminho.read_text(encoding="utf-8")
        ok = True
        for antigo, novo in edicoes:
            n = texto.count(antigo)
            if n != 1:
                print(f"[{lote}] {arq}: {n} ocorrencias de: {antigo[:70]!r}")
                ok = False
                continue
            texto = texto.replace(antigo, novo)
        if ok:
            caminho.write_text(texto, encoding="utf-8")
        else:
            erros += 1
print("arquivos com erro:", erros)
sys.exit(1 if erros else 0)
