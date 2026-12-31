# 09 Protocolos de comunicação
> Um agente isolado sabe pouco e não faz nada. Protocolos evitam escrever uma integração nova para cada par de sistemas. Aqui você vê dois: MCP, para ferramentas e dados, e A2A, para a conversa entre agentes.

## Objetivos
- Garantir comunicação entre agentes e sistemas com tecnologias diferentes
- Conectar a IA a dados e ferramentas externas com eficiência
- Criar servidores MCP como parte do seu ambiente de desenvolvimento
- Integrar agentes, APIs e sistemas sem limitações de tecnologia
- Criar aplicações prontas para ecossistemas com múltiplos agentes

## Tool Calling e MCP (Model Context Protocol)
- Protocolos de comunicação vs Tool Calling
  Tool calling é a capacidade do modelo de pedir a execução de uma função. O protocolo define como a aplicação descobre e chama ferramentas que estão em outro processo. Eles se completam. Para uma função interna de um só programa, tool calling basta.
- Fundamentos do MCP (Tools, Resources e Prompts)
  Um servidor MCP oferece três coisas. Tools são ações que o modelo decide usar. Resources são dados que a aplicação pode ler. Prompts são modelos de instrução que o usuário escolhe. Pergunte sempre quem está no controle.
- Servidores MCP e Docker MCP Toolkit
  O Docker MCP Toolkit ajuda a encontrar, configurar e executar servidores em containers. Isso evita instalar dependências na máquina e reduz o alcance do servidor. Ainda assim, confira pastas montadas, rede e credenciais que você liberou.
- MCPs na prática, incluindo Resources e Prompts
  Imagine um servidor de documentação interna: um resource expõe cada página, uma tool faz a busca, e um prompt monta o pedido de resumo. Nem todo cliente suporta os três, então verifique o seu.
- Desenvolvimento de servidores MCP
  Use um dos SDKs oficiais. Comece com uma ferramenta só de leitura, com descrição precisa e resposta curta, e teste com o MCP Inspector. Não copie a API inteira: agrupe chamadas em tarefas que façam sentido para o modelo.
- Deploy e distribuição utilizando Docker
  Empacote em uma imagem pequena, com usuário sem privilégios e versão fixa. Segredos entram na execução, nunca na imagem. Se o servidor for remoto, exija autenticação e controle o que cada usuário pode ver.

## Google A2A (Agent to Agent)
- Fundamentos do A2A
  É um protocolo aberto para um agente pedir trabalho a outro sem conhecer o que há por dentro dele. O outro agente continua uma caixa fechada: você vê o que ele oferece e o que entrega, e não seus prompts ou ferramentas.
- Tasks, Messages, Parts, Agent Cards e Artifacts
  Agent Card apresenta o agente. Message é uma troca na conversa. Task é uma unidade de trabalho com estado. Part é um pedaço de conteúdo. Artifact é o resultado produzido, como um relatório.
- Arquitetura e fluxo de comunicação A2A
  O cliente lê o Agent Card, autentica e envia uma mensagem. O servidor responde na hora ou cria uma task. Em tarefas longas, o cliente acompanha consultando, recebendo por streaming ou por notificação.
- Estrutura de uma Task e estados possíveis
  A task tem identificador, contexto, status, histórico e artefatos. Ela é submetida e fica em andamento. Pode pausar, à espera de informação ou de autenticação. Termina concluída, com falha, cancelada ou rejeitada. Trate a pausa como parte normal do fluxo.
- Tipos de mensagens e partes (text, file, json)
  Uma mensagem vem do usuário ou do agente e tem uma ou mais partes: texto, arquivo ou dados estruturados. Prefira dados estruturados quando outro programa for ler, e valide antes de usar.
- Descoberta de agentes (agent.json)
  O Agent Card fica em um endereço padrão do domínio e lista habilidades, endereço e autenticação. Atenção: o programa cita agent.json, que é o nome antigo. A especificação atual usa agent-card.json, dentro de well-known. O cartão diz o que o agente afirma sobre si, e isso não prova que ele seja confiável.
- Composição de agentes de frameworks diferentes
  Um agente em ADK pode delegar para outro em LangGraph, desde que os dois falem A2A. É útil entre times e empresas. Dentro do mesmo sistema, uma chamada de função costuma ser mais simples.

## Conectar com segurança
- Cada servidor é uma porta a mais
  Um servidor MCP devolve texto que o modelo lê, e esse texto pode trazer instruções escondidas. Instale apenas os de origem conhecida, fixe a versão e leia as descrições das ferramentas antes de ativar.
- Valide o que chega, de onde vier
  A regra clássica da segurança na web vale aqui: todo dado de entrada é suspeito, mesmo o que vem do seu próprio servidor. Confira tipo, tamanho e valores permitidos nos dois lados da chamada.
- Separe leitura e escrita
  Comece com ferramentas de leitura. As que alteram algo ficam em outro grupo, com credencial própria e aprovação. Quem lê conteúdo externo não deveria ter, na mesma sessão, dados sigilosos e um canal para enviá-los.
- MCP, API ou automação visual?
  Se um programa chama sempre a mesma coisa, use a API. Se são etapas fixas entre serviços, uma ferramenta como o N8N resolve. MCP compensa quando o modelo precisa escolher, em tempo real, qual ferramenta usar.

## APIs e confiança zero
- A rede interna não é um muro
  Quem entra por uma única fresta tenta passar de um serviço a outro: é o movimento lateral. APIs internas costumam ser as menos protegidas, porque alguém supôs que ninguém chegaria ali. Um servidor MCP interno tem o mesmo problema.
- Zero Trust na prática
  Estar dentro da rede não dá confiança a ninguém. Cada chamada prova quem é e o que pode fazer. Isso não impede toda invasão, mas limita o estrago ao que aquela identidade alcança. Por isso, dê a cada serviço uma credencial própria e mínima.
- Autenticado não quer dizer autorizado
  Saber quem é o usuário não basta. Se ele troca o número do pedido no endereço e vê o pedido de outra pessoa, falta checar o dono. Essa falha é a primeira da lista da OWASP para APIs, na edição de 2023.
- Inventário: a versão 1 esquecida
  Corrigir a falha na versão 2 e deixar a versão 1 no ar não resolve: o invasor só troca o número no endereço. Liste todas as APIs, com dono e data de fim. A OWASP trata a falta de inventário como risco próprio, o nono da lista.
- Quando a credencial é verdadeira
  Se roubaram uma chave válida, a senha confere. O que denuncia é o comportamento: dois países em poucos minutos, volume fora do comum. É sinal, e não prova, porque uma VPN produz o mesmo efeito. Peça nova confirmação antes de bloquear.

## Prática e revisão
- Exercício: seu servidor MCP
  Crie um servidor que busca em uma pasta de documentos em Markdown, com uma tool de busca e um resource por arquivo. Empacote em Docker, monte a pasta somente para leitura e confirme que ele não acessa nada fora dela.
- Exercício: dois agentes por A2A
  Publique um agente que resume textos e faça outro, em um framework diferente, descobri-lo pelo Agent Card e pedir um resumo. Teste também o que acontece quando falta informação.
- Pergunta: qual a diferença entre uma tool e um resource no MCP?
  A tool é uma ação que o modelo decide chamar. O resource é um dado que a aplicação lê e fornece como contexto.
- Pergunta: uma task pediu mais informação. Isso é um erro?
  Não. É um estado de pausa. O cliente responde na mesma task e o trabalho continua.
