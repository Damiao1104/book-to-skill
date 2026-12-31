# 04 Design Docs com IA
> Documentar deixou de ser só registro para pessoas. O documento virou o contexto que a IA usa para construir. Se a intenção não está escrita, o modelo vai inventar uma.

## Objetivos
- Criar documentações que aumentam a efetividade da IA
- Entender os diferentes tipos de design docs na engenharia de software
- Gerar e manter documentação técnica com apoio da IA
- Registrar decisões técnicas de forma clara e objetiva
- Transformar documentação em ativo técnico para o time e para a IA

## Fundamentos de Design Docs
- Estruturação
  Uma estrutura que funciona: contexto, problema, objetivos, proposta, alternativas consideradas, riscos e questões em aberto. A seção de alternativas é a que mais mostra se houve reflexão.
- Objetivos e escopo
  Escreva o que será feito e também o que não será. Os não objetivos evitam que o time, ou o agente, amplie o trabalho por conta própria.
- Ferramentas
  Markdown no repositório facilita revisão, histórico e leitura pela IA. Wikis ajudam quem não é técnico. O pior cenário é ter as duas cópias e nenhuma ser a oficial.
- Design Docs na era da IA
  A IA reduz o esforço de escrever, e por isso o risco agora é o excesso de texto genérico. O valor está na decisão e no motivo, que só o time conhece.
- Documentação como contexto
  Documentos curtos, com nomes claros e ligados entre si, permitem ao agente carregar só o necessário. Documento desatualizado é pior do que nenhum, porque o modelo acredita nele.

## Formatos de documentação
- Requisitos e produto (PRD, TRD, FRD, User Stories e Epics)
  O PRD diz o que o produto precisa e por quê. O FRD detalha funções. O TRD traz requisitos técnicos. Epics agrupam histórias, e cada história descreve uma necessidade do usuário com critérios de aceite.
- Decisões técnicas (RFCs e Architecture Decision Record)
  A RFC abre a discussão antes da decisão. O ADR registra a decisão tomada. Uma RFC aprovada costuma dar origem a um ou mais ADRs.
- Engineering Guidelines (Workflow, Coding Standards, Code Review, PRs e Testing)
  São os acordos de como o time trabalha. O que puder ser verificado por ferramenta deve sair do texto e virar automação.
- Design e Arquitetura (System Design, Low Level Design e C4 Model)
  System Design mostra o sistema e suas partes. Low Level Design desce a classes, tabelas e algoritmos. O C4 Model organiza os diagramas em quatro níveis de aproximação.
- Operações (Runbook, Playbook, Postmortem)
  Runbook é o passo a passo de uma operação. Playbook orienta a resposta a um tipo de situação. Postmortem analisa um incidente depois, sem buscar culpados, e termina em ações com dono.

## Documentos de Produto (PRDs)
- PRDs de alto nível e PRDs de feature
  O de alto nível cobre o produto: visão, público e metas. O de feature cobre uma entrega. Para um agente implementar, use o de feature, com link para o geral.
- Principais seções de um PRD
  Problema, usuários, objetivos e métricas, requisitos, não objetivos, critérios de aceite, dependências e riscos. Se for cortar algo, não corte os critérios de aceite.
- Exemplos práticos de PRD
  Compare: exportar relatórios é vago. Exportar o relatório mensal em CSV, com até dez mil linhas, em menos de cinco segundos, só para administradores, já pode ser construído e testado.
- Geração de PRD com IA
  Peça que a IA entreviste você antes de escrever, com uma pergunta por vez. Peça também que marque as suposições. Um PRD gerado de uma frase só devolve a frase com mais palavras.

## Design e Arquitetura
- High Level Design Document
  Mostra componentes, integrações, fluxo de dados e requisitos como disponibilidade e segurança. Quem chega ao projeto deve entender o sistema lendo só ele.
