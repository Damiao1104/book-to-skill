"""Converte o PDF do livro em Markdown bruto, página a página.

Uso: python3 -I extrair.py LIVRO.pdf SAIDA_DIR
Gera SAIDA_DIR/bruto.md e SAIDA_DIR/figuras/*.png
"""
import re
import sys
from pathlib import Path

import pymupdf

PDF, SAIDA = sys.argv[1], Path(sys.argv[2])
FIG = SAIDA / "figuras"
FIG.mkdir(parents=True, exist_ok=True)

TOPO, RODAPE = 62, 785


def is_mono(font):
    return "Mono" in font or "Courier" in font


def is_bold(span):
    return "Bold" in span["font"] or bool(span["flags"] & 16)


def is_italic(span):
    return "Italic" in span["font"] or "Oblique" in span["font"] or bool(span["flags"] & 2)


def dentro(b, r, folga=2):
    x0, y0, x1, y1 = b
    return x0 >= r[0] - folga and y0 >= r[1] - folga and x1 <= r[2] + folga and y1 <= r[3] + folga


def centro_dentro(b, r):
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    return r[0] <= cx <= r[2] and r[1] <= cy <= r[3]


def tabela_md(page, t):
    """Reconstrói linhas da tabela agrupando por espaçamento vertical."""
    bbox = t.bbox
    # limites de coluna a partir das células da primeira linha
    cols = []
    for c in t.rows[0].cells:
        if c is not None:
            cols.append(c[0])
    cols = sorted(set(round(x, 1) for x in cols))
    palavras = [w for w in page.get_text("words") if centro_dentro(w[:4], bbox)]
    if not palavras:
        return None
    # agrupar em linhas por y
    palavras.sort(key=lambda w: (round(w[1]), w[0]))
    linhas = []
    for w in palavras:
        if linhas and abs(linhas[-1]["y"] - w[1]) < 3:
            linhas[-1]["w"].append(w)
        else:
            linhas.append({"y": w[1], "w": [w]})
    gaps = [b["y"] - a["y"] for a, b in zip(linhas, linhas[1:])]
    passo = min([g for g in gaps if g > 4], default=12)
    linhas_tab = []
    for i, l in enumerate(linhas):
        nova = i == 0 or (l["y"] - linhas[i - 1]["y"]) > passo * 1.45
        celulas = [[] for _ in cols]
        for w in sorted(l["w"], key=lambda w: w[0]):
            k = max(j for j, x in enumerate(cols) if w[0] >= x - 3) if w[0] >= cols[0] - 3 else 0
            celulas[k].append(w[4])
        txt = [" ".join(c) for c in celulas]
        if nova or not linhas_tab:
            linhas_tab.append(txt)
        else:
            linhas_tab[-1] = [(a + " " + b).strip() for a, b in zip(linhas_tab[-1], txt)]
    # remover colunas vazias
    usadas = [j for j in range(len(cols)) if any(r[j].strip() for r in linhas_tab)]
    linhas_tab = [[r[j].replace("|", "\\|") for j in usadas] for r in linhas_tab]
    if len(usadas) < 2:
        return None
    out = ["| " + " | ".join(linhas_tab[0]) + " |", "|" + "---|" * len(usadas)]
    for r in linhas_tab[1:]:
        out.append("| " + " | ".join(r) + " |")
    return "\n".join(out)


