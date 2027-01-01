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

## PRD por entrevista
- Uma pergunta por vez
  Um formulário com vinte perguntas recebe vinte respostas curtas. Peça à IA que faça uma por vez e use a resposta para escolher a próxima. Ao fim de cada assunto, ela resume em duas linhas e pede a sua confirmação.
- Opções para quem não sabe
  Diante de uma pergunta difícil, a pessoa responde que tanto faz. Combine outra saída: se eu não souber, ofereça duas ou três opções, com a consequência de cada uma. Escolher é mais fácil do que inventar.
- Hipótese tem etiqueta
  Quando falta um número, a IA pode sugerir um padrão, como noventa e nove vírgula nove por cento de disponibilidade. Mas a sugestão precisa ficar marcada como hipótese. Sem a etiqueta, daqui a um mês ela parece uma decisão que alguém tomou.
- A ordem da conversa
  Comece pelo contexto, pelo problema e pelas metas com número. Siga com escopo, requisitos funcionais com os erros, e não funcionais. Depois vêm arquitetura, decisões, dependências e riscos. Termine com critérios de aceite e testes. Cada bloco usa o que foi dito antes.
- A conferência de contradições
  Antes de entregar, peça uma revisão cruzada. Toda meta tem um requisito? Todo requisito tem um critério de aceite? Algo fora do escopo voltou escondido em outra seção? É nessa passada que aparecem os conflitos.

## Estudo de caso: limitar requisições
- O que o limitador decide
  Ele responde a uma pergunta a cada chamada: esta pessoa ainda pode? O PRD precisa dizer quem é contado, se é usuário, chave ou endereço, qual é o limite de cada plano e quanto tempo a resposta pode levar. Cinco milissegundos é uma boa meta, porque ele roda em toda chamada.
- Janela fixa ou balde de fichas
  Na janela fixa, são cem chamadas por minuto, e o contador zera na virada. É simples, mas permite duzentas em poucos segundos, no fim de um minuto e no começo do outro. No balde de fichas, cada chamada gasta uma ficha, e elas voltam aos poucos. Ele aceita um pico curto e segura o abuso.
- E se o contador cair?
  Os contadores costumam ficar no Redis. Se ele parar, há dois caminhos: deixar todos passarem ou barrar todos. Deixar passar mantém o serviço, mas tira a proteção. Nenhum dos dois é errado. Errado é descobrir a resposta durante o incidente.
- Uma recusa que ajuda
  Quem passou do limite recebe o código 429 e o cabeçalho Retry-After, que diz quando tentar de novo. Sem isso, o cliente tenta outra vez na mesma hora e piora o problema. Mostre também quantas chamadas restam.
- Como provar que funciona
  Três provas entram no documento. Uma de carga, com muitas chamadas ao mesmo tempo, para ver se a contagem não escapa. Uma de falha, desligando o Redis de propósito. E uma de privacidade: o identificador guardado não revela quem é a pessoa.

## Documentar um sistema legado
- Para que você quer o documento?
  Documentar tudo não termina nunca. Comece pela finalidade: corrigir defeitos, trazer gente nova ou trocar uma parte. Cada uma pede um documento diferente, e a resposta corta a maior parte do trabalho.
- Várias vistas do mesmo sistema
  Uma vista mostra o produto: o que ele faz e para quem. Outra, as tecnologias e versões. Outra, as regras de negócio. Uma quarta mostra onde mexer em um ponto quebra outro. A IA lê o código e faz o primeiro rascunho de cada uma.
- Comece por onde dói
  Liste os módulos e marque os que mais mudam, os que mais quebram e os que só uma pessoa entende. Documente esses primeiro. Um módulo que ninguém toca há três anos pode esperar.
- O que o código não conta
  O código mostra o que acontece, e não o motivo. Aquela condição estranha pode ser um erro antigo ou uma exigência de um cliente. Marque como pergunta e leve a quem viveu a época. Se a IA explicar sozinha, ela vai inventar um motivo convincente.

## DDD: entender o negócio antes de desenhar
- A complexidade que não está no código
  Um sistema pode ser difícil pela técnica ou pelo negócio. Domain-Driven Design, o DDD, cuida da segunda parte: conversar com quem conhece o trabalho e fazer o software falar a mesma língua. Sem regra de negócio complicada, ele é peso extra.
- Domínio e subdomínios
  Domínio é o assunto do sistema. Ele se divide em três tipos. O principal é o que diferencia a empresa. O de apoio ajuda, mas não diferencia. O genérico todo mundo tem, como emissão de nota. Invista no principal e compre pronto o genérico.
