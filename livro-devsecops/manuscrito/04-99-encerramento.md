## Encerramento do Módulo 04

### Resumo do módulo

SecOps foi apresentada como uma capacidade de observação e decisão. SIEM organizou fontes e investigação. A análise de logs mostrou que tempo, semântica e qualidade são partes do controle. A resposta a incidentes acrescentou coordenação, autoridade e recuperação. Python demonstrou automação com limites. Dashboards apresentaram evidências para decisões. A gestão de fadiga preservou a diferença entre reduzir ruído e reduzir cobertura.

O fio condutor foi um replay de autenticação com dados fictícios. A saída preservou duplicatas, rejeições e recorte como informações distintas. Os candidatos continuam exigindo triagem; não foram tratados como incidentes confirmados nem produziram ações externas.

### Checklist de aprendizado

- Diferencio evento, alerta, caso e incidente.

- Explico o que um SIEM precisa receber para responder a uma pergunta.

- Documento finalidade, proprietário e contrato de uma fonte.

- Distingo tempo do evento e momento de ingestão.

- Reconheço a influência de duplicação, conflito e atraso.

- Defino limites temporais e contexto necessário à regra.

- Não trato IP ou sequência temporal como prova de uma pessoa ou causa.

- Separo fatos, hipóteses e lacunas na triagem.

- Identifico autoridade e efeitos de uma ação de contenção.

- Planejo preservação, recuperação e aprendizagem.

- Diferencio integridade por hash e autenticidade da fonte.

- Limito entrada e efeitos da automação defensiva.

- Verifico o marcador de conclusão antes de consumir saídas.

- Defino população, período e limitação de uma métrica.

- Diferencio falso positivo, duplicação e resultado não acionável.

- Avalio perda de cobertura ao alterar limiares ou supressões.

### Perguntas de revisão

1. Que diferença existe entre um alerta de falhas repetidas e um incidente confirmado?

2. Por que uma fonte sem contrato pode invalidar a interpretação de uma regra?

3. Como timestamps sem fuso ou eventos atrasados afetam uma investigação?

4. Por que repetir o mesmo ID com conteúdo diferente merece tratamento próprio?

5. Quais limites exatos são usados na janela de falhas e na procura de sucesso?

6. Por que a ausência de sucesso é inconclusiva quando o recorte posterior está incompleto?

7. O que falta para interpretar o P1 didático como comprometimento real?

8. Que informações tornam uma decisão de contenção revisável?

9. Como verificar recuperação sem confundi-la com simples disponibilidade?

10. Por que um hash não prova que o evento de origem é verdadeiro?

11. O que o retorno zero do replay permite concluir e o que continua desconhecido?

12. Como o painel deve representar dado ausente, zero e não aplicável?

13. Por que quatro instâncias de um tipo de alerta não são quatro classes de falhas?

14. Como o experimento de limiar seis ajuda a avaliar fadiga e sensibilidade?

15. Por que recall não pode ser calculado apenas com resultados positivos revisados?

16. Que critérios tornam uma exceção de alerta estreita e temporária?

### Exercícios de fixação

### Exercício 1 — Contrato de telemetria

Escreva um contrato para decisões negadas de autorização na API de pedidos. Inclua finalidade, campos, campos proibidos, relógio, fonte, responsável e retenção. Critério: não copiar o token nem o conteúdo do pedido e não afirmar que o contrato já está implantado.

### Exercício 2 — Regra e fronteiras

Descreva a regra de falhas com as duas janelas e prepare casos exatamente nos limites. Critério: distinguir recorte `[inicio, fim)`, falhas `(t − janela, t]` e sucesso posterior `(t, t + janela)`. Explique que um agrupamento KQL por intervalo fixo não equivale automaticamente a essa regra.

### Exercício 3 — Triagem do candidato P1

Preencha fatos, hipóteses, impacto possível, lacunas e próximos passos para `conta-a`. Critério: não afirmar invasão ou origem de atacante sem evidência. Liste uma informação que confirmaria a hipótese e outra que a enfraqueceria.

### Exercício 4 — Decisão de contenção

Proponha duas ações alternativas para uma sessão suspeita: uma mais restrita e outra de maior impacto. Compare autoridade, consequência, evidência e reversibilidade. Critério: manter tudo como exercício de mesa; não revogar ou bloquear uma conta real.

### Exercício 5 — Métrica e interpretação

