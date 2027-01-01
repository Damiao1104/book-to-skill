# 03 Arquitetura na era da IA
> Os fundamentos de arquitetura continuam valendo. O que muda é conviver com um componente lento, caro por chamada e que não responde sempre igual. Esta disciplina mostra como desenhar em volta disso.

## Objetivos
- Entender os limites da arquitetura tradicional
- Compreender o impacto da IA nas decisões arquiteturais
- Atualizar seu entendimento sobre o papel do arquiteto de software
- Medir estabilidade e acoplamento com mais clareza
- Entender como IA e agentes influenciam a estrutura dos sistemas

## Arquitetura de Software e Solução na era da IA
- O mundo da Arquitetura antes e depois da IA
  Antes, a mesma entrada dava a mesma saída, e o custo de uma chamada era quase irrelevante. Com modelos, a saída varia, cada chamada tem preço e a latência é de segundos. Avaliação e controle de custo entram no desenho desde o início.
- O novo perfil de desenvolvedor
  Escreve menos código à mão e passa mais tempo especificando, dividindo o trabalho, revisando e verificando. O conhecimento técnico continua necessário, porque é ele que permite reconhecer uma resposta errada.
- O novo papel do arquiteto
  Além de definir estruturas, define limites para os agentes: o que podem acessar, como são avaliados e quem responde pelo resultado. Também registra decisões de um jeito que pessoas e IA consigam usar.
- A nova geração de aplicações orientadas à IA
  São sistemas em que o modelo decide parte do fluxo, e não só responde em uma caixa de chat. Mantenha as regras críticas em código e use o modelo onde há linguagem e ambiguidade.

## Acoplamento e Saúde da Aplicação ao Longo do Tempo
- Tipos de acoplamento e quando ele vira dor arquitetural
  Há acoplamento por conteúdo, por dados compartilhados, por controle e por tempo, entre outros. Ele dói quando uma mudança simples obriga a mexer em muitos módulos. Com IA há mais um: o acoplamento a um modelo ou a um prompt específico.
- Main Sequence e as zonas de acoplamento
  É um conceito de Robert Martin, que relaciona abstração e instabilidade. Na zona da dor ficam módulos concretos de que todos dependem. Na zona da inutilidade ficam abstrações que ninguém usa. O equilíbrio está na linha entre as duas.
- Cálculo e visualização de acoplamento
  Instabilidade é o acoplamento de saída dividido pela soma do acoplamento de entrada e de saída. Vai de zero, muito estável, a um, muito instável. Somando a abstração e subtraindo um, o valor absoluto dá a distância até a linha ideal.
- Planejamento e execução de refatoração
  Priorize módulos muito acoplados que também mudam muito. Garanta testes, avance em passos pequenos e meça de novo. Módulo feio que ninguém toca pode esperar.
- Refatoração guiada por agentes de IA
  Agentes são bons em mudanças mecânicas e repetidas. Dê a eles a meta em forma de métrica, os testes como barreira e um módulo por vez. A revisão humana fica nas fronteiras entre módulos.

## Agentes de IA e Protocolos de Comunicação
- Software, Microservices vs Agentes de IA
  Um microserviço cumpre um contrato fixo. Um agente recebe um objetivo e escolhe os passos. Se você consegue desenhar o fluxograma, provavelmente não precisa de um agente.
- Arquiteturas de Agentes de IA
  O básico é modelo, ferramentas, memória e um laço de execução. A partir daí surgem o agente único, o supervisor com especialistas e os pipelines. Comece com um só agente.
- Orquestração de Agentes
  É decidir quem faz o quê, em que ordem e com que contexto. Um coordenador central é mais fácil de depurar. Agentes que conversam livremente gastam mais e falham de formas difíceis de rastrear.
- MCP (Model Context Protocol) e meios de transporte
  MCP é um protocolo aberto, criado pela Anthropic, para ligar aplicações de IA a ferramentas e dados. Usa entrada e saída padrão para servidores locais e HTTP para servidores remotos. Um servidor MCP roda com permissões reais, então trate como qualquer dependência.