- A mesma palavra, dois sentidos
  Para vendas, cliente é quem tem interesse e carrinho. Para o suporte, é quem tem contrato e chamados. Forçar um cadastro único não agrada a ninguém. Cada sentido vive em um contexto delimitado, com o próprio modelo. Palavra que muda de sentido é o melhor sinal de fronteira.
- Linguagem ubíqua, e a IA agradece
  É o vocabulário combinado dentro de um contexto e usado na conversa, no documento e no código. Registre em um glossário curto e coloque nas instruções do agente. Sem isso, ele cria pedido, ordem e compra para a mesma coisa.
- O mapa entre os contextos
  Desenhe quem fornece e quem consome. Em alguns casos os times trabalham em parceria. Em outros, você só aceita o que o outro lado manda. Quando o modelo do outro é ruim, use uma camada anticorrupção: um tradutor que impede que os termos dele entrem no seu código.

## Event storming: o processo na parede
- O que é
  É uma oficina para descobrir como o negócio funciona. Quem conhece o trabalho e quem programa escrevem, juntos, o que acontece, em notas coladas na ordem do tempo. Em poucas horas aparecem as dúvidas que um documento levaria semanas para mostrar.
- Comece pelo que aconteceu
  O evento é um fato, sempre no passado: pedido confirmado, pagamento recusado. Cada pessoa escreve os seus, sem discutir. Só depois se coloca em ordem. Botão clicado quase nunca é evento de negócio.
- Comando, evento e política
  O comando é a intenção de alguém: confirmar pedido. O evento é o resultado. A política é a regra que liga um ao outro: sempre que o pagamento for aprovado, separar o estoque. As políticas revelam as decisões que estavam só na cabeça de uma pessoa.
- Os pontos quentes
  Quando duas pessoas discordam, não resolva ali. Marque a nota como ponto quente e siga. No fim, esses pontos são a parte mais valiosa: são as perguntas que precisam de resposta antes do código.
- Dos grupos às fronteiras
  Junte os eventos que mudam a mesma coisa: ali costuma haver um agregado. Depois, olhe onde o vocabulário muda e onde o processo troca de mãos. São candidatos a contexto delimitado. Contexto é fronteira de significado, e nem todo contexto precisa virar um microsserviço.
- Onde a IA entra
  Fotografe o quadro e peça a transcrição em tabela: evento, comando, política, dúvida. Peça também os caminhos que faltam, como o que acontece quando o pagamento expira. A IA ajuda a organizar e a perguntar. Quem confirma a regra é quem faz o trabalho.

## Prática e revisão
- Exercício: a página que faltava
  Escolha um documento técnico já aprovado. Acrescente uma página com três ameaças, a fronteira de confiança no diagrama, o plano para voltar atrás e a métrica de sucesso. Anote o que no desenho original precisou mudar.
- Exercício: do problema ao ADR
  Escolha uma feature real. Escreva um PRD de uma página com critérios de aceite, um FDD com um diagrama de sequência em Mermaid e um ADR para a decisão mais difícil de reverter. Entregue os três a um agente e anote o que ele ainda precisou perguntar.
- Exercício: seja entrevistado
  Peça à IA que entreviste você sobre uma funcionalidade, uma pergunta por vez, e escreva o PRD no fim. Depois, conte quantas linhas estão marcadas como hipótese e decida as três mais importantes.
- Pergunta: qual a diferença entre RFC e ADR?
  A RFC propõe e discute antes. O ADR registra o que foi decidido e por quê.
- Pergunta: uma decisão registrada mudou. O que fazer com o ADR antigo?
  Marcar como substituído e apontar para o novo, sem apagar nem reescrever.
- Pergunta: o que há de errado em aceitar um valor sugerido pela IA sem marcar?
  Ele vira decisão sem dono. Mais tarde, ninguém sabe se o número veio do cliente, de uma medição ou de um palpite, e o time constrói em cima dele.
- Exercício: event storming de um processo seu
  Escolha um processo que você conhece, como pedir reembolso. Escreva de dez a vinte eventos no passado, ordene, acrescente comandos e políticas e marque três pontos quentes. Depois, peça à IA os caminhos de falha que você esqueceu.
- Pergunta: vendas e suporte discordam sobre o que é um cliente. Quem está certo?
  Os dois, cada um no seu contexto. Em vez de um modelo único cheio de campos opcionais, crie um modelo por contexto e combine como eles trocam informação.
- Pergunta: confirmar pedido é comando ou evento?
  Comando, porque é uma intenção e pode ser recusada. O evento seria pedido confirmado, que já aconteceu.