Calcule a proporção de rejeições na amostra e escreva uma frase correta sobre ela. Depois escreva uma conclusão que seria indevida. Critério: usar 19 linhas como denominador desse indicador e não converter o resultado em taxa de ataque da organização.

### Exercício 6 — Ajuste com regressão

Compare os resultados de limiar cinco e seis. Critério: registrar o caso conhecido que deixa de aparecer e explicar por que não há base para afirmar melhora da precisão ou medir recall real. Proponha uma melhoria de contexto em vez de apenas elevar o número.

### Mini projeto prático — Do evento ao caso investigável

### Objetivo e escopo

O projeto reúne uma amostra, um processador, testes, um painel e modelos de decisão. A finalidade é demonstrar uma cadeia local de evidência. Não instala SIEM comercial, não integra EDR, não executa resposta automática e não mede desempenho operacional em produção.

Os modelos de triagem, resposta e exceção são documentos de exercício. Eles não contêm aprovação real e não são consumidos pelo detector como autorização. Uma equipe pode adaptá-los depois de definir políticas e responsáveis.

### Estrutura dos materiais

```
modulo-04/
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
  modelos/triagem.md
  modelos/plano-resposta.md
  modelos/excecao.json
```

Os resultados observados estão no registro de validação do repositório; o painel é gerado a cada execução. A amostra é fornecida e pode ser regenerada. Cada execução precisa de uma pasta nova para evitar substituir evidência anterior.

O workflow `workflows/secops.yml` exemplifica geração da amostra, testes e replay em CI, com permissões mínimas de leitura. Ele pressupõe o conteúdo de `modulo-04/` na raiz do repositório. Foi verificado com actionlint, sem execução remota no GitHub.

### Preparação

Trabalhe na pasta `modulo-04/`. Um ambiente virtual pode ajudar a identificar o interpretador, embora não haja dependências de terceiros:

```
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python gerar-eventos.py
python -m unittest discover -s tests -v
```

O resultado esperado é Python 3.12 ou superior e 42 testes concluídos com sucesso. O laboratório não precisa de `pip install`, conta de provedor ou token. Não substitua o arquivo fictício por uma exportação real sem uma análise de finalidade, acesso e tratamento dos dados.

### Replay e validação de saídas

Execute o comando-base do capítulo 4.2 e examine `metricas.json`, `alertas.json` e `rejeicoes.json`. A saída deve produzir os números documentados. As rejeições indicam posição e motivo; não repetem o conteúdo incompatível.

Para conferir os hashes das saídas, rode:

```
python - <<'PY'
import hashlib
import json
from pathlib import Path
pasta = Path('resultado-base')
manifesto = json.loads((pasta / 'concluido.json').read_text())
for nome, esperado in manifesto.items():
    observado = hashlib.sha256((pasta / nome).read_bytes()).hexdigest()
    if observado != esperado:
        raise SystemExit('Conteudo divergente: ' + nome)
print('Seis resultados correspondem ao manifesto local.')
PY
```

Esse comando confere a correspondência entre arquivos locais do exercício e seu manifesto. Em um pipeline que receba manifestos externos, valide também nomes e caminhos antes de ler arquivos; não confie em um nome arbitrário para atravessar diretórios. O manifesto do replay usa apenas os nomes que ele próprio gera.

Um hash correspondente não prova uma origem autêntica nem detecta a alteração coordenada de arquivo e manifesto por quem controla ambos. A evidência de origem e de custódia exige controles adicionais.

### Comparação e sensibilidade

Execute o cenário de limiar seis em outra pasta. Compare o conteúdo de métricas e candidatos, mantendo a mesma amostra e o mesmo recorte. O primeiro resultado possui dois candidatos; o segundo, zero. Registre quais IDs e condições deixam de produzir encaminhamento.

O aumento do limiar é um experimento, não uma alteração recomendada. Os casos de teste e o contexto do serviço orientam se uma mudança é aceitável. Uma redução de ruído precisa demonstrar o que permaneceu coberto.

### Triagem e exercício de mesa

Use os modelos para escrever uma triagem de cada candidato. Para `conta-a`, proponha investigação de contexto e ações posteriores. Para `conta-b`, avalie explicações operacionais e quais dados seriam necessários para distingui-las de tentativa de abuso.

Escolha um candidato e faça o exercício de coordenação. Defina quem decide, quem executaria, quem seria consultado e quando comunicar. Escreva uma ação limitada e sua condição de retorno. Nenhum documento deve ser tratado como autorização real para alterar serviços.

