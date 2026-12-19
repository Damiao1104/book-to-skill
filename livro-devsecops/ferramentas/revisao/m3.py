PH = "(sincronizado com o repositório)\n"
E = [
("03-00-abertura.md", "Semgrep 1.99.0 e pip-audit 2.9.0 são versões de reprodução desta edição. A dependência de ferramentas `setuptools==80.9.0` mantém a compatibilidade necessária ao Semgrep escolhido. Fixar versões não significa",
 "Os laboratórios foram validados em dezembro de 2026 com Flask 3.1.3, Semgrep 1.190.0, pip-audit 2.10.1 e ZAP 2.17.1. São versões de reprodução, registradas em `requirements-ferramentas.txt` e em `imagem-zap.txt`. Fixar versões não significa"),
("03-02.md", "No pacote, `app.py` contém a implementação completa e `tests/test_app.py` verifica o contrato.",
 "No repositório do livro, `modulo-03/app.py` contém a implementação completa e `tests/test_app.py` verifica o contrato."),
# 3.3
("03-03.md", "A figura organiza o raciocínio, mas não atribui capacidades que a configuração local não possui. As duas regras do laboratório não realizam uma análise completa de taint nem provam todas as propriedades da aplicação.",
 "A figura organiza o raciocínio, mas não atribui capacidades que a configuração local não possui. As duas regras do laboratório reconhecem padrões; não realizam uma análise completa de taint nem provam todas as propriedades da aplicação."),
("03-03.md", "O arquivo `regras/semgrep.yaml` acompanha o pacote:\n\n```",
 "O arquivo `modulo-03/regras/semgrep.yaml` contém as duas regras:\n\n<!-- lab: modulo-03/regras/semgrep.yaml -->\n```"),
("03-03.md", "A primeira regra procura interpolação diretamente no argumento SQL da chamada. Ela não cobre todas as formas de montar uma consulta em variáveis anteriores.",
 "A primeira regra usa `pattern-either` para reconhecer cinco formas de montar SQL com texto do usuário: f-string, operador `%`, concatenação com `+`, `.format()` e uma f-string guardada em variável e depois executada na mesma função. Ela ainda não acompanha a consulta através de outras funções nem de reatribuições sucessivas; para isso existe a análise de taint, que o Semgrep oferece com `mode: taint`."),
("03-03.md", "O arquivo `fixtures/sast_vulneravel.py` contém duas funções que não devem ser executadas:\n\n```",
 "O arquivo `fixtures/sast_vulneravel.py` contém seis funções que não devem ser executadas, uma para cada forma reconhecida:\n\n<!-- lab: modulo-03/fixtures/sast_vulneravel.py -->\n```"),
("03-03.md", "O arquivo parametrizado substitui o primeiro padrão por parâmetros",
 "O arquivo parametrizado substitui as consultas por parâmetros"),
("03-03.md", "Com `--error`, o resultado esperado é saída um e dois achados.",
 "Com `--error`, o resultado esperado é saída um e seis achados: cinco da regra de SQL e um da regra de shell."),
("03-03.md", "  fixtures/sast_parametrizado.py app.py rodar-lab.py\n```",
 "  fixtures/sast_parametrizado.py app.py rodar-lab.py \\\n  identidade.py priorizacao.py validar-local.py\n```"),
("03-03.md", "um ramo liga Fixture insegura a Dois achados e Saída um esperada",
 "um ramo liga Fixture insegura a Seis resultados e Saída um esperada"),
# 3.4
("03-04.md", "Nesta edição, a imagem stable excedeu o espaço disponível ao ser extraída. A alternativa bare foi obtida por digest e usada pelo daemon e sua API; não foi presumida a presença de `zap-baseline.py` nessa imagem.",
 "O laboratório usa a imagem `zaproxy/zap-stable` do Docker Hub, fixada por digest em `imagem-zap.txt`. O roteiro `avaliar-zap.py` conversa diretamente com o daemon e sua API, sem depender do script `zap-baseline.py`."),
("03-04.md", "  ghcr.io/zaproxy/zaproxy:stable \\", "  zaproxy/zap-stable \\"),
("03-04.md", "Esse bloco descreve o uso do script oficial, não a execução validada nesta edição. Para reprodução do que foi executado, use `avaliar-zap.py` e siga o README complementar.",
 "Esse bloco mostra o script oficial de baseline, que é o caminho mais curto para um primeiro uso. A validação deste livro seguiu outro caminho, mais controlado: para reproduzi-la, use `avaliar-zap.py` e siga o README da pasta `modulo-03/`."),
# 3.5
("03-05.md", "`requirements.lock` contém versões exatas e hashes dos wheels usados nesta edição.",
 "`requirements.lock` contém versões exatas e hashes dos wheels selecionados para o laboratório."),
("03-05.md", "O pacote também fornece os wheels selecionados. É possível repetir a instalação sem consultar um índice de pacotes:\n\n```\n",
 "Para instalar sem consultar um índice no momento do build, como faz o Dockerfile do laboratório, baixe antes os wheels para uma pasta local, conferindo os mesmos hashes:\n\n```\n.venv-app/bin/python -m pip download --require-hashes \\\n  --only-binary=:all: -r requirements.lock -d wheelhouse\n"),
("03-05.md", "### Ferramentas relacionadas e contexto profissional pip-audit, OSV-Scanner,",
 "### Ferramentas relacionadas e contexto profissional\n\npip-audit, OSV-Scanner,"),
("03-05.md", "\n::: dica\n",
 """
### Atualização automatizada, reputação e pacotes que não existem

Dependabot, nativo do GitHub, e Renovate, de código aberto, abrem pull requests de atualização a partir dos manifestos e lockfiles do repositório. Eles também entendem actions fixadas por SHA com a versão em comentário, como no capítulo 1.5, e propõem o novo SHA junto com o comentário atualizado. O repositório do livro traz uma configuração mínima em `.github/dependabot.yml`:

<!-- lab: .github/dependabot.yml -->
```
""" + PH + """```

A opção `cooldown` espera alguns dias antes de propor uma versão recém-publicada; no Renovate, a opção equivalente é `minimumReleaseAge`. Ela responde diretamente a ataques como o Shai-Hulud, do capítulo 2.7: versões maliciosas costumam ser removidas do registro em horas ou poucos dias, e uma espera curta evita adotá-las automaticamente. Ferramentas de atualização reduzem trabalho, mas não substituem revisão: um pull request de atualização aprovado sem leitura é uma porta aberta, e um volume de atualizações maior que a capacidade de revisão da equipe acaba ignorado.

Antes de adotar uma dependência nova, avalie também o projeto, além da versão. O OpenSSF Scorecard executa verificações automatizadas sobre um repositório público: proteção de branch, revisão de código, dependências fixadas, permissões de token nos workflows, workflows perigosos, manutenção recente, releases assinados, entre outras. Cada verificação recebe nota de 0 a 10. A nota não prova que o código é seguro; indica práticas observáveis do projeto, e é útil para comparar alternativas e para decidir quais dependências merecem acompanhamento mais próximo.

Assistentes de código com IA trouxeram um risco novo para essa etapa. Modelos de linguagem às vezes sugerem nomes de pacotes que não existem; estudos publicados em 2025 encontraram nomes inexistentes em cerca de um quinto dos pacotes recomendados por modelos em testes de geração de código, e muitos desses nomes se repetem entre consultas. Um atacante pode registrar esses nomes com código malicioso, prática que recebeu o nome de *slopsquatting*. A defesa é a mesma do typosquatting, aplicada com mais rigor: confira que o pacote existe há tempo, tem mantenedores identificáveis e corresponde ao projeto que você pretendia usar, antes de acrescentá-lo ao manifesto. Um lockfile com hashes garante que você instala o que revisou; não garante que você revisou a coisa certa. O capítulo 6.10 volta a esse tema.

::: dica
"""),
# 3.8
("03-08.md", "O pacote desta revisão testa essa fronteira em `autorizar_leitura`.",
 "O repositório do livro testa essa fronteira em `modulo-03/identidade.py`, na função `autorizar_leitura`."),
("03-08.md", "Esta integração com um IdP não foi executada na revisão. O que foi executado são testes locais da decisão de autorização. O roteiro acima define a validação que falta, sem atribuir ao pacote uma implementação completa de OAuth ou OIDC.",
 "Neste livro, a integração com um IdP real não foi executada, porque depende de um tenant seu. O que foi executado são os oito testes locais da decisão de autorização. O roteiro acima define a validação que falta, sem atribuir ao laboratório uma implementação completa de OAuth ou OIDC."),
# 3.9
("03-09.md", "A função `priorizar` do pacote aplica uma política didática e testa fronteiras de entrada. O limiar EPSS de 0,1 e as faixas de CVSS usados no código são escolhas para o exercício; não são limites prescritos por FIRST ou CISA. A organização deve definir sua política segundo capacidade, risco e obrigações aplicáveis.",
 """A função `priorizar`, em `modulo-03/priorizacao.py`, aplica uma política didática:

<!-- lab: modulo-03/priorizacao.py -->
```
""" + PH + """```

A ordem das condições é a política. A declaração VEX vem primeiro para nunca ser descartada em silêncio; o KEV vem antes do EPSS porque evidência de exploração vence estimativa. Sete testes em `tests/test_priorizacao.py` cobrem as fronteiras (EPSS 0,0999 e 0,1; CVSS 6,9, 7,0, 8,9 e 9,0) e a recusa de valores fora do domínio, inclusive `True` no lugar de um número, que o Python aceitaria como 1. O limiar EPSS de 0,1 e as faixas de CVSS são escolhas para o exercício; não são limites prescritos por FIRST ou CISA. A organização deve definir sua política segundo capacidade, risco e obrigações aplicáveis."""),
("03-09.md", "O exemplo local retorna\n\n`revisar-justificativa-vex`; não promove",
 "O exemplo local retorna `revisar-justificativa-vex` mesmo quando a vulnerabilidade está no KEV; não promove"),
# 3.10
("03-10.md", "Esta revisão explicita a versão 5.0.0 como referência estável consultada.",
 "Este livro adota a versão 5.0.0 como referência estável."),
("03-10.md", "O pacote contém `modelos/rastreabilidade.csv`.",
 "O repositório do livro contém `modulo-03/modelos/rastreabilidade.csv`, com uma linha por requisito, o teste que o evidencia, o estado e a lacuna conhecida."),
("03-10.md", "Não foi realizada nesta revisão uma avaliação integral do serviço contra o ASVS.",
 "Este livro não faz uma avaliação integral do serviço contra o ASVS."),
# 3.99
("03-99-encerramento.md", "O pacote contém os arquivos completos.",
 "A pasta `modulo-03/` do repositório do livro contém os arquivos completos."),
("03-99-encerramento.md", "O arquivo `.github/workflows/appsec.yaml` fornece uma integração de referência",
 "O arquivo `workflows/appsec.yml` fornece uma integração de referência"),
("03-99-encerramento.md", "Foi analisado localmente, mas não foi publicado nem executado no GitHub nesta etapa. Seu diretório de trabalho pressupõe que o conteúdo do laboratório ocupa a raiz do repositório; adapte caminhos deliberadamente se a estrutura for diferente.",
 "Foi verificado com actionlint, mas não executado no GitHub durante a validação. Para usá-lo, copie-o para `.github/workflows/` de um repositório em que o conteúdo de `modulo-03/` ocupe a raiz, ou ajuste os caminhos deliberadamente."),
("03-99-encerramento.md", """laboratorio/
  README.md
  app.py
  rodar-lab.py
  requirements.lock
  requirements-ferramentas.txt
  wheelhouse/
  tests/test_app.py
  regras/semgrep.yaml""",
 """modulo-03/
  README.md
  app.py
  rodar-lab.py
  identidade.py
  priorizacao.py
  requirements.in
  requirements.lock
  requirements-ferramentas.txt
  tests/test_app.py
  tests/test_identidade.py
  tests/test_priorizacao.py
  modelos/rastreabilidade.csv
  regras/semgrep.yaml
  workflows/appsec.yml"""),
("03-99-encerramento.md", "Extraia em uma pasta nova e execute a partir da raiz do laboratório:\n\n```\npython3 -m venv .venv-app\n",
 "Execute a partir da pasta `modulo-03/`. A pasta `wheelhouse/` não fica no repositório; o primeiro `pip download` a preenche conferindo os hashes do lockfile:\n\n```\npython3 -m venv .venv-app\n.venv-app/bin/python -m pip download --require-hashes \\\n  --only-binary=:all: -r requirements.lock -d wheelhouse\n"),
("03-99-encerramento.md", "O resultado esperado é 16 testes unitários e a conclusão do experimento isolado de mutação. Os casos cobrem proprietário, cliente alheio, identidade ausente ou inválida, token não ASCII, consulta, tamanho, headers, falha do banco e configuração de debug.",
 "O resultado esperado é 33 testes unitários e a conclusão do experimento isolado de mutação. Os 18 testes da API cobrem proprietário, cliente alheio, identidade ausente ou inválida, token não ASCII, consulta, tamanho, headers, falha do banco, configuração de debug e o registro das negações sem token; os 8 de `identidade.py` e os 7 de `priorizacao.py` cobrem os capítulos 3.8 e 3.9."),
("03-99-encerramento.md", "O pacote inclui os resultados observados na preparação como evidência histórica, não como substituição da consulta atual.",
 "O registro de validação do repositório traz os resultados observados em dezembro de 2026; eles não substituem a consulta atual."),
("03-99-encerramento.md", "O processo de aplicação e a API do ZAP são publicados apenas em loopback. Uma chave temporária protege a API; a aceitação de endereços na API se destina somente à rede isolada do laboratório e não constitui configuração de produção.",
 "Nada é publicado no host: a rede é criada com `--internal`, sem saída para a internet, e o roteiro fala com a API do ZAP por `docker exec`, com uma chave temporária no cabeçalho `X-ZAP-API-Key`. Essa configuração serve à rede isolada do laboratório e não é configuração de produção."),
("03-99-encerramento.md", "| Testes | 16 testes concluídos e aprovados |", "| Testes | 33 testes concluídos e aprovados |"),
("03-99-encerramento.md", "| SAST de controle | Dois achados na fixture e erro de política esperado |", "| SAST de controle | Seis achados na fixture e erro de política esperado |"),
("03-99-encerramento.md", """### Registro de validação desta edição

As verificações locais foram executadas com Python 3.12. O conjunto final concluiu 16 testes unitários. Em cópia temporária, a retirada do predicado de proprietário provocou duas falhas esperadas. A aplicação original não foi enfraquecida para esse experimento.

Semgrep 1.99.0 executou duas regras locais: encontrou dois resultados na fixture insegura e nenhum no conjunto formado por `app.py`, `rodar-lab.py` e a amostra parametrizada.""",
 """### Registro de validação

As verificações foram executadas em 19 de dezembro de 2026, com Python 3.12.3 em Linux x86-64. O conjunto final concluiu 33 testes unitários. Em cópia temporária, a retirada do predicado de proprietário provocou três falhas esperadas: os dois testes de acesso alheio e o de registro da negação. A aplicação original não foi enfraquecida para esse experimento.

Semgrep 1.190.0 executou as duas regras locais: encontrou seis resultados na fixture insegura, com retorno 1, e nenhum nos seis arquivos da aplicação e do controle parametrizado, com retorno 0."""),
("03-99-encerramento.md", "A auditoria inicial dos sete componentes encontrou o aviso de Flask 3.1.2.",
 "Com pip-audit 2.10.1, a auditoria dos sete componentes com Flask 3.1.2 encontrou o aviso `PYSEC-2026-2151`."),
("03-99-encerramento.md", "ZAP 2.17.0 executou inspeção passiva de quatro mensagens, com 61 regras passivas habilitadas. As respostas foram 200, 200, 401 e 401. Portanto, o scanner não alcançou o conteúdo protegido das duas últimas URLs.",
 "ZAP 2.17.1 executou inspeção passiva de quatro mensagens, com 62 regras passivas habilitadas. As respostas foram 200 para `/saude` e 401 para as outras três URLs. Portanto, o scanner não alcançou o conteúdo protegido."),
("03-99-encerramento.md", "| Testes unitários | 16 aprovados |", "| Testes unitários | 33 aprovados |"),
("03-99-encerramento.md", "| Mutação de autorização | Duas falhas esperadas |", "| Mutação de autorização | Três falhas esperadas |"),
("03-99-encerramento.md", "| SAST de fixture | Dois resultados | Duas regras de padrão |", "| SAST de fixture | Seis resultados | Duas regras de padrão |"),
("03-99-encerramento.md", "| SAST de aplicação | Nenhum resultado dessas regras | Três arquivos e configuração local |", "| SAST de aplicação | Nenhum resultado dessas regras | Seis arquivos e configuração local |"),
("03-99-encerramento.md", "| Workflow | YAML examinado localmente | Sem execução remota no GitHub |", "| Workflow | actionlint 1.7.12 sem erros | Sem execução remota no GitHub |"),
("03-99-encerramento.md", "o repositório do laboratório anterior não foi alterado nem publicado.", "nenhum dado saiu da máquina de validação."),
]
E += [
("03-02.md", 'if linha is None:\n    return jsonify(erro="recurso_indisponivel"), 404',
 'if linha is None:\n    negar("ler_pedido", str(pedido_id), 404)\n    return jsonify(erro="recurso_indisponivel"), 404'),
("03-02.md", "Não escreve token, consulta ou conteúdo do pedido no log. Um ambiente profissional precisará de correlação e diagnóstico protegido, sem transformar a resposta ao cliente em um dump de exceção.",
 "Não escreve token, consulta ou conteúdo do pedido no log. Cada negação, por falta de autenticação ou por pedido alheio, gera um evento com ação, alvo, usuário, resultado e um identificador de correlação. O identificador vem do cabeçalho `X-Request-ID` quando ele tem formato válido, ou é gerado pela aplicação, e volta na resposta. Um valor recebido fora do formato é descartado, para que o cliente não consiga injetar texto no log. Um ambiente profissional precisará ainda de destino protegido e retenção definida para esses eventos, sem transformar a resposta ao cliente em um dump de exceção."),
("03-04.md", "Na raiz do laboratório, instale o lockfile", "Na pasta `modulo-03/`, instale o lockfile"),
("03-04.md", "O verificador complementar gera seus próprios valores em memória", "O roteiro `avaliar-zap.py` gera seus próprios valores em memória"),
]
