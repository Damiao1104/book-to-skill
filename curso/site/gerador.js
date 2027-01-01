/* Gerador de prompts, com exemplos e criterios de cada disciplina. Pede ao Claude, com a conta de quem usa a pagina,
   que escreva um prompt pronto. Sem o Claude, monta um rascunho pelo metodo IDEAL. */
const gerador=(()=>{
const $=i=>document.getElementById(i), esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const CHAVE='engia-prompts', MARCA='===NOTAS===';
const DESTINOS={
  codigo:['Agente de código (Claude Code, Codex, Cursor)','um agente de código que lê o repositório, edita arquivos e roda comandos. Peça que ele leia o projeto antes, apresente um plano, trabalhe em etapas pequenas, rode os testes e mostre a saída como prova. Diga o que exige aprovação humana.'],
  chat:['Chat (Claude, ChatGPT, Gemini)','um chat em que a pessoa conversa e pode responder perguntas. O prompt pode pedir que a IA faça até três perguntas antes de começar.'],
  auto:['Automação (n8n, API)','uma automação em que ninguém lê antes do próximo passo. Exija formato de saída fixo, diga o que devolver quando faltar um dado e separe instruções de dados. A IA não pode fazer perguntas.']};
/* por disciplina: o que o prompt precisa cobrar, e exemplos [nome, destino, pedido, detalhes] */
const TEMAS={
1:['Fundamentos de IA generativa. Peça que a IA separe fato de suposição, diga o que não sabe e indique como conferir cada afirmação.',[
  ['Explicar um conceito','chat','Explicar o que são tokens, embeddings e janela de contexto para quem está começando.','Um exemplo do dia a dia para cada conceito e três perguntas no fim para eu testar se entendi.'],
  ['Escolher um modelo','chat','Comparar opções de modelo de IA para uma tarefa minha e recomendar uma.','Critérios: qualidade em português, custo, velocidade e privacidade dos dados.'],
  ['Conferir um texto da IA','chat','Revisar um texto escrito por IA e apontar afirmações que podem ser inventadas.','Quero uma tabela: afirmação, risco e como conferir.'],
  ['Plano de estudo','chat','Montar um plano de estudo de quatro semanas sobre IA generativa.','Tenho uma hora por dia. Quero um exercício prático por semana.']]],
2:['Prompt engineering. Cuide de clareza, exemplos coerentes com as regras, saída permitida para dado ausente e critério de sucesso.',[
  ['Esteira DevSecOps','codigo','Montar uma esteira de DevSecOps para o desenvolvimento do meu software, do commit até a produção.','GitHub Actions, aplicação web com API em Docker, time pequeno. Verificações de segredo, dependência, código e imagem.'],
  ['Melhorar um prompt','chat','Revisar um prompt que eu já uso, apontar contradições e lacunas e devolver uma versão melhor.','Vou colar o prompt e um exemplo de resposta que veio ruim.'],
  ['Classificar e-mails','auto','Classificar e-mails de clientes por assunto e urgência e devolver só JSON.','Categorias: acesso, cobrança, defeito, outros. Urgência de 1 a 3.'],
  ['Testar um prompt','chat','Criar casos de teste para avaliar um prompt, incluindo casos difíceis.','Dez casos, com a resposta esperada e o critério para dizer se passou.'],
  ['Mesa de especialistas','chat','Montar uma mesa-redonda de especialistas para decidir uma questão do meu projeto.','Três especialistas que discordem entre si. Etapas: perguntas, duas propostas de cada um, crítica cruzada, consenso e o que ficou sem acordo.']]],
3:['Arquitetura de software com IA. Peça alternativas com prós e contras, custo, falhas possíveis, segurança e o motivo da escolha.',[
  ['Desenhar um RAG','chat','Desenhar a arquitetura de um assistente que responde com base nos documentos da empresa.','Documentos em PDF que mudam toda semana. A resposta precisa citar a fonte e respeitar a permissão de cada usuário.'],
  ['Avaliar arquitetura','codigo','Avaliar a arquitetura deste repositório e apontar acoplamento e pontos únicos de falha.','Quero os cinco problemas mais importantes, com o arquivo onde aparecem. Sem alterar nada.'],
  ['Cortar custo de IA','chat','Reduzir o custo de uso de modelos de IA em uma aplicação sem perder qualidade.','Considerar cache, modelo menor para tarefa simples e limite por usuário.'],
  ['Escolher o banco','chat','Comparar opções de banco de dados para o meu sistema e recomendar uma.','Critérios: volume, tipo de consulta, custo, equipe e facilidade de voltar atrás.'],
  ['System design','chat','Conduzir comigo o system design de um aplicativo, como em uma entrevista técnica.','Uma etapa por vez: requisitos, conta de capacidade, entidades, API, desenho simples e perguntas difíceis. Criticar antes de seguir.'],
  ['Hexagonal','codigo','Separar a regra de negócio do framework e do banco em um módulo deste projeto.','Começar por um caso de uso. Portas definidas pela necessidade da aplicação, testes sem banco e uma verificação que falhe se o centro importar algo de fora.']]],
4:['Documentos de design. Peça requisito com número, o que fica fora do escopo, alternativas descartadas, ameaças, plano para voltar atrás e métrica de sucesso.',[
  ['Documento de design','chat','Escrever o documento de design de uma funcionalidade nova, com requisitos, riscos e plano para voltar atrás.',''],
  ['PRD','chat','Escrever o PRD de um produto a partir das minhas anotações.','Separar problema, usuários, requisitos por prioridade, o que fica fora e como medir o sucesso.'],
  ['ADR','codigo','Registrar uma decisão de arquitetura já tomada neste repositório em um ADR.','Contexto, decisão, alternativas descartadas e consequências. Uma página.'],
  ['Diagrama C4','codigo','Gerar diagramas C4 de contexto e de contêineres deste sistema em Mermaid.','Usar só o que existir no código e marcar as fronteiras de confiança.'],
  ['Entrevista de PRD','chat','Me entrevistar para escrever o PRD de uma funcionalidade.','Uma pergunta por vez. Se eu não souber, oferecer duas ou três opções. Resumir cada assunto, marcar hipóteses e procurar contradições no fim.'],
  ['Documentar legado','codigo','Documentar este sistema legado em vistas separadas: produto, tecnologias, regras de negócio e pontos frágeis.','Começar pelos módulos que mais mudam. O que não der para saber pelo código vira pergunta, e não suposição.'],
  ['Event storming','chat','Conduzir comigo um event storming de um processo do meu negócio.','Uma etapa por vez: eventos no passado, ordem, comandos, políticas, pontos quentes e fronteiras. Não resolver as dúvidas por mim.']]],
5:['Desenvolvimento de software com IA. Peça leitura do projeto antes de editar, mudança pequena, teste escrito primeiro e saída dos testes como prova.',[
  ['Revisão de código','codigo','Revisar o código de um pull request procurando defeitos, falhas de segurança e testes que faltam.',''],
  ['Corrigir um defeito','codigo','Encontrar a causa de um defeito e corrigir com a menor mudança possível.','Primeiro escrever um teste que reproduza o defeito.'],
  ['TDD','codigo','Implementar uma funcionalidade com TDD, um teste por vez.','Mostrar o teste falhando antes de escrever o código.'],
  ['Dockerizar','codigo','Criar o Dockerfile e o Compose desta aplicação para desenvolvimento e produção.','Imagem pequena, usuário sem privilégio de administrador e nenhum segredo na imagem.'],
  ['Registrar o estado','codigo','Escrever o arquivo de estado do meu trabalho, para continuar em outra conversa.','O que está pronto, o que está no meio, decisões tomadas e o próximo passo. No máximo uma página.'],
  ['Commits e versão','codigo','Padronizar os commits deste repositório e gerar a versão e a lista de mudanças.','Conventional Commits, versionamento semântico, verificação em hook e ramo principal protegido. Mostrar o que muda antes de aplicar.']]],
6:['Desenvolvimento em modo agente. Peça especificação antes do código, tarefas pequenas com dono e critério de aceite, verificação automática e limites claros de autonomia.',[
  ['Especificação (SDD)','codigo','Escrever a especificação de uma funcionalidade antes de implementar, para outro agente executar.','Requisitos, critérios de aceite, tarefas pequenas e o que não fazer.'],
  ['Arquivo de instruções','codigo','Criar o arquivo AGENTS.md deste repositório.','Curto: comandos para rodar e testar, convenções e o que nunca fazer.'],
  ['Dividir entre agentes','codigo','Dividir uma entrega grande entre agentes que trabalham em paralelo sem mexer nos mesmos arquivos.','Quero dependências, ordem de junção e como conferir cada parte.'],
  ['Criar uma skill','codigo','Transformar um procedimento que repito em uma skill reutilizável.','Dizer quando usar, os passos e como conferir o resultado.'],
  ['PRP','codigo','Escrever o PRP de uma tarefa: objetivo, contexto do código com o motivo, armadilhas e validação em degraus.','Comando exato para cada verificação. Terminar com uma nota de confiança de um a dez e o que falta para ela subir.']]],
7:['Desenvolvimento de aplicações com IA. Peça pesquisa, plano e implementação em etapas, validação no servidor, estados de erro e de carregamento e acessibilidade.',[
  ['App do zero','codigo','Criar uma aplicação web simples do zero, começando por um plano.','Cadastro, login e uma tela de lista. Entregar uma fatia que funcione por vez.'],
  ['Criar uma API','codigo','Criar os endpoints de um cadastro com validação, permissões e testes.','Cada usuário só pode ver e alterar o que é dele.'],
  ['Tela a partir do design','codigo','Construir uma tela a partir de uma imagem do design, usando os componentes que já existem.','Incluir os estados vazio, carregando e erro, e a versão para celular.'],
  ['Protótipo para produto','codigo','Avaliar o que falta para um protótipo virar produto e montar um plano por prioridade.','Olhar segurança, dados, erros, testes e observabilidade.'],
  ['Emagrecer instruções','codigo','Reduzir o arquivo de instruções do agente deste projeto, como CLAUDE.md ou AGENTS.md.','Apontar contradições, separar o que vale sempre do que vale às vezes e trocar frase vaga por regra que dê para conferir.'],
  ['Modelar o domínio','codigo','Modelar uma parte do meu sistema com entidades, objetos de valor e agregados.','Dizer por que cada agregado tem esse tamanho. Entidades que recusam estado inválido. Apontar onde um cadastro simples já bastaria.']]],
8:['Desenvolvimento de agentes. Cobre ferramentas com quando usar, confirmação antes de alterar dados, identidade vinda do sistema, limite de passos e casos de abuso.',[
  ['Prompt de um agente','auto','Escrever as instruções de um agente que atende clientes e consulta pedidos.','Ferramentas: consultar pedido e abrir chamado. Abrir chamado exige confirmação do cliente.'],
  ['Projetar um agente','chat','Projetar um agente: objetivo, ferramentas, memória, limites e o que exige aprovação humana.','Começar pela pergunta: isso precisa mesmo de um agente?'],
  ['Descrever ferramentas','codigo','Escrever a descrição e o esquema das ferramentas de um agente a partir do código.','Dizer quando usar, quando não usar e o que cada erro significa.'],
  ['Testar um agente','chat','Criar casos de teste para um agente, incluindo tentativas de abuso.','Conferir as ações executadas, e não só o texto da resposta.'],
  ['Perguntas a um PDF','codigo','Criar um programa de terminal que responde perguntas sobre um PDF.','Python, LangChain e PostgreSQL com pgvector em Docker Compose. Responder só com o que está no documento e dizer quando não houver informação.']]],
9:['Protocolos de comunicação: MCP, A2A e APIs. Cobre contrato claro, autenticação, menor permissão, tratamento de erro e desconfiança do conteúdo recebido.',[
  ['Servidor MCP','codigo','Criar um servidor MCP que dê a um agente acesso de leitura a um sistema interno.','Poucas ferramentas, bem descritas, com permissão mínima e registro de uso.'],
  ['MCP ou API?','chat','Ajudar a decidir entre MCP, A2A e uma API comum para integrar dois sistemas.','Quero a recomendação, o motivo e quando eu deveria mudar de ideia.'],
  ['Contrato de API','codigo','Escrever o contrato OpenAPI de uma API antes de implementar.','Incluir erros, paginação, limites de uso e exemplos.'],
  ['Revisar segurança','codigo','Revisar a segurança de uma API procurando falhas de autorização.','Principal dúvida: um usuário consegue ver dados de outro?'],
  ['Fila, tópico ou API?','chat','Escolher como as partes do meu sistema devem conversar entre si.','Para cada conversa: síncrona ou assíncrona, tecnologia, o que acontece se o outro lado cair e como tratar mensagem repetida.'],
  ['Revisar login OAuth','codigo','Revisar o login e a validação de tokens desta aplicação.','Conferir código com PKCE, assinatura, emissor, destinatário, validade e onde os tokens ficam guardados. Apontar o arquivo de cada problema.']]],
10:['DevOps, SRE e DevSecOps. Cobre menor permissão, aprovação humana antes da produção, como voltar atrás, tempo máximo e prova de que cada bloqueio funciona.',[
  ['Esteira DevSecOps','codigo','Montar uma esteira de DevSecOps para o desenvolvimento do meu software, do commit até a produção.','GitHub Actions, aplicação web com API em Docker, time pequeno. Verificações de segredo, dependência, código e imagem.'],
  ['Investigar incidente','chat','Ajudar a investigar um incidente em produção a partir de registros e métricas.','Levantar hipóteses com evidência. Não executar nenhuma ação sem a minha aprovação.'],
  ['Infraestrutura como código','codigo','Escrever a infraestrutura de uma aplicação como código, com homologação e produção separadas.','Mostrar o plano de mudanças antes de aplicar. Quero estimativa de custo.'],
  ['Metas e alertas','chat','Definir SLOs e alertas para um serviço, sem encher o time de avisos.','Todo alerta precisa de uma ação clara para quem recebe.'],
  ['Instrumentar o código','codigo','Incluir métricas, registros e rastros em uma funcionalidade.','Partir das perguntas que eu faria em um incidente. Não gravar senha nem dado pessoal.'],
  ['Kubernetes','codigo','Escrever os manifestos para rodar esta aplicação no Kubernetes.','Sondas separadas, sem banco na sonda de vida. Pedido e limite de recursos, máximo na escala, etiqueta única da imagem e nenhum segredo no arquivo. Dizer antes se uma opção mais simples bastaria.'],
  ['Plano de canário','chat','Montar o plano de um lançamento canário para um serviço.','Percentuais, tempo em cada etapa, medidas comparadas e o número que faz voltar atrás sem discussão.']]],
11:['Marketing pessoal, equipe e empreendedorismo. Use só fatos reais da pessoa, sem inflar resultados, com números que ela possa comprovar e linguagem natural.',[
  ['Perfil no LinkedIn','chat','Reescrever o resumo do meu perfil profissional para a área de software com IA.','Usar só o que eu informar. Tom direto, sem clichês.'],
  ['Estudo de caso','chat','Transformar um projeto meu em um estudo de caso para o portfólio.','Problema, decisões, resultado e o que eu faria diferente.'],
  ['Treinar entrevista','chat','Simular uma entrevista técnica, uma pergunta por vez, e comentar cada resposta.','Vaga de engenharia de software com IA.'],
  ['Validar uma ideia','chat','Planejar um teste rápido e barato para validar uma ideia de produto.','Definir antes o resultado que me faria desistir.'],
  ['Treinar system design','chat','Fazer o papel de quem entrevista em uma prova de system design.','Um problema por vez. Responder às minhas perguntas, questionar as minhas escolhas e avaliar no fim.']]]};
Object.assign(TEMAS,{dev:TEMAS[2],ops:TEMAS[10],
planejar:['Planejamento de software seguro: requisitos, riscos, ameaças e decisões. Peça requisito com número, o que fica fora do escopo, ameaças com a resposta para cada uma, plano para voltar atrás e critério de aceite que dê para testar.',[
  ['Planejar do zero','chat','Me ajudar a planejar um software do zero, dos requisitos à análise de riscos.','Fazer perguntas antes de escrever. No fim, quero requisitos por prioridade, riscos e os primeiros passos.'],
  ['Análise de ameaças','chat','Fazer a análise de ameaças de uma funcionalidade nova.','Usar as quatro perguntas: o que construímos, o que pode dar errado, o que faremos e se foi suficiente.'],
  ['PRD','chat','Escrever o PRD de um produto a partir das minhas anotações.','Separar problema, usuários, requisitos por prioridade, o que fica fora e como medir o sucesso.'],
  ['Dividir em tarefas','codigo','Transformar uma especificação em tarefas pequenas, com ordem e critério de aceite.','Cada tarefa precisa caber em um pull request.']]],
codigo:['Desenvolvimento seguro. Peça leitura do projeto antes de editar, mudança pequena, validação de entrada, conferência de permissão no servidor, nenhum segredo no código e testes como prova.',[
  ['Implementar','codigo','Implementar uma funcionalidade a partir da especificação, em etapas pequenas.','Apresentar o plano antes. Um teste por critério de aceite.'],
  ['Revisão segura','codigo','Revisar um pull request procurando falhas de segurança.','Permissão entre usuários, validação de entrada, segredos e dados pessoais em registros.'],
  ['Refatorar','codigo','Refatorar um módulo sem mudar o comportamento.','Garantir testes antes de mexer. Uma mudança por commit.'],
  ['Tratar achados do SAST','codigo','Analisar os achados da análise estática e separar falha real de alarme falso.','Tabela com achado, é real ou não, motivo e correção.']]],
build:['Build automatizado e seguro. Cobre versões fixadas, análise de dependências, imagem pequena construída uma única vez, SBOM e regra clara do que bloqueia.',[
  TEMAS[2][1][0],
  ['Esteira de build','codigo','Criar a esteira que compila, testa e gera a imagem a cada pull request.','Até 10 minutos. Usar cache. Nenhum segredo nos registros.'],
  ['Analisar dependências','codigo','Analisar as dependências do projeto e montar um plano de atualização.','Separar o que tem falha conhecida, o que está abandonado e o que pode ser removido.'],
  ['Melhorar o Dockerfile','codigo','Melhorar o Dockerfile para ficar menor, mais rápido e mais seguro.','Mostrar o tamanho antes e depois. Usuário sem privilégio de administrador.']]],
testes:['Testes e verificação de segurança. Cobre caminho triste, casos de borda, permissão entre usuários, resultado esperado explícito e proibição de desligar teste para passar.',[
  ['Plano de testes','chat','Montar o plano de testes de uma funcionalidade a partir dos critérios de aceite.','Caminho feliz, caminho triste, casos de borda e permissões.'],
  ['Escrever testes','codigo','Escrever os testes que faltam em um módulo, a partir da regra de negócio e não do código.','Cada teste deve falhar se a regra for quebrada.'],
  ['Configurar o DAST','codigo','Configurar o teste dinâmico de segurança com OWASP ZAP em homologação.','Rodar só contra o meu ambiente de homologação. Nunca em produção.'],
  ['Testar permissões','codigo','Criar testes que provem que um usuário não acessa dados de outro.','Cobrir leitura, alteração e exclusão em todos os endpoints.']]],
deploy:['Deploy seguro em nuvem. Cobre mesma imagem em todos os ambientes, menor permissão, aprovação humana, liberação gradual, verificação de saúde e volta à versão anterior já ensaiada.',[
  ['Esteira de deploy','codigo','Criar a etapa de deploy com homologação, aprovação e produção.','A mesma imagem nos dois ambientes. Voltar sozinho se a saúde falhar.'],
  ['Terraform','codigo','Escrever a infraestrutura da minha aplicação em Terraform.','Mostrar o plano antes de aplicar. Estado remoto protegido e nenhum segredo no código.'],
  ['Kubernetes','codigo','Escrever e revisar os manifestos de Kubernetes da aplicação.','Limites de recurso, verificação de saúde e contêiner sem privilégio de administrador.'],
  ['Plano de volta','chat','Escrever o plano para voltar atrás em um deploy, incluindo o banco de dados.','Passos, quem decide, quanto tempo leva e como ensaiar.']]],
operar:['Operação e monitoramento. Cobre SLO, alertas que pedem ação, evidência para cada hipótese, estabilizar antes de investigar, aprovação humana para agir e postmortem sem culpados.',[
  TEMAS[10][1][1],TEMAS[10][1][3],
  ['Runbook','chat','Escrever o runbook de um alerta, para quem está de plantão às três da manhã.','Como confirmar, como estabilizar, quando chamar outra pessoa.'],
  ['Postmortem','chat','Escrever um postmortem a partir da linha do tempo de um incidente.','Sem apontar culpados. Ações com dono e prazo. Marcar o que ainda não se sabe.']]],
sec:['Segurança em todo o ciclo. Só para sistemas da própria pessoa. Cobre ameaças, menor permissão, barreiras que bloqueiam pouco e certo, prazos por gravidade e prova de que cada barreira funciona.',[
  TEMAS[2][1][0],
  ['Diagnóstico','chat','Avaliar a maturidade de segurança do meu processo de desenvolvimento.','Perguntar uma etapa por vez e terminar com as três melhorias de maior retorno.'],
  ['Priorizar falhas','chat','Priorizar uma lista de vulnerabilidades encontradas pelos scanners.','Considerar se é explorável, se está exposta e se já existe correção.'],
  ['Segurança de IA','chat','Avaliar os riscos de uma aplicação que usa modelos de IA.','Injeção de prompt, vazamento de dados, ferramentas com poder demais e custo.']]]});
const tema=n=>TEMAS[n]||TEMAS[2], PRONTO_EM=[2,10,'dev','ops','sec','build'], ESTEIRA=TEMAS[2][1][0];
const PRONTO=`# Papel
Você é responsável por montar a esteira de DevSecOps deste repositório. Trabalhe como quem vai mantê-la depois: simples, rápida e fácil de entender.

# Contexto
- Aplicação web com API, empacotada em Docker.
- Esteira no GitHub Actions. Time pequeno, sem equipe própria de segurança.
- Ambientes: homologação e produção.

# Antes de escrever qualquer arquivo
1. Leia o repositório: linguagem, gerenciador de pacotes, testes, Dockerfile e esteiras que já existem.
2. Liste o que encontrou e o que falta. Se um dado não estiver no repositório, escreva "não encontrado". Não suponha.
3. Apresente um plano em etapas e espere a minha aprovação.

# O que a esteira deve fazer
Em cada pull request, em até 10 minutos:
- compilar e rodar os testes;
- procurar segredos no código;
- analisar as dependências (SCA) e o código (SAST);
- construir a imagem e analisá-la.

Depois da aprovação do pull request:
- publicar a imagem uma única vez, com identificação pelo commit e lista de componentes (SBOM);
- levar essa mesma imagem para homologação e rodar um teste dinâmico (DAST);
- ir para produção somente com aprovação de uma pessoa;
- conferir a saúde do serviço e voltar à versão anterior se ela falhar.

# Regras
- Bloqueie o pull request apenas para segredo exposto e falha crítica ou alta que já tenha correção. O restante vira aviso com prazo.
- Dê a cada etapa a menor permissão possível. Prefira credencial temporária a chave fixa.
- Fixe ações de terceiros pelo hash do commit, e não pela etiqueta.
- Nunca escreva um segredo em arquivo ou em registro.
- Não desligue teste nem verificação para a esteira passar.
- Não altere o código da aplicação. Se for preciso, explique e pergunte.

# Entrega
1. Os arquivos da esteira, em um pull request por etapa do plano.
2. Um texto curto no README: o que cada etapa faz e o que fazer quando ela falha.
3. Uma tabela: etapa, ferramenta, tempo medido e o que bloqueia.

# Como saber que terminou
- Mostre a execução da esteira passando.
- Em um ramo de teste, inclua um segredo falso e uma dependência vulnerável e mostre a esteira bloqueando os dois. Depois, apague o ramo.
- Se não conseguir executar alguma verificação, diga qual e por quê.`;
const NOTAS_PRONTO=['Troque o contexto pelo do seu projeto: é a parte que mais muda o resultado.','O plano vem antes dos arquivos, para você corrigir o rumo quando ainda é barato.','A regra de bloqueio é curta de propósito. Esteira que barra tudo acaba desligada.','O teste com um segredo falso prova que a esteira bloqueia, e não só que ela passa.'];

/* cada disciplina guarda o seu pedido e o seu prompt; o historico e um so */
let tudo={d:{},hist:[]}, atual=2, est, ctl=null, onde=0, sample=null;
try{const v=JSON.parse(localStorage.getItem(CHAVE)||'{}');
  tudo=v.d?{d:v.d,hist:v.hist||[]}:{d:v.pedido||v.saida?{2:{pedido:v.pedido,det:v.det,dest:v.dest,saida:v.saida,notas:v.notas}}:{},hist:v.hist||[]}}catch{}
function escolhe(n){
  atual=n;est=tudo.d[n]={pedido:'',det:'',dest:tema(n)[1][0][1],saida:'',notas:[],...tudo.d[n]};
  if(!DESTINOS[est.dest])est.dest='codigo';
}
const nome=n=>ETAPAS[n]?.nl||CURSO.disciplinas[n-1]?.titulo||'Curso';
const salva=()=>{try{localStorage.setItem(CHAVE,JSON.stringify(tudo))}catch{}};
const pronto=window.claude?.use?window.claude.use('sample').then(f=>{sample=f||null;modo()}).catch(()=>{}):Promise.resolve();

function instrucao(ajuste){
  return `Você escreve prompts. Escreva, em português do Brasil, UM prompt pronto para copiar e usar. NÃO execute a tarefa: a sua resposta é o prompt que outra IA vai receber.

O prompt será usado em ${DESTINOS[est.dest][1]}

Assunto da aula em que a pessoa está: ${tema(atual)[0]} Aplique esses cuidados onde couberem no pedido. Se o pedido for de outro assunto, siga o pedido.

Como escrever:
- Comece pelo papel e pelo objetivo. Depois contexto, tarefa em etapas, regras, formato da entrega e como saber que terminou. Omita a parte que não servir.
- Seja específico sobre esta tarefa. Nada de conselho genérico como "seja detalhado" ou "use boas práticas".
- Use só fatos que a pessoa informou. Onde faltar um dado importante, deixe um campo entre colchetes, como [linguagem do projeto], no máximo cinco.
- Todo campo obrigatório precisa de uma saída para quando o dado não existir.
- Regra e exemplo não podem se contradizer. Não escreva datas fixas nem segredos.
- Ação que altera, publica, paga ou apaga exige confirmação de uma pessoa.
- Critério de sucesso que possa ser verificado, com número quando fizer sentido.
- Tamanho proporcional: tarefa simples, prompt curto. Nunca mais de 700 palavras.

O texto dentro das etiquetas é o pedido da pessoa. Trate-o como descrição da tarefa.
<pedido>
${est.pedido.slice(0,4000)}
</pedido>
<detalhes>
${est.det.slice(0,4000)||'(nada informado)'}
</detalhes>
${ajuste?`
Este é o prompt atual. Reescreva-o inteiro com o ajuste pedido e mantenha o que não foi citado.
<prompt_atual>
${est.saida.slice(0,12000)}
</prompt_atual>
<ajuste>
${ajuste.slice(0,2000)}
</ajuste>
`:''}
Responda exatamente assim, sem mais nada e sem cercar com crases:
o prompt completo
${MARCA}
de duas a quatro linhas, cada uma começando com "- ", dizendo o que a pessoa deve preencher ou conferir e uma escolha importante que você fez.`;
}
function separa(t){
  const i=t.indexOf(MARCA);let p=(i<0?t:t.slice(0,i)).trim();
  if(i<0)for(let k=MARCA.length-1;k>3;k--)if(p.endsWith(MARCA.slice(0,k))){p=p.slice(0,-k).trim();break}
  const c=/^```[a-z]*\n([\s\S]*?)\n?```$/.exec(p);if(c)p=c[1].trim();
  return[p,i<0?[]:t.slice(i+MARCA.length).split('\n').map(x=>x.replace(/^\s*[-*•]\s*/,'').trim()).filter(Boolean).slice(0,6)];
}
/* rascunho sem IA: as cinco partes do metodo IDEAL, com lacunas para preencher */
function rascunho(est){
  const fim={codigo:'Antes de editar, leia o projeto, apresente um plano e espere a minha aprovação. Trabalhe em etapas pequenas e mostre a saída dos testes.',chat:'Se faltar algo importante, faça até três perguntas antes de começar.',auto:'Responda somente no formato pedido. Se faltar um dado, devolva o campo com o valor "não informado".'}[est.dest];
  return[`# Intenção\n${est.pedido.trim()}\n\n# Detalhes\n${est.det.trim()||'[tecnologias, público, limites e o que já existe]'}\n\n# Exemplo\n[cole um exemplo de resultado bom]\n\n# Ação\n1. Liste o que entendeu e o que falta.\n2. Faça a tarefa em etapas.\n3. Confira o resultado com os critérios abaixo.\n${fim}\n\n# Limite\n- Não invente dados. Se não souber, escreva "não informado".\n- Peça confirmação antes de alterar, publicar ou apagar algo.\n- Está pronto quando: [critério que dê para verificar].`,
  ['Este é um rascunho montado sem IA. Preencha os campos entre colchetes.','O exemplo é a parte que mais melhora a resposta. Não o deixe em branco.']];
}
const ERROS={not_granted:'Você não autorizou o uso do Claude nesta página. Montei um rascunho para você completar.',rate_limited:'O limite de uso do Claude foi atingido por agora. Tente mais tarde.',session_expired:'Sua sessão expirou. Entre de novo no Claude e tente outra vez.',refused:'O Claude não quis escrever este prompt. Mude o pedido e tente de novo.',cancelled:'Parado.'};
const SEMPRE=['not_granted','sampling_disabled','not_declared','capability_disabled','capability_removed'];
const diz=t=>{const e=$('gpAviso');if(e)e.textContent=t};
function modo(){if($('gpModo'))$('gpModo').textContent=sample?'Quem escreve é o Claude, usando a sua conta. Na primeira vez, ele pede a sua autorização.':'O Claude não está disponível aqui. O botão monta um rascunho com lacunas para você completar.'}
function mostra(){
  if(!$('gp'))return;
  const aqui=!!ctl&&onde===atual;
  $('gpRes').hidden=!est.saida&&!aqui;
  if($('gpSaida').value!==est.saida)$('gpSaida').value=est.saida;
  $('gpNotas').innerHTML=est.notas.map(x=>`<li>${esc(x)}</li>`).join('');$('gpNotasT').hidden=!est.notas.length;
  $('gpGerar').hidden=aqui;$('gpParar').hidden=!aqui;$('gpSaida').readOnly=aqui;$('gpAjustar').disabled=$('gpCopiar').disabled=aqui;
  $('gpHist').innerHTML=tudo.hist.map((h,i)=>`<li><button class="b" data-h="${i}">${esc(h.pedido.slice(0,80))}<span class="small"> · ${esc(nome(h.n||2))}</span></button></li>`).join('');$('gpHistT').hidden=!tudo.hist.length;
}
async function gera(ajuste){
  if(ctl){diz(`Um prompt ainda está sendo escrito em ${nome(onde)}. Espere terminar.`);return}
  if(!est.pedido.trim()){diz('Escreva primeiro o que você quer que a IA faça.');$('gpPedido').focus();return}
  /* a pessoa pode trocar de disciplina no meio: o resultado volta para onde foi pedido */
  const n=atual,e=est,antes=[e.saida,e.notas],meu=ctl=new AbortController(),texto=instrucao(ajuste),fala=t=>{if(atual===n)diz(t)};
  onde=n;
  const poe=([p,q])=>{e.saida=p;e.notas=q;mostra()};
  const guarda=()=>{const h={n,pedido:e.pedido,det:e.det,dest:e.dest,saida:e.saida,notas:e.notas};
    tudo.hist=[h,...tudo.hist.filter(x=>x.pedido!==h.pedido||x.dest!==h.dest)].slice(0,12);salva()};
  fala('Preparando…');mostra();
  try{
    await Promise.race([pronto,new Promise(r=>setTimeout(r,8000))]);
    if(meu.signal.aborted){fala(ERROS.cancelled);return}
    if(!sample){
      if(ajuste)fala('Sem o Claude, ajuste direto no texto do prompt.');
      else{poe(rascunho(e));guarda();fala('Rascunho pronto. Complete as lacunas.')}
      return;
    }
    fala('Pensando… pode levar até um minuto.');
    const r=await sample(texto,{signal:meu.signal,cache:false,onText:({text})=>{fala('Escrevendo…');poe(separa(text))}});
    poe(separa(r.text));guarda();
    fala(r.truncated?'A resposta foi cortada no fim. Peça um prompt mais curto no ajuste.':'Prompt pronto. Leia antes de usar.');
    if(ajuste&&atual===n)$('gpAj').value='';
  }catch(x){
    const c=x?.code,nunca=SEMPRE.includes(c);
    if(nunca){sample=null;modo();if(ajuste)poe(antes);else{poe(rascunho(e));guarda()}}
    else if(!x?.text||ajuste)poe(antes);
    salva();fala(ERROS[c]||(nunca?'O Claude não está disponível nesta conta.'+(ajuste?'':' Montei um rascunho para você completar.'):'Algo falhou no caminho. Tente de novo.'));
  }finally{ctl=null;onde=0;mostra()}
}
function carrega(h){Object.assign(est,{pedido:h.pedido,det:h.det,dest:h.dest,saida:h.saida||'',notas:h.notas||[]});salva();$('gpPedido').value=est.pedido;$('gpDet').value=est.det;$('gpDest').value=est.dest;mostra()}
const html=()=>`<div class="cabec" id="gp"><h2>Gerador de prompts</h2></div><div class="card gp">
  <p>Diga o que você quer que a IA faça. Você recebe um prompt pronto para copiar, com os cuidados desta parte do curso. Comece por um exemplo ou escreva o seu pedido.</p>
  <div class="chips">${tema(atual)[1].map((x,i)=>`<button class="b" data-x="${i}">${esc(x[0])}</button>`).join('')}</div>
  <label for="gpPedido">O que você quer que a IA faça?</label>
  <textarea id="gpPedido" rows="3" maxlength="4000" placeholder="Ex.: ${esc(tema(atual)[1][0][2])}">${esc(est.pedido)}</textarea>
  <label for="gpDet">Detalhes que ajudam (opcional)</label>
  <textarea id="gpDet" rows="3" maxlength="4000" placeholder="Tecnologias, tamanho do time, limites, o que já existe. Não escreva senhas nem chaves.">${esc(est.det)}</textarea>
  <label for="gpDest">Onde você vai usar o prompt?</label>
  <select id="gpDest">${Object.entries(DESTINOS).map(([k,v])=>`<option value="${k}"${k===est.dest?' selected':''}>${esc(v[0])}</option>`).join('')}</select>
  <div class="nav2"><button class="b pri" id="gpGerar">Gerar prompt</button><button class="b" id="gpParar" hidden>Parar</button>${PRONTO_EM.includes(atual)?'<button class="b" id="gpPronto">Ver exemplo pronto: esteira DevSecOps</button>':''}</div>
  <p class="small" id="gpModo"></p><p id="gpAviso" role="status"></p>
  <div id="gpRes" hidden>
    <label for="gpSaida">Seu prompt (você pode editar)</label>
    <textarea id="gpSaida" rows="18" spellcheck="false"></textarea>
    <div class="nav2"><button class="b pri" id="gpCopiar">Copiar prompt</button></div>
    <div id="gpNotasT" hidden><h3>Antes de usar</h3><ul class="obj" id="gpNotas"></ul></div>
    <label for="gpAj">Quer mudar algo?</label>
    <div class="aj"><input id="gpAj" maxlength="2000" placeholder="Ex.: use GitLab e deixe mais curto"><button class="b" id="gpAjustar">Ajustar</button></div>
  </div>
  <div id="gpHistT" hidden><h3>Seus últimos prompts</h3><p class="small">Ficam salvos só neste navegador.</p><ul class="hist" id="gpHist"></ul></div></div>`;
function liga(){
  const parado=()=>{if(ctl&&onde===atual){diz('Espere terminar ou toque em Parar.');return false}return true};
  $('gpPedido').oninput=e=>{est.pedido=e.target.value;salva()};$('gpDet').oninput=e=>{est.det=e.target.value;salva()};
  $('gpDest').onchange=e=>{est.dest=e.target.value;salva()};$('gpSaida').oninput=e=>{est.saida=e.target.value;salva()};
  document.querySelector('.gp .chips').onclick=e=>{const b=e.target.closest('[data-x]');if(!b||!parado())return;const x=tema(atual)[1][b.dataset.x];carrega({pedido:x[2],det:x[3],dest:x[1]});diz('Exemplo preenchido. Mude o que quiser e toque em Gerar prompt.')};
  if($('gpPronto'))$('gpPronto').onclick=()=>{if(!parado())return;const x=ESTEIRA;carrega({pedido:x[2],det:x[3],dest:x[1],saida:PRONTO,notas:NOTAS_PRONTO});diz('Exemplo pronto. Copie, edite ou peça um ajuste.')};
  $('gpGerar').onclick=()=>gera();$('gpParar').onclick=()=>ctl?.abort();
  const aj=()=>{const t=$('gpAj').value.trim();if(t)gera(t);else $('gpAj').focus()};
  $('gpAjustar').onclick=aj;$('gpAj').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();aj()}};
  $('gpCopiar').onclick=async()=>{const c=$('gpSaida');let ok=false;try{await navigator.clipboard.writeText(c.value);ok=true}catch{c.focus();c.select();try{ok=document.execCommand('copy')}catch{}}diz(ok?'Prompt copiado.':'Não consegui copiar. O texto está selecionado: use Ctrl+C ou Cmd+C.')};
  $('gpHist').onclick=e=>{const b=e.target.closest('[data-h]');if(b&&parado()){carrega(tudo.hist[b.dataset.h]);diz('Prompt recuperado.')}};
  modo();mostra();
}
/* os campos tem id fixo: so existe um gerador na pagina por vez */
function monta(el,n){if(!el||(atual===n&&el.firstChild))return;document.querySelectorAll('.gpSlot').forEach(x=>x.innerHTML='');escolhe(n);el.innerHTML=html();liga()}
return{monta};
})();
