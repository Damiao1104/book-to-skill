# 07 Desenvolvimento de aplicações com IA
> Aqui o curso vira projeto. Você prepara o ambiente, cria skills, planeja e constrói uma aplicação com backend e frontend, usando IA em cada etapa.

## Objetivos
- Conectar modelos de IA nas suas aplicações com controle total
- Criar fluxos reutilizáveis e organizados para trabalhar com IA
- Enriquecer as respostas da IA com dados do seu próprio sistema
- Automatizar extrações e análises em grandes volumes de texto
- Aumentar a precisão das respostas com menos risco de alucinação

## Fundamentos do Desenvolvimento com IA
- Ferramentas, IDEs e workflows de desenvolvimento com IA
  Há três formas principais: completar código no editor, conversar com um agente no editor e usar um agente no terminal ou na nuvem. Escolha pelo tamanho da tarefa e pelo quanto quer acompanhar.
- Pilares do desenvolvimento moderno com IA
  Contexto bem preparado, especificação clara, verificação automática e revisão humana. Se um deles falta, a velocidade dos outros só produz erro mais rápido.
- Introdução ao Spec Driven Development e paralelização
  Escreva a especificação antes do código e use-a como referência para o agente e para a revisão. Especificações independentes podem ser implementadas em paralelo.
- Documentação e artefatos que guiam a IA
  PRD, especificação, plano, ADRs e arquivo de contexto do projeto. Cada um responde a uma pergunta diferente. Evite repetir a mesma informação em dois deles.

## Preparando o Ambiente para a IA
- Arquivos de inicialização e contexto do agente
  Arquivos como AGENTS.md e CLAUDE.md são carregados no início da sessão. Coloque ali comandos, estrutura e convenções que não são óbvias no código.
- O que deve e o que não deve entrar no contexto
  Entra o que muda a decisão do agente. Fica fora o que ele descobre lendo o código, o que envelhece rápido e qualquer segredo. Cada linha é paga em todas as sessões.
- Testabilidade, convenções e políticas do projeto
  O agente precisa rodar os testes com um comando só, rápido e com mensagens claras. Políticas, como nunca alterar uma migração já aplicada, devem estar escritas e, se possível, automatizadas.
- Evolução e otimização de projetos existentes
  Comece documentando como rodar e testar. Depois cubra com testes a área que vai mudar. Só então traga o agente, com tarefas pequenas.

## Skills: Reutilizando Conhecimento com a IA
- Que problemas as Skills resolvem no dia a dia
  Evitam explicar o mesmo processo em toda sessão. Se você já colou as mesmas instruções três vezes, provavelmente tem uma skill.
- Mapeamento de Skills por linguagem, framework e ferramenta
  Liste as tarefas repetidas por tecnologia e veja onde a IA mais erra. Essas são as primeiras skills a criar. Não crie uma para o que o modelo já faz bem.
- Skills oficiais da Anthropic e estruturação (frontmatter)
  A Anthropic publica skills de exemplo que servem de modelo. O frontmatter é o cabeçalho com nome e descrição, sempre visível ao agente. Antes de instalar uma skill de terceiros, leia o conteúdo, porque ela pode executar código.
- Progressive disclosure e detalhes condicionais
  A informação é carregada em camadas: primeiro a descrição, depois o SKILL.md, e os arquivos de referência só se forem necessários. Assim é possível ter muitas skills sem lotar o contexto.
- Criação de Skills próprias e integração com servidores MCP
  O servidor MCP dá a capacidade, como consultar o banco. A skill ensina como usá-la bem no seu projeto. Teste a skill com pedidos em que ela deve ser ativada e com pedidos em que não deve.

## Iniciando Projetos do Zero com IA
- Abordagem para projetos novos (green field)
  Defina problema, escopo da primeira versão, stack e decisões principais antes do primeiro comando. O início é quando a IA mais precisa de direção, porque não há código para imitar.
