## Encerramento do Módulo 03

### Resumo do módulo

AppSec foi apresentada como uma prática de engenharia que acompanha desenho, código, execução e manutenção. O OWASP Top 10:2025 forneceu vocabulário. A implementação mostrou autorização por objeto e separação entre linguagem SQL e valores. SAST verificou padrões delimitados. DAST evidenciou a importância de alcance e identidade. SCA ligou inventário e tratamento. A revisão humana reuniu esses resultados em uma decisão contextual.

O exemplo de pedidos manteve um princípio comum aos módulos anteriores: uma conclusão precisa dizer qual propriedade foi verificada, em qual alvo e sob quais premissas. A evidência melhora quando é capaz de falhar diante da regressão que pretende detectar.

### Checklist de aprendizado

- Identifico a edição 2025 do OWASP Top 10 e suas dez categorias.

- Distingo conscientização, requisitos e teste de conformidade.

- Diferencio autenticação e autorização por objeto.

- Uso parâmetros para valores SQL e reconheço seus limites.

- Distingo validação, normalização e codificação contextual.

- Planejo saída, falhas e logs sem exposição desnecessária.

- Explico o alcance das duas regras SAST locais.

- Comprovo que uma amostra incompatível gera resultado esperado.

- Distingo falha de ferramenta e achado de análise.

- Registro rotas e identidades alcançadas pelo DAST.

- Diferencio avaliação passiva e ativa.

- Preservo lockfile, hashes e premissas de plataforma.

- Contextualizo vulnerabilidades sem apagar o resultado original.

- Relaciono SBOM ao conteúdo e ao escopo inventariado.

- Verifico uma atualização com auditoria e testes.

- Conduzo revisão baseada em fronteiras e cenários de abuso.

### Perguntas de revisão

1. Por que o Top 10 não é uma lista completa de requisitos de uma aplicação?

2. Como um identificador válido pode ser usado em uma operação não autorizada?

3. Por que parâmetros SQL não substituem a condição de proprietário?

4. Quando uma f-string representa apenas um valor, sem montar a linguagem SQL?

5. Por que codificação HTML não resolve SSRF ou travessia de diretórios?

6. Qual é a diferença entre regra de padrão e análise de fluxo?

7. Que evidências mostram que uma regra SAST realmente analisou seu alvo?

8. Por que repetidas respostas 401 podem limitar uma avaliação dinâmica?

9. Como comparar acesso entre dois clientes ao mesmo objeto?

10. O que um hash do wheel demonstra e o que ele não demonstra?

11. Como o uso efetivo de uma biblioteca influencia a triagem de um aviso?

12. Por que atualizar um lockfile não remove automaticamente uma versão de produção?

13. Que elementos sustentam uma avaliação de não afetado em VEX?

14. Como um experimento de mutação ajuda a avaliar um teste negativo?

15. Que perguntas uma pessoa revisora deve fazer antes de aprovar uma mudança de pipeline?

### Exercícios de fixação

### Exercício 1 — Requisito derivado de risco

Escolha duas categorias do Top 10 e escreva um cenário do serviço de pedidos, um requisito e uma evidência. Critério: diferencie categoria, vulnerabilidade e consequência; não escreva apenas executar scanner.

### Exercício 2 — Consulta e autorização

Explique por que a consulta com `id = ?` ainda é insuficiente sem o vínculo de proprietário. Proponha casos positivos e negativos com dois clientes. Critério: a identidade deve vir do mecanismo de autenticação, não de um parâmetro livre de busca.

### Exercício 3 — Cobertura da regra SAST

Crie somente para análise estática uma variação em que a consulta é montada antes da chamada a `execute`. Verifique se a regra local a encontra. Critério: registrar um falso negativo possível e seu alcance; não concluir que a construção é segura porque não gerou alerta.

### Exercício 4 — Matriz de avaliação dinâmica

Liste quatro rotas ou condições, duas identidades e o comportamento esperado. Inclua um acesso negado e uma falha de dependência. Critério: mostrar como distinguir falta de autenticação, autorização insuficiente e aplicação indisponível.

### Exercício 5 — Tratamento de dependência

