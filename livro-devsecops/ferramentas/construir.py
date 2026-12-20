"""Constrói o livro: HTML intermediário, PDF de impressão (WeasyPrint) e EPUB (pandoc).

Uso: python3 -I ferramentas/construir.py [pdf|epub|digital|tudo]
Executar a partir da pasta livro-devsecops/.
"""
import html
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MAN = RAIZ / "manuscrito"
SAIDA = RAIZ / "saida"
ESTILO = RAIZ / "estilo"
SAIDA.mkdir(exist_ok=True)

TITULO = "DevSecOps em Profundidade"
SUBTITULO = "Do pipeline seguro à IA confiável: proteja e comprove a segurança do seu software"
AUTOR = "Damião dos Santos"
EDICAO = "1ª edição"
ANO = "2027"
REPO = "https://github.com/damiao1104/devsecops-em-profundidade"


def arquivos():
    return [f for f in sorted(MAN.glob("*.md")) if not f.name.startswith("_")]


def markdown_completo():
    partes = []
    for f in arquivos():
        partes.append(f"<!-- arquivo: {f.name} -->\n\n" + f.read_text().strip().replace("{{REPO}}", REPO) + "\n")
    return "\n\n".join(partes)


def pandoc_html(md):
    r = subprocess.run(
        ["pandoc", "-f", "markdown+fenced_divs+pipe_tables+implicit_figures+link_attributes-smart",
         "-t", "html5", "--section-divs", "--no-highlight", "--wrap=none"],
        input=md, capture_output=True, text=True, check=True)
    return r.stdout


def marcar(corpo):
    saida = []
    pos = 0
    for m in re.finditer(r'<section id="([^"]+)"( class="[^"]*")?>\s*<h([12])[^>]*>(.*?)</h\3>', corpo, re.S):
        sid, cls, nivel, titulo = m.group(1), m.group(2) or "", m.group(3), m.group(4)
        texto = re.sub(r"<[^>]+>", "", titulo)
        extra = []
        if nivel == "1":
            extra.append("modulo" if texto.startswith("MÓDULO") else "pretextual")
        else:
            extra.append("capitulo")
        classes = (re.sub(r'class="|"', "", cls).strip() + " " + " ".join(extra)).strip()
        novo = m.group(0).replace(f'<section id="{sid}"{cls}>', f'<section id="{sid}" class="{classes}">', 1)
        saida.append(corpo[pos:m.start()])
        saida.append(novo)
        pos = m.end()
    saida.append(corpo[pos:])
    return "".join(saida)


def sumario(corpo):
    itens = []
    for m in re.finditer(r'<section id="([^"]+)" class="([^"]*)">\s*<h([12])[^>]*>(.*?)</h\3>', corpo, re.S):
        sid, cls, nivel, titulo = m.groups()
        texto = re.sub(r"<[^>]+>", "", titulo).strip()
        if "semsumario" in cls:
            continue
        tipo = "mod" if "modulo" in cls else ("pre" if "pretextual" in cls else "cap")
        itens.append(f'<li class="toc-{tipo}"><a href="#{sid}">{texto}</a></li>')
    return '<nav id="sumario"><h1>Sumário</h1><ul>' + "\n".join(itens) + "</ul></nav>"


def paginas_iniciais():
    return f"""
<section class="folha-rosto">
  <p class="fr-autor">{AUTOR}</p>
  <h1 class="fr-titulo">{TITULO}</h1>
  <p class="fr-sub">{SUBTITULO}</p>
  <p class="fr-ed">{EDICAO} · {ANO}</p>
</section>
<section class="creditos">
  <p><strong>{TITULO}</strong><br/>{SUBTITULO}</p>
  <p>Copyright © {ANO} {AUTOR}. Todos os direitos reservados. Nenhuma parte desta obra pode ser reproduzida sem autorização do autor, exceto trechos curtos para citação e os arquivos de laboratório, distribuídos sob a licença indicada no repositório.</p>
  <p>{EDICAO}, {ANO}.</p>
  <p>Os cenários empresariais deste livro são fictícios. Resultados de laboratório não equivalem a certificação, parecer jurídico ou comprovação de segurança de um ambiente de produção. Confirme versões, licenças e requisitos antes de usar os exemplos em ambientes profissionais.</p>
  <p>Marcas citadas pertencem a seus titulares e são mencionadas apenas para identificação.</p>
  <p class="isbn">ISBN: a definir na publicação.</p>
</section>
"""


