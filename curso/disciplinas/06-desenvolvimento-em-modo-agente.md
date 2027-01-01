# 06 Desenvolvimento em modo Agente
> No modo agente, a IA planeja, edita, executa e corrige por conta própria. Quanto mais autonomia, mais importante fica o que está em volta dela: planos, regras, pontos de verificação e limites.

## Objetivos
- Pilotar a IA em modo agente com mais controle e confiança
- Usar um workflow com IA que pode te deixar até 5x mais produtivo
  O número vem do material do curso. Considere como meta a verificar, contando também o tempo de revisão e de retrabalho.
- Criar planos de ação que evitam perda de contexto
- Quebrar tarefas em etapas claras para a IA seguir
- Usar ciclos de verificação para reduzir falhas e retrabalho

## Fundamentos do Desenvolvimento Agêntico
- Task Breakdown
  Divida até que cada tarefa tenha um resultado verificável e caiba em uma sessão. Se você não sabe como conferir o resultado, a tarefa ainda está grande ou vaga.
- Gerenciamento de estado
  A conversa se perde ou é resumida. Guarde em arquivo o plano, o que foi feito, o que falta e as decisões. Uma sessão nova deve conseguir continuar lendo só esse arquivo.
- Verificação, análise e correção de discrepâncias
  Compare o que foi pedido com o que foi entregue, item por item. Use uma sessão limpa para revisar, porque quem escreveu tende a defender o próprio trabalho.
- Criação e execução automatizada de testes
  O teste é o retorno que permite ao agente se corrigir sozinho. Fique atento a um atalho comum: o agente mudar o teste para ele passar.

## Spec-Driven Development (SDD)
- Os 3 níveis do SDD
  Uma classificação conhecida é esta. Em spec-first, a especificação é escrita antes e pode ser descartada depois. Em spec-anchored, ela é mantida junto com o código. Em spec-as-source, ela é a fonte, e o código é gerado a partir dela.
- Do PRD à especificação e plano (Spec-writer)
  O PRD diz o quê e por quê. A especificação define comportamento, contratos e critérios. O plano ordena as tarefas. Revise em cada passagem, porque um erro na especificação se multiplica no código.
- Skills para geração de PRD e especificação
  Uma skill empacota o modelo do documento, as perguntas a fazer e os critérios de qualidade. O resultado fica consistente, seja quem for que a use.
- Features e Pull Requests guiados por SDD
  Cada pull request aponta para a especificação e mostra quais critérios atende. O revisor confere a intenção, e não só as linhas alteradas.
- Testes E2E com Playwright e avaliação de critérios
  O Playwright controla um navegador real. Transforme cada critério de aceite em um cenário que o agente possa executar. Prefira localizar elementos pelo papel ou pelo texto, e não por seletores frágeis.

## Desenvolvimento Paralelo com SDD
- Integração entre features e regras de ouro
  Defina os contratos entre features antes de separar o trabalho. Regras úteis: ninguém altera contrato sozinho, cada agente tem os seus arquivos e a integração é frequente.
- Geração de features em batch com subagentes
  Um coordenador distribui especificações independentes para subagentes com contexto próprio. Só funciona se forem mesmo independentes. Comece com duas ou três.
- Arquitetura de orquestrador para economia de tokens
  O orquestrador guarda só plano e resumos, e os detalhes ficam nos subagentes. Tarefas simples podem ir para modelos menores. O contexto principal fica limpo, embora o total de tokens possa até subir.
- Execução de agentes em paralelo e resolução de conflitos
  Use uma git worktree por agente, para que não editem a mesma pasta. Integre um de cada vez e rode todos os testes após cada merge. Merge sem conflito de texto ainda pode ter conflito de lógica.

## Harness Engineering
- O que é Agent Harness (general-purpose e user harness)
  Harness é tudo o que envolve o modelo: laço de execução, ferramentas, permissões, contexto e verificações. O de uso geral vem pronto na ferramenta. O do usuário é o que você acrescenta, como regras, skills, hooks e scripts.
- Harness vs Context vs Prompt Engineering
  Prompt é o que você pede. Contexto é o que o modelo vê. Harness é o sistema em que ele trabalha, incluindo o que pode fazer e como é verificado. Cada um contém o anterior.