- A2A (Agent to Agent)
  Protocolo aberto, iniciado pelo Google, para agentes de sistemas diferentes se descobrirem e trocarem tarefas. MCP liga o agente a ferramentas. A2A liga um agente a outro.
- Iniciativas de novos protocolos
  A área ainda está em movimento, e há propostas concorrentes. Isole o protocolo atrás de uma interface sua, para trocar sem reescrever a aplicação.
- Evaluation de agentes e protocolos
  Avalie o resultado final e também o caminho: ferramentas certas, número de passos e custo. Um agente pode chegar à resposta correta por um caminho perigoso.

## Design Patterns com IA
- Design Patterns para desenvolvimento de sistemas e agentes
  Os mais úteis são encadear etapas, rotear por tipo de pedido, paralelizar, orquestrar com trabalhadores e usar um avaliador que devolve para correção. Combine poucos. Cada um acrescenta chamadas.
- Design Patterns para segurança
  Menor privilégio, aprovação humana para ações irreversíveis, execução isolada e separação entre quem lê conteúdo não confiável e quem tem poder de agir.
- 12 Factors Agents
  É um guia da comunidade inspirado no Twelve-Factor App. Defende, entre outras coisas, ser dono dos seus prompts e do seu contexto, manter agentes pequenos e focados e deixar o fluxo de controle no seu código.

## Caching
- Conceitos básicos de caching
  Cache guarda um resultado para não refazer o trabalho. Com IA, o ganho é duplo, em tempo e em dinheiro. A pergunta central é sempre a mesma: por quanto tempo essa resposta continua válida?
- Formas de invalidação (TTL, Cache-aside, Write-through)
  TTL faz o item expirar depois de um tempo. Em cache-aside, a aplicação consulta o cache e, se faltar, busca na origem e guarda. Em write-through, a escrita vai ao cache e à origem juntos. A rigor, só o TTL é invalidação. Os outros dois são estratégias de leitura e escrita.
- Eviction Policies: LRU, LFU, FIFO, MRU, Random
  Definem quem sai quando o cache enche. LRU remove o usado há mais tempo. LFU, o menos usado. FIFO, o mais antigo. MRU, o usado mais recentemente. Random sorteia. LRU é um bom ponto de partida.
- Caching de tokens em LLMs (OpenAI, Gemini, Claude)
  Os três oferecem desconto para prefixos repetidos, com regras próprias de ativação, tamanho mínimo e duração. Alguns ativam sozinhos, outros pedem marcação no prompt. Confira a documentação atual e acompanhe os tokens em cache na resposta.
- Caching de contexto e embeddings em aplicações com RAG
  Guarde o embedding de cada trecho pela impressão digital do texto, e só recalcule se o texto mudar. Inclua o nome do modelo na chave. Ao guardar respostas, respeite as permissões: a resposta de um usuário pode não servir a outro.
- Cache-aware prompts e fingerprints
  Ordene o prompt do mais estável para o mais variável. O fingerprint é um hash do conteúdo, usado como chave e para descobrir por que o cache deixou de funcionar.

## Context Engineering e Prompt Engineering
- Prompt Engineering
  Cuida de como você formula a instrução. Dentro da arquitetura, o prompt é um componente com versão, dono e teste.
- Context Engineering para aplicações de grande porte
  Cuida de tudo o que entra na janela: instruções, documentos, ferramentas, histórico e resultados. O objetivo é o menor conjunto de informações que permite acertar. Mais contexto nem sempre melhora.
- Versionamento de prompts e histórico de iterações
  Guarde cada versão com o resultado da avaliação e o motivo da mudança. Assim você consegue voltar atrás quando a qualidade cai.

## Segurança
- Jailbreaking
  É convencer o modelo a ignorar as próprias regras, geralmente pelo próprio usuário. Não dependa só do modelo: valide a saída e limite o que ele consegue fazer.
- Prompt Injection
  Instruções maliciosas chegam escondidas em dados, como um e-mail ou uma página que o agente lê. Não existe hoje uma defesa completa. A proteção mais forte é garantir que quem lê conteúdo não confiável não tenha poder para causar dano.
