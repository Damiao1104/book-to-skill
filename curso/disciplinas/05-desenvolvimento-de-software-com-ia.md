# 05 Desenvolvimento de Software com IA
> Fazer a IA escrever código é fácil. Difícil é fazer com que ela escreva o que você precisa. Esta disciplina trata do ambiente, do contexto e do fluxo do dia a dia.

## Objetivos
- Estruturar um fluxo de desenvolvimento orientado por IA
- Reduzir erros com geração automatizada de testes e refatorações
- Usar IA para debugging, análise de logs e identificação de falhas
- Criar rules, contextos e memories que guiam a IA com precisão
- Integrar ferramentas como Cursor, Copilot e servidores MCP no seu dia a dia

## Preparar o ambiente e o contexto
- Fundamentos do desenvolvimento IA Driven
  O ciclo é especificar, planejar, gerar, verificar e corrigir. Você continua responsável pelo código entregue. A regra prática é não aceitar o que não consegue explicar.
- Comparativo entre ferramentas: Cursor, Windsurf e GitHub Copilot
  Cursor e Windsurf são editores construídos em torno da IA. O Copilot se integra a editores existentes e ao GitHub. Os recursos mudam rápido e se aproximam, então compare com uma tarefa do seu projeto, e não com uma tabela.
- Estruturação de documentação para Contexto
  Mantenha no repositório um arquivo de entrada curto, que diz como rodar e testar e aponta para os documentos detalhados. O agente lê o resto quando precisar.
- Geração de Rules e Memories
  Rules são instruções que você escreve e versiona. Memories são fatos que a ferramenta guarda entre sessões. Crie uma regra quando o mesmo erro acontecer pela segunda vez, e apague as que deixaram de valer.
- Servidores MCP para Desenvolvimento e Docker Catalog
  Servidores MCP dão ao agente acesso a banco, navegador ou documentação. O Docker oferece um catálogo de servidores empacotados em containers, o que ajuda no isolamento. Ative só os que usa, porque cada ferramenta ocupa contexto.
- Biblioteca de prompts para desenvolvimento
  Guarde no repositório os prompts que deram certo para tarefas repetidas, como criar um endpoint ou revisar uma migração. Todo o time passa a partir do mesmo ponto.

## Construir, testar e manter
- Novas Aplicações vs Aplicações Existentes
  No projeto novo, o risco é a IA escolher tudo por você, então defina arquitetura e padrões antes. No existente, o risco é ela ignorar o que já há, então peça que localize algo parecido e siga o mesmo padrão.
- Testes automatizados e detecção de Edge Cases
  A IA é boa em listar casos esquecidos: vazio, nulo, limite, concorrência, fuso horário. Defina o resultado esperado a partir do requisito. Se ela o deduzir do código, o teste só confirma o defeito.
- Boas práticas de Refactoring
  Refatorar é mudar a estrutura sem mudar o comportamento. Tenha testes antes, faça um tipo de mudança por commit e não misture com função nova.
- Processos de debugging otimizados
  Dê à IA o erro completo, os passos para reproduzir e o que já foi descartado. Peça hipóteses e como testar cada uma, antes de qualquer correção. Exija a causa, e não apenas o sintoma sumir.
- Análise automatizada de logs e debugging
  Filtre antes por período e por identificador da requisição, remova dados pessoais e só então envie. A IA ajuda a agrupar erros e a montar a linha do tempo. Correlação ainda precisa ser confirmada.
- Verificação de vulnerabilidades
  Combine analisadores estáticos e verificação de dependências com a revisão por IA, que entende melhor a lógica de autorização. Confira também se os pacotes sugeridos existem, porque nomes inventados podem ser registrados por atacantes.

## TDD como guia para a IA
- Vermelho, verde, refatorar
  Escreva um teste que falha, faça o código mais simples que o deixa passar e depois melhore a estrutura. Com IA, o teste que falha é a sua especificação: ele diz ao agente quando parar.
- Passos de bebê
  Quanto menor o passo, mais fácil achar o que quebrou. Peça um comportamento por vez, rode os testes e só então siga. Um pedido grande gera uma mudança que ninguém revisa direito. Em trecho fácil e conhecido, o passo pode crescer.
- O teste difícil é um aviso sobre o design
  Se o teste precisa de muitos objetos simulados, a classe depende de coisas demais. Se precisa de muitos cenários, ela faz coisas demais. Antes de pedir à IA um teste mais esperto, melhore o código.

## Segurança ao usar agentes de código
- Por que o agente de código é um alvo
  Ele lê arquivos, executa comandos e fala com servidores externos. Um arquivo de leitura, um comentário ou até uma imagem do repositório podem trazer instruções escondidas. Trate repositório desconhecido como entrada não confiável.
- Cansaço de aprovação
  Depois de dezenas de confirmações, a pessoa aprova sem ler. A saída não é desligar a confirmação, e sim liberar o que é seguro e repetido, para que a pergunta apareça só quando importa.
- Onde rodar sem confirmações
  Só em ambiente isolado e descartável, sem dados reais, sem credenciais e com rede limitada. Na sua máquina, mantenha as permissões por projeto, negue o que for perigoso e atualize a ferramenta.

## Containers: o fim do "na minha máquina funciona"
- Máquina virtual ou container?
  A máquina virtual carrega um sistema operacional inteiro. O container é um processo isolado que usa o núcleo do sistema hospedeiro, por isso é leve e liga rápido. Em troca, o isolamento é menor. Para código em que você não confia, a máquina virtual protege mais.
- Dockerfile, imagem e container
  O Dockerfile é a receita, guardada junto com o código. A imagem é o pacote pronto, que não muda. O container é a imagem rodando. Se a versão nova falha, você volta para a imagem anterior e compara as receitas para ver o que mudou.
- Portas e volumes
  A página não abre? O container tem rede própria, e a porta precisa ser mapeada para a sua máquina. Os dados sumiram? O que é gravado só dentro dele se perde quando ele é removido. Banco e arquivos ficam em um volume.
- Um arquivo para subir tudo
  O Docker Compose descreve aplicação, banco, portas e volumes em um só arquivo, e um comando sobe o conjunto. É ótimo para dar ao agente de código um ambiente que ele pode ligar, testar e apagar. O Kubernetes só entra quando a escala pede.
- A imagem que não liga no servidor
  Um notebook com processador ARM gera, por padrão, uma imagem para ARM. Muitos servidores são de outra arquitetura, e ela falha ao iniciar. Informe a plataforma de destino na construção, ou deixe a esteira construir a imagem.

## Prática e revisão
- Exercício: uma correção guiada
  Pegue um defeito real. Escreva o arquivo de contexto do projeto, peça hipóteses, crie um teste que falha, corrija e confirme que o teste passa. No fim, transforme o que você precisou repetir em uma regra.
- Pergunta: por que não pedir testes só com base no código?
  Porque o teste passa a descrever o que o código faz, inclusive os erros, e não o que ele deveria fazer.
- Pergunta: quando criar uma rule?
  Quando um erro se repete. Regras demais ocupam contexto e perdem força.
