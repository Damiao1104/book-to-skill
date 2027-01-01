# 10 DevOps e SRE com IA
> A IA já ajuda a entregar e a operar software. Em produção, porém, um erro tem consequência imediata. A linha desta disciplina é usar a IA para entender mais rápido, e só aumentar a autonomia conforme ela provar que merece.

## Objetivos
- Automatizar deploys, pipelines e releases com suporte de IA
- Integrar copilotos e agentes ao ciclo de confiabilidade
- Identificar e resolver falhas com apoio de diagnósticos inteligentes
- Aumentar a segurança com análise assistida de vulnerabilidades
- Gerar resumos, alertas e postmortems com base em dados reais

## Fundamentos de DevOps e SRE
- Princípios e práticas do DevOps moderno
  DevOps aproxima quem constrói de quem opera. Na prática: mudanças pequenas, integração contínua, infraestrutura como código e retorno rápido. Quatro medidas clássicas ajudam: frequência de deploy, tempo até produção, taxa de falha e tempo de recuperação.
- O papel do SRE e a cultura de confiabilidade
  SRE aplica engenharia de software à operação. Trabalha com SLI, a medida, e SLO, a meta. A folga entre a meta e cem por cento é o error budget. Enquanto há folga, o time pode arriscar mais. Quando acaba, a prioridade é estabilidade.
- Diferenças e complementaridades entre DevOps e SRE
  DevOps é uma cultura, com princípios. SRE é uma forma concreta de praticá-la, com papéis e métricas. Uma empresa pode ter as duas ideias sem ter dois times.
- Onde a GenAI atua em cada um dos papéis
  Em DevOps, ajuda a escrever pipelines, revisar infraestrutura e resumir releases. Em SRE, ajuda a investigar, correlacionar sinais e redigir. Em ambos, a decisão sobre produção continua com um responsável.

## Automação de pipelines e deploys com IA
- Geração assistida de pipelines e arquivos de configuração
  Descreva linguagem, etapas e ambiente e peça o arquivo. Depois confira versões, permissões e segredos. Um erro comum é o modelo dar ao pipeline mais permissão do que ele precisa.
- Otimização de etapas com base em histórico de builds e deploys
  Forneça a duração de cada etapa em várias execuções e pergunte onde está o maior ganho. Otimize a etapa mais lenta do caminho crítico, porque acelerar as outras não reduz o total.
- Sugestões automáticas de ajustes e paralelizações
  Cache de dependências, testes divididos e etapas independentes em paralelo são as sugestões frequentes. Meça depois. Testes que dependem de ordem costumam falhar ao serem paralelizados.
- Geração de changelogs e notas de release com copilotos
  A IA transforma commits e pull requests em texto para cada público. O resultado depende da qualidade desses registros. Confira se mudanças que quebram compatibilidade aparecem com destaque.

## Segurança em pipelines com IA
- Introdução ao conceito de DevSecOps
  É trazer a segurança para dentro do fluxo, desde o início, e não deixá-la para uma auditoria no fim. A verificação roda a cada mudança, e o time que escreve o código recebe o retorno.
- Geração assistida de regras de SAST (análise estática) e DAST (análise dinâmica)
  SAST examina o código sem executar. DAST testa a aplicação rodando. A IA ajuda a escrever regras para padrões do seu projeto. Valide cada regra com um exemplo vulnerável e um seguro.
- Automatização da detecção de vulnerabilidades via LLM
  O modelo percebe falhas de lógica que regras não pegam, como falta de verificação de dono. Também erra e varia. Use como complemento e exija a prova: o caminho da entrada até o dano.
- Validação de dependências e análise de pacotes com copilotos
  Um scanner diz quais versões têm falhas conhecidas. A IA ajuda a entender se a falha atinge o seu uso e como atualizar. Desconfie de pacotes sugeridos que você não conhece: verifique existência, dono e histórico.
- Geração automatizada de alertas de segurança em pipelines
  A IA pode agrupar achados repetidos, explicar o risco e indicar o responsável. Só bloqueie o pipeline no que é grave e confiável. Alerta demais ensina o time a ignorar todos.