Use os relatórios inicial e final para explicar o caso Flask. Critério: preservar o aviso, contextualizar sessão e cache, descrever a atualização e limitar a conclusão da nova consulta ao inventário e ao momento.

### Exercício 6 — Revisão fundamentada

Escreva uma descrição de pull request que altera a autorização de consulta. Inclua problema, comportamento resultante, riscos, testes e recuperação. Critério: comentários de revisão devem apontar propriedade, condição e forma de verificação.

### Mini projeto prático — Aplicação de pedidos com evidências de AppSec

### Objetivo e limites

O projeto reúne a API, testes, regras, amostras estáticas, componentes e avaliação passiva. Não há dados reais, integração financeira, autenticação de produção ou exposição pública. O laboratório serve para observar propriedades e limitações dos métodos.

A pasta `modulo-03/` do repositório do livro contém os arquivos completos. As fixtures inseguras não são importadas pela aplicação nem copiadas para sua imagem. A base usa o mesmo digest Python registrado no Módulo 02. A imagem da aplicação instala somente os wheels do lockfile e executa como usuário 10001, com as restrições de runtime aplicadas pelo verificador.

O arquivo `workflows/appsec.yml` fornece uma integração de referência com instalação verificada, testes, mutação isolada, SAST da aplicação e auditoria de composição. Não inclui DAST automaticamente. Foi verificado com actionlint, mas não executado no GitHub durante a validação. Para usá-lo, copie-o para `.github/workflows/` de um repositório em que o conteúdo de `modulo-03/` ocupe a raiz, ou ajuste os caminhos deliberadamente.

### Estrutura dos materiais

```
modulo-03/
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
  workflows/appsec.yml
  fixtures/sast_vulneravel.py
  fixtures/sast_parametrizado.py
  openapi.yaml
  Dockerfile
  imagem-zap.txt
  avaliar-zap.py
  validar-local.py
```

O arquivo OpenAPI documenta rotas e o esquema de autenticação do laboratório. Ele não foi usado para afirmar cobertura de scan ativo ou autenticado. Um contrato que documenta um caminho precisa ser relacionado ao que o servidor realmente implementa.

### Preparação e instalação

Execute a partir da pasta `modulo-03/`. A pasta `wheelhouse/` não fica no repositório; o primeiro `pip download` a preenche conferindo os hashes do lockfile:

```
python3 -m venv .venv-app
.venv-app/bin/python -m pip download --require-hashes \
  --only-binary=:all: -r requirements.lock -d wheelhouse
.venv-app/bin/python -m pip install --no-index \
  --find-links=wheelhouse --require-hashes -r requirements.lock
.venv-app/bin/python -m pip check
python3 -m venv .venv-tools
.venv-tools/bin/python -m pip install -r requirements-ferramentas.txt
export PATH="$PWD/.venv-tools/bin:$PATH"
mkdir -p evidencias .cache
```

A aplicação tem artefatos e hashes selecionados. O arquivo de ferramentas fixa as versões principais e a restrição de compatibilidade, mas não constitui um lockfile completo com hashes de todas as dependências transitivas dos scanners. Em uma plataforma profissional, gere e mantenha também esse conjunto resolvido, além de atualizar ferramentas de forma controlada.

Não instale ferramentas de segurança no ambiente da aplicação para facilitar o PATH. Isso altera o inventário e pode tornar a auditoria ambígua. Registre claramente se o alvo é o manifesto da aplicação ou o ambiente inteiro.

### Testes funcionais e de segurança

```
.venv-app/bin/python -m unittest discover -s tests -v
.venv-app/bin/python validar-local.py
```

O resultado esperado é 33 testes unitários e a conclusão do experimento isolado de mutação. Os 18 testes da API cobrem proprietário, cliente alheio, identidade ausente ou inválida, token não ASCII, consulta, tamanho, headers, falha do banco, configuração de debug e o registro das negações sem token; os 8 de `identidade.py` e os 7 de `priorizacao.py` cobrem os capítulos 3.8 e 3.9. A mutação remove uma condição de autorização em cópia temporária e precisa provocar falha de teste.