- Guardrails
  São verificações na entrada e na saída: filtros, validação de formato, limites de ação. Prefira os determinísticos quando possível, e trate os baseados em modelo como uma camada a mais.
- Proteção de dados sensíveis
  Envie só o necessário, mascare dados pessoais e cuide também dos registros. Verifique retenção e uso para treino no contrato do provedor, e as exigências da LGPD.
- OWASP Top 10 LLM e Gen AI
  É a lista de referência dos principais riscos em aplicações com modelos de linguagem, como injeção de prompt, vazamento de informação e excesso de autonomia. Use como roteiro de revisão, consultando a edição mais recente.

## System Design e Sistemas distribuídos com IA
- Princípios de System Design com IA
  Trate o modelo como uma dependência externa, lenta e falível. Defina o que acontece quando ele demora, erra ou fica fora do ar.
- Escala: performance, custo e qualidade
  Melhorar um costuma piorar outro. Defina o mínimo aceitável de qualidade, e depois otimize custo e tempo sem passar abaixo dele.
- Pipelines, mensageria e streaming
  Filas absorvem picos e respeitam os limites de uso do provedor. Torne os consumidores idempotentes, para que uma repetição não cobre nem execute duas vezes.
- Bancos de dados vetoriais (ex: Pinecone)
  Guardam embeddings e buscam os vizinhos mais próximos, em geral de forma aproximada. Pinecone é um serviço gerenciado. Se você já usa PostgreSQL, a extensão pgvector pode bastar no começo.
- Compatibilidade entre versões de embeddings
  Vetores de modelos diferentes não são comparáveis. Trocar de modelo exige reindexar tudo. Guarde a versão junto do vetor e migre com um índice paralelo.
- Arquitetura RAG
  Tem duas partes. Na ingestão, você limpa, divide, gera embeddings e indexa. Na consulta, você busca, reordena, monta o contexto e gera. Quando a resposta é ruim, verifique primeiro se o trecho certo foi recuperado.
- Cloud Providers e serviços-chave
  Os grandes provedores oferecem modelos por API dentro da própria nuvem, como Amazon Bedrock, os serviços da Microsoft no Azure e os do Google Cloud. A vantagem é usar a mesma rede, identidade e contrato que você já tem.
- Observabilidade
  Além de erro e latência, registre modelo, versão do prompt, tokens, custo e chamadas de ferramenta. Sem o rastro completo, não dá para explicar uma resposta ruim.

## Testes e Qualidade em Sistemas com IA
- Testes de prompts e contextos (Prompt Testing)
  Rode os casos conhecidos a cada mudança de prompt, modelo ou fonte de contexto. Trate queda de qualidade como regressão.
- Avaliação de agentes com datasets reais e sintéticos
  Os reais mostram o que acontece de fato. Os sintéticos cobrem situações raras. Anonimize os reais e revise os sintéticos, que tendem a ser fáceis demais.
- Snapshot testing para validação de respostas
  Compara a saída com uma versão aprovada. Com texto livre, a comparação exata quebra à toa. Aplique à estrutura e aos campos estáveis.
- Testes determinísticos e estratégias para LLMs
  Substitua o modelo por respostas gravadas para testar o código em volta. Para o modelo em si, verifique propriedades e aceite uma taxa mínima de acerto em várias execuções.
- Principais ferramentas (ex: LangSmith)
  LangSmith reúne rastreamento, datasets e avaliações. Existem alternativas de código aberto. Mais importante do que a ferramenta é ter o conjunto de casos.

## Controle de Custos em Arquiteturas com IA
- Input tokens, output tokens e limites por modelo
  O custo é a soma dos tokens de entrada e de saída, cada um com o seu preço. Os provedores também limitam requisições e tokens por minuto, e esse limite pode parar o sistema antes do orçamento.
- Estratégias de caching para reduzir chamadas repetidas
  Use cache exato para perguntas idênticas e cache de prefixo para instruções longas. O cache semântico, por similaridade, economiza mais, mas pode devolver a resposta de outra pergunta.
- Calculadoras e ferramentas de estimativa de custo
  Faça a conta antes de construir: chamadas por usuário, tokens por chamada, usuários por mês. Refaça com o pior caso, porque agentes multiplicam chamadas.