- Context anxiety e self-evaluation
  Context anxiety descreve o modelo que apressa o fim do trabalho quando acha que o contexto está acabando. Já na autoavaliação, ele tende a ser generoso consigo mesmo. As respostas são recomeçar com um bom resumo e usar um avaliador separado.
- Desafios para domar o agente
  Declarar pronto cedo demais, fugir do escopo, repetir a mesma tentativa e perder decisões antigas. Para cada um, prefira um mecanismo que impeça, em vez de mais um aviso no prompt.

## Princípios de Harness Engineering
- Orquestração de subagentes
  Use subagentes para isolar contexto, como em pesquisas longas, ou para obter uma segunda opinião. Dê objetivo, limites e formato de retorno, porque eles não viram a sua conversa.
- Artefatos, estado e unidades pequenas e verificáveis
  Cada etapa produz um arquivo que a próxima consome. Unidades pequenas permitem descobrir cedo onde deu errado e voltar só um passo.
- Guardrails e enforcements mecânicos
  Uma regra no texto pode ser esquecida. Um hook, um linter ou uma permissão negada, não. Tudo o que for inegociável deve ser imposto por mecanismo.
- Evaluation, rubrics e verificação funcional
  Uma rubrica transforma bom em critérios que se pode pontuar. A verificação funcional usa o produto de verdade: abre a tela, clica e confere.
- Observabilidade e gestão de degradação
  Registre chamadas, erros, custo e duração. Sessões longas perdem qualidade. Defina sinais para parar, resumir e recomeçar.

## Skills, Gates e Design System
- Criação de Skills para Harness Engineering (SKILL.md)
  Uma skill é uma pasta com um arquivo SKILL.md, que tem nome, descrição e instruções, e pode levar scripts e referências. A descrição é o que faz o agente decidir usá-la, então diga quando ela se aplica.
- Scaffolding, scripts e AGENTS.md
  O scaffolding dá a estrutura inicial. Scripts tornam repetível o que é mecânico. O AGENTS.md é um formato aberto de instruções para agentes, lido por várias ferramentas. Mantenha curto.
- Gates do projeto e scripts de inicialização
  Um gate é uma condição para avançar: compilar, passar nos testes, ter aprovação. O script de inicialização deixa o ambiente pronto, para o agente não gastar esforço descobrindo como rodar o projeto.
- Guidelines de UI, tokens e Design System
  Sem referência, a IA gera telas genéricas e inconsistentes. Forneça tokens de cor, espaço e tipografia e os componentes existentes, e proíba valores soltos por meio de um linter.

## Ciclo Completo de Implementação
- PRD Writer, tracking e SpecWriter na prática
  O PRD Writer produz os requisitos, o SpecWriter transforma em especificação, e o tracking mostra o estado de cada item. São papéis: podem ser skills, agentes ou prompts.
- Contract.md e avaliação de arquivos gerados
  O contrato registra, antes de codificar, o que será entregue e como será verificado. O avaliador compara os arquivos com o contrato, e não com a opinião de quem implementou.
- Ciclo completo de implementação e workflow
  Requisitos, especificação, contrato, implementação, avaliação, correção e pull request. Limite as voltas de correção. Se não convergir em poucas, o problema costuma estar na especificação.
- Avaliação e análise pós-implementação
  Compare previsto e realizado, e veja onde houve intervenção humana. Cada intervenção repetida é uma melhoria a fazer no harness.

## Paralelização e tmux
- Skill para paralelização independente
  Ela analisa as dependências, separa o que pode correr junto e prepara o contexto de cada agente. Na dúvida sobre a independência, execute em sequência.
- Waves e consolidação de resultados
  Uma onda reúne tarefas sem dependência entre si. Ao terminar, você integra, testa e só então libera a próxima. Um erro fica contido na onda.
- Multi-sessão na prática com tmux
  O tmux mantém várias sessões de terminal abertas, mesmo se a conexão cair. Use uma janela por agente, com nomes claros. O limite real é a sua capacidade de revisar, e não o número de janelas.

## Times de agentes
- Líder, colegas e lista de tarefas
  Em um time de agentes, um líder planeja e divide, e cada colega trabalha com contexto próprio. Eles compartilham uma lista de tarefas e trocam mensagens. No fim, o líder reúne tudo. A diferença para o subagente é essa conversa entre pares.