Uma resposta 404 uniforme para inexistente e alheio é uma escolha de contrato. Não demonstra ausência de inferência por tempo nem resolve todos os canais laterais. A aplicação não possui limitação completa de volume ou uso de recursos; essas propriedades exigem trabalho adicional antes de qualquer implantação real.

### Análise estática e composição

Execute os dois comandos SAST do capítulo 3.3, verificando o retorno um da fixture insegura e o retorno zero do alvo parametrizado e da aplicação. Examine contagem de resultados e erros no JSON. O teste da regra não deve ser transformado em uma falha permanente do job que avalia o serviço.

Execute a auditoria do capítulo 3.5 e gere o inventário CycloneDX. O registro de validação do repositório traz os resultados observados em dezembro de 2026; eles não substituem a consulta atual. Se surgir um aviso novo, preserve o resultado e investigue; não ajuste a expectativa para continuar afirmando que não há vulnerabilidades conhecidas.

### Avaliação HTTP e passiva com ZAP

O roteiro `avaliar-zap.py` requer Docker e a imagem ZAP indicada em `imagem-zap.txt`. Obtenha essa referência explicitamente e execute:

```
docker pull "$(cat imagem-zap.txt)"
python3 avaliar-zap.py
```

O script cria somente a rede e os contêineres com prefixo `livro-m3`, usando nomes reservados ao exercício. Se já existirem objetos com esses nomes, ele interrompe antes de reutilizá-los. Nada é publicado no host: a rede é criada com `--internal`, sem saída para a internet, e o roteiro fala com a API do ZAP por `docker exec`, com uma chave temporária no cabeçalho `X-ZAP-API-Key`. Essa configuração serve à rede isolada do laboratório e não é configuração de produção.

O roteiro faz quatro verificações HTTP autenticadas separadas e solicita ao ZAP quatro URLs sem autenticação. Confirma regras passivas ativas e aguarda o término da fila. Não inicia scan ativo, não segue redirecionamentos nessas visitas e não usa um alvo externo. Ao terminar, remove os contêineres e a rede que criou, preservando relatório e imagem local.

Uma chave temporária e tokens sintéticos são mantidos em memória e não são escritos no relatório. Não execute inspeções que os imprimam, nem compartilhe dumps do ambiente. A referência da imagem e os resultados sem credenciais ficam disponíveis para revisão.

### Critérios de aceitação

| Etapa | Critério de aceitação | Limitação que deve acompanhar a evidência |
|---|---|---|
| Instalação | Lockfile e hashes aceitos; dependências consistentes | Plataforma e artefatos selecionados |
| Testes | 33 testes concluídos e aprovados | Contrato exercitado, não prova universal |
| Mutação | Remover a autorização em cópia provoca falha | Experimento dirigido a uma propriedade |
| SAST de controle | Seis achados na fixture e erro de política esperado | Duas regras locais de padrão |
| SAST da aplicação | Sem achados e sem erros no escopo definido | Ausência de alerta não prova toda AppSec |
| SCA | Consulta concluída e avisos tratados ou explicitados | Inventário, fonte e momento da consulta |
| SBOM | Arquivo CycloneDX gerado e componentes identificáveis | Não é inventário completo da imagem |
| HTTP | Dois acessos próprios permitidos e dois cenários negados | Autenticação didática de laboratório |
| ZAP | Mensagens, regras, fila e alertas registrados | Passivo e não autenticado nas URLs escolhidas |
| Revisão | Decisões ligadas a requisito, versão e evidência | Aprovação não garante ausência de falha |

: Tabela 1

### Modelo de triagem e decisão

Para cada achado, registre identificador, versão, alvo, método, evidência, cenário, impacto, responsável, tratamento e resultado de reteste. Se a ferramenta não executou, classifique como falha de verificação. Se o cenário é real e a correção foi adiada, classifique como risco aceito temporariamente, com autoridade e prazo.

Não misture dados pessoais, tokens ou respostas sensíveis ao relatório público. Mantenha a evidência completa em destino protegido quando necessária. Conteúdo mínimo suficiente costuma ser mais fácil de revisar e de manter.

### Limpeza