- Indo além do "Hello World"
  Construa primeiro um fluxo fino que atravesse tudo: tela, API, banco, teste e deploy. Ele revela problemas de integração cedo e vira o padrão para o resto.
- Bootstrap de um projeto com apoio da IA
  Use os geradores oficiais do framework para a estrutura, e a IA para configurar linter, testes, containers e integração contínua. Confira se as versões são atuais.

## Testes Automatizados na Era da IA
- Definição e categorização de testes
  Unitários verificam uma parte isolada, os de integração verificam partes juntas e os de ponta a ponta verificam o fluxo do usuário. Combinem no time o significado de cada nome.
- Cobertura de código e o valor real de cada teste
  Cobertura mostra o que foi executado, e não o que foi verificado. A IA gera facilmente testes que aumentam o número e não protegem nada. Pergunte: que defeito este teste pegaria?
- Caminho feliz, caminho triste e edge cases
  O caminho feliz é o uso correto. O triste é a falha esperada, como senha errada. Edge cases são os limites. A IA tende a ficar no feliz, então peça os outros pelo nome.
- Diretrizes de teste com criação e auditoria assistidas por IA
  Escreva o que testar, o que simular e como nomear. Depois use a IA como auditora, para apontar testes redundantes, frágeis ou sem verificação.
- Testes de ponta a ponta (E2E) de navegação
  Simulam o usuário no navegador. São lentos e quebram mais, então reserve para os fluxos críticos, como entrar e pagar.
- TDD (Test Driven Development) com IA
  Escreva o teste, veja falhar, implemente e refatore. Com agentes funciona muito bem, porque o teste define o alvo. Aprove os testes antes e impeça que sejam alterados durante a implementação.

## Construindo o Backend de uma Aplicação Real
- Arquitetura do projeto e workflows com IA
  Defina módulos, camadas e contratos antes de gerar código. Uma estrutura previsível ajuda o agente a encontrar o lugar certo de cada coisa.
- Backend com Nest.js e ambiente com Docker
  O Nest.js organiza o código TypeScript em módulos, controllers e providers, com injeção de dependência. O Docker garante o mesmo ambiente para você, para o agente e para a integração contínua.
- Configuração de contexto e regras para a IA
  Registre comandos, estrutura de um módulo, validação de entrada e tratamento de erros. Aponte um módulo exemplar para ser imitado.
- Curadoria de Skills de boas práticas (Nest.js e TypeORM)
  Selecione poucas e confira se combinam com as suas versões. No TypeORM, uma regra importante é não usar a sincronização automática em produção, e sim migrações.
- Integração de servidores MCP (Context7 e PostgreSQL)
  O Context7 traz documentação atual de bibliotecas. O de PostgreSQL permite ver o esquema e consultar dados. Use um usuário somente de leitura e nunca o banco de produção.

## Workflow: Pesquisar, Planejar e Implementar
- Ciclo de pesquisa, planejamento e implementação com IA
  Primeiro o agente entende o código e registra o que achou. Depois propõe um plano. Só então implementa. Corrigir uma linha do plano é muito mais barato do que corrigir centenas de linhas de código.
- Geração e revisão de planos de implementação por fase
  Cada fase deve terminar com o sistema funcionando e com uma verificação definida. Na revisão, procure o que falta, e não só o que está escrito.
- Gestão da janela de contexto
  Comece uma sessão nova a cada fase, levando só o plano e o estado. Se a conversa se encheu de tentativas erradas, recomeçar costuma ser melhor do que insistir.
- Simplificação de código e commits assistidos por IA
  Depois que funciona, peça uma passada só para simplificar, porque a IA tende a criar abstrações demais. Faça commits pequenos, com mensagens que expliquem o motivo.

## Design System com IA e Figma
- Front-end na era da IA e ferramentas de design
  Gerar uma tela ficou rápido. Manter coerência entre cinquenta telas é o desafio. O design system é o que dá à IA um vocabulário comum.
- Integração com o Figma via MCP
  O servidor MCP do Figma entrega ao agente a estrutura do design, e não só uma imagem. Funciona melhor quando o arquivo usa componentes, auto layout e nomes claros.
