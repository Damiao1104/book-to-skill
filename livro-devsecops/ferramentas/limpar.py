"""Limpeza editorial automática de cada arquivo do manuscrito.

- Figuras: remove Tipo/Objetivo didático/Fonte; Descrição vira texto
  alternativo; Legenda vira legenda; Explicação vira parágrafo comum.
- Tabelas: legenda "Tabela N – A / B" vira legenda numerada por capítulo.
- "Fonte: elaboração própria." é removida.
- Dica/Atenção/Boas práticas/Erro comum viram blocos ::: estilizados.
Uso: python3 -I limpar.py ORIGEM_DIR DESTINO_DIR
"""
import re
import sys
from pathlib import Path

ORIG, DEST = Path(sys.argv[1]), Path(sys.argv[2])
DEST.mkdir(parents=True, exist_ok=True)

CALLOUT = {
    "Dica": "dica",
    "Atenção": "atencao",
    "Boas práticas": "boas-praticas",
    "Erro comum": "erro-comum",
}


def desnegrito(s):
    return re.sub(r"\*\*|(?<!\*)\*(?!\*)", "", s).strip()


def capitulo_de(nome):
    m = re.match(r"(\d\d)-(\d\d)", nome)
    if not m:
        return None
    mod, cap = int(m.group(1)), int(m.group(2))
    if mod == 0 or mod >= 90 or cap in (0, 99):
        return None
    return f"{mod}.{cap}"


def blocos(texto):
    """Divide em parágrafos preservando blocos de código inteiros."""
    out, cod = [], None
    for parte in re.split(r"(```[^\n]*\n.*?\n```)", texto, flags=re.S):
        if parte.startswith("```"):
            out.append(parte)
        else:
            out += [x for x in parte.split("\n\n") if x.strip()]
    return out


def processar(texto, nome):
    pars = blocos(texto)
    saida = []
    cap = capitulo_de(nome)
    nfig = ntab = 0
    i = 0
    while i < len(pars):
        if pars[i].startswith("```"):
            saida.append(pars[i])
            i += 1
            continue
        p = pars[i].strip()
        bruto = desnegrito(p)
        # ---- figura
        m = re.match(r"^\[Imagem\s+([\d.]+)\s*[–-]\s*(.+?)\]?$", bruto, re.S)
        if m:
            titulo = re.sub(r"\s+", " ", m.group(2)).rstrip("]").strip()
            campos = {"img": None, "desc": "", "leg": ""}
            j = i + 1
            while j < len(pars):
                q = pars[j].strip()
                qb = desnegrito(q)
                if q.startswith("!["):
                    campos["img"] = re.search(r"\((figuras/[^)]+)\)", q).group(1)
                    j += 1
                    continue
                if re.match(r"^(Tipo|Objetivo didático|Descrição da imagem|Legenda|Fonte)\s*:", qb):
                    for rot, val in re.findall(
                        r"(Tipo|Objetivo didático|Descrição da imagem|Legenda|Fonte)\s*:\s*(.*?)(?=\s(?:Tipo|Objetivo didático|Descrição da imagem|Legenda|Fonte)\s*:|$)",
                        qb, re.S):
                        if rot == "Descrição da imagem":
                            campos["desc"] = val.strip()
                        elif rot == "Legenda":
                            campos["leg"] = val.strip()
                    j += 1
                    continue
                break
            nfig += 1
            ident = f"{cap}.{nfig}" if cap else m.group(1)
            leg = f"Figura {ident} – {titulo}."
            if campos["leg"]:
                leg += " " + campos["leg"].rstrip(".") + "."
            alt = campos["desc"].replace('"', "'")
            if campos["img"]:
                saida.append(f'![{leg}]({campos["img"]}){{fig-alt="{alt}"}}')
            i = j
            # Explicação: vira parágrafo comum
            if i < len(pars) and desnegrito(pars[i]).startswith("Explicação:"):
                saida.append(re.sub(r"^\**Explicação:\**\s*", "", pars[i].strip()).strip()[0].upper()
                             + re.sub(r"^\**Explicação:\**\s*", "", pars[i].strip()).strip()[1:])
                i += 1
            continue
        # ---- legenda de tabela
        m = re.match(r"^Tabela\s+\d+\s*[–-]\s*(.+)$", bruto, re.S)
        if m and i + 1 < len(pars) and pars[i + 1].lstrip().startswith("|"):
            ntab += 1
            ident = f"{cap}.{ntab}" if cap else f"{ntab}"
            saida.append(pars[i + 1].strip() + f"\n\n: Tabela {ident}")
            i += 2
            continue
        if p.startswith("|") and (not saida or not saida[-1].startswith("|")):
            # tabela sem legenda
            ntab += 1
            ident = f"{cap}.{ntab}" if cap else f"{ntab}"
            saida.append(p + f"\n\n: Tabela {ident}")
            i += 1
            continue
        # ---- fonte
        if re.match(r"^Fonte: elaboração própria\.?$", bruto):
            i += 1
            continue
        if re.match(r"^Fonte:", bruto) and saida and ": Tabela" in saida[-1]:
            saida[-1] += " " + bruto  # anexa a fonte à legenda
            i += 1
            continue
        # ---- callouts
        m = re.match(r"^(Dica|Atenção|Boas práticas|Erro comum)\s*:\s*(.*)$", bruto, re.S)
        if m:
            corpo = re.sub(r"^\*\*[^*]+:\*\*\s*", "", p)
            saida.append(f"::: {CALLOUT[m.group(1)]}\n**{m.group(1)}:** {corpo.strip()}\n:::")
            i += 1
            continue
        # ---- limpeza de spans
        p = re.sub(r"`([^`\n]+)`\s`([^`\n]+)`", r"`\1 \2`", p)
        p = re.sub(r"`([^`\n]+)`\s`([^`\n]+)`", r"`\1 \2`", p)
        p = re.sub(r"\*\*\s+\*\*", " ", p)
        saida.append(p)
        i += 1
    return "\n\n".join(s for s in saida if s.strip()) + "\n"


for f in sorted(ORIG.glob("*.md")):
    if f.name.startswith("_descartar"):
        continue
    (DEST / f.name).write_text(processar(f.read_text(), f.name))
print("ok")
