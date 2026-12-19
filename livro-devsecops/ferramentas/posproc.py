"""Remove marcadores de página e une parágrafos/códigos quebrados entre páginas.
Uso: python3 -I posproc.py bruto.md limpo.md"""
import re, sys
t = open(sys.argv[1]).read()
# código quebrado entre páginas: fecha ``` + marcador + abre ```
t = re.sub(r"```\n\n?(<!-- pdf:\d+ -->\n)```\n", r"\1", t)
blocos, atual, em = [], [], False
for l in t.split("\n"):
    if l.startswith("<!-- pdf:"):
        continue
    if l.startswith("```"):
        if not em:
            if atual: blocos.append(("t", "\n".join(atual)))
            atual, em = [l], True
        else:
            atual.append(l); blocos.append(("c", "\n".join(atual))); atual, em = [], False
        continue
    atual.append(l)
if atual: blocos.append(("c" if em else "t", "\n".join(atual)))
saida = []
for k, b in blocos:
    if k == "t":
        b = re.sub(r"([^\n.:;!?\)\]>|`*])\n\n([a-zà-ú(])", r"\1 \2", b)
        b = re.sub(r"\n{3,}", "\n\n", b)
    saida.append(b)
open(sys.argv[2], "w").write("\n".join(saida))