### Painel e comunicação

Abra o HTML e filtre P1 e P2. Explique a diferença entre filtrar uma tabela e alterar a regra. Prepare uma atualização de situação com três partes: fatos observados, lacunas e próxima decisão. Evite substituir lacunas por uma porcentagem ou pontuação sem evidência.

Compare a comunicação operacional e a executiva. A primeira pode precisar de referências de evento e passos de verificação; a segunda pode precisar de impacto e decisão. Ambas devem preservar o mesmo significado e o mesmo grau de certeza.

### Critérios de aceitação

| Entregável | Critério | Conclusão que permanece fora do escopo |
|---|---|---|
| Fonte fictícia | 19 linhas reproduzíveis | Representatividade de uma organização |
| Normalização | Tipos, tempo e IP verificados | Autenticidade da fonte |
| Qualidade | Duplicata e quatro rejeições visíveis | Coleta completa em produção |
| Detecção | Dois candidatos no cenário-base | Dois incidentes confirmados |
| Experimento | Limiar seis remove os candidatos da amostra | Melhor eficácia de segurança |
| Testes | 42 verificações aprovadas | Ausência de qualquer defeito |
| Evidências | Seis arquivos com manifesto correspondente | Origem autenticada apenas por hash |
| Painel | Dados e filtros coerentes | Atualização em tempo real |
| Triagem | Fatos e hipóteses separados | Atribuição de atacante |
| Resposta | Plano com autoridade e consequências | Contenção realmente executada |

: Tabela 1

### Limpeza e preservação

O replay não inicia processos persistentes nem cria recursos de nuvem. Ao terminar, decida quais pastas de resultado deseja manter para estudo. Remova apenas as que você criou e não precisa preservar. A regeneração da amostra deve ser feita somente na pasta de exercício, pois o gerador escreve seu arquivo fictício conhecido.

Em um cenário real, retenção e descarte exigiriam política, autorização e eventuais obrigações de preservação. Não aplique ao material de um incidente o mesmo critério de limpeza de um laboratório descartável.

### Registro de validação

Em 19 de dezembro de 2026 foram executados 42 testes com Python 3.12.3. Os resultados cobrem parser, schema, limites, normalização de fuso, frações de segundo e IP, duplicação, conflito, janelas, agrupamento, recorte, saídas, manifesto, base SQLite, restauração e codificação de conteúdo no painel.

Um defeito real apareceu durante a validação, e ele é instrutivo. A primeira versão do normalizador truncava os horários para segundos inteiros. No cenário do Módulo 7, um sucesso registrado 300 milissegundos depois do gatilho ficava com o mesmo segundo do gatilho e deixava de ser "posterior"; o candidato caía de P1 para P2. A correção preserva a fração de segundo e ordena os eventos pelo instante, não pelo texto. Dois testes novos protegem esse comportamento.

O replay-base produziu 19 linhas, 14 eventos únicos normalizados, 13 eventos no recorte, um fora do período, uma duplicata e quatro rejeições. Houve dois candidatos, um P1 e um P2. O replay com limiar seis produziu zero candidatos sobre os mesmos dados.

O painel foi renderizado em Chromium para verificar duas linhas iniciais, uma linha ao filtrar cada prioridade e retorno às duas linhas. Não houve requisições HTTP externas durante a verificação. A captura inserida no capítulo foi gerada a partir desse conteúdo. Isso não foi apresentado como teste de distribuição ou de atualização em tempo real. As regras Sigma passaram em `sigma check` com sigma-cli 4.2.0, e a conversão para Splunk foi gerada, mas não executada em um Splunk.

Não foram instalados ou consultados Microsoft Sentinel, Splunk, Elastic Security, Wazuh, EDR ou SOAR. A consulta KQL é uma referência de sintaxe e requer validação no schema correspondente. Não houve notificação, bloqueio, revogação, comunicação externa de incidente ou tratamento de dados pessoais reais.

### Respostas orientadoras

Nas perguntas 1 e 2, diferencie uma condição detectada e uma situação confirmada, com dados adequados. Em 3 a 6, explicite tempo, qualidade e limites da observação. Na pergunta 7, exija contexto de identidade, serviço e ações posteriores, sem transformar prioridade didática em certeza.

Para 8 a 10, destaque autoridade, consequências, verificação de recuperação e proveniência. Em 11 e 12, preserve a diferença entre conclusão do processo e qualidade do dado. Em 13 e 14, diferencie instâncias, tipos e perda de sensibilidade. Em 15 e 16, exija referência independente para cobertura e escopo restrito para exceção.