def main():
    doc = pymupdf.open(PDF)
    blocos_saida = []  # (pagina, tipo, texto)
    nfig = 0
    for pno in range(len(doc)):
        page = doc[pno]
        npag = pno + 1
        blocos_saida.append((npag, "pagina", f"<!-- pdf:{npag} -->"))
        if npag == 1:
            continue
        # tabelas
        tabs = []
        try:
            for t in page.find_tables().tables:
                if t.bbox[1] < TOPO or t.bbox[3] > RODAPE + 20:
                    continue
                md = tabela_md(page, t)
                if md:
                    tabs.append((t.bbox, md))
        except Exception as e:  # noqa
            print("tabela falhou", npag, e, file=sys.stderr)
        # figuras: região entre os metadados da legenda e "Legenda"/"Tipo"
        d = page.get_text("dict")
        lns = []
        for b in d["blocks"]:
            for l in b.get("lines", []):
                t = "".join(s["text"] for s in l["spans"]).strip()
                if t and TOPO < l["bbox"][1] < RODAPE:
                    lns.append((l["bbox"], t, max(s["size"] for s in l["spans"])))
        lns.sort(key=lambda x: (round(x[0][1]), x[0][0]))
        figs = []
        meta = re.compile(r"^(Tipo|Objetivo didático|Descrição da imagem)\s*:")
        for i, (bb, t, sz) in enumerate(lns):
            if not t.startswith("[Imagem"):
                continue
            j = i + 1
            topo = bb[3]
            # pular continuação da legenda e metadados
            em_meta = True
            while j < len(lns):
                b2, t2, s2 = lns[j]
                if b2[1] - topo > 24:
                    break
                if meta.match(t2) or (em_meta and b2[1] - topo < 16 and s2 >= 7.5):
                    topo = b2[3]
                    j += 1
                    continue
                break
            fundo = None
            k = j
            while k < len(lns):
                b2, t2, s2 = lns[k]
                if re.match(r"^(Legenda|Tipo)\s*:", t2):
                    fundo = b2[1]
                    break
                k += 1
            if fundo is None:
                fundo = RODAPE
            if fundo - topo > 30:
                figs.append(pymupdf.Rect(70, topo + 2, page.rect.width - 50, fundo - 2))
        if not figs:
            for info in page.get_image_info():
                r = info["bbox"]
                if r[3] - r[1] > 40 and r[1] > TOPO:
                    figs.append(pymupdf.Rect(r))
        unidas = figs
        fig_saida = []
        for r in unidas:
            nfig += 1
            nome = f"fig-{npag:03d}-{nfig:03d}.png"
            pix = page.get_pixmap(clip=r, dpi=220)
            pix.save(FIG / nome)
            fig_saida.append((r, nome))
        # linhas de texto
        itens = []
        for b in d["blocks"]:
            for l in b.get("lines", []):
                spans = [s for s in l["spans"] if s["text"].strip() or s["text"] == " "]
                if not spans:
                    continue
                bb = l["bbox"]
                if bb[1] < TOPO or bb[1] > RODAPE:
                    continue
                if any(centro_dentro(bb, tb[0]) for tb in tabs):
                    continue
                if any(centro_dentro(bb, f[0]) for f in fig_saida):
                    continue
                itens.append({"bbox": bb, "spans": spans})
        # ordenar por y, juntar spans de mesma linha visual
        itens.sort(key=lambda i: (round(i["bbox"][1]), i["bbox"][0]))
        linhas = []
        for it in itens:
            if linhas and abs(linhas[-1]["bbox"][1] - it["bbox"][1]) < 2.5:
                linhas[-1]["spans"] += it["spans"]
                lb = linhas[-1]["bbox"]
                linhas[-1]["bbox"] = (min(lb[0], it["bbox"][0]), lb[1], max(lb[2], it["bbox"][2]), max(lb[3], it["bbox"][3]))
            else:
                linhas.append({"bbox": it["bbox"], "spans": list(it["spans"])})
        for ln in linhas:
            ln["spans"].sort(key=lambda s: s["bbox"][0])
        # eventos ordenados: linhas, tabelas, figuras
        eventos = [(ln["bbox"][1], "linha", ln) for ln in linhas]
        eventos += [(tb[0][1], "tabela", tb[1]) for tb in tabs]
        eventos += [(f[0].y0, "figura", f[1]) for f in fig_saida]
        eventos.sort(key=lambda e: e[0])
        for y, tipo, obj in eventos:
            if tipo == "tabela":
                blocos_saida.append((npag, "tabela", obj))
            elif tipo == "figura":
                blocos_saida.append((npag, "figura", f"![](figuras/{obj})"))
            else:
                blocos_saida.append((npag, "linha", obj))
    escrever(blocos_saida)


def texto_linha(ln):
    partes = []
    for s in ln["spans"]:
        t = s["text"]
        if is_mono(s["font"]) and t.strip():
            partes.append(("code", t))
        elif is_bold(s) and t.strip():
            partes.append(("b", t))
        elif is_italic(s) and t.strip():
            partes.append(("i", t))
        else:
            partes.append(("t", t))
    # juntar consecutivos do mesmo tipo
    out = []
    for k, t in partes:
        if out and out[-1][0] == k:
            out[-1][1] += t
        else:
            out.append([k, t])
    s = ""
    for k, t in out:
        if k == "code":
            lead = " " if t.startswith(" ") else ""
            trail = " " if t.endswith(" ") else ""
            s += f"{lead}`{t.strip()}`{trail}"
        elif k == "b":
            lead = " " if t.startswith(" ") else ""
            trail = " " if t.endswith(" ") else ""
            s += f"{lead}**{t.strip()}**{trail}"
        elif k == "i":
            lead = " " if t.startswith(" ") else ""
            trail = " " if t.endswith(" ") else ""
            s += f"{lead}*{t.strip()}*{trail}"
        else:
            s += t
    return s