O verificador dinâmico remove seus contêineres e sua rede ao concluir ou falhar depois da criação. Confira esse resultado com a lista de objetos do exercício. Interrompa qualquer servidor iniciado manualmente e remova seu banco fictício apenas se não precisar mais dele. Desative as variáveis temporárias no terminal com `unset LAB_TOKEN_A LAB_TOKEN_B`.

Não execute prune genérico. Imagens, wheels e relatórios podem ser mantidos para repetição ou removidos individualmente. Nenhum roteiro cria recursos pagos de nuvem ou publica o projeto em um repositório.

### Registro de validação

As verificações foram executadas em 19 de dezembro de 2026, com Python 3.12.3 em Linux x86-64. O conjunto final concluiu 33 testes unitários. Em cópia temporária, a retirada do predicado de proprietário provocou três falhas esperadas: os dois testes de acesso alheio e o de registro da negação. A aplicação original não foi enfraquecida para esse experimento.

Semgrep 1.190.0 executou as duas regras locais: encontrou seis resultados na fixture insegura, com retorno 1, e nenhum nos seis arquivos da aplicação e do controle parametrizado, com retorno 0. Os relatórios foram examinados quanto a erros e alvos analisados. Isso não equivale à cobertura de todos os riscos do Top 10.

Com pip-audit 2.10.1, a auditoria dos sete componentes com Flask 3.1.2 encontrou o aviso `PYSEC-2026-2151`. Após atualizar para 3.1.3, instalar com os novos hashes e repetir a consulta, não foram informadas vulnerabilidades conhecidas nesse inventário naquele momento. Foi gerado um documento CycloneDX com os componentes da aplicação. A instalação e os testes não substituem avaliação de suporte e atualização futura.

ZAP 2.17.1 executou inspeção passiva de quatro mensagens, com 62 regras passivas habilitadas. As respostas foram 200 para `/saude` e 401 para as outras três URLs. Portanto, o scanner não alcançou o conteúdo protegido. Quatro verificações HTTP separadas confirmaram dois acessos próprios permitidos, um pedido alheio negado e um token inválido recusado.

A primeira inspeção passiva apresentou cinco instâncias de alerta, de dois tipos: uma sobre diretivas de CSP sem fallback e quatro sobre divulgação de versão no header Server. A

CSP foi completada com `base-uri 'none'` e `form-action 'none'`, e o teste de cabeçalhos foi atualizado. Na nova execução, o alerta de CSP não apareceu.

Permaneceram quatro instâncias do alerta 10036, classificadas pelo ZAP como Low, referentes ao mesmo tipo de divulgação de versão em quatro URLs. Foram preservadas como resultado residual do uso do servidor de desenvolvimento. Não foram chamadas de falso positivo nem resolvidas com a ocultação do relatório. O laboratório não está pronto para publicação; um desenho de produção exige servidor e entrada adequados, além dos demais controles não implementados.

| Verificação | Resultado observado | Limite |
|---|---|---|
| Testes unitários | 33 aprovados | Contrato local |
| Mutação de autorização | Três falhas esperadas | Cópia temporária e alteração dirigida |
| SAST de fixture | Seis resultados | Duas regras de padrão |
| SAST de aplicação | Nenhum resultado dessas regras | Seis arquivos e configuração local |
| Auditoria final | Sem avisos conhecidos nos sete componentes | Fonte e momento da consulta |
| HTTP autenticado | Quatro expectativas atendidas | Identidades de laboratório |
| ZAP passivo final | Quatro mensagens e quatro alertas Low residuais | Uma classe de alerta, sem scan ativo ou autenticação no scanner |
| Workflow | actionlint 1.7.12 sem erros | Sem execução remota no GitHub |

: Tabela 2

Nenhum resultado permite afirmar ausência geral de vulnerabilidades. Foram verificados mecanismos e condições específicas. Os contêineres e a rede do exercício foram removidos ao final; nenhum dado saiu da máquina de validação.

### Respostas orientadoras

Nas perguntas 1 e 2, diferencie vocabulário de risco e decisão por objeto. Em 3 e 4, separe estrutura da linguagem, valores e autorização. Em 5, identifique o destino e a autoridade exercida. Em 6 e 7, exija demonstração da regra, alvo e erros.