### Glossário do Módulo 04

| Termo | Definição |
|---|---|
| Alerta | Resultado de uma condição de detecção que exige interpretação |
| Caso | Registro organizado de investigação, evidências e decisões |
| Cadeia de custódia | Histórico de origem, posse, manipulação e acesso a evidências |
| Correlação | Relação entre sinais conforme critérios definidos |
| Deduplicação | Tratamento de repetições segundo uma identidade estabelecida |
| EDR | Capacidade de detecção e resposta em endpoints |
| Enriquecimento | Adição de contexto relevante a um evento ou resultado |
| Evento | Observação registrada por uma fonte |
| Fadiga de alertas | Sobrecarga que reduz atenção e capacidade de agir sobre resultados |
| Heartbeat | Sinal periódico usado para observar continuidade de uma fonte ou componente |
| Incidente | Situação que atende aos critérios de resposta da organização |
| Janela deslizante | Intervalo temporal recalculado em relação ao ponto analisado |
| JSON Lines | Formato com um objeto JSON por linha |
| KQL | Linguagem de consulta usada, entre outros contextos, em serviços Microsoft |
| Lookback | Contexto anterior incluído para avaliar uma condição temporal |
| MTTD | Indicador de tempo médio até detecção, conforme a definição adotada |
| MTTR | Sigla usada para diferentes indicadores de recuperação ou resolução; exige definição explícita |

: Tabela 2

| Termo | Definição |
|---|---|
| Normalização | Transformação de fontes para um contrato semântico comum |
| Playbook | Orientação estruturada de decisões e ações para um cenário |
| Precisão | Proporção de resultados positivos corretos no conjunto positivo avaliado |
| Recall | Proporção dos positivos relevantes encontrados no conjunto de referência |
| Replay | Reprocessamento de eventos existentes para avaliar comportamento |
| RPO | Objetivo de ponto de recuperação, relacionado à perda tolerada de dados |
| RTO | Objetivo de tempo de recuperação |
| Runbook | Procedimento operacional para atividades definidas |
| SecOps | Operações de segurança com observação, investigação, resposta e melhoria |
| SIEM | Capacidade de gerenciamento e análise de eventos e informações de segurança |
| SOAR | Orquestração, automação e resposta de segurança |
| Supressão | Restrição de encaminhamento de resultados sob critérios definidos |
| Triagem | Avaliação inicial que organiza contexto, prioridade e próximos passos |

### Referências técnicas e manutenção

- NIST SP 800-61 Rev. 3, referência de resposta a incidentes: https://doi.org/10.6028/NIST.SP.800-61r3

- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework

- MITRE ATT&CK: https://attack.mitre.org/

- Sigma, regras e especificações: https://github.com/SigmaHQ/sigma

- OpenTelemetry, conceitos: https://opentelemetry.io/docs/concepts/

- Elastic Common Schema: https://www.elastic.co/guide/en/ecs/current/index.html

- Open Cybersecurity Schema Framework: https://schema.ocsf.io/

- Microsoft, KQL: https://learn.microsoft.com/en-us/kusto/query/

- Python 3.12, datetime: https://docs.python.org/3.12/library/datetime.html

- Python 3.12, json: https://docs.python.org/3.12/library/json.html

- Python 3.12, sqlite3: https://docs.python.org/3.12/library/sqlite3.html

- Python 3.12, ipaddress: https://docs.python.org/3.12/library/ipaddress.html

As referências indicam fontes para aprofundamento e manutenção. A documentação externa não foi integralmente auditada nesta etapa; as verificações observadas são as do laboratório. O acesso ao PDF NIST foi recusado pelo destino ou pela rota de rede durante a preparação, portanto o capítulo não apresenta transcrição nem afirma revisão integral daquela publicação. Edições, serviços e sintaxes devem ser confirmados antes de uso profissional.

### Ponte para o Módulo 05

Os quatro primeiros módulos produziram requisitos, controles, testes e evidências de operação. O próximo organizará a relação entre esses elementos e a responsabilidade institucional: risco, políticas, auditoria, terceiros e comunicação de resultados.

Governança não será uma camada de formulários desconectados. Ela precisará explicar quem decide, com qual critério e como o controle é demonstrado. O Módulo 05, a seguir, desenvolve a avaliação de riscos, a governança e o uso responsável de evidências.