- Logging e monitoramento do uso de IA
  Atribua o custo por funcionalidade e por cliente, e crie alertas. Sem isso, você descobre o problema na fatura.
- Otimização de prompts e truncamento inteligente
  Remova instruções redundantes, resuma o histórico e envie só os trechos relevantes. Meça a qualidade depois de cada corte.
- Escolha de modelos: custo x qualidade x latência
  Use o menor modelo que passa na sua avaliação. Um roteador pode mandar o simples para o barato e o difícil para o mais capaz.

## Fluxos de Chamada
- Chamadas síncronas vs assíncronas em aplicações com IA
  Na síncrona, o usuário espera a resposta. Na assíncrona, a tarefa vai para uma fila e o resultado chega depois. O tempo de espera tolerável é o que decide.
- Streaming e latência percebida
  Mostrar o texto conforme ele é gerado não reduz o tempo total, mas reduz a sensação de espera. O cuidado é que não dá para validar a resposta inteira antes de exibir.
- Quando transformar IA em processamento assíncrono
  Quando a tarefa leva mais do que alguns segundos, envolve vários passos ou muitos itens, ou precisa resistir a falhas. Ofereça andamento e forma de cancelar.

## AI Gateways
- Integração com múltiplos provedores (OpenAI, Anthropic)
  O gateway fica entre a aplicação e os provedores, com uma interface única. Trocar de modelo vira configuração, mas prompts e comportamento ainda precisam ser reavaliados.
- Compatibilidade e LiteLLM
  LiteLLM é um projeto de código aberto que expõe muitos provedores em um formato parecido com o da OpenAI. Recursos exclusivos de cada provedor podem se perder nessa tradução.
- LiteLLM como Proxy e Router
  Como proxy, é um serviço central por onde passam as chamadas. Como router, distribui entre modelos e contas. Por concentrar as chaves e o tráfego, precisa de alta disponibilidade e proteção.
- Governança: acesso, custo e limites
  Dê uma chave a cada time, com orçamento e modelos permitidos. As chaves reais dos provedores ficam só no gateway.
- Resiliência: timeout, retry e fallback
  Defina tempo máximo, repita com espera crescente e aleatória só em erros temporários, e tenha um modelo alternativo já testado. Repetição sem limite transforma uma lentidão em queda.

## Estudo de caso: um RAG do começo ao fim
- O fluxo de ingestão
  Um arquivo novo cai em uma pasta. O fluxo apaga os trechos antigos daquele arquivo, baixa, extrai o texto, classifica o assunto, gera os embeddings e grava em uma tabela com pgvector. Tudo sem ninguém apertar um botão.
- Por que apagar antes de inserir
  Sem isso, cada reenvio duplica os trechos, e a busca passa a misturar a versão velha com a nova. Guarde o identificador do arquivo nos metadados e use igualdade exata para apagar. Se a gravação falhar no meio, é preciso poder repetir.
- Arquivo alterado não é arquivo novo
  Um gatilho que só reage à criação ignora as edições e as exclusões. O documento muda, e o assistente segue citando o antigo. Trate os três casos: criou, alterou e removeu.
- Metadado que ninguém usa
  Gravar o assunto de cada trecho só ajuda se a consulta filtrar por ele. O mesmo vale para permissões: o filtro de quem pode ler o quê fica no banco ou no seu código, e nunca só no prompt.
- O aviso que não se deve pular
  No Supabase, criar a tabela sem segurança por linha pode deixar os documentos ao alcance de quem tiver a chave pública do projeto. Em um exercício, passa. Em produção, ative a proteção e escreva as políticas de acesso.

## Escolhas de dados e de nuvem
- Persistência poliglota
  É usar bancos diferentes para necessidades diferentes no mesmo sistema: relacional para pedidos, chave-valor para sessões, grafo para relações. Cada banco a mais é mais um para operar, então só acrescente quando a dor for real.
