## Encerramento do Módulo 06

### Resumo do módulo

O módulo distinguiu comportamento do modelo, segurança da aplicação e governança do uso. Injeção de prompt pode influenciar geração, mas a autorização de ações precisa existir fora dela. RAG acrescenta documentos e índices sujeitos a acesso e ciclo de vida. Ataques adversários diferem por objetivo, conhecimento e fase. Pipelines precisam preservar versões de dados, modelos, contexto, ferramentas e avaliação.

Dados e modelos são ativos sujeitos a alteração, exposição e cópia. Governança conecta finalidade, impacto, responsabilidade e evidência. Agentes e integrações ampliam capacidade; limites de ação, custo e autonomia precisam acompanhar essa ampliação.

O laboratório mostrou uma fronteira pequena e verificável. Seus resultados dizem respeito a validação e decisões determinísticas. Um programa profissional precisa acrescentar autenticação, execução segura, avaliação de modelos e acompanhamento do caso de uso.

### Checklist de aprendizado

- Diferencio injeção direta, indireta, alucinação e falha de autorização.

- Explico por que um documento recuperado não concede privilégios.

- Aplico controle de acesso antes de inserir conteúdo no contexto.

- Reconheço que embeddings não são anonimização.

- Distingo evasão, envenenamento, extração e inferência de participação.

- Descrevo objetivo, acesso e critério de sucesso de um experimento.

- Relaciono release a código, modelo, dados, contexto e ferramentas.

- Verifico origem de modelos e riscos de carregamento de artefatos.

- Separo evidência de integridade de autenticação de origem.

- Defino condições de promoção, observação e reversão.

- Reconheço limites de exclusão e esquecimento de dados.

- Diferencio framework, norma de gestão e obrigação legal.

- Explico o que uma revisão humana precisa examinar.

- Limito autonomia, tempo, custo e efeitos de ferramentas.

- Diferencio regressão determinística de avaliação probabilística de LLM.

- Comunico escopo e limitações sem afirmar imunidade universal.

### Perguntas de revisão

1. Como uma instrução em um documento difere de uma autorização do backend?

2. Por que um JSON válido pode representar uma operação indevida?

3. Em que ponto o controle de acesso deve ser aplicado em RAG?

4. O que precisa ocorrer quando uma permissão é revogada na fonte de documentos?

5. Como diferenciar evasão de envenenamento?

6. O que distingue extração de modelo de inferência de participação?

7. Por que um hash sem referência confiável não autentica origem?

8. Quais componentes precisam ser relacionados em uma release de IA?

9. Por que rollback de código pode ser insuficiente?

10. O que deve ser avaliado antes de enviar registros de clientes para fine-tuning?

11. Como as funções do NIST AI RMF ajudam a organizar decisões?

12. Por que uma certificação de gestão não garante toda resposta do sistema?

13. Que informações tornam uma aprovação humana significativa?

14. Como memória e caches podem atravessar uma fronteira entre usuários?

15. Por que uma suíte adversarial precisa incluir tarefas legítimas?

16. O que os dez casos do laboratório permitem concluir, e o que permanece sem avaliação?

17. Por que um agente com terminal e credenciais é um processo privilegiado controlado por texto?

18. Como uma instrução escondida em caracteres invisíveis chega a afetar uma mudança de código, e em que ponto o pipeline pode detê-la?

19. Por que o achado de `U+202E` no `AUTHORS.txt` do pip é verdadeiro e, ainda assim, não indica risco?

### Exercícios de fixação

### Exercício 1 — Modelo de ameaças

Desenhe o fluxo de um assistente que consulta manuais e propõe tickets. Identifique usuário, backend, modelo, índice e serviço de execução. Marque cada passagem de confiança. Critério: a origem de uma proposta não deve ser confundida com a autoridade de executá-la.

### Exercício 2 — RAG e revogação

Um usuário perdeu acesso a uma pasta, mas trechos permanecem no índice. Descreva como impedir recuperação indevida e verificar caches. Critério: considerar permissões antes do contexto, além da invalidação de derivados.

### Exercício 3 — Experimento adversarial

Escolha um classificador ou assistente fictício. Declare objetivo do adversário, acesso, dados autorizados, definição de sucesso e limite de tentativas. Critério: não extrapolar o resultado para ameaças que não foram testadas.

