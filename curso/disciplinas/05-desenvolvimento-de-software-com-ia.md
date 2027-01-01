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

## A IA como quem chegou hoje
- Todo chat novo é um primeiro dia
  Cada conversa começa sem memória do que vocês combinaram ontem. Pense em uma pessoa competente que acabou de ser contratada. Ela precisa saber o que é o produto, como rodar, quais são as regras e onde paramos. Isso fica em arquivos, e não na sua cabeça.
- Uma conversa por tarefa
  Conversas longas misturam assuntos, e a IA passa a usar uma decisão que já caiu. Terminou a tarefa? Registre o resultado e abra outra conversa. O que precisa sobreviver vai para um documento.
- O arquivo de onde paramos
  Mantenha um arquivo curto com o estado atual: o que está pronto, o que está no meio e o próximo passo. A IA atualiza ao terminar e lê ao começar. Ele é seu e muda toda hora, então costuma ficar fora do Git.
- A documentação da versão certa
  O modelo aprendeu com versões antigas da biblioteca e pode escrever uma função que não existe mais. Dê a ele a documentação da versão que você usa, em uma pasta do projeto ou por um servidor MCP de documentação. Muitos erros que parecem alucinação são só versão trocada.
- Revisão que vira regra
  Trate o código da IA como o de alguém em início de carreira: leia, comente e devolva. Se o mesmo comentário aparece duas vezes, escreva no guia de estilo. Na terceira, tente transformar em verificação automática.
- Diga o que não testar
  Sem orientação, a IA testa tudo: o formato da data, a validação que a biblioteca já faz, cada botão. São muitos testes e pouca proteção. Diga o que importa: entrada no sistema, permissão, dinheiro e regra de negócio. E diga o que dispensar.

## Containers além da sua máquina
- Uma placa de vídeo emprestada
  Rodar um modelo de IA local pede uma placa de vídeo que muita gente não tem. Serviços como o Docker Offload executam o container na nuvem e mantêm o endereço local, como se estivesse na sua máquina. A cobrança é por tempo ligado, e baixar o modelo também conta. Desligue ao terminar e confira o preço atual.
- Segredo em arquivo, não em variável
  Variável de ambiente aparece em registros de erro, em comandos de inspeção e em processos filhos. O Compose permite entregar o segredo como arquivo, só para o serviço que precisa dele. A aplicação lê o arquivo ao iniciar.
- Um arquivo por cima do outro
  Mantenha um Compose básico e outro menor só com as diferenças. Em um, o modelo roda local. No outro, vem de um provedor. Você troca de ambiente escolhendo os arquivos, sem copiar e sem editar o principal.

## Docker por dentro
- Um processo que se acha sozinho
  O container não é uma máquina pequena. É um processo do Linux com a visão limitada. Três recursos do sistema tornam isso possível: namespaces, cgroups e um sistema de arquivos em camadas.
- Namespace: o que ele enxerga
  O namespace dá ao processo a sua própria lista de processos, rede, usuários e pastas. Ele olha em volta e só vê os filhos dele. Se o processo principal termina, o container termina junto. É por isso que o hello world sobe, escreve na tela e some.
- Cgroup: o que ele pode gastar
  Sem limite, um vazamento de memória em um container prejudica a máquina inteira. Os cgroups definem o teto de memória e a parte do processador. Coloque limite sobretudo em containers criados por um agente, que pode repetir uma tarefa sem perceber.
- Camadas: só a diferença
  A imagem é uma pilha de camadas que não mudam. Duas imagens com a mesma base dividem o mesmo pedaço no disco. Ao rodar, o Docker põe uma camada de escrita por cima. Ela some quando o container é removido, e é por isso que o dado importante vai para um volume.
- Cliente, servidor e registro
  O comando docker é só um cliente. Ele fala com um serviço que fica em segundo plano e cuida de imagens, redes e volumes. As imagens vêm de um registro, como o Docker Hub. Quem controla esse serviço manda na máquina. Não o entregue a um agente sem pensar.
- No Windows, use o Linux de dentro
  O WSL 2 roda um núcleo Linux de verdade no Windows, e o Docker trabalha sobre ele. Uma regra muda tudo: guarde o projeto na pasta do Linux, e não no disco do Windows. Ler arquivos atravessando os dois é lento, e o agente de código lê milhares deles.

## Imagens menores e containers que conversam
- Construir em uma, rodar em outra
  Compilar exige ferramentas que a produção não precisa. Com o build em estágios, a primeira imagem compila e a segunda recebe só o resultado. Um programa em Go pode sair de centenas de megabytes para poucos. Menos peças também significa menos falhas para corrigir.
- A ordem das linhas vale minutos
  O Docker reaproveita cada camada até a primeira que mudou. Copie antes o arquivo de dependências, instale, e só depois copie o código. Assim, mudar uma linha do programa não instala tudo de novo. É o mesmo raciocínio do cache de prompt: o estável vem primeiro.
- ENTRYPOINT ou CMD?
  O ENTRYPOINT define o programa fixo do container. O CMD dá os argumentos padrão, fáceis de trocar na hora de rodar. Use os dois juntos quando a imagem funciona como uma ferramenta. Um script de entrada deve terminar entregando o lugar ao programa, para ele receber o aviso de desligar.
