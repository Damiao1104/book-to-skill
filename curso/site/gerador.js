/* Gerador de prompts (disciplina 2). Pede ao Claude, com a conta de quem usa a pagina,
   que escreva um prompt pronto. Sem o Claude, monta um rascunho pelo metodo IDEAL. */
const gerador=(()=>{
const $=i=>document.getElementById(i), esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const CHAVE='engia-prompts', MARCA='===NOTAS===';
const DESTINOS={
  codigo:['Agente de código (Claude Code, Codex, Cursor)','um agente de código que lê o repositório, edita arquivos e roda comandos. Peça que ele leia o projeto antes, apresente um plano, trabalhe em etapas pequenas, rode os testes e mostre a saída como prova. Diga o que exige aprovação humana.'],
  chat:['Chat (Claude, ChatGPT, Gemini)','um chat em que a pessoa conversa e pode responder perguntas. O prompt pode pedir que a IA faça até três perguntas antes de começar.'],
  auto:['Automação (n8n, API)','uma automação em que ninguém lê antes do próximo passo. Exija formato de saída fixo, diga o que devolver quando faltar um dado e separe instruções de dados. A IA não pode fazer perguntas.']};
const EXEMPLOS=[
  ['Esteira DevSecOps','codigo','Montar uma esteira de DevSecOps para o desenvolvimento do meu software, do commit até a produção.','GitHub Actions, aplicação web com API em Docker, time pequeno. Verificações de segredo, dependência, código e imagem.'],
  ['Documento de design','chat','Escrever o documento de design de uma funcionalidade nova, com requisitos, riscos e plano para voltar atrás.',''],
  ['Revisão de código','codigo','Revisar o código de um pull request procurando defeitos, falhas de segurança e testes que faltam.',''],
  ['Classificar e-mails','auto','Classificar e-mails de clientes por assunto e urgência e devolver só JSON.','Categorias: acesso, cobrança, defeito, outros. Urgência de 1 a 3.']];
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

let est={pedido:'',det:'',dest:'codigo',saida:'',notas:[],hist:[]}, ctl=null, sample=null;
try{est={...est,...JSON.parse(localStorage.getItem(CHAVE)||'{}')}}catch{}
if(!DESTINOS[est.dest])est.dest='codigo';
const salva=()=>{try{localStorage.setItem(CHAVE,JSON.stringify(est))}catch{}};
const pronto=window.claude?.use?window.claude.use('sample').then(f=>{sample=f||null;modo()}).catch(()=>{}):Promise.resolve();

function instrucao(ajuste){
  return `Você escreve prompts. Escreva, em português do Brasil, UM prompt pronto para copiar e usar. NÃO execute a tarefa: a sua resposta é o prompt que outra IA vai receber.

O prompt será usado em ${DESTINOS[est.dest][1]}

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
function rascunho(){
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
  $('gpRes').hidden=!est.saida&&!ctl;
  if($('gpSaida').value!==est.saida)$('gpSaida').value=est.saida;
  $('gpNotas').innerHTML=est.notas.map(x=>`<li>${esc(x)}</li>`).join('');$('gpNotasT').hidden=!est.notas.length;
  $('gpGerar').hidden=!!ctl;$('gpParar').hidden=!ctl;$('gpSaida').readOnly=!!ctl;$('gpAjustar').disabled=$('gpCopiar').disabled=!!ctl;
  $('gpHist').innerHTML=est.hist.map((h,i)=>`<li><button class="b" data-h="${i}">${esc(h.pedido.slice(0,80))}</button></li>`).join('');$('gpHistT').hidden=!est.hist.length;
}
function guarda(){
  const h={pedido:est.pedido,det:est.det,dest:est.dest,saida:est.saida,notas:est.notas};
  est.hist=[h,...est.hist.filter(x=>x.pedido!==h.pedido||x.dest!==h.dest)].slice(0,8);salva();
}
async function gera(ajuste){
  if(ctl)return;
  if(!est.pedido.trim()){diz('Escreva primeiro o que você quer que a IA faça.');$('gpPedido').focus();return}
  const antes=[est.saida,est.notas],meu=ctl=new AbortController();
  diz('Preparando…');mostra();
  await Promise.race([pronto,new Promise(r=>setTimeout(r,8000))]);
  if(meu.signal.aborted){ctl=null;diz(ERROS.cancelled);mostra();return}
  if(!sample){
    ctl=null;
    if(ajuste)diz('Sem o Claude, ajuste direto no texto do prompt.');
    else{[est.saida,est.notas]=rascunho();guarda();diz('Rascunho pronto. Complete as lacunas.')}
    mostra();return;
  }
  diz('Pensando… pode levar até um minuto.');
  const pinta=t=>{[est.saida,est.notas]=separa(t);mostra()};
  try{
    const r=await sample(instrucao(ajuste),{signal:meu.signal,cache:false,onText:({text})=>{diz('Escrevendo…');pinta(text)}});
    pinta(r.text);guarda();
    diz(r.truncated?'A resposta foi cortada no fim. Peça um prompt mais curto no ajuste.':'Prompt pronto. Leia antes de usar.');
    if(ajuste&&$('gpAj'))$('gpAj').value='';
  }catch(e){
    const c=e?.code;
    if(SEMPRE.includes(c)){
      sample=null;modo();
      if(ajuste)[est.saida,est.notas]=antes;else{[est.saida,est.notas]=rascunho();guarda()}
    }else if(!e?.text||ajuste)[est.saida,est.notas]=antes;
    salva();diz(ERROS[c]||(SEMPRE.includes(c)?'O Claude não está disponível nesta conta.'+(ajuste?'':' Montei um rascunho para você completar.'):'Algo falhou no caminho. Tente de novo.'));
  }finally{ctl=null;mostra()}
}
function carrega(h){est={...est,pedido:h.pedido,det:h.det,dest:h.dest,saida:h.saida||'',notas:h.notas||[]};salva();$('gpPedido').value=est.pedido;$('gpDet').value=est.det;$('gpDest').value=est.dest;mostra()}
const html=()=>`<div class="cabec" id="gp"><h2>Gerador de prompts</h2></div><div class="card gp">
  <p>Diga o que você quer que a IA faça. Você recebe um prompt pronto para copiar, escrito com as técnicas desta disciplina.</p>
  <div class="chips">${EXEMPLOS.map((x,i)=>`<button class="b" data-x="${i}">${esc(x[0])}</button>`).join('')}</div>
  <label for="gpPedido">O que você quer que a IA faça?</label>
  <textarea id="gpPedido" rows="3" maxlength="4000" placeholder="Ex.: montar uma esteira de DevSecOps para o meu software">${esc(est.pedido)}</textarea>
  <label for="gpDet">Detalhes que ajudam (opcional)</label>
  <textarea id="gpDet" rows="3" maxlength="4000" placeholder="Tecnologias, tamanho do time, limites, o que já existe. Não escreva senhas nem chaves.">${esc(est.det)}</textarea>
  <label for="gpDest">Onde você vai usar o prompt?</label>
  <select id="gpDest">${Object.entries(DESTINOS).map(([k,v])=>`<option value="${k}"${k===est.dest?' selected':''}>${esc(v[0])}</option>`).join('')}</select>
  <div class="nav2"><button class="b pri" id="gpGerar">Gerar prompt</button><button class="b" id="gpParar" hidden>Parar</button><button class="b" id="gpPronto">Ver exemplo pronto: esteira DevSecOps</button></div>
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
  const parado=()=>{if(ctl){diz('Espere terminar ou toque em Parar.');return false}return true};
  $('gpPedido').oninput=e=>{est.pedido=e.target.value;salva()};$('gpDet').oninput=e=>{est.det=e.target.value;salva()};
  $('gpDest').onchange=e=>{est.dest=e.target.value;salva()};$('gpSaida').oninput=e=>{est.saida=e.target.value;salva()};
  document.querySelector('.gp .chips').onclick=e=>{const b=e.target.closest('[data-x]');if(!b||!parado())return;const x=EXEMPLOS[b.dataset.x];carrega({pedido:x[2],det:x[3],dest:x[1]});diz('Exemplo preenchido. Mude o que quiser e toque em Gerar prompt.')};
  $('gpPronto').onclick=()=>{if(!parado())return;const x=EXEMPLOS[0];carrega({pedido:x[2],det:x[3],dest:x[1],saida:PRONTO,notas:NOTAS_PRONTO});diz('Exemplo pronto. Copie, edite ou peça um ajuste.')};
  $('gpGerar').onclick=()=>gera();$('gpParar').onclick=()=>ctl?.abort();
  const aj=()=>{const t=$('gpAj').value.trim();if(t)gera(t);else $('gpAj').focus()};
  $('gpAjustar').onclick=aj;$('gpAj').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();aj()}};
  $('gpCopiar').onclick=async()=>{const c=$('gpSaida');let ok=false;try{await navigator.clipboard.writeText(c.value);ok=true}catch{c.focus();c.select();try{ok=document.execCommand('copy')}catch{}}diz(ok?'Prompt copiado.':'Não consegui copiar. O texto está selecionado: use Ctrl+C ou Cmd+C.')};
  $('gpHist').onclick=e=>{const b=e.target.closest('[data-h]');if(b&&parado()){carrega(est.hist[b.dataset.h]);diz('Prompt recuperado.')}};
  modo();mostra();
}
return{html:n=>n===2?html():'',liga:n=>{if(n===2)liga()}};
})();
