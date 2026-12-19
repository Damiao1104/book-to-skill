## Encerramento do Módulo 05

### Resumo do módulo

Governança organizou direção, responsabilidade e supervisão. Conformidade foi relacionada a requisitos específicos, sem ser confundida com segurança absoluta. ISO/IEC 27001, SOC 2, GDPR e LGPD foram diferenciados por natureza e objeto. Avaliação de risco conectou cenários e decisões. Políticas transformaram orientação em requisitos aplicáveis. Auditoria exigiu população e evidência. Terceiros acrescentaram dependências. Métricas preservaram alcance e incerteza.

O laboratório demonstrou um critério local de mudanças. Um arquivo pode corresponder ao hash e não demonstrar o commit correto. Uma exceção pode permanecer vigente sem transformar o desvio em controle eficaz. Um conjunto pode ter resultados avaliáveis e ainda não sustentar uma conclusão sobre toda a população real.

### Checklist de aprendizado

- Distingo certificação ISO, relatório SOC 2 e obrigação legal.

- Explico escopo, data e período sem tratá-los como detalhes administrativos.

- Diferencio Type 1 e Type 2 e reconheço responsabilidades complementares do cliente.

- Contextualizo GDPR e LGPD sem presumir equivalência total.

- Relaciono dados, finalidade, agentes, acesso e retenção.

- Escrevo cenários de risco antes de pontuá-los.

- Distingo residual atual e residual alvo.

- Reconheço os limites de escalas ordinais e de modelos quantitativos.

- Defino política, padrão, procedimento, autoridade e exceção.

- Preservo resultado técnico separado da decisão de risco.

- Documento população, amostra, período e procedimento.

- Diferencio integridade, origem, vínculo e completude.

- Mantenho resultados inconclusivos visíveis.

- Avalio o serviço efetivamente prestado por um terceiro.

- Planejo encerramento e revogação de acesso de fornecedores.

- Uso métricas com denominadores e decisões verificáveis.

### Perguntas de revisão

1. Por que um certificado de SGSI não demonstra automaticamente segurança de qualquer produto da empresa?

2. O que muda entre SOC 2 Type 1 e Type 2?

3. Por que um relatório pode depender de controles complementares da entidade usuária?

4. Como GDPR e LGPD diferem de uma certificação voluntária?

5. Por que consentimento não deve ser usado como resposta automática a toda finalidade de tratamento?

6. Que diferença existe entre risco residual atual e alvo?

7. O que uma pontuação em matriz ordinal não permite afirmar?

8. Como uma exceção vigente deve aparecer quando o requisito técnico não foi atendido?

9. Por que um hash correspondente não autentica a origem de um registro?

10. Como o vínculo com o commit afeta uma conclusão de revisão de mudança?

11. Por que ausência de evidência pode ser inconclusiva em um teste e constituir desvio em outro?

12. Que procedimentos poderiam ajudar a verificar completude de uma população de implantações?

13. O que deve ser analisado além da marca de um fornecedor e da existência de um certificado?

14. Por que uma bridge letter não equivale automaticamente a ampliar um exame independente?

15. Qual é o denominador de cada proporção apresentada pelo laboratório?

16. Como comunicar uma lacuna de evidência sem declarar aprovação ou falha que não foi demonstrada?

### Exercícios de fixação

### Exercício 1 — Natureza e escopo

Um cliente pede ISO, SOC 2 e proteção de dados de pedidos. Escreva perguntas para esclarecer cada solicitação. Critério: distinguir objeto, escopo, período e conclusão, sem prometer um único documento que resolva tudo.

### Exercício 2 — Registro de risco

Use o modelo para um cenário de exportação com acesso excessivo. Registre consequências, premissas, controles observados e tratamento planejado. Critério: não reduzir o residual atual por uma ação futura e não interpretar categorias como probabilidades exatas.

### Exercício 3 — Política aplicável

Adapte a política de mudanças a uma equipe pequena. Defina requisito normal, autoridade emergencial e evidência. Critério: manter segregação ou compensações explícitas, sem afirmar que a escolha foi automaticamente aprovada por um framework.

### Exercício 4 — Vínculo e integridade

Explique a diferença entre alterar bytes sem atualizar o manifesto e apresentar um arquivo íntegro sobre o commit errado. Critério: o primeiro deve impedir a verificação; o segundo pode permitir registrar um resultado inconclusivo de vínculo. Nenhum caso deve ser corrigido apenas trocando o resultado para aprovado.

### Exercício 5 — Exceção em duas datas

