"""Gera o Apendice B a partir de laboratorios/REGISTRO-DE-VALIDACAO.md,
para que o livro e o repositorio nunca divirjam."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
registro = (RAIZ / "laboratorios" / "REGISTRO-DE-VALIDACAO.md").read_text(encoding="utf-8")
linhas = registro.splitlines()[1:]  # descarta o titulo do arquivo
corpo, n_tab = [], 0
titulos = {"## Executado": "### B.1 O que foi executado",
           "## Achados durante a validação (já corrigidos no código e no livro)": "### B.2 Defeitos encontrados durante a validação",
           "## Não executado neste ambiente": "### B.3 O que não foi executado"}
for l in linhas:
    if l in titulos:
        corpo.append(titulos[l]); continue
    corpo.append(l)
    if l.startswith("|---"):
        n_tab += 1
texto = "\n".join(corpo)
# legenda das tabelas, no padrao do livro
partes = texto.split("\n\n")
saida, k = [], 0
for p in partes:
    saida.append(p)
    if p.lstrip().startswith("| ") and "|---" in p:
        k += 1
        saida.append(f": Tabela B.{k}")
intro = """# Apêndice B – Registro de validação

Este apêndice reproduz o arquivo `REGISTRO-DE-VALIDACAO.md` do repositório do livro, gerado a partir dele para que os dois nunca divirjam. Os resultados do Módulo 07 com cluster k3s e modelo local, de outubro de 2026, estão no encerramento daquele módulo e não se repetem aqui.
"""
(RAIZ / "manuscrito" / "91-B-registro-validacao.md").write_text(intro + "\n" + "\n\n".join(saida) + "\n", encoding="utf-8")
print("Apêndice B gerado com", k, "tabelas")
