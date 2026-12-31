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

## Prática e revisão
- Exercício: simule um incidente
  Em um ambiente de teste, publique uma versão com erro. Use a IA para montar a linha do tempo, propor a mitigação e rascunhar o postmortem. Depois marque cada afirmação do rascunho como comprovada ou suposta.
- Exercício: revise um pipeline
  Peça à IA um pipeline com build, testes e análise de segurança. Reduza as permissões ao mínimo, fixe as versões e meça a duração antes e depois de paralelizar.
- Pergunta: o SLO é de 99,9 por cento em trinta dias. Quanto tempo de falha é permitido?
  Cerca de quarenta e três minutos. Trinta dias têm quarenta e três mil e duzentos minutos, e o error budget é um milésimo disso.
- Pergunta: durante um incidente, o que vem primeiro, achar a causa ou mitigar?
  Mitigar. Primeiro se reduz o impacto para o usuário, preservando as evidências para investigar depois.