Compare M02 e M03 no evento e na avaliação. Critério: preservar validade histórica, situação atual e resultado técnico separadamente. Não interpretar vigência como prova de autoridade real ou eficácia de compensação.

### Exercício 6 — Terceiro e relatório executivo

Escolha um dos fornecedores fictícios e escreva três pedidos de esclarecimento e uma decisão pendente. Depois produza uma atualização executiva com fatos, limitações e próximo passo. Critério: não alegar que um documento real foi examinado nem classificar o fornecedor como conforme sem base.

### Mini projeto prático — Pacote verificável de governança de mudanças

### Objetivo e escopo

O projeto reúne população declarada, evidências, exceções e modelos de gestão. A pergunta é se os registros fornecidos permitem aplicar um critério documental local às mudanças selecionadas. A pergunta não é se uma empresa está certificada, se cumpre todas as leis ou se seu software está livre de risco.

Os dados são fictícios. O exercício não autentica autores, revisores ou autoridades. Identificadores distintos são uma condição local, não prova de independência entre pessoas em uma organização. Em uma avaliação real, identidade, delegação e configuração precisariam de outras fontes.

### Estrutura dos materiais

```
modulo-05/
  README.md
  dados_demo.py
  governanca.py
  dados/populacao.json
  dados/manifesto.json
  dados/excecoes.json
  dados/evidencias/
  tests/test_governanca.py
  modelos/politica-mudancas.md
  modelos/registro-riscos.json
  modelos/matriz-relacionamento.md
  modelos/avaliacao-terceiros.md
  modelos/relatorio-executivo.md
```

O workflow `.github/workflows/laboratorios.yml`, na raiz do repositório, executa estes testes e confere o retorno um esperado do cenário-base. Não constitui uma política de aprovação de mudanças reais; foi verificado com actionlint, sem execução remota no GitHub durante a validação.

Os modelos não são consumidos como aprovação pelo verificador. Servem para o trabalho humano que a checagem de registros não substitui. A matriz relaciona objetivos e famílias de requisitos, sem copiar cláusulas ou declarar equivalência.

### Preparação e testes

Não há dependências externas. Na pasta `modulo-05/`, execute:

```
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m unittest discover -s tests -v
```

O resultado esperado é Python 3.12 ou superior e 34 testes concluídos. Os casos incluem cenário-base, autoaprovação, ordem temporal, checks falhos ou ignorados, evidência ausente, commit divergente, coleta incompatível, hashes, caminhos, links, duplicação, exceções e saídas.

O gerador cria uma pasta nova e recusa substituir uma existente. Use a pasta `dados` fornecida ou gere `dados-novos` conforme o capítulo 5.4. Não substitua arquivos de uma organização real por esses modelos.

### Verificação documental

Execute o comando do capítulo 5.4 com uma pasta de saída nova. Leia o código de retorno e confira se existe `concluido.json`. No cenário-base, a saída um é esperada: o processamento terminou e encontrou desvios ou inconclusivos.

| Mudança | Resultado observado | Interpretação |
|---|---|---|
| M01 | Atende ao critério local | Metadados declarados satisfazem o procedimento |
| M02 | Desvio por autor igual ao revisor | Exceção válida no evento, expirada na avaliação |
| M03 | Desvio de ordem temporal | Exceção declarada vigente, sem apagar o desvio |
| M04 | Inconclusivo por ausência | Não há registro de evidência suficiente no conjunto |
| M05 | Inconclusivo por vínculo | O commit no arquivo não corresponde ao alvo |
| M06 | Fora do escopo temporal | Não integra as cinco mudanças avaliadas |

: Tabela 1

O programa verifica todos os arquivos referenciados no manifesto fornecido antes de concluir o conjunto. Um arquivo faltante ou corrompido nesse manifesto é problema de execução do conjunto de dados, e o programa termina com retorno dois. A falta de uma entrada de evidência para uma mudança selecionada é representada como ausência de evidência, conforme o contrato local.

### Experimento de integridade

Faça uma cópia descartável dos dados e modifique um arquivo de evidência sem alterar o manifesto. Execute a avaliação na cópia, apontando outra pasta de saída. O retorno deve ser dois e a verificação não deve produzir um novo relatório concluído.

Não atualize o hash apenas para fazer o experimento passar. Em uma alteração legítima de fonte, seria necessário documentar origem, motivo, responsável e nova versão. Integridade não deve ser removida do procedimento como forma de tratar uma divergência.

### Experimento de correção e reavaliação

Em outra cópia de exercício, proponha um tratamento para M02 ou M03. Diferencie correção do processo para mudanças futuras e documentação de um fato passado. Não altere uma data histórica para fingir que a revisão ocorreu antes.