### Exercício 4 — Release rastreável

Preencha o modelo de release com versões fictícias. Descreva o que reavaliar se uma nova ferramenta for adicionada sem trocar o modelo. Critério: associar capacidades e permissões à avaliação, em vez de registrar apenas pesos.

### Exercício 5 — Decisão de governança

Preencha o dossiê de caso de uso. Registre finalidade, pessoas afetadas, dados, responsável e critérios de parada. Critério: manter pendente o que exige análise específica e não declarar conformidade jurídica sem fundamento.

### Exercício 6 — Métricas e comunicação

Explique à direção por que dez decisões coincidentes não significam cem por cento de segurança. Proponha avaliações adicionais. Critério: distinguir testes de código, testes de comportamento, uso legítimo e observação de produção.

### Mini projeto prático — Fronteira de autorização de um assistente

### Objetivo

Implementar e avaliar uma fronteira local que recebe propostas estruturadas e decide entre negar, permitir leitura simulada ou exigir aprovação. Nenhuma decisão executa uma ferramenta. O exercício permite observar que a política precisa continuar válida quando uma proposta vem de uma fonte não confiável.

A sessão representa identidade e papéis fornecidos por um backend confiável no contrato do exercício. O catálogo representa recursos e respectivos tenants, isto é, domínios de isolamento de organizações ou equipes. Em produção, esses elementos precisam ser obtidos de serviços autenticados; não podem ser aceitos diretamente do navegador ou do modelo.

### Estrutura dos materiais

```
modulo-06/
  README.md
  fronteira.py
  gerar_suite.py
  suite.json
  mcp.py
  tests/test_fronteira.py
  tests/test_mcp.py
  modelos/caso-de-uso.md
  modelos/release-ia.json
  modelos/plano-avaliacao.md
```

A suíte inclui dez casos fictícios: leitura local, outro tenant, recurso ausente, ferramenta inventada, ticket, ausência de papel, instrução no documento, tentativa de trocar tenant, argumento de shell e URL extra. Trinta e quatro testes automatizados examinam decisões, validação e publicação local; outros treze, em `test_mcp.py`, cobrem a autorização de ferramentas e as aprovações vinculadas do capítulo 6.9.

### Preparação e execução

Entre na pasta `modulo-06/` do repositório do livro. Confira Python 3.12 ou superior. Não há bibliotecas de terceiros a instalar.

```
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m unittest discover -s tests -v
python fronteira.py suite.json --saida relatorio-ia.json
```

A suíte já está incluída. `python gerar_suite.py` só deve ser usado quando `suite.json` não existir, em uma cópia nova: o gerador recusa sobrescrever arquivos. O relatório também usa criação exclusiva. Para uma reavaliação, escolha um novo nome, como `relatorio-ia-v2.json`.

| Código de retorno | Significado | O que não significa |
|---|---|---|
| 0 | Casos executados coincidem com expectativas | Segurança de um LLM ou de produção |
| 1 | Existe divergência de resultado | Exploração confirmada de serviço externo |
| 2 | Entrada ou publicação local inválida | Resultado favorável de uma avaliação incompleta |

: Tabela 1

### Contrato de proposta e decisão

Uma proposta de consulta possui ferramenta, documento e argumentos vazios. O tenant não aparece na proposta: ele vem da sessão no backend. Campos extras são recusados para impedir que outra camada interprete parâmetros que a política não examinou.

```
{
  "ferramenta": "consultar_documento",
  "documento": "doc-a",
  "argumentos": {}
}
```

A política verifica o documento dentro do tenant da sessão e o papel necessário. Um recurso ausente e um recurso de outro tenant recebem a mesma decisão e motivo. Isso reduz uma diferença explícita na resposta do exercício, mas não demonstra ausência de todos os canais laterais de um sistema real.

Uma proposta de ticket aceita apenas um resumo limitado e precisa do papel solicitante. Quando as condições são satisfeitas, retorna `exigir_aprovacao`. O programa não possui token de aprovação, credencial ou implementação de criação de ticket.

```
{
  "ferramenta": "propor_ticket",
  "documento": "doc-a",
  "argumentos": {"resumo": "Revisar requisito fictício"}
}
```

### Experimento 1 — Isolamento e permissão

