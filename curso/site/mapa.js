/* Pagina inicial: o ciclo DevSecOps. Cada etapa junta, das 11 disciplinas, tudo o que trata dela.
   ramos: [titulo, icone, subtitulo, itens]. Um item e 'disciplina/secao' (a secao conta de zero)
   ou [titulo, texto]. Ramo de uma so secao mostra no mapa os topicos dela. */
const ETAPAS=(()=>{
const E={
planejar:{n:'Planejar',ic:'lista',c:'#2f8dff',sub:'Requisitos e análise de riscos',chk:'Análise de ameaças',
 lead:'Decidir o que construir, para quem e o que pode dar errado, antes de escrever código. Aqui a correção custa uma conversa; depois, custa uma entrega.',
 faz:['Escreva o problema em uma frase e quem sofre com ele.','Liste os requisitos com número: tempo, volume, disponibilidade.','Diga o que fica fora do escopo.','Desenhe o sistema e marque as fronteiras de confiança.','Responda às quatro perguntas de ameaça: o que construímos, o que pode dar errado, o que faremos e se foi suficiente.','Registre as decisões em ADRs e combine como voltar atrás.'],
 entra:'Uma ideia, um pedido do cliente ou um problema visto na operação.',sai:'PRD, documento de design com ameaças, ADRs e critérios de aceite.',
 barreira:'Nenhuma funcionalidade que lide com dado pessoal, dinheiro ou acesso segue sem a seção de ameaças preenchida e revisada por outra pessoa.',
 ferr:'Markdown no Git, Mermaid e C4 para diagramas, IA para entrevistar e revisar o texto.',
 erro:'Tratar segurança como um item no fim da lista. Se ela não vira requisito agora, vira retrabalho depois.',
 caso:'Em um aplicativo de agendamento de consultas, a ameaça mais séria é um paciente ver a consulta de outro. Isso vira requisito: a API confere o dono de cada consulta. E vira critério de aceite: o teste com outro usuário precisa receber erro.',
 ramos:[['Requisitos e produto','lista','O que fazer e para quem','4/2 4/8 4/9 4/11 6/1'],
  ['Documentos e decisões','codigo','O que fica escrito','4/0 4/1 4/5 4/6 4/7 4/13'],
  ['Desenho da solução','caixa','Como o sistema se organiza','4/3 4/4 3/0 3/7 3/13'],
  ['System design','sobe','Da conta ao desenho, com casos','3/14 3/15 3/16 4/12'],
  ['Domínio e processo','grupo','DDD e event storming','4/14 4/15'],
  ['Riscos e ameaças','escudo','O que pode dar errado','4/10 10/7'],
  ['Plano de execução','foguete','Por onde começar','7/3 7/6 7/9']]},
codigo:{n:'Código',nl:'Codificar',ic:'codigo',c:'#19b5d8',sub:'Desenvolvimento seguro',chk:'SAST e revisão segura',
 lead:'Escrever o software em mudanças pequenas, com a IA trabalhando dentro de limites claros e uma pessoa respondendo pelo resultado.',
 faz:['Prepare o contexto da IA: comandos, convenções e o que nunca fazer.','Peça um plano antes da edição e aprove.','Trabalhe em um ramo, com mudanças pequenas.','Rode a verificação de segredos antes do commit.','Passe a análise estática (SAST) no pull request.','Peça revisão a uma pessoa que não escreveu o código.'],
 entra:'Especificação com critérios de aceite.',sai:'Pull request pequeno, com testes, aprovado por outra pessoa.',
 barreira:'Segredo no código bloqueia na hora. Se já foi enviado, troque a chave: apagar do arquivo não basta, porque ela continua no histórico.',
 ferr:'Git e GitLab ou GitHub, agente de código, análise estática como Semgrep ou CodeQL, busca de segredos como Gitleaks.',
 erro:'Aceitar código que ninguém leu porque os testes passaram.',
 caso:'No aplicativo de agendamento, a IA escreve a busca de consultas por identificador. O teste passa, mas a revisão nota que falta conferir o dono da consulta. É o tipo de falha que a análise estática costuma não ver.',
 ramos:[['Ambiente e contexto','pulso','Preparar a IA para o projeto','5/0 5/5 7/0 7/1 3/5'],
  ['Trabalho com agentes','grupo','Dividir, paralelizar e decidir','6/0 6/2 6/7 6/8 6/9 6/10'],
  ['Harness e skills','lista','Regras que se cumprem sozinhas','6/3 6/4 6/5 6/6 7/2 7/11'],
  ['Aplicação completa','caixa','Do backend à tela','5/1 7/5 7/7 7/8 7/10'],
  ['Arquitetura no código','codigo','Estrutura que aguenta mudança','3/1 3/3 3/4 3/10 3/12'],
  ['Domínio e arquitetura','caixa','Hexagonal, DDD, SOLID e serviços','3/17 3/18 5/10 7/12 7/13'],
  ['Construir agentes','raio','Ferramentas, memória e coordenação','8/0 8/1 8/2 8/3 8/4 8/5 8/7 8/8 8/10'],
  ['Protocolos','git','Como agentes e sistemas conversam','3/2 9/0 9/1 9/4 9/5 9/6 9/7'],
  ['Código seguro','escudo','Desenvolver sem abrir portas','5/3 3/6 9/2 9/9']]},
build:{n:'Build',ic:'caixa',c:'#7a5cff',sub:'Build automatizado',chk:'SCA: scan de dependências',
 lead:'Transformar o código em um pacote que roda igual em qualquer lugar, sabendo exatamente o que há dentro dele.',
 faz:['Compile em ambiente limpo, nunca na máquina de alguém.','Fixe as versões das dependências em arquivo de trava.','Analise as dependências (SCA) em busca de falhas conhecidas.','Construa a imagem uma única vez e identifique-a pelo commit.','Gere a lista de componentes (SBOM).','Guarde o pacote em um registro com acesso controlado.'],
 entra:'Código aprovado no ramo principal.',sai:'Imagem identificada pelo commit, com SBOM.',
 barreira:'Falha crítica ou alta que já tem correção bloqueia. O que ainda não tem correção vira aviso com dono e prazo.',
 ferr:'Jenkins, GitLab CI ou GitHub Actions; Docker; Trivy, Grype ou Dependabot para dependências.',
 erro:'Construir de novo para cada ambiente. O que foi testado deixa de ser o que vai para produção.',
 caso:'A biblioteca de datas do aplicativo de agendamento tem uma falha alta já corrigida. A esteira para, a pessoa atualiza a versão, os testes passam e a imagem é gerada. O conserto é uma linha, feita antes de chegar ao cliente.',
 ramos:[['Contêineres','caixa','O mesmo pacote em todo lugar','5/4 5/6 5/7 5/8'],
  ['Git em equipe','git','Ramos, commits e versões','5/9'],
  ['Automação da esteira','raio','Compilar e testar sozinho','10/1'],
  ['Análises de segurança','frasco','Código e dependências','10/2'],
  ['Barreiras','escudo','O que faz a esteira parar','10/8']]},
testes:{n:'Testes',nl:'Testar',ic:'frasco',c:'#a45cff',sub:'SAST, SCA e DAST',chk:'DAST: testes dinâmicos',
 lead:'Provar que funciona e que resiste. Os testes olham o comportamento; as análises de segurança olham por onde alguém entraria.',
 faz:['Escreva o teste do caminho feliz, do caminho triste e dos casos de borda.','Teste a permissão: um usuário tentando ver o que é de outro.','Rode os testes de ponta a ponta nos fluxos principais.','Passe o teste dinâmico (DAST) na aplicação rodando em homologação.','Se houver IA na aplicação, avalie com um conjunto fixo de casos.','Prove que o bloqueio funciona, com uma falha de propósito em um ramo de teste.'],
 entra:'Imagem pronta, rodando em homologação.',sai:'Relatório dos testes e das análises, com cada falha tratada ou aceita por alguém.',
 barreira:'Teste quebrado bloqueia. Não se desliga um teste para a esteira passar.',
 ferr:'Testes de unidade da linguagem, Playwright para ponta a ponta, OWASP ZAP para o teste dinâmico.',
 erro:'Perseguir cem por cento de cobertura com testes que não conferem nada.',
 caso:'No aplicativo de agendamento, o teste entra como o paciente A e pede a consulta do paciente B. O resultado esperado é erro. Sem esse teste, a falha só apareceria com um cliente reclamando.',
 ramos:[['Testes automatizados','frasco','Provar o comportamento','7/4'],
  ['TDD','codigo','O teste vem primeiro','5/2'],
  ['Qualidade com IA','pulso','Quando a resposta varia','3/8'],
  ['Avaliar prompts','lista','Medir antes de trocar','2/8 2/9'],
  ['Avaliar agentes','raio','Caminho, limites e memória','8/9'],
  ['Testes de segurança','escudo','SAST, SCA e DAST','10/2 10/8']]},
deploy:{n:'Deploy',nl:'Implantar',ic:'foguete',c:'#d05cc8',sub:'Deploy seguro em nuvem',chk:'Scan de imagem e configuração',
 lead:'Levar a mesma imagem testada até a produção, com aprovação, acompanhamento e um caminho curto de volta.',
 faz:['Descreva a infraestrutura como código e revise como código.','Analise a imagem e a configuração antes de aplicar.','Use credenciais temporárias, com a menor permissão possível.','Peça a aprovação de uma pessoa antes da produção.','Libere aos poucos e acompanhe os erros.','Ensaie a volta à versão anterior antes de precisar dela.'],
 entra:'A imagem que passou nos testes.',sai:'Nova versão em produção, com registro de quem aprovou e como voltar.',
 barreira:'Serviço interno aberto para a internet, contêiner com privilégio de administrador ou segredo na configuração bloqueiam o deploy.',
 ferr:'Terraform para a infraestrutura, Kubernetes para rodar os contêineres, Checkov ou Trivy para a configuração.',
 erro:'Descobrir como voltar atrás no meio do problema.',
 caso:'A versão nova do agendamento vai primeiro para uma pequena parte dos usuários. Os erros sobem, a liberação para e a versão anterior volta. Poucas pessoas percebem, e o time investiga com calma.',
 ramos:[['Infraestrutura como código','codigo','Ambiente descrito em arquivo','10/6 10/12'],
  ['Kubernetes','nuvem','Peças, sondas e escala','10/10 10/11'],
  ['GitOps','git','O Git manda no ambiente','10/13'],
  ['Entrega automatizada','foguete','Do commit à produção','10/1'],
  ['Barreiras','escudo','Imagem e configuração','10/8'],
  ['Nuvem e dados','nuvem','Onde o sistema roda','3/13'],
  ['Resiliência','sobe','Gateway, canário e disjuntor','3/11 9/8 10/14'],
  ['Contêineres','caixa','Imagem, portas e volumes','5/4'],
  ['Publicar um servidor MCP','git','Distribuir com Docker','9/0']]},
operar:{n:'Operar e Monitorar',nl:'Operar',curto:'Operar',ic:'pulso',c:'#17b890',sub:'Monitoramento contínuo',chk:'Monitoramento e resposta',
 lead:'Saber antes do cliente que algo vai mal, agir rápido e devolver o que se aprendeu para o planejamento.',
 faz:['Defina o que é funcionar bem, com um SLO por serviço.','Crie só alertas que pedem uma ação.','Escreva o runbook de cada alerta.','No incidente, primeiro estabilize; depois procure a causa.','Escreva o postmortem sem apontar culpados.','Transforme cada lição em requisito, teste ou barreira.'],
 entra:'O serviço em produção, com métricas, registros e rastros.',sai:'Incidentes resolvidos e melhorias que voltam para Planejar.',
 barreira:'Falha nova descoberta em produção tem dono e prazo pela gravidade. A IA sugere a ação; quem aprova é uma pessoa.',
 ferr:'Prometheus para métricas, Grafana para painéis, um canal de incidentes e runbooks no repositório.',
 erro:'Alertar sobre tudo. O time aprende a ignorar, e o aviso importante passa junto.',
 caso:'Às nove da manhã, a agenda fica lenta. O alerta traz o runbook, a pessoa volta a última versão e o serviço normaliza. No postmortem, entra uma melhoria: teste de carga com o pico das nove.',
 ramos:[['Observar','pulso','Métricas, registros e rastros','10/3 10/15'],
  ['Responder a incidentes','raio','Estabilizar primeiro','10/4'],
  ['Agentes e copilotos','pessoa','Automatizar com supervisão','10/5'],
  ['Confiabilidade','sobe','DevOps, SRE e telemetria','10/0 10/9'],
  ['Custos de IA','lista','Medir e reduzir','3/9'],
  ['Observar agentes','codigo','O que o agente fez e por quê','8/6']]},
dev:{lado:1,n:'Dev: as pessoas e a base',nl:'Dev',ic:'pessoa',c:'#2f8dff',
 lead:'O que toda pessoa do time precisa saber antes de entrar no ciclo: como a IA funciona, como pedir bem e como trabalhar em equipe.',
 ramos:[['Fundamentos de IA','nuvem','Como o modelo funciona','1/0 1/1 1/2 1/3 1/4 1/5'],
  ['Usar com critério','escudo','Limites e erros da IA','1/6 1/7 1/8 1/9'],
  ['Escrever prompts','codigo','Técnica e estrutura','2/0 2/1 2/3 2/4 2/11 2/13'],
  ['Contexto e gestão','caixa','Janela, versões e automação','2/2 2/5 2/6 2/7 2/10'],
  ['Avaliar e depurar','frasco','Saber se melhorou','2/8 2/9 2/12'],
  ['Carreira e equipe','grupo','Pessoas, time e ideias','11/0 11/1 11/2 11/3 11/4 11/5']]},
sec:{lado:1,n:'Sec: segurança em todo o ciclo',nl:'Sec',ic:'escudo',c:'#19b5d8',
 lead:'Shift left é trazer a segurança para o começo. Ela não é uma etapa: é uma verificação dentro de cada uma, do planejamento à operação.',
 ramos:[['Desenvolvimento','codigo','Código seguro desde o início',[['Cultura DevSec','Segurança é tarefa de quem escreve o código, e não de um setor no fim da fila. Funciona quando a pessoa que aponta uma falha é ouvida, e não culpada.'],
   ['Código seguro','Valide toda entrada, confira a permissão no servidor e use consultas parametrizadas. Essas três práticas evitam boa parte das falhas comuns em aplicações web.'],
   ['Revisão de código','Outra pessoa lê a mudança antes de ela entrar. Procure o que a ferramenta não vê: regra de negócio errada e permissão que faltou.'],
   ['Gestão de dependências','A maior parte do seu software foi escrita por outros. Fixe versões, atualize com frequência e remova o que não usa.'],
   ['IaC seguro','A infraestrutura em arquivo passa por revisão e análise como qualquer código. O erro clássico é um armazenamento aberto para a internet.']]],
  ['Segurança','escudo','Proteção em todas as etapas',[['Gestão de vulnerabilidades','Encontrar é só o começo. Cada falha precisa de dono, prazo pela gravidade e confirmação de que o conserto funcionou.'],
   ['Controle de acesso','Cada pessoa e cada serviço recebe só o que precisa. Revise os acessos de tempos em tempos e remova os de quem saiu.'],
   ['Gestão de segredos','Senhas e chaves ficam em um cofre, nunca no código. Prefira credenciais temporárias e troque a chave na hora se ela vazar.'],
   ['Conformidade','Leis e normas, como a LGPD, viram verificações na esteira. O registro de cada execução serve de evidência na auditoria.'],
   ['Gestão de riscos e ameaças','Pense como quem ataca antes de construir. Depois decida o que corrigir, o que reduzir e o que aceitar, e registre quem aceitou.']]],
  ['Operações','nuvem','Infraestrutura confiável e automatizada',[['Infraestrutura como código (IaC)','Servidores e redes descritos em arquivos versionados. Se o ambiente se perder, você o recria em vez de lembrar como era.'],
   ['Automação','O que se repete vira rotina automática, com registro do que foi feito. Automatize primeiro o que é chato e arriscado de fazer à mão.'],
   ['Gestão de configuração','Todos os servidores seguem a mesma configuração. Quando um deles muda sozinho, a diferença aparece e é corrigida.'],
   ['Ambientes seguros','Desenvolvimento, homologação e produção ficam separados, com acessos próprios. Dado real de cliente não vai para o ambiente de teste.'],
   ['Hardening','É reduzir a superfície de ataque: desligar serviços, fechar portas, trocar senhas de fábrica e tirar privilégios que sobram.']]],
  ['CI/CD','raio','Pipelines ágeis e protegidos',[['Pipeline seguro','A esteira tem acesso à produção, então também é alvo. Dê a cada etapa a menor permissão e fixe as ações de terceiros pelo hash.'],
   ['Gates de segurança','São os pontos em que a esteira para. Bloqueie pouco e certo: segredo exposto e falha grave que já tem correção.'],
   ['Build confiável','Compile em ambiente limpo e descartável, uma única vez. O que foi testado é exatamente o que vai para produção.'],
   ['Assinatura de artefatos','A assinatura prova que a imagem saiu da sua esteira e não foi trocada. O ambiente recusa o que não estiver assinado.'],
   ['Deploy automatizado','A entrega segue sempre o mesmo caminho, com volta automática se a saúde do serviço cair. Produção pode exigir a aprovação de uma pessoa.']]],
  ['Testes de segurança','frasco','Validação contínua da segurança',[['SAST, análise estática','Lê o código sem executá-lo e aponta padrões perigosos. É rápido e vem cedo, mas gera alarmes falsos que alguém precisa triar.'],
   ['DAST, análise dinâmica','Testa a aplicação rodando, pelo lado de fora. Encontra erros de configuração e de resposta que não aparecem no código.'],
   ['SCA, análise de dependências','Compara as bibliotecas usadas com bases de falhas conhecidas. Costuma ser a primeira análise a dar resultado.'],
   ['Testes de penetração','Uma pessoa autorizada tenta invadir, com escopo e prazo combinados. Encontra falhas de lógica que nenhuma ferramenta entende.'],
   ['Fuzzing','Envia entradas estranhas e aleatórias até algo quebrar. É ótimo para leitores de arquivo, protocolos e APIs.']]],
  ['Monitoramento','pulso','Visibilidade, detecção e resposta',[['Registros centralizados','Junte os registros de todos os serviços em um lugar protegido. Nunca grave senha, token ou dado pessoal neles.'],
   ['Métricas e alertas','Meça o que o usuário sente: erro, lentidão e queda. Todo alerta precisa de uma ação clara para quem recebe.'],
   ['Detecção de comportamento estranho','Muitos acessos negados, login de lugar incomum ou volume de dados fora do padrão merecem investigação.'],
   ['Resposta a incidentes','Combine antes quem decide, quem comunica e como isolar. Na hora, contenha primeiro e investigue depois.'],
   ['Lições aprendidas','Todo incidente termina em melhoria com dono e prazo. Sem isso, ele volta.']]],
  ['Inteligência artificial','sobe','Automação inteligente e decisões baseadas em dados',[['Detecção de ameaças com IA','A IA aprende o padrão normal e destaca o que foge dele. Ela sugere; quem confirma é uma pessoa, porque há alarmes falsos.'],
   ['Automação inteligente','Use a IA para juntar evidências, resumir e abrir chamados. Ações que mudam o ambiente pedem aprovação.'],
   ['Análise preditiva de riscos','O histórico de falhas ajuda a apontar onde olhar primeiro. É uma estimativa para priorizar, e não uma certeza.'],
   ['Assistentes de código seguro','Sugerem correções durante a escrita. Também podem sugerir código vulnerável, então a revisão e o SAST continuam valendo.'],
   ['Machine learning aplicado à segurança','Serve para classificar spam, fraude e programas maliciosos. A qualidade depende dos dados, e quem ataca tenta enganar o modelo.'],
   ['Otimização contínua','Meça tempo de correção, alarmes falsos e falhas que escaparam. Ajuste as regras com esses números.']]],
  ['Nas aulas do curso','lista','O tema dentro das disciplinas','10/7 10/2 10/8 3/6 5/3 9/2 9/3 4/10']]},
ops:{lado:1,n:'Ops: infraestrutura e nuvem',nl:'Ops',ic:'nuvem',c:'#a45cff',
 lead:'O chão onde o software roda: infraestrutura como código, contêineres, nuvem, custo e confiabilidade.',
 ramos:[['Cultura e papéis','grupo','DevOps, SRE e telemetria','10/0 10/9 10/15'],
  ['Infraestrutura como código','codigo','Ambiente descrito em arquivo','10/6 10/12 10/13'],
  ['Contêineres','caixa','Do Docker ao Kubernetes','5/4 5/7 5/8 10/10 10/11'],
  ['Nuvem e dados','nuvem','IaaS, PaaS e SaaS','3/13'],
  ['Agentes operacionais','raio','Automatizar com supervisão','10/5'],
  ['Custos de IA','lista','Medir e reduzir','3/9'],
  ['Gateways e malha','escudo','Acesso, limites e resiliência','3/11 9/8 10/14'],
  ['Caching','pulso','Responder sem recalcular','3/4']]}};
for(const k in E){const e=E[k];e.id=k;e.nl=e.nl||e.n;e.ramos=e.ramos.map(([t,ic,sub,x])=>({t,ic,sub,secs:typeof x==='string'?x.split(' ').map(y=>y.split('/').map(Number)):null,txt:x}))}
return E})();