- Agregados: o que anda junto
  Em bancos de documentos, junte o que é lido e gravado de uma vez, como o pedido com seus itens. Não há limite certo em geral: depende do acesso. Se você sempre precisa de relatórios que cruzam tudo, o relacional costuma ganhar.
- IaaS, PaaS e SaaS
  Na infraestrutura como serviço, você cuida do sistema operacional para cima. Na plataforma, só da aplicação e dos dados. No software pronto, você apenas usa. Uma API de modelo é um serviço pronto: o dado enviado ainda é responsabilidade sua.
- Níveis de disponibilidade
  Várias máquinas na mesma zona já cobrem a queda de uma delas. Várias zonas cobrem a queda de um centro de dados. Várias regiões custam bem mais. Escolha pelo prejuízo de ficar fora do ar, e lembre que o provedor do modelo também cai.

## System design, passo a passo
- Comece pelos requisitos, não pelo desenho
  O erro mais comum é abrir com caixas e setas. Antes, separe duas listas. Os requisitos funcionais dizem o que o sistema faz, como pedir uma corrida. Os não funcionais dizem como ele se comporta, como responder rápido e não perder dados. O desenho vem depois, para atender às duas.
- O número por trás do rápido
  Quando alguém pedir baixa latência, pergunte quanto. Quatrocentos milissegundos e quatro segundos levam a sistemas diferentes. Pergunte também quantas pessoas usam, em que horário e o que acontece no pico. Se ninguém souber, proponha um número e marque como hipótese.
- Consistência ou disponibilidade?
  Quando a rede entre as partes falha, é preciso escolher: recusar o pedido ou responder com um dado que pode estar velho. É a ideia do teorema CAP. A escolha não vale para o sistema inteiro. Um feed pode mostrar dado de um minuto atrás. Um pagamento, não.
- A conta de guardanapo
  Imagine cem milhões de pessoas por dia, cada uma abrindo o feed dez vezes. É um bilhão de leituras por dia, perto de doze mil por segundo na média. No pico pode ser cinco vezes isso. Se uma em cada cem publica uma foto de dois megabytes, são dois terabytes por dia. A conta é grosseira e já muda o desenho.
- Entidades e API
  Os substantivos dos requisitos viram entidades: passageiro, motorista, corrida. Os verbos viram operações da API: estimar, pedir, aceitar. Se uma operação não corresponde a nenhum requisito, ela provavelmente sobra. Quem é o usuário vem do token, e não do corpo do pedido.
- O desenho simples primeiro
  Faça a versão que atende aos requisitos funcionais com o mínimo de peças. Só depois procure onde ela quebra com a carga que você calculou. Cada peça nova, como cache, fila ou réplica, precisa apontar para o problema que resolve.
- As perguntas difíceis
  Feche com o que pode derrubar o sistema. O que acontece se o banco parar? E se a mesma mensagem chegar duas vezes? Qual parte cresce primeiro? Um bom desenho não é o que tem mais caixas. É o que responde a essas perguntas.

## Estudo de caso: um app de corridas
- O que entra e o que fica fora
  Entra: estimar o preço, confirmar a corrida e o motorista aceitar ou recusar. Fica fora desta versão: avaliação, categorias de carro, mudança de rota e divisão do pagamento. Dizer o que fica fora é o que torna o exercício possível em uma hora.
- Dois passageiros, um motorista
  Um motorista nunca pode aceitar duas corridas ao mesmo tempo. Aqui a consistência vence, mesmo que alguém espere um pouco. Uma saída é gravar o aceite com condição: só muda para ocupado quem ainda está livre. Se dois tentam juntos, um ganha e o outro recebe recusa.
- Achar quem está perto
  Calcular a distância até todos os motoristas da cidade não funciona. Divida o mapa em células e guarde quem está em cada uma. A busca olha a célula do passageiro e as vizinhas. Bancos com índice geográfico e o Redis já oferecem esse recurso.
- A posição que chega atrasada
  O carro envia a posição a cada poucos segundos, e ela vale por pouco tempo. Se uma se perder, a próxima corrige. Por isso, aqui a disponibilidade vence. Guarde a última posição em memória e mande o histórico para outro lugar, sem pressa.