## Monitoramento e observabilidade assistidos por IA
- Detecção de anomalias com explicação em linguagem natural
  Deixe a detecção para métodos estatísticos, que são baratos e constantes. Use o modelo de linguagem para explicar o desvio com os dados ao redor. Pedir ao modelo que leia toda a telemetria é caro e pouco confiável.
- Consultas conversacionais a métricas e logs
  A pergunta em português vira uma consulta à ferramenta. Mostre sempre a consulta gerada, para que alguém possa conferir. Limite período e volume, e dê acesso apenas de leitura.
- Insights e correlações automáticas com múltiplas fontes
  Juntar métricas, logs, rastros e deploys em uma linha do tempo costuma revelar o que mudou. Duas coisas que acontecem juntas são uma pista, e não uma causa.
- Geração automatizada de resumos e dashboards
  Peça o painel a partir de uma pergunta, como: os usuários estão conseguindo pagar? Comece pelos quatro sinais de ouro: latência, tráfego, erros e saturação. Painel sem pergunta vira decoração.

## Resposta a incidentes com suporte de IA
- Geração automática de resumos de incidentes
  Quem chega no meio precisa saber impacto, início, o que já foi tentado e quem está à frente. A IA mantém esse resumo atualizado a partir do canal. Separe fatos de hipóteses.
- Sugestões de mitigação com base em runbooks e histórico
  O sistema busca incidentes parecidos e o runbook certo, e propõe o próximo passo com a fonte. Primeiro reduza o impacto, por exemplo, voltando a versão. A causa pode esperar.
- Interações via ChatOps com copilotos operacionais
  ChatOps é operar a partir do canal de conversa, com tudo registrado. O copiloto consulta e propõe. Comandos que alteram produção devem exigir permissão e confirmação de uma pessoa identificada.
- Rascunhos automáticos de postmortem com base em dados reais
  A IA monta a linha do tempo com alertas, mensagens e deploys. A análise das causas é trabalho do time. Mantenha o texto sem culpados e termine com ações que tenham dono e prazo.

## Agentes operacionais e copilotos
- Diferença entre copilotos e agentes autônomos
  O copiloto sugere e a pessoa executa. O agente executa dentro de limites. A diferença prática é quem aperta o botão, e portanto quanto controle é preciso ter em volta.
- Exemplos de agentes atuando em diagnóstico e ações corretivas
  Diagnóstico: reunir evidências logo que o alerta toca. Correção: reiniciar uma instância, ampliar capacidade ou reverter um deploy. Prefira ações reversíveis, de alcance limitado e que possam ser repetidas sem dano.
- Estratégias de adoção gradual com supervisão humana
  Avance em degraus. Primeiro, só leitura. Depois, sugestões. Em seguida, execução com aprovação. Por fim, autonomia em ações de baixo risco. Cada degrau exige um histórico medido no anterior, e um botão de desligar.
- Casos práticos em ambientes com alta exigência de confiabilidade
  Em pagamentos ou saúde, o agente investiga e prepara, e a pessoa autoriza. Registre tudo para auditoria. E planeje para a própria IA estar fora do ar durante o incidente: o runbook manual precisa continuar funcionando.

## Da última milha à infraestrutura como código
- A última milha
  É o trecho entre o código pronto e o código em produção: integração, homologação, migração de dados, ensaio de deploy. Se a IA acelera só a escrita, a fila cresce aqui. Meça esse trecho antes de comemorar a velocidade.
- Provisionar, configurar e fazer deploy
  São três coisas diferentes. Provisionar é criar a máquina ou o serviço. Configurar é deixá-lo no estado desejado. Deploy é colocar nele uma versão da aplicação. Pergunte à IA sobre uma de cada vez.
- Infraestrutura como código com IA
  O servidor passa a ser descrito em arquivos versionados, revisados e testados, e pode ser recriado. A IA escreve bem esses arquivos. Antes de aplicar, leia o plano de mudanças e procure o que será destruído.
