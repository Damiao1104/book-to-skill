"""Divide o Markdown limpo em arquivos por seção, na nova ordem do livro.

Uso: python3 -I dividir.py limpo.md manuscrito/
Cada entrada: (arquivo de saída, padrão do início no texto original).
A seção vai do início até o próximo início (na ordem original do texto).
"""
import re
import sys
from pathlib import Path

ORIGEM, DESTINO = Path(sys.argv[1]), Path(sys.argv[2])
DESTINO.mkdir(parents=True, exist_ok=True)

# (arquivo, regex do início, título novo)
SECOES = [
    ("_descartar-abertura.md", r"^# DevSecOps em Profundidade", None),
    ("00-03-nota-do-autor.md", r"^# Nota do autor", "Nota do autor"),
    ("_descartar-nota-revisao.md", r"^# Nota da revisão técnica", None),
    ("00-05-apresentacao.md", r"^\*\*Apresentação do livro\*\*", "Apresentação"),
    ("00-06-prefacio.md", r"^### Prefácio", "Prefácio"),
    ("00-07-introducao.md", r"^### Introdução geral", "Introdução geral"),
    ("00-08-como-usar.md", r"^### Como usar este livro", "Como usar este livro"),
    ("_descartar-sumario.md", r"^# Sumário 1/4", None),
    ("00-09-estrutura.md", r"^### Estrutura detalhada dos módulos", "Mapa do percurso"),
    ("01-00-abertura.md", r"^# MÓDULO 01", None),
    ("01-01.md", r"^## Capítulo 1\.1 ", None),
    ("01-02.md", r"^## Capítulo 1\.2 ", None),
    ("01-03.md", r"^## Capítulo 1\.3 ", None),
    ("01-04.md", r"^## Capítulo 1\.4 ", None),
    ("01-05.md", r"^## Capítulo 1\.5 ", None),
    ("01-06.md", r"^## Capítulo 1\.6 ", None),
    ("01-99-encerramento.md", r"^## Encerramento do Módulo 01", None),
    ("02-00-abertura.md", r"^# MÓDULO 02", None),
    ("02-01.md", r"^## Capítulo 2\.1 ", None),
    ("02-02.md", r"^## Capítulo 2\.2 ", None),
    ("02-03.md", r"^## Capítulo 2\.3 ", None),
    ("02-04.md", r"^## Capítulo 2\.4 ", None),
    ("02-05.md", r"^## Capítulo 2\.5 ", None),
    ("02-06.md", r"^## Capítulo 2\.6 ", None),
    ("02-99-encerramento.md", r"^## Encerramento do Módulo 02", None),
    ("03-00-abertura.md", r"^# MÓDULO 03", None),
    ("03-01.md", r"^## Capítulo 3\.1 ", None),
    ("03-02.md", r"^## Capítulo 3\.2 ", None),
    ("03-03.md", r"^## Capítulo 3\.3 ", None),
    ("03-04.md", r"^## Capítulo 3\.4 ", None),
    ("03-05.md", r"^## Capítulo 3\.5 ", None),
    ("03-06.md", r"^## Capítulo 3\.6 ", None),
    ("03-99-encerramento.md", r"^## Encerramento do Módulo 03", None),
    ("04-00-abertura.md", r"^# MÓDULO 04", None),
    ("04-01.md", r"^## Capítulo 4\.1 ", None),
    ("04-02.md", r"^## Capítulo 4\.2 ", None),
    ("04-03.md", r"^## Capítulo 4\.3 ", None),
    ("04-04.md", r"^## Capítulo 4\.4 ", None),
    ("04-05.md", r"^## Capítulo 4\.5 ", None),
    ("04-06.md", r"^## Capítulo 4\.6 ", None),
    ("04-99-encerramento.md", r"^## Encerramento do Módulo 04", None),
    ("05-00-abertura.md", r"^# MÓDULO 05", None),
    ("05-01.md", r"^## Capítulo 5\.1 ", None),
    ("05-02.md", r"^## Capítulo 5\.2 ", None),
    ("05-03.md", r"^## Capítulo 5\.3 ", None),
    ("05-04.md", r"^## Capítulo 5\.4 ", None),
    ("05-05.md", r"^## Capítulo 5\.5 ", None),
    ("05-06.md", r"^## Capítulo 5\.6 ", None),
    ("05-99-encerramento.md", r"^## Encerramento do Módulo 05", None),
    ("06-00-abertura.md", r"^# MÓDULO 06", None),
    ("06-01.md", r"^## Capítulo 6\.1 ", None),
    ("06-02.md", r"^## Capítulo 6\.2 ", None),
    ("06-03.md", r"^## Capítulo 6\.3 ", None),
    ("06-04.md", r"^## Capítulo 6\.4 ", None),
    ("06-05.md", r"^## Capítulo 6\.5 ", None),
    ("06-06.md", r"^## Capítulo 6\.6 ", None),
    ("06-99-encerramento.md", r"^## Encerramento do Módulo 06", None),
    ("07-00-abertura.md", r"^# MÓDULO 07", None),
    ("07-01.md", r"^# Capítulo 7\.1 ", None),
    ("07-02.md", r"^# Capítulo 7\.2 ", None),
    ("07-03.md", r"^# Capítulo 7\.3 ", None),
    ("07-04.md", r"^# Capítulo 7\.4 ", None),
    ("07-05.md", r"^# Capítulo 7\.5 ", None),
    ("07-99-encerramento.md", r"^# Encerramento do Módulo 07", None),
    ("_descartar-caderno.md", r"^# Caderno complementar", None),
    ("01-07.md", r"^# Capítulo 1\.7 ", None),
    ("01-08.md", r"^# Capítulo 1\.8 ", None),
    ("02-07.md", r"^# Capítulo 2\.7 ", None),
    ("02-07b-extensao.md", r"^# Extensão do capítulo 2\.7", None),
    ("02-08.md", r"^# Capítulo 2\.8 ", None),
    ("02-08b-extensao.md", r"^# Extensão do capítulo 2\.8", None),
    ("02-09.md", r"^# Capítulo 2\.9 ", None),
    ("03-07.md", r"^# Capítulo 3\.7 ", None),
    ("03-08.md", r"^# Capítulo 3\.8 ", None),
    ("03-09.md", r"^# Capítulo 3\.9 ", None),
    ("03-10.md", r"^# Capítulo 3\.10 ", None),
    ("04-07.md", r"^# Capítulo 4\.7 ", None),
    ("04-08.md", r"^# Capítulo 4\.8 ", None),
    ("04-09.md", r"^# Capítulo 4\.9 ", None),
    ("05-07.md", r"^# Capítulo 5\.7 ", None),
    ("06-07.md", r"^# Capítulo 6\.7 ", None),
    ("06-08.md", r"^# Capítulo 6\.8 ", None),
    ("_material-6-9-limites.md", r"^# Capítulo 6\.9 ", None),
    ("06-09-mcp.md", r"^# Capítulo 6\.10 ", None),
    ("90-01-conclusao.md", r"^### Conclusão geral", None),
    ("90-02-proximos-passos.md", r"^### Próximos passos para o leitor", None),
    ("90-03-aprofundamento.md", r"^### Sugestões de aprofundamento", None),
    ("90-04-glossario.md", r"^\*\*Glossário geral consolidado\*\*", None),
    ("91-A-artefatos-plataforma.md", r"^# Apêndice A ", None),
    ("_material-apendice-b.md", r"^# Apêndice B ", None),
    ("_material-apendice-c.md", r"^# Apêndice C ", None),
    ("_descartar-indice.md", r"^# Apêndice D ", None),
]

linhas = ORIGEM.read_text().split("\n")
# localizar inícios fora de blocos de código
em_codigo = False
pos = {}
for i, l in enumerate(linhas):
    if l.startswith("```"):
        em_codigo = not em_codigo
        continue
    if em_codigo:
        continue
    for nome, rx, _ in SECOES:
        if nome not in pos and re.match(rx, l):
            pos[nome] = i
            break
faltando = [n for n, _, _ in SECOES if n not in pos]
if faltando:
    sys.exit(f"inícios não encontrados: {faltando}")
ordem = sorted(pos.items(), key=lambda kv: kv[1])
for k, (nome, ini) in enumerate(ordem):
    fim = ordem[k + 1][1] if k + 1 < len(ordem) else len(linhas)
    trecho = linhas[ini:fim]
    titulo = dict((n, t) for n, _, t in SECOES)[nome]
    if titulo:
        trecho[0] = "# " + titulo
    (DESTINO / nome).write_text("\n".join(trecho).strip() + "\n")
print(len(ordem), "seções")
