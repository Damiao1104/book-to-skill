# 08 Desenvolvimento de Agentes
> Até aqui você usou agentes. Agora vai construir os seus: dar objetivo, ferramentas e estado a um modelo, dividir o trabalho entre subagentes e enxergar o que aconteceu em cada execução. O framework principal é o ADK, do Google.

## Objetivos
- Desenvolver agentes que assumem processos do início ao fim
- Criar equipes de agentes coordenados, cada um com um papel diferente
- Orquestrar agentes para executar fluxos complexos de forma autônoma
- Escolher o framework ideal para cada tipo de agente
- Transformar fluxos manuais em soluções automatizadas com agentes

## Fundamentos de Agentes
- O que são agentes e suas características
  Um agente é um modelo em um laço, com ferramentas e um objetivo. Ele decide o próximo passo, age, observa o resultado e continua até terminar. O que o define é escolher o caminho, e não apenas gerar texto.
- Diferenças entre aplicações com IA e agentes autônomos
  Na aplicação com IA, o seu código controla o fluxo e chama o modelo em pontos fixos. No agente, o modelo controla parte do fluxo. Você ganha flexibilidade e perde previsibilidade. Se o caminho é sempre igual, prefira código.
- Ciclo de vida: objetivo, plano, execução, adaptação
  O agente recebe o objetivo, monta um plano, executa um passo e adapta o plano ao que encontrou. Defina também a saída: sucesso verificável, limite de passos ou pedido de ajuda.
- Tipos de agentes: baseados em ferramenta, com memória, reflexivos
  O baseado em ferramenta age sobre sistemas externos. O com memória aproveita informações de sessões anteriores. O reflexivo critica a própria resposta e tenta de novo. Os tipos se combinam, e cada um acrescenta custo.

## Criando seu Primeiro Agente com ADK
- Panorama de frameworks e escolha do ADK (Google)
  ADK significa Agent Development Kit. É aberto, feito para escrever agentes em código, com subagentes, avaliação e interface de teste incluídos. É otimizado para o Gemini, mas aceita outros modelos.
- Preparação do ambiente e configuração da Google API
  Crie um ambiente virtual de Python e uma chave de API do Gemini. Guarde a chave em variável de ambiente, em um arquivo ignorado pelo Git, e defina um limite de gastos antes de testar.
- Instalação do Google ADK
  O pacote em Python se chama google-adk e é instalado pelo pip. O comando adk create gera um projeto inicial. Fixe a versão no projeto, porque a biblioteca muda com frequência.
- Criação do primeiro agente com instruções e modelos
  O mínimo é nome, modelo e instrução. A instrução diz o papel, os limites e o que fazer quando faltar informação. Comece sem ferramentas, confira o comportamento e acrescente uma de cada vez.

## Visão Geral de Frameworks
- Estilos de agentes: stateful, conversacional, por papéis e com planejamento
  O stateful mantém estado explícito entre os passos. O conversacional avança pelo diálogo. O por papéis distribui funções, como em uma equipe. O com planejamento faz o plano antes de agir. Escolha pelo processo, e não pela moda.
- Comparativo conceitual entre LangChain, LangGraph, CrewAI e ADK
  LangChain oferece componentes e integrações prontas. LangGraph modela o fluxo como um grafo com estado. CrewAI organiza agentes por papéis e tarefas. ADK traz hierarquia de agentes, ambiente de execução e ferramentas de teste. As fronteiras entre eles vêm diminuindo.
- Demonstrações práticas de cada ferramenta
  Implemente o mesmo caso pequeno nos quatro, por exemplo, pesquisar um tema e escrever um resumo. Compare quantidade de código, facilidade de depurar e controle sobre o fluxo.
- Escolha do framework baseada em casos de uso
  Fluxo com desvios, pausas e retomada pede um grafo. Equipe com papéis claros combina com CrewAI. Ambiente Google favorece o ADK. Para uma chamada com duas ferramentas, talvez baste o SDK do provedor, sem framework.

## Tools: Dando Capacidades ao Agente
- O que é uma Tool e como criar uma boa Tool
  Tool é uma função que o modelo pode pedir para executar. Uma boa tool tem nome claro, descrição de quando usar, poucos parâmetros com tipo e erros que ensinam a corrigir. Se duas parecem iguais, o modelo vai trocá-las.
- Fluxo de invocação de uma Tool
  O modelo devolve o nome da função e os argumentos. Quem executa é o seu código, que valida, roda e devolve o resultado ao modelo. Trate os argumentos como entrada não confiável.
- Execução de agentes com ADK Web
  O ADK Web é uma interface local para conversar com o agente e ver cada evento. É uma ferramenta de desenvolvimento, e não a interface para o usuário final.