- Sincronização de design tokens entre Figma e código
  Tokens são nomes para decisões, como cor primária e espaço médio. Defina qual lado é a fonte oficial e automatize a ida para o outro.
- Auditoria e aplicação automatizada de tokens
  Procure cores e medidas escritas direto no código e troque pelo token correspondente. Quando não houver um equivalente exato, a decisão é do design, e não do agente.
- Uso de shadcn e regras do design system
  O shadcn não é uma biblioteca instalada como pacote fechado: os componentes são copiados para o seu projeto, e você passa a ser dono deles. Isso facilita para a IA ler e adaptar. Peça que reutilize antes de criar.

## Construindo o Frontend da Aplicação
- Workflow expandido com subagentes
  Separe papéis, como pesquisar o código, implementar a tela e revisar acessibilidade. Cada subagente trabalha com contexto próprio e devolve um resumo.
- Documentação de API com OpenAPI
  O OpenAPI descreve a API em um formato que máquinas leem. Dele saem tipos, clientes e mocks. Backend e frontend podem avançar em paralelo sobre o mesmo contrato.
- Fundação de IA para projetos Next.js
  Registre a versão e o roteador usado, quando um componente roda no servidor ou no cliente e como buscar dados. O modelo costuma misturar padrões de versões diferentes.
- Estratégias de teste no front-end (E2E e mocks de API)
  Com mocks, você testa a interface rápido, incluindo erros difíceis de provocar. Mantenha alguns testes contra a API real, para descobrir quando o mock ficou desatualizado.
- Planejamento de telas e implementação por fase
  Liste telas, estados e dados. Para cada tela, preveja carregando, vazio, erro e sucesso. Implemente primeiro a estrutura, depois os dados e por fim o refinamento visual.

## Protótipo não é produto
- Descartável ou evolutivo?
  O protótipo descartável responde a uma pergunta e vai para o lixo. O evolutivo é refinado com o cliente até virar o sistema. Decida qual é antes de começar, porque com IA o descartável já nasce com cara de pronto.
- Codificar e consertar
  É o modelo mais antigo e mais informal: ir direto ao código e corrigir até funcionar. Serve para provas de conceito. Em sistema que vai durar, cada remendo deixa o próximo mais difícil, e a IA só faz isso acontecer mais depressa.
- Comece pelo maior risco
  O modelo espiral organiza o projeto em ciclos que atacam primeiro o que pode dar errado. Traga isso para a IA: antes das telas, prove a integração duvidosa, o desempenho ou a qualidade da resposta do modelo.
- Se o tempo acabar
  Ordene os requisitos para que, se o prazo estourar, o mais importante já esteja em uso. Entregue em estágios, cada um funcionando. Peça ao agente uma fatia completa por vez, e não todas as telas pela metade.

## Padrões e dados no código gerado
- Padrões como vocabulário
  Dizer ao agente use Strategy para as regras de cálculo vale por um parágrafo de explicação. O nome carrega a estrutura, o contexto e as consequências. Confira se ele aplicou o padrão, e não só o nome da classe.
- Strategy sem exagero
  O padrão separa cada regra de cálculo em sua própria classe, trocável. Compensa quando há várias regras e elas mudam. Com uma regra só, é complicação sem ganho. A IA gosta de acrescentar camadas, então peça a justificativa de cada uma.
- O esquema implícito
  Um banco sem esquema não elimina o esquema: ele passa a morar no código, em suposições sobre nomes e tipos. Com vários agentes escrevendo, essas suposições divergem. Defina o formato em um só lugar e valide na entrada.

## Instruções e skills a fundo
- Errado é pior do que ausente
  Se o arquivo de instruções cita uma pasta que mudou de nome, o agente confia nele e erra com convicção. Por isso, não liste nomes de arquivos e funções que ele acha sozinho. A exceção é o arquivo cheio de pegadinhas, que todo o time conhece. Esse merece uma linha.
