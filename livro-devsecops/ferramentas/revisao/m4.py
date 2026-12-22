PH = "(sincronizado com o repositório)\n"
E = [
("04-04.md", "O conjunto entregue executa 35 testes. Ele inclui formato, fuso, IPv6, duplicação, conflito, linha longa, limites de janela,",
 "O conjunto executa 42 testes: 37 do processador e 5 do ensaio de restauração do capítulo 4.9. Ele inclui formato, fuso, frações de segundo, IPv6, duplicação, conflito, linha longa, limites de janela,"),
("04-07.md", "Sigma oferece uma forma de expressar a condição de maneira independente do mecanismo de busca. Sua estrutura típica declara a fonte de log, blocos de seleção nomeados, uma condição que os combina, uma lista de falsos positivos conhecidos e um nível. O esqueleto abaixo expressa, nesse formato, a mesma hipótese que o capítulo 4.2 implementou em Python:\n\n```\ntitle: Falhas repetidas de autenticacao seguidas de sucesso",
 """Sigma oferece uma forma de expressar a condição de maneira independente do mecanismo de busca. Uma regra de evento declara a fonte de log, blocos de seleção nomeados, uma condição que os combina, uma lista de falsos positivos conhecidos e um nível. Desde a versão 2.0 da especificação, contagens e sequências no tempo não se escrevem mais dentro da condição, com a antiga sintaxe `count() by`: elas viram **regras de correlação**, que referenciam regras de evento pelo nome.

A pasta `modulo-04/regras/sigma/` do repositório do livro expressa, nesse formato, a mesma hipótese que o capítulo 4.2 implementou em Python. São quatro arquivos: duas regras de evento, para falha e sucesso de autenticação, uma correlação `event_count` para as falhas repetidas e uma `temporal_ordered` para falhas seguidas de sucesso, equivalente ao P1 didático. A regra de evento da falha:

<!-- lab: modulo-04/regras/sigma/falha-autenticacao.yml -->
```
""" + PH + """```

E a correlação que conta as falhas por chave:

<!-- lab: modulo-04/regras/sigma/falhas-repetidas.yml -->
```
""" + PH + """```

A regra de evento sozinha tem nível `informational` e não gera alerta; quem gera candidato é a correlação. Valide e converta com o sigma-cli:

```
sigma check regras/sigma/
sigma convert -t splunk regras/sigma/
```

Na validação, com sigma-cli 4.2.0, `sigma check` não apontou erros, e a conversão para Splunk gerou a consulta guardada em `convertido-splunk.spl`. O trecho que trata as falhas repetidas:

<!-- lab: modulo-04/regras/sigma/convertido-splunk.spl linhas=1-7 -->
```
""" + PH + """```

Os falsos positivos ficam declarados na própria regra, junto com a condição."""),
("04-07.md", "A comparação com o detector do capítulo 4.2 é instrutiva e deve ser feita explicitamente. O `timeframe` de Sigma, convertido para a maioria dos mecanismos, vira agrupamento por intervalo fixo; a implementação em Python usa janela deslizante com limites abertos e fechados declarados.",
 "A comparação com o detector do capítulo 4.2 é instrutiva e deve ser feita explicitamente. O `timespan` de Sigma, nessa conversão, virou `bin _time span=5m`: o tempo é dividido em blocos fixos de cinco minutos. A implementação em Python usa janela deslizante com limites abertos e fechados declarados. Cinco falhas entre 10:03 e 10:07 podem cair em dois blocos e não disparar no Splunk, embora disparem no Python."),
("04-09.md", "`ensaiar_restauracao`, no pacote, cria uma base SQLite com dois pedidos fictícios, produz um backup consistente pela API do banco, restaura em outro arquivo e executa\n\n`PRAGMA integrity_check`.",
 "`ensaiar_restauracao`, em `modulo-04/restauracao.py`, cria uma base SQLite com dois pedidos fictícios, produz um backup consistente pela API do banco, restaura em outro arquivo e executa `PRAGMA integrity_check`."),
("04-99-encerramento.md", """laboratorio/
  README.md
  .gitignore
  secops.py
  gerar-eventos.py
  eventos-ficticios.jsonl
  tests/test_secops.py
  modelos/triagem.md""",
 """modulo-04/
  README.md
  secops.py
  gerar-eventos.py
  eventos-ficticios.jsonl
  restauracao.py
  executar_restauracao.py
  tests/test_secops.py
  tests/test_restauracao.py
  regras/sigma/falha-autenticacao.yml
  regras/sigma/sucesso-autenticacao.yml
  regras/sigma/falhas-repetidas.yml
  regras/sigma/falhas-seguidas-de-sucesso.yml
  regras/sigma/convertido-splunk.spl
  workflows/secops.yml
  modelos/triagem.md"""),
("04-99-encerramento.md", "O pacote da edição também contém os resultados observados, o painel e o registro de validação. A amostra é fornecida e pode ser regenerada.",
 "Os resultados observados estão no registro de validação do repositório; o painel é gerado a cada execução. A amostra é fornecida e pode ser regenerada."),
("04-99-encerramento.md", "O workflow complementar `.github/workflows/secops.yaml` exemplifica geração da amostra, testes e replay em CI, com permissões mínimas de leitura. Ele pressupõe o laboratório na raiz do repositório. Sua estrutura foi examinada localmente, sem publicação ou execução remota no GitHub nesta etapa.",
 "O workflow `workflows/secops.yml` exemplifica geração da amostra, testes e replay em CI, com permissões mínimas de leitura. Ele pressupõe o conteúdo de `modulo-04/` na raiz do repositório. Foi verificado com actionlint, sem execução remota no GitHub."),
("04-99-encerramento.md", "Extraia o laboratório em uma pasta própria. Um ambiente virtual pode ajudar",
 "Trabalhe na pasta `modulo-04/`. Um ambiente virtual pode ajudar"),
("04-99-encerramento.md", "O resultado esperado é Python 3.12 e 35 testes concluídos com sucesso.",
 "O resultado esperado é Python 3.12 ou superior e 42 testes concluídos com sucesso."),
("04-99-encerramento.md", "| Testes | 35 verificações aprovadas |", "| Testes | 42 verificações aprovadas |"),
("04-99-encerramento.md", """### Registro de validação desta edição

Foram executados 35 testes com Python 3.12.14. Os resultados cobrem parser, schema, limites, normalização de fuso e IP, duplicação, conflito, janelas, agrupamento, recorte, saídas, manifesto, base SQLite e codificação de conteúdo no painel.""",
 """### Registro de validação

Em 19 de dezembro de 2026 foram executados 42 testes com Python 3.12.3. Os resultados cobrem parser, schema, limites, normalização de fuso, frações de segundo e IP, duplicação, conflito, janelas, agrupamento, recorte, saídas, manifesto, base SQLite, restauração e codificação de conteúdo no painel.

Um defeito real apareceu durante a validação, e ele é instrutivo. A primeira versão do normalizador truncava os horários para segundos inteiros. No cenário do Módulo 7, um sucesso registrado 300 milissegundos depois do gatilho ficava com o mesmo segundo do gatilho e deixava de ser "posterior"; o candidato caía de P1 para P2. A correção preserva a fração de segundo e ordena os eventos pelo instante, não pelo texto. Dois testes novos protegem esse comportamento."""),
("04-99-encerramento.md", "A renderização foi feita em memória; a política de navegação local do ambiente de edição não permitiu abrir o endereço file diretamente. Isso não foi apresentado como teste de distribuição ou de atualização em tempo real.",
 "Isso não foi apresentado como teste de distribuição ou de atualização em tempo real. As regras Sigma passaram em `sigma check` com sigma-cli 4.2.0, e a conversão para Splunk foi gerada, mas não executada em um Splunk."),
]

from pathlib import Path as _P
_t = (_P(__file__).resolve().parents[2] / "manuscrito" / "04-07.md").read_text(encoding="utf-8")
_i = _t.index("Sigma oferece uma forma")
_f = _t.index("level: medium\n```\n", _i) + len("level: medium\n```")
for _k, (_a, _o, _n) in enumerate(E):
    if _a == "04-07.md" and _o.startswith("Sigma oferece"):
        E[_k] = (_a, _t[_i:_f], _n)