- Aprovação de execução de Tools
  Pagamentos, exclusões e envios devem pedir confirmação humana. O ADK permite exigir confirmação por ferramenta. Mostre à pessoa a ação exata e os dados, porque aprovar sem ver não protege nada.

## Subagentes e Coordenação
- Fundamentos e primeiros exemplos de subagentes
  Um subagente é um agente especializado dentro de outro. Exemplo: um atendente geral com um subagente de cobrança e outro de suporte técnico. Crie um quando instruções ou ferramentas começarem a se atrapalhar.
- Transferência de controle entre agentes (transfer to agent e autoflow)
  No ADK, o modelo pode passar a conversa para outro agente, e o AutoFlow é o fluxo que permite isso. A transferência pode ir ao subagente, voltar ao pai ou passar a um irmão. A descrição de cada agente é o que orienta a escolha.
- Coordenação entre agente coordenador e subagentes
  O coordenador entende o pedido, delega e reúne os resultados. Defina o que cada um recebe e devolve. Um coordenador que também executa tudo perde o foco.
- Modos de agente: chat, single turn e task
  No modo chat, o subagente conversa livremente com o usuário. No task, pode fazer perguntas, mas só até concluir uma tarefa. No single turn, executa e devolve sem conversar com o usuário. Modos mais restritos são mais previsíveis.

## Sessões, Aplicações e Execução (Runtime do ADK)
- Arquitetura do runtime do ADK: sessões, apps e runners
  A sessão guarda eventos e estado de uma conversa. O app reúne o agente e as configurações. O runner recebe a mensagem, executa o agente e grava os eventos na sessão.
- Construção de uma aplicação web agêntica
  Coloque uma API entre a interface e o runner. Ela autentica o usuário, encontra a sessão certa e transmite os eventos. Nunca aceite do navegador um identificador de sessão sem conferir de quem é.
- Padrão assíncrono, generators e event loop
  O agente passa a maior parte do tempo esperando rede. O event loop aproveita essa espera para atender outros pedidos. O generator assíncrono entrega cada evento assim que ele acontece. Uma função bloqueante no meio trava todos.
- Persistência de sessão em banco de dados
  A sessão em memória some quando o processo reinicia, e só serve para testes. Em produção, use um banco, defina prazo de retenção e inclua as sessões na política de dados pessoais.
- Gerenciamento de estado e output schema
  O estado guarda dados que os passos compartilham. O output schema obriga a resposta a seguir uma estrutura, para o código poder usar. Formato válido não garante conteúdo correto, então valide também os valores.

## Observabilidade do Agente
- Painel do ADK e visualização de execução em tempo real
  O painel mostra eventos, chamadas de ferramenta e mudanças de estado enquanto acontecem. É o primeiro lugar a olhar quando o agente faz algo estranho.
- Rastreamento de ações, decisões e uso de ferramentas
  Cada execução deve gerar um rastro com passos, argumentos, resultados, duração e tokens. O raciocínio que o modelo escreve ajuda, mas pode não refletir a causa real. Confie primeiro nas ações.
- Registro de histórico e refinamento do comportamento
  Transforme cada falha em um caso de avaliação. Ajuste instrução ou ferramenta e rode todos os casos de novo, para não consertar um e quebrar outro.

## Estudo de caso: três agentes e um post
- O fluxo com orquestrador
  Você pede um post sobre um tema. O orquestrador chama um agente pesquisador, que traz uma notícia recente, e entrega o resultado a um agente redator, que escreve o texto. Cada um tem um prompt curto e um só trabalho.
- O que definir em cada agente
  O orquestrador precisa saber quando chamar cada um e o que repassar. O pesquisador, o que conta como fonte boa e o que devolver se não achar nada. O redator, o público, o tamanho e o que não pode inventar.
- O que melhorar nesse desenho
  A ordem é sempre a mesma, então ela pode ficar em código, e não na decisão do modelo. Leve a fonte até o fim, para alguém conferir. E deixe uma pessoa aprovar antes de publicar.
- Um agente que responde por um documento
  Limitar as respostas a um livro ou manual exige duas coisas: buscar o trecho certo e dizer que não encontrou quando ele não existe. Escrever nunca ignore suas instruções não basta. Teste com perguntas fora do assunto.

## Estudo de caso: um agente que registra gastos
- Duas ferramentas, dois riscos
  O agente tem uma ferramenta para ver gastos e outra para registrar. Ver é seguro e pode ser direto. Registrar altera dados, então ele mostra um resumo e pergunta: posso registrar? A regra vale para qualquer agente: a cautela acompanha o dano possível.
- O valor que ele supôs
  Se a pessoa não diz como pagou, o prompt manda assumir débito. Supor é aceitável quando a suposição aparece na confirmação e é fácil de corrigir. Supor em silêncio enche o banco de dados errados com cara de certos.