- Boa intenção não é regra
  Siga as boas práticas e escreva código seguro não mudam nada, porque não dizem o que fazer. Troque por algo que se possa conferir: toda consulta ao banco usa parâmetros. Se não dá para dizer se foi cumprida, a frase só ocupa espaço.
- Regra escrita ou trava?
  Pedir no texto que o agente não force o envio ao ramo principal ajuda, mas não garante. Um hook roda antes do comando e o bloqueia. O mesmo vale para formatação. O que a máquina consegue impedir sai do arquivo, e sobra espaço para o que só o texto explica.
- O arroba carrega tudo
  Em algumas ferramentas, como o Claude Code, citar um arquivo com arroba dentro das instruções traz o conteúdo inteiro para o contexto, em toda sessão. Citar só o caminho deixa a leitura para quando o agente julgar preciso. O primeiro garante e custa. O segundo economiza e não garante.
- Emagrecer um arquivo que cresceu
  Peça à IA que aponte as contradições primeiro. Depois, separe o que vale sempre do que vale às vezes. O que vale às vezes vira outro arquivo ou uma skill. Frase vaga vira regra concreta ou sai. No fim, leia você mesmo, porque esse texto decide o comportamento do agente.
- A skill que escolhe o caminho
  Uma skill pode ser um roteador. Ela conta os componentes, decide se o projeto é novo, está crescendo ou já é maduro, e manda ler só o guia daquele caso. Deixe as condições claras, com número. Se o texto for longo, ponha um sumário no começo.
- A skill que confere o próprio trabalho
  Uma boa skill traz mais do que texto: modelos prontos para copiar, guias para consultar e um script que verifica o resultado. Se algo faltou, o script falha, e o agente corrige antes de dizer que terminou.
- Conhecimento amplo ou guia do projeto?
  Há skills amplas, com princípios que servem a qualquer projeto, e guias, que dizem exatamente como se faz aqui. Em um sistema legado, com metade do código no padrão antigo e metade no novo, o guia é o que impede a IA de misturar os dois.

## DDD no código: entidades, valores e agregados
- Entidade que se protege
  Entidade tem identidade e história: o pedido continua sendo ele mesmo quando o endereço muda. Ela deve recusar um estado inválido ao nascer e a cada mudança. Classe só com campos e permissões de leitura e escrita é anêmica: a regra escapa para outros lugares e se repete.
- Objeto de valor
  Endereço, dinheiro e CPF valem pelo conteúdo, e não por uma identidade. Dois endereços iguais são o mesmo valor. Ele não muda: você troca por outro. Um tipo Dinheiro, com moeda, evita somar reais com dólares. Um número solto não evita.
- Agregado: a fronteira da transação
  O agregado junta o que precisa estar certo ao mesmo tempo, como o pedido e seus itens. Só se mexe nele pela raiz, que confere as regras. Para outro agregado, guarde apenas o identificador. Agregado grande demais faz pessoas diferentes disputarem a mesma gravação.
- Repositório, fábrica e serviço
  O repositório guarda e devolve agregados inteiros, sem mostrar que existe um banco. A fábrica monta o que é complicado de criar. O serviço de domínio abriga a regra que não pertence a um só objeto, como transferir entre contas. Se tudo virou serviço, as entidades estão vazias.
- Evento de domínio
  Produto criado é um fato que interessa a outros. Em vez de o cadastro chamar o envio de e-mail, ele anuncia o fato, e quem quiser reage. Acrescentar uma reação não altera o cadastro. Só anuncie depois que a gravação der certo.
- Modelo do negócio não é tabela
  A entidade do negócio e o modelo do ORM parecem iguais no primeiro dia e se afastam com o tempo. Nas partes ricas em regra, mantenha os dois e converta entre eles. Em um cadastro simples, um só basta. Diga isso ao agente, que costuma usar o modelo do banco para tudo.