- O motorista recusou
  A busca por motorista é um processo com estados: procurando, oferecida, aceita, expirada. Se um recusa ou não responde, a oferta vai para o próximo. Passados dois minutos, o pedido é cancelado e o passageiro é avisado. Sem esse limite, a pessoa fica olhando a tela para sempre.

## Estudo de caso: um feed para milhões
- Duas cargas diferentes
  Em uma rede de fotos, lê-se muito mais do que se publica. Por isso, separe os caminhos. Publicar pode demorar um pouco e seguir em segundo plano. Abrir o feed precisa responder em menos de quatrocentos milissegundos. Cada caminho cresce no seu ritmo.
- Montar o feed na hora da leitura
  A pessoa abre o aplicativo, o sistema busca quem ela segue, pega as publicações e ordena. É simples e não repete dado. Mas quem segue mil perfis dispara muito trabalho a cada abertura. O nome é fan-out on read.
- Montar o feed na hora da publicação
  Alguém publica, e o sistema já coloca a publicação na lista de cada seguidor. A leitura fica rápida, porque o feed está pronto. O custo passa para a escrita. É o fan-out on write, e funciona bem para quem tem poucos seguidores.
- O problema da celebridade
  Uma pessoa com duzentos milhões de seguidores publica uma foto. Gravar duzentos milhões de listas não faz sentido. A solução é misturar: perfis comuns vão para a lista na publicação, e os gigantes são buscados na leitura. As duas partes se juntam na hora de mostrar.
- Guardar a publicação ou só o número dela?
  Com a publicação inteira em cada lista, a leitura é direta, mas uma edição obriga a mudar milhões de cópias. Guarde só os números na lista e cada publicação uma vez no cache. A leitura faz um passo a mais, e a edição muda um lugar só.
- O vídeo de um giga não passa pela sua API
  A API cria a publicação como pendente e devolve um endereço assinado, que vale por pouco tempo. O celular envia o arquivo em partes direto para o armazenamento. Quando termina, um aviso dispara a conversão, e o estado muda para publicado. A entrega sai de uma CDN, perto de quem assiste.
- Rolagem sem repetir
  Com página um, página dois, uma publicação nova empurra as outras, e você vê a mesma foto duas vezes. Use um cursor: me dê as vinte anteriores a esta. A lista pronta também tem limite. Guarde algumas centenas de itens e descarte o resto.

## Arquitetura hexagonal e Clean Architecture
- A regra no centro
  As duas ideias nascem da mesma dor: a regra de negócio presa ao framework e ao banco. A saída é pôr a regra no centro, sem conhecer nada do que está em volta. Trocar o banco ou a tela deixa de mexer no cálculo do pedido.
- Porta e adaptador
  A porta é um contrato escrito pela aplicação, como guardar produto. O adaptador é quem cumpre o contrato, com PostgreSQL ou com um arquivo. Do outro lado, a API, a linha de comando e a fila são adaptadores que chamam a mesma regra. Por isso o nome também é portas e adaptadores.
- A seta aponta para dentro
  Clean Architecture organiza o mesmo em círculos: entidades, casos de uso, adaptadores e, por fora, as tecnologias. A regra de ouro é a direção da dependência. O de fora conhece o de dentro, e nunca o contrário. Abra um arquivo do centro: se ele importa o framework, a regra foi quebrada.
- Um caso de uso, uma intenção
  Criar produto é um caso de uso. Mudar preço é outro. Cada um recebe dados simples, faz uma coisa e devolve dados simples. Não reaproveite um no outro só porque hoje se parecem: eles mudam por motivos diferentes.
- Por que isso ajuda a IA
  Com a regra isolada, o agente testa o centro em segundos, sem subir banco. E a fronteira vira verificação automática: um teste que falha quando o centro importa algo de fora. Sem essa barreira, a IA atravessa as camadas no caminho mais curto.
- Quando não vale
  Um cadastro simples com três telas não precisa de portas, adaptadores e conversões em cada camada. O custo é real: mais arquivos e mais tradução de dados. Use onde há regra de negócio que vai durar mais do que a tecnologia.