- Alertas que pedem ação
  Um bom alerta exige que alguém faça algo agora e diz por onde começar. O resto vai para um painel. Alerta que todos ignoram esconde o verdadeiro, e resumir com IA um excesso de alertas não corrige o excesso.

## DevSecOps além do scanner
- Por que comprar um scanner não basta
  O desenvolvedor é cobrado por velocidade, a operação por estabilidade e a segurança por reduzir risco. Com metas opostas, os alertas viram uma pilha que ninguém limpa. Antes da ferramenta, combine uma meta comum e um prazo de correção por gravidade.
- Poucos especialistas para muito código
  O levantamento BSIMM, em edições de anos atrás, encontrou por volta de um profissional de segurança para setenta e cinco desenvolvedores. Revisar tudo à mão não fecha a conta. A saída é automatizar o repetitivo e guardar as pessoas para as decisões de desenho.
- Segurança em todas as etapas
  Só empurrar testes para o início, o shift left, deixa a operação de fora. Shift everywhere cobre o ciclo inteiro: ameaças no planejamento, verificações na esteira e proteção em produção. O que a produção descobre volta para o próximo planejamento.
- Modelagem de ameaças em quatro perguntas
  O que estamos construindo? O que pode dar errado? O que vamos fazer a respeito? Fizemos um bom trabalho? Uma hora de conversa sobre o diagrama evita meses de retrabalho. A IA ajuda a listar ameaças, e o time decide quais importam.
- Campeões de segurança e ambiente sem medo
  Campeão é alguém do próprio time que recebe formação extra e faz a ponte com a segurança. Funciona se avisar de um risco não custar o emprego. Onde se procura culpado, o próximo problema fica escondido.
- Contenção não é correção
  Um firewall de aplicação ou uma regra na entrada do tráfego bloqueia um ataque em minutos, sem mexer no código. Use para ganhar tempo. A falha continua lá, então abra a tarefa de correção no mesmo dia, com dono e prazo.

## A esteira segura, barreira por barreira
- Primeira barreira: segredos
  Procure senhas e chaves antes de qualquer outra etapa e, melhor ainda, antes de o código sair da máquina. Achou uma que já foi enviada? Apagar a linha não resolve, porque ela fica no histórico. Revogue a chave e gere outra.
- Segunda e terceira: dependências e código
  A análise de composição, ou SCA, compara as bibliotecas de terceiros com bases de falhas conhecidas. O SAST lê o código da própria equipe. Os dois apontam suspeitas. Alguém ainda precisa entender a falha e corrigir a causa.
- Quarta: infraestrutura e imagem
  Código bom em nuvem mal configurada continua exposto. Verifique os arquivos de infraestrutura atrás de portas abertas e permissões exageradas. Depois examine a imagem pronta, que traz pacotes do sistema que você nem escolheu.
- Quinta: a aplicação viva
  A esteira sobe a aplicação em um ambiente temporário, o DAST ataca de fora e o ambiente é destruído. Um teste curto cabe a cada mudança. A varredura completa demora e costuma rodar à noite. Só ataque o que é seu ou o que você tem autorização para testar.
- O scanner também é um alvo
  Em março de 2026, invasores alteraram a ação do Trivy no GitHub, um scanner muito usado, para roubar segredos das esteiras. Fixe cada ação pelo código completo do commit, e não pela etiqueta, que pode ser trocada. Dê ao scanner o mínimo de permissões.
- Entrega contínua ou implantação contínua?
  Na entrega contínua, a versão fica pronta e uma pessoa aprova a ida para produção. Na implantação contínua, passou nos testes, vai ao ar. A segunda só é segura com bons testes, publicação gradual e volta rápida à versão anterior.

## Do muro à telemetria
- Dois times, duas metas
  O desenvolvimento era cobrado por mudar, e a operação, por não deixar cair. Com metas opostas, a entrega virava disputa. O código ia por cima do muro uma vez por mês, e a culpa voltava pelo mesmo caminho. O DevOps nasceu para juntar as metas.
- O mínimo do outro lado
  Ninguém precisa virar especialista em tudo. Quem desenvolve sabe ler um registro de produção, montar a imagem e entender a esteira. Quem opera sabe ler o código e o que mudou na versão. Esse mínimo já encurta qualquer incidente.