Se houver evidência complementar legítima, uma reavaliação deve preservar o resultado anterior e explicar como a nova fonte muda a conclusão. O laboratório não fabrica uma aprovação passada nem executa uma revisão real do código.

### Trabalho de gestão

Preencha o registro de risco e a política com premissas fictícias. Relacione o critério local a objetivos pertinentes na matriz, registrando limites. Escolha um fornecedor e analise o serviço, o período e as informações faltantes.

Produza um relatório executivo curto: objeto e período, principais resultados, limitações e decisões. Para cada ação, indique responsável fictício, prazo proposto e critério de encerramento. O modelo não registra uma decisão real de diretoria ou de aceitação de risco.

### Painel e distribuição

Abra `painel.html` em um navegador com acesso autorizado ao arquivo. O filtro separa atendimento, desvios e inconclusivos. O painel não consulta sistemas, não altera o resultado técnico e não aplica exceções.

O painel é gerado a cada execução, a partir do mesmo relatório. As evidências detalhadas permanecem em JSON. Mesmo em uma apresentação executiva, mantenha as limitações e evite transformar um terço dos avaliáveis em um índice geral de conformidade.

### Critérios de aceitação

| Entregável | Critério | Limite da conclusão |
|---|---|---|
| População declarada | Seis registros válidos e cinco no escopo | Completude externa não demonstrada |
| Evidências | Hashes conferidos e schemas aceitos | Origem não autenticada |
| Vínculo | Serviço, commit, autor e implantação comparados | Qualidade de revisão não avaliada |
| Critério local | Uma mudança atendida, dois desvios e dois inconclusivos | Sem conclusão sobre frameworks inteiros |
| Exceções | Evento e avaliação tratados separadamente | Autoridade e compensação são declaradas |
| Integridade alterada | Retorno dois na cópia corrompida | Não é investigação forense completa |
| Testes | 34 verificações aprovadas | Não elimina todos os defeitos possíveis |
| Painel | Estados e filtros coerentes | Não é plataforma GRC em produção |
| Modelos | Cenário, autoridade e lacunas explícitos | Sem aprovação ou avaliação real de terceiros |

: Tabela 2

### Preservação e limpeza

O exercício não inicia serviços persistentes nem cria recursos de nuvem. Preserve as versões de saída que deseja comparar. Remova somente pastas locais que você criou e não precisa manter. Não aplique a mesma regra de descarte a evidências reais sujeitas a retenção ou preservação.

O manifesto de saída contém hashes de `relatorio.json` e `painel.html` e é gravado por último. Ele ajuda a verificar correspondência, sem autenticar o conjunto. Evite distribuir documentos reais de terceiros, identidades ou segredos junto de um relatório público.

### Registro de validação

O laboratório foi executado em 19 de dezembro de 2026, com Python 3.12.3 e também 3.13. Os 34 testes passaram, incluindo erros esperados de integridade e tratamento de estados desconhecidos. O cenário-base retornou um, com relatório concluído, e uma cópia com bytes alterados foi recusada com retorno dois, sem um novo resultado publicado.

Foram observadas seis mudanças declaradas, cinco no escopo, três avaliáveis, um atendimento local, dois desvios e dois inconclusivos. Uma exceção declarada permaneceu vigente e uma estava expirada na avaliação. As duas eram válidas nas datas fictícias dos eventos; o desvio técnico não foi reclassificado como controle eficaz.

O painel foi aberto no Chromium, controlado pela Playwright. Foram verificados cinco registros iniciais, um ao filtrar atendimento, dois ao filtrar desvios e dois ao filtrar inconclusivos, com retorno ao conjunto completo. Não houve requisições HTTP externas durante essa verificação.

Não foram consultados sistemas reais de CI, auditorias, certificados, relatórios SOC 2, autoridades de proteção de dados ou fornecedores para avaliar uma organização. As referências legais e normativas orientam aprofundamento; não houve revisão integral de todos os textos oficiais. O material não representa certificação, exame de atestação ou decisão jurídica.

### Respostas orientadoras

Nas perguntas 1 a 4, diferencie objeto, escopo e natureza da referência. Em 5, relacione finalidade e condições do tratamento. Em 6 e 7, preserve controles observados, planos e limites da escala. Em 8 e 9, distinga decisão de risco, eficácia e autenticidade.

Para 10 a 12, examine vínculo, objetivo do teste e completude. Nas perguntas 13 e 14, considere serviço, período e responsabilidades complementares. Em 15 e 16, mantenha denominadores e estados inconclusivos visíveis, com encaminhamento e critério de encerramento.

