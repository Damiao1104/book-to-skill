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