- A ferramenta não muda a cultura
  Comprar uma plataforma e manter dois times que não se falam só automatiza o muro. Comece por algo pequeno e comum: quem escreveu acompanha a entrega, e quem opera participa do planejamento. A ferramenta entra para apoiar o combinado.
- Monitorar e observar
  Monitorar responde a perguntas que você já conhecia: o disco encheu? Observar permite fazer perguntas novas: por que só os clientes daquela cidade estão lentos? O alarme diz que algo está errado. A observabilidade ajuda a descobrir o motivo.
- A telemetria nasce no código
  Se você só pensa em registros depois do incidente, o dado de que precisa não existe. Inclua métricas, registros e rastros na definição de pronto. Peça ao agente de código que instrumente cada funcionalidade nova, sem gravar senha nem dado pessoal.

## Kubernetes: as peças que importam
- O que ele promete
  Você declara o estado desejado: três cópias desta imagem no ar. O Kubernetes compara com a realidade e corrige sem parar. Uma cópia morreu? Ele cria outra. Não é um comando dado uma vez. É um acordo vigiado o tempo todo.
- Pod, Deployment e Service
  O pod é a menor unidade, com um ou mais containers, e é descartável. O Deployment cuida das cópias e troca a versão aos poucos. O Service dá um nome fixo a um grupo de pods que mudam o tempo todo. Quase ninguém cria pod solto em produção.
- Configuração fora da imagem
  O ConfigMap guarda o que não é secreto, e o Secret guarda o sensível. Cuidado: por padrão, o Secret só está codificado em base 64, que qualquer um desfaz. Limite quem pode ler, ligue a criptografia no armazenamento e não envie o arquivo para o Git.
- Dados que ficam
  Banco precisa de nome estável e disco próprio. O StatefulSet dá os dois, e o volume persistente sobrevive ao pod. Dá trabalho operar banco assim. Se existe um serviço gerenciado que atende, ele costuma custar menos do que as suas madrugadas.
- A porta para a internet
  O Ingress recebe o tráfego de fora e o leva ao serviço certo pelo endereço. Ele continua funcionando, mas a evolução foi para a Gateway API. Em projeto novo, avalie começar por ela. O cert-manager renova sozinho os certificados.
- Você precisa disso?
  Kubernetes cobra em aprendizado e operação. Para um sistema pequeno, um serviço de containers gerenciado ou o Compose em uma máquina podem bastar. Ele compensa com muitos serviços, equipes e variação de carga. Peça à IA a alternativa mais simples antes do manifesto.

## Sondas, recursos e escala automática
- Três perguntas de saúde
  A sonda de início pergunta: já terminou de subir? A de prontidão: pode receber clientes agora? A de vida: travou e precisa reiniciar? Sem a de prontidão, o usuário cai em uma cópia que ainda está carregando.
- A sonda que derruba tudo
  Não teste o banco na sonda de vida. Se o banco fica lento, todas as cópias falham juntas, todas reiniciam, e o que era lentidão vira queda. Reiniciar só ajuda quando o problema está no próprio processo. Evite também reiniciar na primeira falha.
- Pedido e limite
  O pedido é a reserva que o agendador usa para escolher a máquina. O limite é o teto. Passou do teto de memória, o container é encerrado. Passou do de processador, ele fica mais lento. Sem pedido, você lota a máquina sem perceber.
- Escalar pela medida certa
  O HPA cria e remove cópias conforme uma medida, em geral o uso do processador em relação ao pedido. Com pedido errado, a conta sai errada. Para quem consome fila, escale pelo tamanho da fila. Defina um máximo: sem ele, um ataque vira fatura.
- Teste antes do pico
  Gere carga em homologação e observe. Quanto tempo leva até a cópia nova atender? Se são dois minutos e o pico dura um, a escala automática não salva. Aí o caminho é manter folga, acelerar o início ou segurar os pedidos em uma fila.