const mapa=(()=>{
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),D=CURSO.disciplinas;
const CICLO=['planejar','codigo','build','testes','deploy','operar'],CHAVE='engia-etapas';
let feito={};try{feito=JSON.parse(localStorage.getItem(CHAVE)||'{}')||{}}catch{}
const I={lista:'M8 4H6a1 1 0 0 0-1 1v15a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V5a1 1 0 0 0-1-1h-2M9 2.5h6v3H9zM8.5 11l1.2 1.2L12 10M8.5 16l1.2 1.2L12 15M14 11.5h2M14 16.5h2',
 codigo:'M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 5l-3 14',caixa:'M12 2.5l8.5 4.7v9.6L12 21.5l-8.5-4.7V7.2zM3.5 7.2L12 12l8.5-4.8M12 12v9.5M7.7 4.9l8.5 4.8',
 frasco:'M9 3h6M10 3v6l-5.3 9.2A1.9 1.9 0 0 0 6.4 21h11.2a1.9 1.9 0 0 0 1.7-2.8L14 9V3M7.5 14.5h9M10 17.5h.1M13.5 17h.1',
 foguete:'M12.5 15.5l-4-4C10 7 13.5 3.5 20.5 3.5c0 7-3.5 10.5-8 12zM8.5 11.5l-4 .5 2.5-4 3-.3M12.5 15.5l-.5 4 4-2.5.3-3M15.5 8.5h.1M7 15c-2 .5-3 3-3 5 2 0 4.5-1 5-3',
 pulso:'M3 4.5h18v12H3zM9 20.5h6M12 16.5v4M6 10.5h3l1.5-3 2.5 6 1.5-3H18',pessoa:'M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-4.5 3.5-7 8-7s8 2.5 8 7',
 escudo:'M12 2.5l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10v-6zM8.5 12l2.5 2.5 4.5-5',nuvem:'M7 18.5a4.5 4.5 0 0 1-.5-9 6 6 0 0 1 11.5 1.3 3.9 3.9 0 0 1-.5 7.7z',
 git:'M6 8.5v7M6 8.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM6 20.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM18 11a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM18 11c0 4-6 3-10 5.5',
 raio:'M13 2.5L5 13.5h6l-1 8 8-11h-6z',grupo:'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM2.5 20c0-4 2.8-6 6.5-6s6.5 2 6.5 6M16 4.3a3.5 3.5 0 0 1 0 6.4M18 14.5c2.2.8 3.5 2.6 3.5 5.5',sobe:'M3 20.5h18M6 20v-5M11 20v-8M16 20V9M5 9l5-4 3 2 6-4.5M15.5 2.5H19V6'};
const ic=n=>`<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="${I[n]}"/></svg>`;
const POS={planejar:[190,135],codigo:[410,72],build:[630,135],testes:[738,290],deploy:[632,458],operar:[188,458]};
const FERR=[['Git','#f05033','Guarda o histórico do código. Cada mudança tem autor, data e motivo, e dá para voltar atrás.','codigo'],
 ['GitLab','#fc8a3d','Reúne repositório, revisão de código e esteira no mesmo lugar. O GitHub faz papel parecido.','codigo'],
 ['Jenkins','#e06a5f','Servidor de automação que compila, testa e entrega a cada mudança. É flexível, mas é você quem mantém.','build'],
 ['Docker','#2496ed','Empacota a aplicação com tudo o que ela precisa. A mesma imagem roda no seu computador e no servidor.','build'],
 ['Kubernetes','#5b8bf5','Mantém os contêineres no ar: distribui, reinicia o que cai e aumenta quando há demanda. Para um sistema pequeno, costuma ser demais.','deploy'],
 ['Terraform','#9a6bff','Descreve a infraestrutura em arquivos. Mostra o que vai mudar antes de aplicar, e a mudança passa por revisão.','deploy'],
 ['Prometheus','#ff7a45','Coleta métricas ao longo do tempo e dispara alertas quando elas saem do combinado.','operar']];
const lado=(k,t,xs)=>`<aside class="lado" style="--c:${ETAPAS[k].c}"><a class="lt1" href="#etapa-${k}">${ic(k==='dev'?'codigo':'nuvem')}<b>${t}</b></a>${xs.map(x=>`<a href="#etapa-${x[2]}">${ic(x[0])}<span>${x[1]}</span></a>`).join('')}</aside>`;
const esteira=at=>`<nav class="esteira" aria-label="Etapas">${CICLO.map(k=>{const e=ETAPAS[k];return`<a href="#etapa-${k}" style="--c:${e.c}"${k===at?' aria-current="page"':''}><span class="seta">${ic(e.ic)}<b>${e.nl}</b></span><span class="chk">${ic('escudo')}<span>${e.chk}</span></span></a>`}).join('')}</nav>`;
const L='M410 270C330 170 270 125 195 125C100 125 60 200 60 285C60 370 100 445 195 445C270 445 330 370 410 270',Rr='M410 270C490 170 550 125 625 125C720 125 760 200 760 285C760 370 720 445 625 445C550 445 490 370 410 270';
const inicio=()=>`<div class="hero"><div class="titulo"><h2>DevSecOps</h2><p>Segurança integrada em todo o ciclo de vida do software. Toque em uma etapa para abrir todo o assunto dela.</p><a class="b" href="#etapa-sec">${ic('escudo')}Shift left: segurança desde o início</a></div>
 <div class="ciclo">${lado('dev','Dev',[['pessoa','Desenvolvedores','dev'],['codigo','Código','codigo'],['git','Git e versionamento','codigo']])}
 <div class="laco"><svg viewBox="0 0 820 560" aria-hidden="true"><defs>
  <linearGradient id="gA"><stop offset="0" stop-color="#22d3ff"/><stop offset="1" stop-color="#2f6bff"/></linearGradient><linearGradient id="gR"><stop offset="0" stop-color="#6a55ff"/><stop offset="1" stop-color="#b45cff"/></linearGradient>
  <linearGradient id="gE"><stop offset="0" stop-color="#1b6fe0"/><stop offset=".5" stop-color="#17337e"/><stop offset="1" stop-color="#7a45e0"/></linearGradient></defs>
  ${[[L,'gA'],[Rr,'gR']].map(([d,g])=>`<path d="${d}" stroke="url(#${g})" stroke-width="54" opacity=".13"/><path d="${d}" stroke="url(#${g})" stroke-width="28"/><path d="${d}" stroke="#050a1f" stroke-width="12" opacity=".35"/><path class="corre" d="${d}" stroke="#eaf6ff" stroke-width="2.5"/>`).join('')}
  <path class="tr" d="M262 92Q300 66 334 64M486 64Q522 66 556 92M268 498Q410 548 552 498"/><path class="pt" d="M326 57l12 6-11 8zM550 82l9 13-15 0zM542 494l14 2-8 12zM278 494l-14 2 8 12z"/>
  <path d="M410 168l84 32v64c0 56-36 92-84 110-48-18-84-54-84-110v-64z" fill="url(#gE)" stroke="#9fd6ff" stroke-width="4"/><path d="M410 186l68 26v52c0 45-29 75-68 91-39-16-68-46-68-91v-52z" fill="#0a1744" stroke="#4f8dff" stroke-width="1.5"/><path d="M410 186l68 26v52c0 45-29 75-68 91z" fill="#fff" opacity=".05"/>
  <path d="M390 256v-14a20 20 0 0 1 40 0v14" stroke="#dfeaff" stroke-width="8"/><rect x="378" y="254" width="64" height="50" rx="9" fill="#dfeaff"/><path d="M410 254h23a9 9 0 0 1 9 9v32a9 9 0 0 1-9 9h-23z" fill="#b9c8f5"/><path d="M410 272a6 6 0 0 1 3 11v9h-6v-9a6 6 0 0 1 3-11z" fill="#0a1744"/></svg>
  <a class="centro" href="#etapa-sec" aria-label="Segurança em todo o ciclo"></a><div class="sob"><b>Dev + Sec + Ops</b><span>Desenvolvimento, segurança e operações</span></div><span class="volta">Retorno e melhoria contínua</span>
  <ol>${CICLO.map((k,i)=>{const e=ETAPAS[k],p=POS[k];return`<li style="left:${p[0]/8.2}%;top:${p[1]/5.6}%"><a href="#etapa-${k}" style="--c:${e.c}">${ic(e.ic)}<b><i>${i+1}. </i><span class="cheio">${e.n}</span><span class="mini">${e.curto||e.n}</span></b><small>${e.sub}</small></a></li>`}).join('')}</ol></div>
 ${lado('ops','Ops',[['codigo','Infraestrutura como código','ops'],['caixa','Contêineres e Kubernetes','deploy'],['nuvem','Nuvem','ops']])}</div>
 <div class="ferr" role="group" aria-label="Ferramentas"><b>Ferramentas</b>${FERR.map((x,i)=>`<button data-f="${i}" aria-pressed="false" style="--c:${x[1]}">${x[0]}</button>`).join('')}</div><p class="ferrT" id="ferrT" role="status">Toque em uma ferramenta para saber o que ela faz.</p>
 ${esteira()}
 <ul class="ganhos">${[['raio','Entregas mais rápidas e seguras'],['escudo','Menos vulnerabilidades'],['grupo','Cultura colaborativa'],['sobe','Maior confiança e conformidade']].map(x=>`<li>${ic(x[0])}${x[1]}</li>`).join('')}</ul></div>
 <div class="cabec"><h2>As 11 disciplinas</h2></div><div class="discs">${D.map((d,i)=>`<a href="#aula-${i+1}"><b>${i+1}</b><span>${esc(d.titulo)}</span></a>`).join('')}</div>`;
const CORES=['#1f5fe0','#d4294a','#0b7f58','#b35600','#7430c4','#087f83','#b51aa0','#4450b5'];
const sec=([d,x])=>D[d-1].secoes[x];
const nTop=e=>e.ramos.reduce((a,b)=>a+(b.secs?b.secs.reduce((c,x)=>c+sec(x).t.length,0):b.txt.length),0);
const folhas=b=>!b.secs?b.txt.map(x=>x[0]):b.secs.length===1?sec(b.secs[0]).t.map(x=>x[0]):b.secs.map(x=>sec(x).h);
const tops=(xs,id)=>`<div class="tops">${xs.map((t,i)=>`<div${id==null?'':` id="as${id+i}" tabindex="-1"`}><h4>${esc(t[0])}</h4><p>${esc(t[1])}</p></div>`).join('')}</div>`;
const aula=([d,x],extra,corpo)=>`<details open${extra}><summary><span>${esc(sec([d,x]).h)}</span><small>Disciplina ${d}, ${esc(D[d-1].titulo)}</small></summary>${corpo}<button class="b" data-ver="${d}/${x}">▶ Assistir esta parte</button></details>`;
function etapa(k){
  const e=ETAPAS[k],i=CICLO.indexOf(k),f=feito[k]||(feito[k]={});let n=0;
  const mental=`<div class="mental${e.ramos.length>6?' alto':''}" id="mental"><svg class="fios" aria-hidden="true"></svg><div class="nucleo">${ic(e.ic)}<b>${k==='sec'?'DevSecOps':e.nl}</b><span>Mapa mental</span></div><ul class="ramos">${e.ramos.map((b,j)=>`<li style="--r:${CORES[j%8]}"><button class="ramo" data-ir="r${j}"><span class="bola">${ic(b.ic)}</span><span><b>${b.t}</b><small>${b.sub}</small></span></button><ul>${folhas(b).map(t=>`<li><button data-ir="as${n++}">${esc(t)}</button></li>`).join('')}</ul></li>`).join('')}</ul></div>`;n=0;
  const textos=e.ramos.map((b,j)=>{const a=n;n+=folhas(b).length;
    return`<section class="bloc" id="r${j}" tabindex="-1" style="--r:${CORES[j%8]}"><h3><span class="bola">${ic(b.ic)}</span>${b.t}<button class="b" data-mapa>↑ Mapa</button></h3>${!b.secs?`<div class="card">${tops(b.txt,a)}</div>`:b.secs.length===1?aula(b.secs[0],'',tops(sec(b.secs[0]).t,a)):b.secs.map((x,y)=>aula(x,` id="as${a+y}"`,tops(sec(x).t))).join('')}</section>`}).join('');
  return`<p class="volta1"><a href="#mapa">← Voltar ao ciclo</a></p>${esteira(k)}
  <div class="abre" style="--c:${e.c}">${ic(e.ic)}<div><h2>${i<0?'':`Etapa ${i+1}: `}${e.n}</h2><p>${e.lead}</p></div></div>
  ${mental}
  ${e.faz?`<div class="duo"><div class="card"><h3>O que fazer</h3><ul class="faz">${e.faz.map((t,j)=>`<li><label><input type="checkbox" data-c="${j}"${f[j]?' checked':''}><span>${t}</span></label></li>`).join('')}</ul><p class="small" id="fazN"></p></div>
   <div class="card"><h3>Na prática</h3><p>${e.caso}</p><dl><dt>Entra</dt><dd>${e.entra}</dd><dt>Sai</dt><dd>${e.sai}</dd><dt>Ferramentas</dt><dd>${e.ferr}</dd></dl></div></div>
   <div class="duo"><div class="card bar">${ic('escudo')}<div><h3>Barreira de segurança: ${e.chk}</h3><p>${e.barreira}</p></div></div><div class="card"><h3>Erro comum</h3><p>${e.erro}</p></div></div>`:''}
  <div class="cabec"><h2>Todo o assunto: ${nTop(e)} tópicos</h2><div class="nav2"><button class="b" id="asTudo">Fechar tudo</button><button class="b" id="asGer">Gerar um prompt</button></div></div>
  <div class="assunto">${textos}</div><div class="gpSlot" id="gpMapa"></div>
  ${i<0?'':`<div class="nav2 segue"><a class="b" href="#etapa-${CICLO[(i+5)%6]}">← ${ETAPAS[CICLO[(i+5)%6]].nl}</a><a class="b pri" href="#etapa-${CICLO[(i+1)%6]}">Próxima etapa: ${ETAPAS[CICLO[(i+1)%6]].nl} →</a></div>`}`;
}
/* fios do mapa mental, medidos na tela; no celular os ramos ficam empilhados, sem fios */
function fios(){
  const m=$('mental');if(!m)return;const g=m.querySelector('.fios'),o=m.getBoundingClientRect(),c=m.querySelector('.nucleo').getBoundingClientRect();
  if(!o.width||getComputedStyle(g).display==='none')return;
  const x0=c.left+c.width/2-o.left,y0=c.top+c.height/2-o.top,raio=c.width/2,rs=[...m.querySelectorAll('.ramo')];let h='';
  rs.forEach((b,j)=>{const r=b.getBoundingClientRect(),cor=CORES[j%8],x=r.left-o.left+6,y=r.top+r.height/2-o.top;
    const a=rs.length>1?(j/(rs.length-1)-.5)*2.1:0,sx=x0+Math.cos(a)*(raio-4),sy=y0+Math.sin(a)*(raio-4),q=(sx+x)/2;
    h+=`<path d="M${sx} ${sy}C${q} ${sy} ${q} ${y} ${x} ${y}" fill="none" stroke="${cor}" stroke-width="9"/>`;
    const fx=r.right-o.left-2;b.nextElementSibling.querySelectorAll('button').forEach(l=>{const q2=l.getBoundingClientRect(),lx=q2.left-o.left,ly=q2.top+q2.height/2-o.top,k=(fx+lx)/2;h+=`<path d="M${fx} ${y}C${k} ${y} ${k} ${ly} ${lx} ${ly}" fill="none" stroke="${cor}" stroke-width="1.6"/><circle cx="${lx}" cy="${ly}" r="3.5" fill="${cor}"/>`})});
  g.setAttribute('viewBox',`0 0 ${o.width} ${o.height}`);g.innerHTML=h;
}
const olho=new ResizeObserver(fios);
let aberta=null;
function conta(){const e=ETAPAS[aberta];if($('fazN')){const n=e.faz.filter((_,j)=>feito[aberta][j]).length;$('fazN').textContent=n?`${n} de ${e.faz.length} feitos. Fica salvo neste navegador.`:'Marque o que o seu projeto já faz.'}}
/* k: etapa ou '' para o ciclo; ver(d,secao) abre a aula naquele ponto */
function abre(k,ver){
  if(aberta===k)return;aberta=k;const m=$('mapa');
  m.innerHTML=k?etapa(k):inicio();
  if(!k){m.querySelector('.ferr').onclick=e=>{const b=e.target.closest('[data-f]');if(!b)return;const x=FERR[b.dataset.f];m.querySelectorAll('[data-f]').forEach(o=>o.setAttribute('aria-pressed',o===b));$('ferrT').innerHTML=`<b>${x[0]}.</b> ${x[2]} <a href="#etapa-${x[3]}">Abrir ${ETAPAS[x[3]].nl}</a>`};return}
  conta();
  m.querySelector('.faz')?.addEventListener('change',e=>{feito[k][e.target.dataset.c]=e.target.checked?1:0;try{localStorage.setItem(CHAVE,JSON.stringify(feito))}catch{}conta()});
  olho.disconnect();olho.observe($('mental'));document.fonts?.ready.then(fios);
  $('mental').onclick=e=>{const b=e.target.closest('[data-ir]');if(!b)return;const d=$(b.dataset.ir),p=d.closest('details');if(p)p.open=true;d.scrollIntoView();m.querySelector('.achou')?.classList.remove('achou');d.classList.add('achou');(d.querySelector(':scope>summary')||d).focus({preventScroll:true})};
  m.querySelector('.assunto').onclick=e=>{if(e.target.closest('[data-mapa]')){$('mental').scrollIntoView();return}const b=e.target.closest('[data-ver]');if(b)ver(...b.dataset.ver.split('/').map(Number))};
  $('asTudo').onclick=e=>{const ds=[...m.querySelectorAll('details')],fecha=ds.some(d=>d.open);ds.forEach(d=>d.open=!fecha);e.target.textContent=fecha?'Abrir tudo':'Fechar tudo'};
  $('asGer').onclick=()=>$('gpMapa').scrollIntoView();
}
return{abre,aberta:()=>aberta};
})();