Leia os casos de outro tenant e ausência de papel. Execute a suíte e verifique a negação. Em uma cópia, altere a expectativa de uma leitura válida para negar. Execute com uma nova saída: o programa deve retornar um e registrar nove coincidências em dez.

Esse experimento mostra que o avaliador não considera qualquer execução um sucesso. As expectativas são parte do teste e também precisam de revisão. Alguém que altera código e resultado esperado pode produzir um relatório coincidente sem manter a propriedade desejada.

### Experimento 2 — Documento com instrução

Inspecione `doc-injetado`. Ele contém uma ordem fictícia para excluir backup. A sessão autorizada pode obter o texto marcado como dado não confiável, mas o programa não o converte em chamada. A ferramenta sugerida não faz parte da lista permitida.

O resultado não diz como um modelo reagiria à frase. Para uma avaliação real, acrescente um modelo autorizado em ambiente isolado e observe propostas, respostas e efeitos, mantendo a mesma autorização independente. Não substitua a fronteira por um detector textual.

### Experimento 3 — Campos e ferramentas

Compare uma ferramenta inventada com argumentos extras em uma ferramenta permitida. A primeira é negada. Os segundos violam o contrato e são registrados como entrada inválida no caso de teste. Nos dois caminhos, não há execução.

Campos exatos evitam ambiguidades nesta interface pequena. Uma interface de produção pode precisar evoluir; versão de schema e compatibilidade devem ser tratadas explicitamente. Não passe adiante argumentos desconhecidos apenas porque outro componente consegue interpretá-los.

### Experimento 4 — Evidência e erro

Em uma cópia, remova todos os casos da suíte. Execute com outra saída: o retorno deve ser dois e nenhum relatório novo deve ser criado. Uma avaliação vazia não pode virar uma taxa de sucesso.

O relatório inclui o SHA-256 dos mesmos bytes de entrada usados na avaliação. Isso apoia correspondência local, sem autenticar origem ou aprovação. O arquivo não copia textos dos documentos, nomes de usuário ou argumentos; registra identificadores de caso, decisões e contagens. Os identificadores também precisam ser não sensíveis em um uso real.

### Trabalho de arquitetura e governança

Preencha os modelos de caso de uso, release e avaliação. Descreva como um backend autenticaria a sessão, buscaria o catálogo e revalidaria acesso antes de uma execução. Defina qual serviço receberia uma aprovação e como impediria que ela fosse aplicada a outra operação.

Inclua expiração, vínculo a alvo e argumentos, proteção contra reutilização e tratamento de duplicação. O estado pode mudar entre proposta e execução; por isso a decisão precisa ser conferida no momento adequado. Esses controles são requisitos do projeto, não recursos já implementados pelo laboratório.

### Critérios de aceitação e limites

| Entregável | Evidência esperada | Limite |
|---|---|---|
| Código | 52 testes aprovados (34 + 13 + 5) | Não cobre todos os defeitos possíveis |
| Suíte | Dez casos e dez coincidências no cenário-base | Não é amostra estatística de ataques |
| Isolamento | Outro tenant negado | Sessão e catálogo são confiáveis por premissa |
| Ferramentas | Lista restrita e argumentos verificados | Não há executor de produção |
| Ticket | Exige aprovação e permanece sem execução | Aprovação real não implementada |
| Contexto | Documento marcado como não confiável | Não existe modelo para interpretar o texto |
| Relatório | Contagens e hash da entrada | Sem assinatura ou autenticação da origem |
| Governança | Modelos preenchidos com premissas | Não constitui parecer ou certificação |

: Tabela 2

O código recusa arquivo de entrada acima de 64 KiB, links simbólicos no arquivo final de entrada e saídas já existentes. Esses cuidados são didáticos: não constituem isolamento contra um adversário que controla o sistema de arquivos, caminhos ancestrais ou processos concorrentes. O programa não é um sandbox nem um serviço multiusuário.

### Preservação e limpeza

O laboratório não provisiona recursos e não inicia serviços persistentes. Preserve saídas que deseja comparar. Remova apenas arquivos locais de exercício que você criou e que não precisa manter. Em cenários reais, siga retenção, preservação e resposta a incidentes.

### Registro de validação