## Terraform e Ansible na prática
- Cada um no seu trabalho
  O Terraform é forte em criar recursos: rede, máquina, banco. O Ansible é forte em configurar o que já existe: instalar pacote, copiar arquivo, reiniciar serviço. Os dois se sobrepõem um pouco. Com containers, sobra menos para configurar.
- Rodar duas vezes, mesmo resultado
  É a idempotência. Uma linha de script que acrescenta texto repete o texto a cada execução. Uma tarefa bem escrita descreve o estado final, e a segunda execução não muda nada. Teste assim: rode de novo e espere zero alterações.
- O arquivo de estado é delicado
  O Terraform guarda em um arquivo o que criou. Ele pode conter senhas em texto aberto. Não vai para o Git. Fica em um armazenamento remoto, com criptografia, histórico e trava, para duas pessoas não aplicarem ao mesmo tempo. Perder esse arquivo é perder o controle do que existe.
- Quando alguém mexe pela tela
  Uma mudança manual no painel da nuvem cria diferença entre o arquivo e a realidade. Rode o plano de tempos em tempos para descobrir. Depois escolha: trazer a mudança para o código ou desfazer. Agente que corrige sozinho sem perguntar pode apagar o remendo que segurava a produção.
- Módulos e o plano revisado
  Transforme em módulo o que se repete, como a rede padrão da empresa. A IA escreve bem esses arquivos, mas inventa opções e deixa porta aberta. A barreira é o plano: leia o que será criado, alterado e, principalmente, destruído. Só depois aplique.

## GitOps: o Git manda no ambiente
- Empurrar ou puxar
  No modelo comum, a esteira entra no cluster e aplica a mudança, e para isso guarda uma credencial poderosa. No GitOps, um agente dentro do cluster lê o repositório e traz a mudança. O Argo CD faz isso. A chave da produção não sai de lá.
- O ciclo completo
  O código muda, a esteira testa e cria a imagem com o código do commit na etiqueta. Depois, atualiza a etiqueta no repositório de configuração. O Argo CD percebe a diferença e sincroniza. Ninguém digita comando em produção.
- Voltar atrás é um commit
  Para desfazer, reverta o commit, e o ambiente volta ao estado anterior, com registro de quem e quando. Se você voltar só pela tela, a próxima sincronização pode trazer o problema de novo. Banco de dados não volta junto: migração precisa do próprio plano.
- Nunca a etiqueta latest
  Com ela, o arquivo não muda, e a ferramenta não enxerga novidade. Pior: duas máquinas podem rodar versões diferentes com o mesmo nome. Use uma etiqueta única por versão. Mais rígido ainda é fixar pelo código da imagem.
- Um lugar seguro para agentes
  No GitOps, o agente não precisa de acesso à produção. Ele abre um pull request com a mudança, as barreiras rodam e uma pessoa aprova. O histórico do Git vira a auditoria. É uma das formas mais simples de usar IA em operação sem perder o controle.

## Service mesh: a rede que se defende
- Regra de rede fora do código
  Com muitos serviços, cada um repete a mesma lógica de tentar de novo, medir e criptografar. Na malha, como o Istio, um proxy cuida disso ao lado de cada serviço ou em cada máquina. A aplicação não muda. Em troca, entram mais peças para operar.
- Canário: um pouco por vez
  Mande cinco por cento do tráfego para a versão nova e compare erros e demora com a antiga. Se estiver bem, aumente. Se piorar, volte a zero em segundos. Decida os números antes de começar. Para o mesmo usuário ver sempre a mesma versão, divida por um identificador dele.
- Circuit breaker
  Se um serviço falha várias vezes seguidas, insistir só piora a fila. O disjuntor abre e para de chamar por um tempo. Depois, testa com poucas chamadas e fecha se deu certo. Na malha, dá para tirar só a cópia doente e deixar as outras atendendo.
- Tentar de novo com juízo
  Se cinco serviços em sequência tentam três vezes cada, um pedido vira centenas. Ponha limite total de tempo, espere cada vez mais entre as tentativas e acrescente um pouco de acaso, para não voltarem todos juntos. Repita só o que pode ser repetido sem dano.