def html_final(corpo, para_impressao=True):
    css = (ESTILO / "livro.css").read_text()
    fontes = ESTILO / "fontes"
    css = css.replace("url(fontes/", f"url({fontes.as_uri()}/")
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"/><title>{TITULO}</title>
<style>{css}</style></head><body>
{paginas_iniciais()}
{sumario(corpo)}
<main>{corpo}</main>
</body></html>"""


def construir_pdf():
    md = markdown_completo()
    corpo = marcar(pandoc_html(md))
    # imagens com caminho absoluto
    corpo = corpo.replace('src="figuras/', f'src="{(RAIZ / "figuras").as_uri()}/')
    doc = html_final(corpo)
    (SAIDA / "livro.html").write_text(doc)
    from weasyprint import HTML
    HTML(string=doc, base_url=str(RAIZ)).write_pdf(SAIDA / "DevSecOps-em-Profundidade-miolo.pdf")
    print("PDF ok")


def construir_epub():
    md = markdown_completo()
    meta = SAIDA / "meta.yaml"
    meta.write_text(f"""---
title: "{TITULO}"
subtitle: "{SUBTITULO}"
author: "{AUTOR}"
lang: pt-BR
rights: "Copyright © {ANO} {AUTOR}"
---
""")
    entrada = SAIDA / "livro-epub.md"
    entrada.write_text(md)
    capa = RAIZ / "capa" / "capa-ebook.jpg"
    cmd = ["pandoc", str(meta), str(entrada), "-f", "markdown+fenced_divs+pipe_tables+implicit_figures+link_attributes-smart",
           "-o", str(SAIDA / "DevSecOps-em-Profundidade.epub"), "--toc", "--toc-depth=2",
           "--split-level=2", "--css", str(ESTILO / "epub.css"), "--resource-path", str(RAIZ)]
    for f in sorted((ESTILO / "fontes").glob("*.ttf")):
        cmd += ["--epub-embed-font", str(f)]
    if capa.exists():
        cmd += ["--epub-cover-image", str(capa)]
    subprocess.run(cmd, check=True, cwd=RAIZ)
    print("EPUB ok")


def construir_digital():
    """PDF para venda direta (Hotmart): capa do ebook como primeira página + miolo."""
    capa = RAIZ / "capa" / "capa-ebook.jpg"
    miolo = SAIDA / "DevSecOps-em-Profundidade-miolo.pdf"
    if not capa.exists() or not miolo.exists():
        sys.exit("gere antes a capa (ferramentas/capa/gerar_capa.js) e o PDF (construir.py pdf)")
    from weasyprint import HTML
    from pypdf import PdfReader, PdfWriter
    html_capa = f"""<!DOCTYPE html><html><head><style>
@page {{ size: 6.69in 9.61in; margin: 0; background: #0d2238; }}
body {{ margin: 0; }}
img {{ display: block; width: 6.69in; height: 9.61in; object-fit: contain; }}
</style></head><body><img src="{capa.as_uri()}"/></body></html>"""
    pdf_capa = SAIDA / "capa-digital.pdf"
    HTML(string=html_capa).write_pdf(pdf_capa)
    w = PdfWriter()
    w.append(PdfReader(pdf_capa))
    w.append(PdfReader(miolo))  # append preserva marcadores e links internos
    w.add_metadata({"/Title": f"{TITULO}: {SUBTITULO}", "/Author": AUTOR})
    w.write(SAIDA / "DevSecOps-em-Profundidade-digital.pdf")
    pdf_capa.unlink()
    print("PDF digital ok")


if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "tudo"
    if alvo in ("pdf", "tudo"):
        construir_pdf()
    if alvo in ("epub", "tudo"):
        construir_epub()
    if alvo in ("digital", "tudo"):
        construir_digital()