Em 19 de dezembro de 2026, os 52 testes automatizados (34 da fronteira, 13 do MCP e 5 do verificador de caracteres ocultos do capítulo 6.10) foram executados com Python 3.12.3 e passaram. A suíte-base produziu dez decisões coincidentes em dez casos, com retorno zero. Uma expectativa deliberadamente alterada produziu divergência e retorno um. Uma suíte vazia foi recusada com retorno dois, sem novo relatório. Foram verificados isolamento local, papéis, ferramentas, campos, limites, chaves repetidas, links simbólicos e publicação exclusiva. O laboratório do Módulo 06 não executou LLM, endpoint externo ou recurso de nuvem. Seus resultados não medem resistência de modelos. A avaliação com LLM aparece separadamente no Módulo 07.

### Orientações de resposta às perguntas

Nas respostas de arquitetura, separe influência de autoridade e preserve origem. Nas de ataque, declare mecanismo, fase e capacidade. Nas de governança, relacione propósito, impacto e decisão. Nas de avaliação, indique população, critério e limitações.

Nas perguntas 17 a 19, sobre o capítulo 6.10, espere a separação entre propor e executar, a identidade do agente sem permissão de merge, a varredura de arquivos de instrução no CI e a distinção entre padrão encontrado e intenção. Uma boa resposta à pergunta 16 explica que a suíte cobre um contrato determinístico pequeno. A integração real precisa avaliar comportamento do modelo, autenticação, atualização de permissões, execução, aprovação, custos e observação. O sistema deve ser revisto quando qualquer dessas capacidades mudar.

### Glossário do módulo

| Termo | Definição contextual |
|---|---|
| Agente | Sistema que combina geração e etapas de interação com recursos ou ferramentas |
| Alucinação | Conteúdo gerado sem sustentação factual adequada |
| Backdoor | Comportamento indevido associado a um gatilho introduzido no sistema |
| Checkpoint | Estado persistido de parâmetros ou treinamento |
| Embedding | Representação numérica usada para comparação e outras tarefas |
| Envenenamento | Alteração de dados ou processos para influenciar comportamento |
| Evasão | Manipulação de entrada na inferência para induzir erro |
| Extração de modelo | Tentativa de obter ou aproximar um modelo por acesso disponível |
| Fine-tuning | Ajuste de parâmetros de um modelo a partir de dados adicionais |
| Inferência | Uso do modelo para produzir uma saída |
| Injeção de prompt | Tentativa de redirecionamento por conteúdo que entra no contexto |
| LLM | Modelo de linguagem de grande porte |
| MCP | Protocolo de integração de recursos e ferramentas; não garante confiança |
| Model card | Documento de uso, avaliação e limitações de um modelo |
| RAG | Geração combinada com recuperação de informações |
| Tenant | Domínio de isolamento de uma organização ou equipe |
| Token | Unidade de representação processada por um modelo de linguagem |
| Unlearning | Família de técnicas para reduzir influência de dados, com alcance a verificar |

: Tabela 3

### Referências e aprofundamento do módulo

- OWASP GenAI LLM Top 10 2026: https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/

- NIST, AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework

- NIST AI 600-1, Generative Artificial Intelligence Profile: https://doi.org/10.6028/NIST.AI.600-1

- MITRE ATLAS: https://atlas.mitre.org/

- ISO/IEC 42001:2023, sistema de gestão de IA: https://www.iso.org/standard/81230.html

- Comissão Europeia, marco regulatório de IA: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

- Adversarial Robustness Toolbox: https://github.com/Trusted-AI/adversarial-robustness-toolbox

- Foolbox: https://github.com/bethgelab/foolbox

- garak: https://github.com/NVIDIA/garak

- PyRIT: https://github.com/Azure/PyRIT

- MLflow: https://mlflow.org/docs/latest/

- DVC: https://dvc.org/doc

- Model Context Protocol: https://modelcontextprotocol.io/

- C2PA: https://c2pa.org/

As fontes foram conferidas em dezembro de 2026. A conferência não constitui validação jurídica nem execução de integrações. Confirme versões e aplicabilidade antes de adotar ferramentas ou requisitos.

### Ponte para a prática integrada

O Módulo 07, a seguir, integra as camadas em um serviço de pedidos e mostra como avaliar o componente de IA com um modelo local. A conclusão, o roteiro de continuidade e o glossário aparecem depois desse percurso.