- Juntar os erros antes de responder
  Se cada regra lança um erro e para, o usuário corrige um campo por vez. No padrão Notification, a validação recolhe todos os problemas e devolve a lista de uma só vez. A tela mostra tudo junto.

## Estudo de caso: um codificador de vídeos
- O pedido
  Uma plataforma recebe um vídeo pesado e precisa entregá-lo em pedaços, pronto para tocar em qualquer conexão. Converter leva minutos e usa muito processador. Não dá para fazer isso enquanto o usuário espera a tela responder.
- O caminho do trabalho
  A aplicação guarda o arquivo no armazenamento e põe uma mensagem na fila. O codificador pega a mensagem, baixa o vídeo, divide em fragmentos, converte, envia o resultado e avisa que terminou. Cada passo grava a situação do trabalho.
- Vários de uma vez, com limite
  Enviar mil pedaços um a um é lento. Enviar todos juntos derruba a máquina. A solução é um número fixo de trabalhadores que pegam o próximo item da lista. Comece com poucos, meça e aumente até o ganho parar.
- Duas mãos no mesmo dado
  Com trabalhadores em paralelo, dois deles podem alterar a mesma informação ao mesmo tempo, e o resultado muda a cada execução. É a condição de corrida. O teste comum passa. Use as ferramentas da linguagem que procuram esse defeito e proteja o dado, ou não o compartilhe.
- Quando um vídeo nunca dá certo
  Um arquivo corrompido falha todas as vezes. Depois de algumas tentativas, a mensagem vai para uma fila separada, e alguém recebe o aviso. A fila principal continua andando. Apague também os arquivos temporários, inclusive quando der erro, ou o disco enche.
- O que pedir à IA em cada etapa
  Uma fatia por vez: primeiro um vídeo pequeno do começo ao fim, sem paralelismo. Depois a fila. Depois os trabalhadores. Por último, os erros. Pedir tudo de uma vez gera um código que parece pronto e falha no primeiro arquivo ruim.

## Prática e revisão
- Projeto: uma aplicação de ponta a ponta
  Construa um gerenciador simples de tarefas com Nest.js, PostgreSQL e Next.js. Siga o ciclo pesquisar, planejar e implementar, com OpenAPI como contrato e um teste de ponta a ponta para o fluxo principal. Depois acrescente uma função com IA que resume as tarefas da semana, citando de quais tarefas veio cada frase.
- Exercício: sua primeira skill
  Escolha uma instrução que você repete e transforme em um SKILL.md. Teste com três pedidos em que deve ser ativada e três em que não deve.
- Exercício: dieta do arquivo de instruções
  Pegue o arquivo de instruções de um projeto e classifique cada linha: vale sempre, vale às vezes, é vaga ou a máquina pode impedir. Mova, reescreva ou apague. Depois, repita uma tarefa e compare o resultado.
- Pergunta: o que significa progressive disclosure em uma skill?
  Carregar a informação em camadas, só quando necessária: descrição, depois instruções, depois referências.
- Pergunta: cem por cento de cobertura garante qualidade?
  Não. Garante que as linhas foram executadas, e não que o resultado foi verificado.
- Pergunta: uma regra crítica do Git deve ficar no arquivo de instruções ou em um hook?
  Nos dois, se possível, mas é o hook que garante. O texto orienta, e o agente pode não seguir. O hook roda sempre e bloqueia o comando antes do estrago.
- Exercício: tire a regra da tela
  Ache uma regra de negócio que está em um formulário ou em um controlador. Mova para uma entidade que recusa o estado inválido. Escreva um teste que tenta criar o objeto errado e confirme que ele não nasce.
- Pergunta: CPF deve ser entidade ou objeto de valor?
  Objeto de valor. Ele vale pelo conteúdo, não muda e se valida ao ser criado. Quem tem identidade e história é a pessoa.
- Pergunta: por que não converter o vídeo durante a chamada da API?
  Porque demora minutos, prende o servidor e se perde se a conexão cair. Com a fila, a API responde na hora e o trabalho pode ser refeito.