- Investigar com hipóteses em paralelo
  Diante de um defeito difícil, cada agente assume uma causa possível e procura provas contra ela. Isso reduz a tendência de parar na primeira explicação razoável. No fim, compare as evidências, e não a segurança com que cada um fala.
- Dividir por camada ou por arquivo
  Em uma mudança grande, separe API, banco, testes e documentação, com donos diferentes para arquivos diferentes. Combine antes o contrato entre as camadas. Dois agentes no mesmo arquivo é receita para retrabalho.
- Quando o time não compensa
  Tarefa sequencial, pequena ou muito interligada anda melhor com um agente só. Cada colega gasta seus próprios tokens, e você ainda precisa revisar a soma. Comece com dois e aumente só se sobrar revisão.

## Quem decide e quem executa
- Separar decisão de execução
  Escrever código, rodar testes e documentar podem ficar com os agentes. Arquitetura, prioridades, orçamento e revisão final pedem uma pessoa que responda pelo resultado. Escreva essa divisão, porque o que não está escrito vai sendo delegado sem querer.
- Chat, assistente de arquivos ou agente de código
  Para pensar e redigir, basta uma conversa. Para organizar documentos e planilhas, um assistente que acessa arquivos. Para mexer em repositório e rodar comandos, um agente de código. Dê a cada tarefa a ferramenta com o menor poder que resolva.

## PRP: o pedido pronto para executar
- O que é um PRP
  A sigla vem do inglês Product Requirement Prompt. É um PRD somado a dois ingredientes: o que há de relevante no código e um roteiro de execução. A ideia é que um agente consiga entregar na primeira tentativa, sem perguntar o óbvio.
- Contexto com motivo
  Não despeje uma lista de arquivos. Para cada um, diga por que ler: este mostra o padrão de validação, aquele tem o erro que não queremos repetir. Inclua a árvore de pastas de hoje e a de depois. O motivo guia a leitura e economiza contexto.
- As armadilhas conhecidas
  Escreva o que já fez alguém perder uma tarde: a biblioteca que só aceita chamadas assíncronas, o limite de itens por gravação, a função antiga que não deve ser usada. São poucas linhas e evitam a maior parte das idas e vindas.
- Validação em degraus
  Primeiro, estilo e tipos, que rodam em segundos. Depois, os testes de unidade. Por último, a integração com o sistema ligado. O agente só sobe de degrau quando o anterior passa. Dê o comando exato de cada um, para ele se corrigir sozinho.
- A nota de confiança
  Peça ao agente que termine o PRP com uma nota de um a dez para a chance de acertar de primeira, e o motivo. A nota não é uma medida exata. O valor está no motivo: ele aponta o contexto que falta antes de você gastar uma execução.
- Quando é demais
  Para trocar um texto na tela, o PRP custa mais do que a mudança. Use quando a tarefa toca vários arquivos, segue padrões do projeto e pode ser verificada por comando. Se você não consegue dizer como verificar, volte para a especificação.

## Prática e revisão
- Exercício: uma feature por especificação
  Escreva a especificação de uma feature pequena com cinco critérios de aceite. Peça o plano, aprove, deixe o agente implementar e use uma sessão nova para avaliar contra os critérios. Anote cada vez que precisou intervir.
- Exercício: transforme um aviso em mecanismo
  Escolha uma regra que o agente costuma ignorar e troque o texto por um hook, um linter ou um teste. Confirme que a violação passa a ser bloqueada.
- Exercício: escreva um PRP
  Escolha uma tarefa que mexa em pelo menos três arquivos. Escreva o objetivo, o contexto com o motivo, as armadilhas e os três degraus de validação. Entregue a um agente e anote o que ele ainda precisou perguntar.
- Pergunta: por que usar uma sessão separada para avaliar?
  Porque ela não carrega as justificativas de quem implementou, e julga só o resultado contra o critério.
- Pergunta: o que o harness inclui além do contexto?
  Ferramentas, permissões, laço de execução e verificações, ou seja, o que o agente pode fazer e como é conferido.
- Pergunta: o que o PRP tem que o PRD não tem?
  O contexto do código, com arquivos, padrões e armadilhas, e um roteiro com comandos de validação. O PRD diz o que construir. O PRP dá ao agente o que ele precisa para construir neste repositório.