- Feature Design Doc (FDD)
  Detalha como uma feature será construída: contratos de API, mudanças no banco, erros, testes e plano de entrega. É a ponte entre o PRD e o código.
- Deep Research aplicada à geração de documentos técnicos
  Use pesquisa profunda para comparar opções, com fontes. Abra as fontes que sustentam a decisão, porque citação existente não significa citação correta.
- Prompts para High Level Design e FDD
  Forneça PRD, restrições, stack e um documento anterior como modelo. Peça alternativas com trade-offs antes da versão final.

## Diagramas com IA
- Diagramas C4: System Context, Containers, Component e Code
  O contexto mostra o sistema entre usuários e outros sistemas. Containers são as partes que rodam, como aplicação e banco. Component abre um container. Code chega às classes. Os dois primeiros níveis resolvem a maioria dos casos.
- Diagramas Mermaid: Flowchart, Sequence, Class, ER e State
  Mermaid descreve diagramas em texto. Flowchart para decisões, Sequence para troca de mensagens, Class para tipos, ER para dados e State para ciclos de vida.
- Geração de diagramas C4 e Mermaid com IA
  Por ser texto, a IA gera, corrige e versiona bem. Sempre renderize para validar a sintaxe, e confira as setas com o código real.

## Architecture Decision Record (ADR)
- Estrutura clássica de um ADR e MADRs
  O formato clássico, de Michael Nygard, tem título, status, contexto, decisão e consequências. O MADR é um modelo em Markdown que acrescenta opções consideradas e critérios. Registre também as consequências ruins.
- Status, metadados e fluxos
  Um ADR passa de proposto a aceito, e depois pode ser descontinuado ou substituído. Não reescreva um ADR aceito: crie outro que o substitui e ligue os dois.
- Quando usar, quando são opcionais e quando evitar
  Use para decisões caras de reverter. São opcionais para escolhas locais. Evite para o óbvio e para o que já é padrão do time, senão ninguém lê os importantes.
- Geração e linkagem de ADRs com IA
  A IA pode redigir a partir de uma discussão ou de um pull request e achar ADRs relacionados. O motivo da decisão precisa ser confirmado por quem decidiu.

## Engineering Guidelines
- Guidelines na era da IA
  Agora são lidas por agentes a cada tarefa. Escreva regras curtas e verificáveis, com um exemplo certo e um errado.
- Seções sugeridas de um guideline
  Estrutura do projeto, nomes, tratamento de erros, testes, segurança, dependências e fluxo de commits e revisão. Inclua os comandos para rodar e testar.
- Project Stack, pre-commit e automações
  Declare linguagens e versões, para a IA não usar uma API antiga. Coloque formatação e linter no pre-commit, para que a regra se cumpra sozinha.
- Geração de guidelines com IA
  Peça que a IA extraia os padrões do código existente e aponte inconsistências. O time decide qual padrão vale. Código antigo também contém maus hábitos.

## Automação da documentação
- Geração automatizada de documentações e criação de assistentes de IA
  Crie um assistente por tipo de documento, com modelo, exemplos e perguntas obrigatórias. Entregue como rascunho para revisão, e não como publicação direta.
- Manutenção e atualização de documentações com IA
  A cada pull request, um agente pode verificar quais documentos a mudança afeta e propor a atualização. Assim o documento muda junto com o código.

## Requisitos que a IA consegue seguir
- Por que a ambiguidade custa mais agora
  O código não aceita ambiguidade: se o requisito deixa uma dúvida, alguém decide por você. Antes era o desenvolvedor, que podia perguntar. Agora pode ser um agente, que costuma escolher e seguir em frente.
- Critérios de um bom requisito
  A engenharia de requisitos pede que ele seja correto, completo, claro, consistente, modificável, priorizado, verificável e rastreável. Se só puder conferir um, confira o verificável: como você provaria que foi atendido?
- Glossário do projeto
  A mesma palavra muda de sentido entre áreas. Cliente pode ser quem paga ou quem usa. Um glossário curto no repositório resolve isso para o time e para a IA, que passa a dar às coisas o nome certo no código.