def escrever(blocos):
    out = []
    par = []  # linhas do parágrafo corrente
    codigo = []  # (x, texto) do bloco de código corrente
    ultimo = None  # bbox da última linha de prosa
    tam_prosa = None

    def fecha_par():
        nonlocal par
        if par:
            txt = ""
            for p in par:
                if txt.endswith("-") and not txt.endswith(" -"):
                    txt = txt + p.lstrip()
                elif txt:
                    txt = txt + " " + p.strip()
                else:
                    txt = p.strip()
            txt = re.sub(r"\s+", " ", txt).replace("** **", " ").replace("****", "")
            out.append(txt.strip())
            out.append("")
        par = []

    def fecha_cod():
        nonlocal codigo
        if codigo:
            x0 = min(x for x, _, _ in codigo)
            larg = min((w for _, _, w in codigo if w), default=4.2)
            out.append("```")
            yant = None
            for x, t, w in codigo:
                ind = int(round((x - x0) / larg))
                out.append(" " * ind + t.rstrip())
            out.append("```")
            out.append("")
        codigo = []

    for npag, tipo, obj in blocos:
        if tipo == "pagina":
            out.append(obj)
            continue
        if tipo in ("tabela", "figura"):
            fecha_par()
            fecha_cod()
            out.append(obj)
            out.append("")
            ultimo = None
            continue
        ln = obj
        spans = [s for s in ln["spans"] if s["text"].strip()]
        if not spans:
            continue
        todo_mono = all(is_mono(s["font"]) for s in spans)
        bb = ln["bbox"]
        if todo_mono:
            fecha_par()
            texto = "".join(s["text"] for s in ln["spans"])
            s0 = spans[0]
            largura = (s0["bbox"][2] - s0["bbox"][0]) / max(len(s0["text"]), 1)
            x = s0["bbox"][0]
            # linha em branco dentro do código
            if codigo and bb[1] - codigo_y[-1] > s0["size"] * 2.2:
                codigo.append((x, "", largura))
            codigo.append((x, texto, largura))
            codigo_y.append(bb[1])
            ultimo = None
            continue
        fecha_cod()
        codigo_y.clear()
        s0 = spans[0]
        tam = round(s0["size"], 1)
        txt = texto_linha(ln)
        titulo = all(is_bold(s) for s in spans) and tam >= 11.5 and "Sans" in s0["font"] or (
            all(is_bold(s) for s in spans) and tam >= 11.5 and "Verdana" in s0["font"])
        if titulo:
            fecha_par()
            t = re.sub(r"\*\*", "", txt).strip()
            if re.match(r"^MÓDULO \d", t) or tam >= 13.5:
                nivel = "#"
            elif re.match(r"^(Capítulo|Extensão do capítulo|Apêndice [A-Z] –|Encerramento do Módulo)", t):
                nivel = "##"
            else:
                nivel = "###"
            # títulos quebrados em duas linhas
            if out and out[-1] == "" and len(out) > 1 and out[-2].startswith(nivel + " ") and ultimo_titulo_y and bb[1] - ultimo_titulo_y[0] < tam * 1.6:
                out[-2] = out[-2] + " " + t
            else:
                out.append(f"{nivel} {t}")
                out.append("")
            ultimo_titulo_y[:] = [bb[1]]
            ultimo = None
            continue
        # parágrafos
        novo = False
        if ultimo is None:
            novo = True
        else:
            gap = bb[1] - ultimo[1]
            if gap > tam * 1.75 or gap < 0:
                novo = True
            elif bb[0] - ultimo_x0[0] > 20 and tam >= 11:
                novo = True  # recuo de primeira linha
            elif tam_prosa and abs(tam - tam_prosa) > 1:
                novo = True
        if re.match(r"^\*?\*?(Dica|Atenção|Boas práticas|Erro comum|Tipo|Objetivo didático|Descrição da imagem|Legenda|Fonte|Explicação|Limite desta extensão|Referências?)\s*:", re.sub(r"\*", "", txt)):
            novo = True
        if re.match(r"^\*?\*?(Tabela \d+ –|\[Imagem )", txt):
            novo = True
        if re.match(r"^(- |• |\d+\. )", txt.strip()):
            novo = True
        if novo:
            fecha_par()
        par.append(txt)
        ultimo = bb
        ultimo_x0[:] = [min(bb[0], ultimo_x0[0]) if not novo else bb[0]]
        tam_prosa = tam
    fecha_par()
    fecha_cod()
    (SAIDA / "bruto.md").write_text("\n".join(out))


codigo_y = []
ultimo_titulo_y = [None]
ultimo_x0 = [0]
main()