## Do monolito aos microsserviços
- Monolito não é xingamento
  Uma só aplicação, um só deploy, chamadas dentro da memória. É mais fácil de testar, de depurar e de manter consistente. O problema não é ser monolito. É ser uma bola de lama, em que tudo acessa tudo.
- O caminho do meio
  No monolito modular, cada módulo tem a sua regra, os seus dados e uma porta de entrada. Nenhum lê a tabela do outro. Você ganha fronteiras claras sem pagar o preço da rede. Se um dia um módulo precisar sair, ele já está pronto.
- Os motivos certos para separar
  Times que se atrapalham no mesmo deploy, uma parte que cresce muito mais do que o resto ou uma tecnologia que só um pedaço precisa. Separar porque é moderno troca um problema conhecido por vários novos: rede, versão, rastreio e dados espalhados.
- Coreografia ou orquestração
  Na coreografia, cada serviço reage aos avisos dos outros, sem chefe. É solto, e fica difícil enxergar o processo inteiro. Na orquestração, um serviço conduz os passos. É claro, e concentra responsabilidade. Muitos sistemas usam os dois: avisos entre áreas e condução dentro de um fluxo crítico.
- Saga: desfazer sem transação única
  Com um banco por serviço, não existe um desfazer geral. A saga quebra o processo em passos, e cada um tem a sua compensação. Se o estoque falha depois do pagamento, o passo de volta é o estorno. Compensar não é apagar: o cliente pode ver a cobrança e o estorno.
- Estrangular o legado
  Em vez de reescrever tudo, coloque uma entrada na frente do sistema antigo e desvie uma função por vez para o novo. O antigo encolhe até poder ser desligado. A cada passo, compare os resultados dos dois. É o padrão conhecido como strangler, e combina com agentes, que trabalham bem em fatias pequenas.

## Prática e revisão
- Exercício: desenhe um assistente com RAG
  Projete um assistente que responde sobre documentos internos. Desenhe ingestão e consulta, indique onde há cache, o que acontece se o provedor cair e como impedir que alguém receba trechos sem permissão. Estime o custo mensal.
- Exercício: meça o acoplamento
  Escolha três módulos de um projeto seu. Conte dependências de entrada e de saída, calcule a instabilidade e veja se os mais instáveis dependem dos mais estáveis, como deveria ser.
- Exercício: desenhe o app de corridas
  Em uma hora, percorra os passos: requisitos, conta, entidades, API, desenho simples e perguntas difíceis. Depois, peça à IA que faça o papel de quem entrevista e ataque o seu desenho. Corrija um ponto.
- Pergunta: qual a diferença entre MCP e A2A?
  MCP conecta um agente a ferramentas e dados. A2A conecta agentes entre si.
- Pergunta: um módulo tem três dependências de entrada e uma de saída. Qual a instabilidade?
  Um dividido por quatro, ou seja, zero vírgula vinte e cinco. É um módulo relativamente estável.
- Pergunta: por que não gravar na lista de todos os seguidores de uma celebridade?
  Porque uma única publicação geraria centenas de milhões de gravações, muitas para pessoas que nem vão abrir o aplicativo. Para esses perfis, compensa buscar na leitura e juntar com a lista pronta.
- Pergunta: aceitar uma corrida pede consistência ou disponibilidade?
  Consistência. Um motorista com duas corridas é pior do que um passageiro que espera alguns segundos. Já a posição do carro no mapa pede disponibilidade, porque um pequeno atraso não faz mal.
- Exercício: ache a seta errada
  Escolha um módulo com regra de negócio. Liste o que ele importa e marque o que é framework, banco ou rede. Peça à IA que proponha uma porta para o pior caso e escreva um teste que rode sem banco.
- Pergunta: em arquitetura hexagonal, quem define a porta?
  A aplicação, conforme a necessidade dela. O adaptador se ajusta. Se a porta copia os métodos de uma biblioteca, a dependência continua lá, só com outro nome.
- Pergunta: o pagamento passou e a reserva do estoque falhou. O que a saga faz?
  Executa a compensação do que já foi feito, ou seja, estorna o pagamento. Cada passo precisa nascer com o seu caminho de volta.