- Quanto detalhe escrever
  Depende do risco. Time interno, próximo e que conhece o negócio precisa de menos. Fornecedor externo, equipe dispersa ou regra crítica pedem mais. Para um agente, trate como alguém competente que chegou hoje.

## Descobrir antes de documentar
- Quem pede nem sempre sabe explicar
  A pessoa descreve a solução que imaginou, e não o problema. Pergunte o que acontece hoje, com que frequência e o que ela faz quando dá errado. Peça para ver um caso real. O exemplo concreto revela regras que ninguém lembrou de contar.
- Escolha a técnica pela dúvida
  Entrevista mostra motivos e opiniões. Observar o trabalho mostra o que a pessoa faz sem perceber. Questionário alcança muita gente, com pouca profundidade. Ler documentos dá o vocabulário. A IA resume tudo isso, mas não substitui a conversa.
- O caminho alternativo
  Um caso de uso descreve um objetivo do usuário, passo a passo. O valor está nos desvios: pagamento recusado, sessão expirada, item sem estoque. Peça à IA que liste os desvios de cada passo e decida com o cliente o que fazer em cada um.
- Qualidade com número
  Rápido, seguro e fácil de usar não são requisitos: são desejos. Escreva: noventa e cinco por cento das buscas respondem em até dois segundos, com cem usuários ao mesmo tempo. Sem número e sem condição, ninguém consegue dizer se foi atendido.
- Priorizar com MoSCoW
  Separe em deve ter, deveria ter, poderia ter e não terá desta vez. Se tudo caiu na primeira caixa, ninguém priorizou. A última é a mais útil para um agente, porque diz com clareza o que ele não deve construir agora.

## Segurança e operação no documento
- Uma seção de ameaças
  Antes do código, responda no próprio documento: o que pode dar errado e o que faremos a respeito. Mudar uma seta no diagrama custa minutos. Mudar a mesma decisão depois de pronta custa semanas.
- Marque a fronteira de confiança
  No diagrama, trace uma linha onde o dado passa de um lugar em que você confia para outro em que não confia: do navegador para a API, do sistema para um fornecedor. Cada seta que cruza a linha precisa de identificação, permissão e validação.
- Como voltar atrás
  Todo documento de mudança deveria dizer como desfazer. Atenção ao banco: voltar o código é fácil, mas uma coluna apagada não volta. Prefira acrescentar primeiro, migrar os dados e só remover o antigo em outra entrega.
- Como vamos saber que funciona
  Defina antes a métrica, o painel e o alerta da mudança. Se a única forma de descobrir a falha é um cliente reclamar, o desenho está incompleto. Coloque isso como critério de aceite, para o agente implementar junto.
- Do requisito ao teste
  Dê um código curto a cada requisito e cite-o na tarefa, no teste e no pull request. É a rastreabilidade. Com ela, você descobre requisito sem teste e código sem requisito, que é um sinal de agente trabalhando fora do escopo.

## Prática e revisão
- Exercício: a página que faltava
  Escolha um documento técnico já aprovado. Acrescente uma página com três ameaças, a fronteira de confiança no diagrama, o plano para voltar atrás e a métrica de sucesso. Anote o que no desenho original precisou mudar.
- Exercício: do problema ao ADR
  Escolha uma feature real. Escreva um PRD de uma página com critérios de aceite, um FDD com um diagrama de sequência em Mermaid e um ADR para a decisão mais difícil de reverter. Entregue os três a um agente e anote o que ele ainda precisou perguntar.
- Pergunta: qual a diferença entre RFC e ADR?
  A RFC propõe e discute antes. O ADR registra o que foi decidido e por quê.
- Pergunta: uma decisão registrada mudou. O que fazer com o ADR antigo?
  Marcar como substituído e apontar para o novo, sem apagar nem reescrever.
