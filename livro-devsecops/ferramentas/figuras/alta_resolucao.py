"""Refaz as figuras do livro em alta resolução a partir do PDF de origem.

- Figura com imagem embutida: extrai a imagem original, sem reamostrar.
- Figura vetorial: localiza a área na página e renderiza a 600 dpi.
As figuras desenhadas em HTML (ferramentas/figuras/*.html) são capturadas por capturar.js.

Uso, a partir de livro-devsecops/:
  python3 -I ferramentas/figuras/alta_resolucao.py CAMINHO_DO_PDF_DE_ORIGEM
"""
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
FIG = RAIZ / "figuras"
DPI_EXTRACAO = 220   # resolução usada na extração original (ferramentas/extrair.py)
DPI_VETOR = 600
X0, MARGEM_DIR = 70, 50  # área horizontal usada pela extração original


def recortar_branco(im, folga=12, limiar=248):
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a < limiar)
    if len(xs) == 0:
        return im
    x0, x1 = max(xs.min() - folga, 0), min(xs.max() + folga, im.width)
    y0, y1 = max(ys.min() - folga, 0), min(ys.max() + folga, im.height)
    return im.crop((x0, y0, x1, y1))


def imagem_embutida(doc, info):
    pix = pymupdf.Pixmap(doc, info["xref"])
    if pix.alpha or pix.n - pix.alpha != 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    return im


def localizar_vetorial(pagina, atual):
    """Acha o y em que a figura atual (renderizada a 220 dpi) começa na página."""
    r = pymupdf.Rect(X0, 0, pagina.rect.width - MARGEM_DIR, pagina.rect.height)
    pix = pagina.get_pixmap(clip=r, dpi=DPI_EXTRACAO)
    pg = np.asarray(Image.frombytes("RGB", (pix.width, pix.height), pix.samples).convert("L"), dtype=np.int16)
    fg = np.asarray(atual.convert("L"), dtype=np.int16)
    w = min(pg.shape[1], fg.shape[1])
    pg, fg = pg[:, :w], fg[:, :w]
    h = fg.shape[0]
    custos = [np.abs(pg[y:y + h] - fg).mean() for y in range(0, pg.shape[0] - h)]
    y = int(np.argmin(custos))
    if custos[y] > 3:
        raise RuntimeError(f"figura não localizada (diferença média {custos[y]:.1f})")
    topo = y * 72 / DPI_EXTRACAO
    return pymupdf.Rect(X0, topo, pagina.rect.width - MARGEM_DIR, topo + h * 72 / DPI_EXTRACAO)


def main(origem):
    doc = pymupdf.open(origem)
    html = {p.stem for p in (RAIZ / "ferramentas" / "figuras").glob("*.html")}
    feitas = {"embutida": 0, "vetorial": 0}
    for f in sorted(FIG.glob("fig-*.png")):
        if f.stem in html:
            continue
        pagina = doc[int(f.stem[4:7]) - 1]
        imgs = [i for i in pagina.get_image_info(xrefs=True) if i["bbox"][3] - i["bbox"][1] > 40]
        if len(imgs) == 1:
            im = imagem_embutida(doc, imgs[0])
            tipo = "embutida"
        elif not imgs:
            area = localizar_vetorial(pagina, Image.open(f))
            pix = pagina.get_pixmap(clip=area, dpi=DPI_VETOR)
            im = recortar_branco(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
            tipo = "vetorial"
        else:
            raise RuntimeError(f"{f.name}: {len(imgs)} imagens na página; revise manualmente")
        im.save(f, optimize=True)
        feitas[tipo] += 1
        print(f"{f.name}: {tipo} {im.width}x{im.height}")
    print("total:", feitas)


if __name__ == "__main__":
    main(sys.argv[1])