- Quebrar de propósito
  Peça à malha que atrase metade das chamadas ou devolva erro em algumas. Veja se a tela avisa, se o disjuntor abre, se o alerta toca. Comece em homologação, com hora para terminar e forma de parar. Falha ensaiada é mais barata do que surpresa.

## Métricas, registros e rastros na prática
- O caminho de um pedido
  O rastro mostra por onde um pedido passou e quanto demorou em cada trecho. Um identificador acompanha a chamada de serviço em serviço. Se um deles não repassa o identificador, o rastro se parte ali. Comece instrumentando a entrada e as chamadas ao banco.
- Um padrão para não ficar preso
  O OpenTelemetry define como gerar e enviar os três sinais. A aplicação fala com um coletor, e o coletor manda para a ferramenta que você escolher. Trocar de fornecedor passa a ser mudança de configuração, e não de código.
- Prometheus vai buscar
  Em vez de receber, o Prometheus visita cada aplicação de tempos em tempos e lê as métricas em uma página. Conte, meça e agrupe. Nunca use o identificador do usuário como rótulo: cada valor cria uma série nova, e milhões delas derrubam a ferramenta.
- Registro que dá para pesquisar
  Escreva registros com campos, e não frases soltas: horário, serviço, nível, identificador do rastro. Ferramentas como o Elastic reúnem e pesquisam. Defina por quanto tempo guardar, porque registro é das contas que mais crescem. Senha e dado pessoal ficam de fora.
- Ligar os três
  A métrica avisa que algo piorou. O rastro mostra em qual trecho. O registro conta o porquê. Com o mesmo identificador nos três, você vai de um ao outro em segundos. Um agente de investigação precisa dessa ligação tanto quanto uma pessoa.

## Prática e revisão
- Exercício: monte a sua esteira segura
  Em um repositório de estudo, coloque nesta ordem: segredos, dependências, análise do código e imagem. Plante uma chave falsa e uma biblioteca antiga com falha conhecida. Confirme que a esteira barra as duas, e só então corrija.
- Exercício: simule um incidente
  Em um ambiente de teste, publique uma versão com erro. Use a IA para montar a linha do tempo, propor a mitigação e rascunhar o postmortem. Depois marque cada afirmação do rascunho como comprovada ou suposta.
- Exercício: revise um pipeline
  Peça à IA um pipeline com build, testes e análise de segurança. Reduza as permissões ao mínimo, fixe as versões e meça a duração antes e depois de paralelizar.
- Pergunta: o SLO é de 99,9 por cento em trinta dias. Quanto tempo de falha é permitido?
  Cerca de quarenta e três minutos. Trinta dias têm quarenta e três mil e duzentos minutos, e o error budget é um milésimo disso.
- Pergunta: durante um incidente, o que vem primeiro, achar a causa ou mitigar?
  Mitigar. Primeiro se reduz o impacto para o usuário, preservando as evidências para investigar depois.
- Pergunta: o painel está todo verde, mas um grupo de clientes reclama. O que falta?
  Observabilidade. O painel só responde às perguntas previstas. Com registros e rastros ligados ao cliente, à região e à versão, dá para filtrar o grupo afetado e achar o que ele tem em comum.
- Exercício: derrube um pod de propósito
  Em um cluster local de estudo, suba três cópias de uma aplicação com as sondas configuradas. Apague uma cópia, quebre a sonda de prontidão de outra e veja para onde o tráfego vai. Peça à IA que preveja o resultado antes e compare.
- Exercício: canário com regra escrita
  Escolha um serviço e escreva o plano de um canário: percentuais, tempo em cada etapa, medidas observadas e o número que faz voltar atrás. Peça à IA que procure o que o plano não prevê.
- Pergunta: o banco ficou lento e todos os pods reiniciaram. O que estava errado?
  A sonda de vida dependia do banco. Ela deve olhar só o próprio processo. Dependência externa entra, com cuidado, na sonda de prontidão.
- Pergunta: por que o GitOps reduz o risco de dar trabalho de operação a um agente?
  Porque o agente só propõe um commit. Ele não tem a chave da produção, e a mudança passa por barreiras, aprovação e histórico.