- Fale pelo nome
  Em uma rede criada por você, um container encontra o outro pelo nome do serviço. O endereço localhost, dentro dele, é ele mesmo. Esse é o erro clássico da aplicação que não acha o banco.
- Ligado não é pronto
  O Compose pode ligar o banco antes da aplicação, mas ligado não quer dizer pronto para receber conexão. Defina uma verificação de saúde no banco e faça a aplicação esperar por ela. E ensine a aplicação a tentar de novo, porque em produção o banco também reinicia.

## Git em equipe: ramos, commits e revisão
- Ramo curto ou Gitflow?
  O Gitflow usa ramos longos de desenvolvimento, versão e correção. Ajuda quem mantém várias versões ao mesmo tempo. Para um site com entrega contínua, costuma bastar um ramo principal e ramos que vivem um ou dois dias. Com agentes trabalhando em paralelo, ramo longo é conflito certo.
- Commits com padrão
  No Conventional Commits, a mensagem começa pelo tipo: feat para novidade, fix para correção, docs para documentação. Pessoas acham mais rápido o que procuram, e ferramentas montam sozinhas a lista de mudanças. É uma regra fácil de ensinar a um agente e de conferir em um hook.
- O que o número da versão promete
  No versionamento semântico, são três números. O primeiro sobe quando algo quebra para quem usa. O segundo, quando entra novidade compatível. O terceiro, quando há só correção. Abaixo da versão um, nada é garantido.
- Quem assinou este commit?
  O nome e o e-mail de um commit são texto livre: qualquer um escreve o que quiser. A assinatura com chave prova a origem, e a plataforma mostra um selo. Não prova que o código é bom. Decida também como identificar o que foi escrito por um agente.
- O ramo principal protegido
  Bloqueie o envio direto. Exija pull request, testes verdes e a aprovação de outra pessoa. Um arquivo de donos do código chama o time certo para cada pasta. Essas regras valem para pessoas e para agentes, sem exceção para a pressa.

## SOLID sem decoreba
- Uma razão para mudar
  A primeira letra, S, pede que cada classe responda a um só interessado. Se a regra do imposto e o formato do relatório estão no mesmo lugar, a mudança de um quebra o outro. Pergunte: quem pediria para alterar isto?
- Acrescentar sem remexer
  O O, de aberto e fechado, diz que uma novidade deve entrar como peça nova. Uma sequência de condições que cresce a cada forma de pagamento é o sinal de alerta. Com um só caso, deixe simples.
- Filho que não desmente o pai
  O L, de Liskov, diz que um tipo derivado precisa funcionar em qualquer lugar em que o original funciona. Se ele lança um erro dizendo que não sabe fazer aquilo, a herança está errada.
- Contrato do tamanho do uso
  O I, de interfaces, pede contratos pequenos. Ninguém deveria implementar dez métodos para usar dois. Vale também para as ferramentas de um agente: poucas e específicas funcionam melhor do que uma que faz tudo.
- Depender da ideia, não da peça
  O D, de inversão de dependência, diz que a regra conhece um contrato, e não o banco ou o serviço de e-mail. Nos testes, você troca a peça por uma falsa. É a base da arquitetura hexagonal.
- Como pedir isso à IA
  Pedir que o código siga SOLID costuma render camadas demais. Descreva o efeito: vou acrescentar formas de pagamento todo mês, e quero que cada uma entre sem alterar as outras. Depois, peça que ela aponte a abstração que pode ser removida.

## Prática e revisão
- Exercício: uma correção guiada
  Pegue um defeito real. Escreva o arquivo de contexto do projeto, peça hipóteses, crie um teste que falha, corrija e confirme que o teste passa. No fim, transforme o que você precisou repetir em uma regra.
- Exercício: o primeiro dia
  Abra uma conversa nova e peça que a IA rode o projeto e os testes usando só os arquivos do repositório. Anote cada pergunta que ela fizer ou erro que cometer. Cada um é uma linha que falta na sua documentação.
- Pergunta: por que não pedir testes só com base no código?
  Porque o teste passa a descrever o que o código faz, inclusive os erros, e não o que ele deveria fazer.
- Pergunta: quando criar uma rule?
  Quando um erro se repete. Regras demais ocupam contexto e perdem força.
- Pergunta: por que o arquivo de estado costuma ficar fora do Git?
  Porque ele descreve o trabalho de uma pessoa naquele momento e muda o tempo todo. O que vale para o time inteiro, como uma decisão de arquitetura, vai para o repositório.
- Exercício: emagreça uma imagem
  Meça o tamanho da imagem de um projeto seu e o tempo de construção depois de mudar uma linha. Passe para build em estágios, reordene as cópias e meça de novo. Anote qual mudança rendeu mais.
- Exercício: proteja o ramo principal
  Em um repositório de estudo, bloqueie o envio direto, exija um teste e uma aprovação. Depois tente furar a regra, com a sua conta e com um agente. Se passou, a regra não estava ligada para todos.
- Pergunta: por que o container do hello world não aparece na lista dos ativos?
  Porque o processo principal escreveu a mensagem e terminou, e o container termina com ele. Ele ainda aparece quando você lista também os parados.
- Pergunta: a aplicação no container procura o banco em localhost e falha. Por quê?
  Porque, dentro do container, localhost é o próprio container. Use o nome do serviço do banco, com os dois na mesma rede.