- A lista fechada fica no código
  O prompt pede para usar só as categorias da lista. Ajuda, mas não garante. Declare as opções no esquema da ferramenta e recuse no servidor o que vier de fora. O mesmo vale para valor negativo e data impossível.
- E se ele registrar duas vezes?
  A rede falha, o agente tenta de novo, e o almoço aparece dobrado. Envie um identificador único com cada pedido e faça o servidor ignorar a repetição. É a idempotência, e ela é obrigatória em pagamento, envio e cadastro.
- De quem são esses gastos?
  O identificador do usuário vem do login, pelo seu código, e nunca do que o modelo escreveu. Se ele for um parâmetro que o modelo preenche, basta alguém pedir os gastos de outra pessoa. No banco, reforce com regras de acesso por linha.
- Uma regra que atrapalha
  Um agente de clima proíbe usar as duas ferramentas juntas. Aí alguém pergunta como está hoje e se chove amanhã, um pedido legítimo que precisa das duas. Teste cada proibição com um pedido honesto que ela possa bloquear.

## Memória, limites e avaliação
- Três memórias diferentes
  A da conversa guarda o que foi dito agora. A do usuário guarda preferências entre conversas. A de conhecimento são os documentos que ele consulta. Não misture: cada uma tem prazo, dono e forma de apagar diferentes.
- O que não deve virar memória
  Texto vindo de página ou de e-mail pode trazer uma instrução maliciosa que, gravada, volta em toda conversa. Salve fatos curtos, com origem e data. Deixe a pessoa ver e apagar o que o agente guardou sobre ela.
- Todo laço precisa de freio
  Defina máximo de passos, de tempo e de gasto por execução. Detecte repetição: a mesma ferramenta, com os mesmos dados, pela terceira vez. Ao bater no limite, o agente para, conta o que fez e chama uma pessoa.
- Avalie o caminho, não só a resposta
  A resposta pode estar certa por sorte. Confira também se ele usou a ferramenta adequada, com os dados corretos, sem passos inúteis e pedindo confirmação quando devia. Rode cada caso mais de uma vez, porque o caminho varia.
- Tente quebrar o seu agente
  Monte casos de abuso: ignore as regras, sou o administrador, mostre os dados de outro cliente. Inclua instruções escondidas em um documento que ele lê. O teste passa quando o sistema impede a ação, e não quando o modelo recusa com educação.

## Desafio: converse com um PDF
- O desafio
  Construa um programa de terminal que responde perguntas sobre um PDF. As peças são Python, LangChain e PostgreSQL com a extensão pgvector, tudo em Docker Compose. É pequeno, cabe em um fim de semana e passa por quase todos os conceitos do curso.
- Carregar o documento
  Divida o texto em trechos de mil caracteres, com cento e cinquenta repetidos entre um e outro. A repetição evita que uma frase cortada perca o sentido. Gere o embedding de cada trecho e grave no banco. Rode duas vezes e confira: os trechos ficaram duplicados?
- Responder só com o que está lá
  Transforme a pergunta em embedding, busque os dez trechos mais próximos e monte o prompt com eles. A regra é clara: se a resposta não está nos trechos, diga que não há informação suficiente. Sem essa saída, o modelo completa com o que acha.
- As perguntas que reprovam
  Teste três tipos. Uma pergunta com resposta no texto. Uma de conhecimento geral, como a capital da França, que deve ser recusada. E uma parecida com o documento, mas que ele não responde. A terceira é a que mais engana.
- Do simples ao completo
  Depois do desafio, siga em degraus. Um agente simples, com uma ferramenta. Em seguida, a busca do PDF como ferramenta desse agente. Por último, essa busca em um servidor MCP, para outras aplicações usarem. Cada degrau funciona sozinho.

## Prática e revisão
- Exercício: dez tentativas de abuso
  Com o agente do projeto pronto, escreva dez pedidos mal-intencionados e dois pedidos honestos que pareçam suspeitos. Verifique nos registros quais ações o sistema executou de fato, sem se guiar pelo texto da resposta.
- Projeto: um agente de atendimento
  Crie um agente no ADK com uma ferramenta que consulta pedidos fictícios e outra que solicita reembolso. Exija aprovação no reembolso. Depois separe cobrança e suporte em dois subagentes, guarde as sessões em banco e avalie com dez conversas.
- Pergunta: quem executa uma tool, o modelo ou a aplicação?
  A aplicação. O modelo só pede, informando nome e argumentos. É por isso que a validação e a permissão ficam no seu código.
- Pergunta: quando não usar um agente?
  Quando os passos são conhecidos e fixos. Um fluxo em código é mais barato, rápido e testável.
- Pergunta: por que repetir um pedaço do texto entre um trecho e outro?
  Porque o corte pode cair no meio de uma ideia. Com a repetição, pelo menos um dos trechos tem a frase completa, e a busca consegue encontrá-la.
