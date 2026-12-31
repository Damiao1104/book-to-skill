/* Uma figura por disciplina. Desenho em 360x240, com as cores do tema. */
{
const T=(x,y,t,c='')=>`<text x="${x}" y="${y}" class="${c}">${t}</text>`;
const R=(x,y,w,h,c,a,b)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" class="${c}"/>`+
  T(x+w/2,y+h/2+(b?-3:5),a,'lb '+(/^k/.test(c)?'lt':''))+(b?T(x+w/2,y+h/2+14,b,'sm '+(/^k/.test(c)?'lt':'')):'');
const A=(d,c='')=>`<path d="${d}" class="ar ${c}" marker-end="url(#pt)"/>`;
const S=(alt,corpo)=>`<svg viewBox="0 0 360 240" role="img" aria-label="${alt}"><defs><marker id="pt" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L8 4L0 8Z" class="tri"/></marker></defs>${corpo}</svg>`;
const barra=(y,t,p,c)=>T(118,y+15,t,'dir')+`<rect x="128" y="${y}" width="${p*1.9}" height="20" rx="4" class="${c}"/>`+T(136+p*1.9,y+15,p+'%','esq');
window.FIGURAS={
1:S('O modelo recebe O céu é, calcula probabilidades e escolhe azul',
  R(80,8,200,40,'cx','O céu é …')+A('M180 50V76')+
  barra(86,'azul',72,'k1')+barra(114,'cinza',15,'k5')+barra(142,'alto',6,'k5')+
  T(180,190,'escolhe um token e recomeça','lb')+A('M330 96C356 120 356 20 288 26')+T(180,216,'uma palavra por vez, até terminar','sm')),
2:S('Blocos de um prompt, do estável ao variável',
  R(20,8,210,34,'k1','Papel')+R(20,46,210,34,'k1','Regras')+R(20,84,210,34,'k1','Contexto')+R(20,134,210,34,'k3','Tarefa')+R(20,172,210,34,'k3','Formato')+
  `<path d="M242 10H252V116H242M242 136H252V204H242" class="ar2"/>`+T(306,58,'estável','lb')+T(306,76,'vai para o cache','sm')+T(306,166,'muda a cada','sm')+T(306,182,'chamada','sm')+T(125,230,'data de hoje: sempre no fim','sm')),
3:S('Aplicação, gateway com cache e limites, e dois provedores',
  R(8,86,92,60,'k5','Aplicação')+A('M102 116H128')+R(132,58,102,116,'k1','','')+T(183,92,'Gateway','lb lt')+T(183,116,'chaves','sm lt')+T(183,133,'limites','sm lt')+T(183,150,'custo','sm lt')+
  A('M236 92L262 66')+R(266,36,88,50,'k2','Modelo A','principal')+A('M236 140L262 166','dash')+R(266,146,88,50,'k3','Modelo B','plano B')+
  R(132,8,102,34,'cx','Cache')+A('M183 57V46')+T(180,226,'tempo máximo, repetição limitada, alternativa','sm')),
4:S('Do PRD ao código e da RFC ao ADR',
  R(4,30,108,60,'k1','PRD','o quê e por quê')+A('M114 60H130')+R(134,30,108,60,'k1','FDD','como')+A('M244 60H260')+R(264,30,92,60,'k5','Código')+
  R(4,146,108,60,'k3','RFC','discute antes')+A('M114 176H130')+R(134,146,108,60,'k2','ADR','decisão e motivo')+A('M188 144V94')+T(302,172,'a decisão orienta','sm')+T(302,188,'o projeto','sm')),
5:S('Ciclo: especificar, planejar, gerar, verificar, corrigir',
  R(125,4,110,38,'k1','Especificar')+R(240,74,110,38,'k1','Planejar')+R(204,172,110,38,'k5','Gerar')+R(46,172,110,38,'k2','Verificar')+R(10,74,110,38,'k3','Corrigir')+
  A('M238 26C268 30 288 48 294 70')+A('M298 115C298 135 288 154 274 168')+A('M200 191H162')+A('M88 168C74 154 66 136 65 118')+A('M68 70C76 48 94 32 120 26')+T(180,122,'você responde','lb')+T(180,140,'pelo código','lb')),
6:S('Harness contém contexto, que contém prompt',
  `<rect x="8" y="6" width="344" height="228" rx="16" class="k1"/><rect x="50" y="62" width="260" height="158" rx="14" class="k2"/><rect x="96" y="124" width="168" height="80" rx="12" class="k3"/>`+
  T(180,28,'Harness','lb lt')+T(180,46,'o que pode fazer e como é conferido','sm lt')+T(180,86,'Contexto','lb lt')+T(180,104,'o que o modelo vê','sm lt')+T(180,162,'Prompt','lb lt')+T(180,180,'o que você pede','sm lt')),
7:S('Pirâmide de testes',
  `<path d="M180 6L226 72H134Z" class="k3"/><path d="M130 78H230L276 144H84Z" class="k2"/><path d="M80 150H280L326 216H34Z" class="k1"/>`+
  T(180,58,'E2E','lb lt')+T(180,108,'Integração','lb lt')+T(180,126,'partes juntas','sm lt')+T(180,180,'Unitários','lb lt')+T(180,198,'uma parte isolada','sm lt')+T(290,36,'lentos, poucos','sm')+T(180,234,'rápidos, muitos','sm')),
8:S('Laço do agente entre modelo e ferramentas',
  R(2,86,74,56,'k5','Objetivo')+A('M78 114H92')+R(96,70,98,88,'k1','Modelo','decide o passo')+R(262,70,96,88,'k2','Seu código','executa a tool')+
  A('M196 94H258')+T(228,86,'pede','sm')+A('M260 134H198')+T(228,150,'resultado','sm')+A('M145 160V184')+R(45,188,200,40,'cx','Saída','sucesso, limite ou ajuda')+T(226,20,'repete até terminar','sm')+A('M306 68C296 24 160 24 148 66')),
9:S('Agente ligado a ferramentas por MCP e a outro agente por A2A',
  R(24,20,116,60,'k1','Agente A')+R(236,20,116,60,'k4','Agente B','outra empresa')+A('M142 50H232')+T(187,40,'A2A','lb')+T(187,70,'tasks','sm')+
  A('M50 82V152')+A('M82 82V152')+A('M114 82L172 152')+T(24,122,'MCP','lb esq0')+
  R(8,158,74,50,'k2','Banco')+R(90,158,74,50,'k2','Arquivos')+R(172,158,74,50,'k2','API')+T(127,230,'tools, resources e prompts','sm')),
10:S('Quatro degraus de autonomia',
  R(6,170,84,60,'k5','Só leitura')+R(94,126,84,104,'k1','Sugere')+R(180,80,88,150,'k3','Executa','com aval')+R(270,34,84,196,'k2','Autônomo','baixo risco')+
  A('M24 150L164 62')+T(66,40,'histórico medido','sm')+T(66,56,'a cada degrau','sm')),
11:S('Liderar a si mesmo, pessoas e líderes',
  `<circle cx="52" cy="140" r="36" class="k1"/><circle cx="158" cy="126" r="50" class="k2"/><circle cx="288" cy="112" r="64" class="k3"/>`+
  T(52,138,'Você','lb lt')+T(52,154,'cumpre','sm lt')+T(158,124,'Pessoas','lb lt')+T(158,140,'dá autonomia','sm lt')+T(288,108,'Líderes','lb lt')+T(288,126,'multiplica','sm lt')+
  A('M88 130H106')+A('M208 120H222')+T(180,216,'liderar a si mesmo vem primeiro','sm')),
};
}