### Glossário do Módulo 05

| Termo | Definição |
|---|---|
| Accountability | Responsabilidade por agir e demonstrar decisões e resultados |
| Apetite a risco | Orientação sobre tipos e níveis de risco que a organização está disposta a assumir |
| Atestação | Trabalho que examina e comunica uma conclusão sobre objeto e critérios definidos |
| Auditoria | Avaliação sistemática com critérios, evidências e conclusão apropriados ao trabalho |
| Base legal | Hipótese jurídica aplicável ao tratamento de dados segundo o regime pertinente |
| Bridge letter | Declaração que pode oferecer contexto sobre período posterior ao relatório, sem equivalência automática a novo exame |
| Controlador | Agente que toma decisões sobre tratamento, conforme a legislação aplicável |
| CUEC | Controle complementar que cabe à entidade usuária no contexto de um exame SOC 2 |
| Declaração de Aplicabilidade | Registro de controles necessários e justificativas pertinentes ao SGSI |
| Evidência | Informação que sustenta uma conclusão com alcance definido |
| Exceção | Decisão limitada e governada sobre um desvio específico |
| GDPR | Regulamento Geral sobre a Proteção de Dados da União Europeia |
| GRC | Governança, risco e conformidade |
| Inconclusivo | Estado em que a evidência não sustenta a conclusão necessária |
| KCI | Indicador de controle segundo a terminologia adotada |
| KPI | Indicador de desempenho ligado a um objetivo |

: Tabela 3

| Termo | Definição |
|---|---|
| KRI | Indicador de risco ou exposição |
| LGPD | Lei Geral de Proteção de Dados Pessoais brasileira |
| Operador | Agente que realiza tratamento em nome do controlador, conforme a legislação aplicável |
| População | Conjunto de itens relevantes ao objetivo e período da avaliação |
| Proveniência | Informação sobre origem e processo de produção de uma evidência |
| Risco inerente | Avaliação anterior aos controles considerados, conforme a convenção adotada |
| Risco residual | Risco que permanece após os controles considerados |
| SGSI | Sistema de Gestão de Segurança da Informação |
| SOC 2 | Exame de controles de organização de serviços segundo critérios aplicáveis |
| Subservice organization | Organização que presta serviços integrantes de uma cadeia relevante ao sistema examinado |
| Tolerância | Limite ou condição que torna uma orientação de risco aplicável |
| Trust Services Criteria | Critérios utilizados no contexto dos exames pertinentes de serviços |

### Referências técnicas e manutenção

- ISO/IEC 27001:2022, página de referência da norma: https://www.iso.org/standard/82875.html

- ISO/IEC 27005, orientação para gestão de riscos: consultar edição aplicável no catálogo ISO.

- AICPA & CIMA, recursos sobre SOC e Trust Services Criteria: https://www.aicpa-cima.com/

- GDPR, texto oficial no EUR-Lex: https://eur-lex.europa.eu/eli/reg/2016/679/oj

- LGPD, texto oficial: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm

- ANPD, orientações e atos normativos: https://www.gov.br/anpd/

- NIST SP 800-30 Rev. 1: https://doi.org/10.6028/NIST.SP.800-30r1

- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework

- NIST SP 800-161 Rev. 1, cadeia de suprimentos: https://doi.org/10.6028/NIST.SP.800-161r1

- Python 3.12, hashlib: https://docs.python.org/3.12/library/hashlib.html

- Python 3.12, pathlib: https://docs.python.org/3.12/library/pathlib.html

- Python 3.12, unittest: https://docs.python.org/3.12/library/unittest.html

Confirme edição, emendas, aplicabilidade e orientações vigentes antes de usar um texto como critério profissional. As referências indicam fontes de consulta; a presença de uma norma na bibliografia não atesta conformidade com ela. Preserve também condições de licença e distribuição dos documentos usados na avaliação.

### Ponte para o Módulo 06

Os cinco módulos construíram cultura, engenharia, infraestrutura, aplicação, operação e governança. O próximo examinará sistemas de inteligência artificial, nos quais dados, modelos e agentes acrescentam novas superfícies e incertezas.

As perguntas permanecem: qual autoridade foi concedida, quais dados podem ser alcançados, como o comportamento é avaliado e que evidência sustenta a decisão? O Módulo 06 aprofundará essa base ao tratar injeção de prompt, ataques adversários, pipelines de IA/ML e governança. O Módulo 06, a seguir, desenvolve os riscos de IA e suas conexões com a engenharia, a operação e a governança.