Para 8 e 9, descreva sessão válida e comparação de sujeitos. Em 10 a 13, discuta integridade, aplicabilidade, distribuição e evidência de VEX. Nas perguntas 14 e 15, exija um teste capaz de falhar e revisão do alcance de identidades do pipeline. Respostas diferentes são aceitáveis quando sustentadas por cenário e evidência.

### Glossário do Módulo 03

| Termo | Definição |
|---|---|
| AppSec | Segurança de aplicações ao longo de desenho, implementação e operação |
| ASVS | Referência OWASP de requisitos de verificação de aplicações |
| Baseline | Referência de configuração ou resultados para comparação |
| BOLA/IDOR | Falha de autorização em nível de objeto, conforme o contexto da classificação |
| Codificação contextual | Tratamento da saída conforme seu interpretador e posição |
| CSRF | Requisição indevida explorando o contexto de autenticação de um navegador |
| CVE | Identificador público de uma vulnerabilidade conhecida |
| CVSS | Sistema de avaliação de severidade técnica |
| DAST | Avaliação de segurança por interfaces de uma aplicação em execução |
| Fixture | Amostra ou dado preparado para um teste |
| Falso negativo | Falha existente que a verificação não identifica |
| Falso positivo | Resultado cuja condição alegada não se confirma no contexto |
| Fuzzing | Variação sistemática de entradas para investigar comportamentos inesperados |
| Injeção | Uso de dados para alterar interpretação de linguagem ou comando |
| Lockfile | Registro de versões resolvidas, com integridade conforme o mecanismo usado |
| Mutação | Alteração controlada para avaliar a sensibilidade de testes |
| ORM | Abstração de persistência que relaciona objetos e armazenamento |
| Parametrização | Separação de valores e estrutura na interface de uma linguagem |

: Tabela 3

| Termo | Definição |
|---|---|
| SAST | Análise estática de código ou representações de um programa |
| SBOM | Inventário estruturado de componentes de software |
| SCA | Análise de composição e dependências de software |
| Sink | Operação sensível que recebe ou interpreta um dado |
| Source | Origem de dados considerada na análise de fluxo |
| SSRF | Requisição induzida do servidor a um destino indevido |
| Taint analysis | Rastreamento de dados entre origens e operações sensíveis |
| VEX | Comunicação estruturada sobre aplicabilidade de vulnerabilidade a um produto |
| Wheel | Formato de distribuição Python que empacota arquivos para instalação |
| XSS | Execução de conteúdo ativo indevido no contexto do navegador |

### Referências técnicas e manutenção

- OWASP Top 10:2025, fonte oficial consultada: https://github.com/OWASP/Top10/tree/master/2025/docs/en

- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/

- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/

- Flask, documentação de segurança: https://flask.palletsprojects.com/en/stable/web-security/

- Python, sqlite3 e parâmetros: https://docs.python.org/3.12/library/sqlite3.html

- Semgrep, documentação: https://semgrep.dev/docs/

- Semgrep, código e releases: https://github.com/semgrep/semgrep

- ZAP, documentação Docker: https://www.zaproxy.org/docs/docker/

- ZAP, API: https://www.zaproxy.org/docs/api/

- pip-audit, documentação e código: https://github.com/pypa/pip-audit

- pip, instalações com verificação: https://pip.pypa.io/en/stable/topics/secure-installs/

- CycloneDX, especificações: https://cyclonedx.org/specification/overview/

- OSV, base e formato de avisos: https://osv.dev/

As referências permitem aprofundar e conferir comportamento. A lista OWASP e os metadados dos componentes foram consultados na preparação; a indicação das demais fontes não constitui auditoria completa de toda sua documentação. Registre versões e datas quando usar uma orientação como critério profissional.

### Ponte para o Módulo 04

Os três primeiros módulos construíram propriedades e evidências de desenvolvimento, infraestrutura e aplicação. O próximo acompanhará o serviço em operação: coleta, detecção, investigação, resposta e aprendizagem. Logs deixarão de ser apenas uma saída e passarão a sustentar decisões sob pressão.

O Módulo 04, a seguir, desenvolve essa capacidade de observação, resposta e aprendizagem.
