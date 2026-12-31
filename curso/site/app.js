{
const $=i=>document.getElementById(i), D=CURSO.disciplinas, Q=CURSO.questoes, AUD=CURSO.audio||{};
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const CHAVE='engia-v1';
let st={d:1,pos:{},visto:{},r:{}};
try{st={...st,...JSON.parse(localStorage.getItem(CHAVE)||'{}')}}catch{}
if(!D[st.d-1])st.d=1;
const salva=()=>{try{localStorage.setItem(CHAVE,JSON.stringify(st))}catch{}};
const cor=d=>`var(--k${D[d-1].cor})`;

/* ---------- slides ---------- */
let s=0, f=-2, tocando=false, vez=0, timer=0, trava=null;
const som=$('som');
const slides=()=>D[st.d-1].slides;
function frases(sl){return [sl.h,...sl.f]}
function desenha(){
  const dis=D[st.d-1], sl=slides()[s], el=$('slide'), i0=1;
  const P=(t,i)=>`<p data-f="${i}">${esc(t)}</p>`, L=(t,i)=>`<li data-f="${i}">${esc(t)}</li>`;
  let c;
  if(sl.k==='capa')c=`<div><h3>${esc(dis.titulo)}</h3>${sl.f.map((t,i)=>P(t,i+i0)).join('')}</div><div>${FIGURAS[st.d]}</div>`;
  else if(sl.k==='sec'||sl.k==='obj')c=`<h3>${esc(sl.h)}</h3><ul>${(sl.l||sl.f).map((t,i)=>sl.l?`<li>${esc(t)}</li>`:L(t,i+i0)).join('')}</ul>`;
  else if(sl.k==='per')c=`<h3>${esc(sl.h)}</h3><div class="resp">${sl.f.map((t,i)=>P(t,i+i0)).join('')}</div>`;
  else c=`<h3>${esc(sl.h)}</h3>${sl.f.map((t,i)=>P(t,i+i0)).join('')}`;
  const n=(sl.l||sl.f).join('').length+sl.h.length;
  el.className='slide '+sl.k+(sl.k==='capa'?' duas':'')+(n>330||(sl.l||[]).length>7||(sl.k==='capa'&&dis.titulo.length>40)?' longo':'');
  el.style.setProperty('--cor',cor(st.d));
  el.innerHTML=`<div class="topo"><span>${esc(sl.s||'Disciplina '+st.d)}</span><span>${st.d} de ${D.length}</span></div><div class="corpo">${c}</div><div class="pe">${esc(dis.titulo)}</div>`;
  marca();
  $('barra').max=slides().length-1;$('barra').value=s;
  $('barra').setAttribute('aria-valuetext',`Slide ${s+1} de ${slides().length}: ${sl.h}`);
  $('pos').textContent=`${s+1} / ${slides().length}`+(AUD[st.d]?` · ${min(AUD[st.d].fim)}`:'');
}
const min=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');
function marca(){
  const el=$('slide');el.classList.toggle('fala',f>-2);
  el.querySelectorAll('[data-f]').forEach(e=>{const i=+e.dataset.f;e.classList.toggle('ja',i===f);e.classList.toggle('foi',i<f)});
}
function vai(n,manter){
  s=Math.max(0,Math.min(slides().length-1,n));f=manter?f:-2;
  st.pos[st.d]=s;st.visto[st.d]=Math.max(st.visto[st.d]||0,s+1);salva();desenha();pintaLista();
}
function voz(){const v=speechSynthesis.getVoices().filter(v=>/^pt/i.test(v.lang));return v.find(x=>/br/i.test(x.lang))||v[0]}
const temVoz=()=>'speechSynthesis'in window&&!!voz();
function botao(){$('play').textContent=tocando?'❚❚ Pausar':'▶ Assistir'}
function para(){
  tocando=false;vez++;clearTimeout(timer);som.pause();if('speechSynthesis'in window)speechSynthesis.cancel();
  trava?.release?.().catch(()=>{});trava=null;f=-2;marca();botao();
}
async function toca(){
  tocando=true;botao();const v=++vez;
  try{trava=await navigator.wakeLock?.request('screen')}catch{}
  if(v!==vez)return;
  if(AUD[st.d])tocaAudio(v);else diz(v,0);
}
/* narracao gravada: um mp3 por disciplina, com o inicio de cada frase */
function tocaAudio(v){
  const a=AUD[st.d],src='audio/'+String(st.d).padStart(2,'0')+'.mp3';
  if(som.dataset.src!==src){som.src=src;som.dataset.src=src}
  const t0=a.t[s][0];
  const ir=()=>{som.currentTime=t0;som.playbackRate=+$('vel').value;som.play().catch(()=>{if(v===vez){para();aviso('Não consegui tocar o áudio. Tente de novo.')}})};
  if(som.readyState>0)ir();else{som.onloadedmetadata=()=>{if(v===vez)ir()};som.load()}
  som.onerror=()=>{if(v===vez){delete AUD[st.d];diz(v,0)}};
  som.onended=()=>{if(v===vez)fimDaAula()};
  som.ontimeupdate=()=>{
    if(v!==vez||som.seeking)return;const t=som.currentTime+.05;
    let ns=s;while(ns+1<a.t.length&&t>=a.t[ns+1][0])ns++;
    if(ns!==s){s=ns;vai(ns,true)}
    let nf=0;a.t[s].forEach((x,i)=>{if(t>=x)nf=i});
    if(nf!==f){f=nf;marca()}
  };
}
/* sem gravacao: voz do proprio aparelho; sem voz, passa no tempo de leitura */
function diz(v,i){
  if(v!==vez)return;
  const fs=frases(slides()[s]);
  if(i>=fs.length){if(s+1<slides().length){vai(s+1);diz(v,0)}else fimDaAula();return}
  f=i;marca();
  const depois=()=>{timer=setTimeout(()=>diz(v,i+1),slides()[s].k==='per'&&i===0?3000:220)};
  if(temVoz()){
    const u=new SpeechSynthesisUtterance(fs[i]);u.voice=voz();u.lang=u.voice.lang;u.rate=+$('vel').value;
    let foi=false;const fim=()=>{if(!foi&&v===vez){foi=true;clearTimeout(timer);depois()}};
    u.onend=fim;u.onerror=fim;window._u=u;speechSynthesis.speak(u);
    timer=setTimeout(fim,4000+fs[i].length*140/u.rate);
  }else timer=setTimeout(depois,(900+fs[i].length*62)/+$('vel').value);
}
function fimDaAula(){para();aviso(st.d<D.length?`Fim da disciplina ${st.d}. Faça o jogo abaixo ou siga para a próxima.`:'Você chegou ao fim do curso.')}
function aviso(t){$('aviso').textContent=t??(AUD[st.d]?'Narração gravada em português. Espaço toca e pausa; as setas trocam de slide.':'A narração usa a voz em português do seu aparelho. Se ele não tiver uma, os slides passam no ritmo da leitura.')}
const pula=n=>{const tc=tocando;if(tc)para();vai(n);if(tc)toca()};
$('play').onclick=()=>tocando?para():toca();
$('ant').onclick=()=>pula(s-1);$('prox').onclick=()=>pula(s+1);
$('barra').oninput=e=>{if(tocando)para();vai(+e.target.value)};
$('vel').onchange=()=>{som.playbackRate=+$('vel').value;if(tocando&&!AUD[st.d]){para();toca()}};
if(!$('palco').requestFullscreen)$('cheia').hidden=true;
$('cheia').onclick=()=>{(document.fullscreenElement?document.exitFullscreen():$('palco').requestFullscreen()).catch(()=>aviso('A tela cheia não está disponível aqui.'))};

/* ---------- disciplina ---------- */
function pintaLista(){
  $('lista').innerHTML=D.map((x,i)=>{const n=i+1,p=Math.round(100*(st.visto[n]||0)/x.slides.length);
    return `<li><button data-d="${n}" aria-current="${n===st.d}"><b style="background:${cor(n)}">${n}</b><span>${esc(x.titulo)}<i role="img" aria-label="${p}% visto"><u style="width:${p}%"></u></i></span></button></li>`}).join('');
}
$('lista').onclick=e=>{const b=e.target.closest('[data-d]');if(b){abre(+b.dataset.d);location.hash='aula-'+b.dataset.d}};
function acervo(n){
  const l=CURSO.acervo?.[n];
  return l?`<div class="cabec"><h2>Do seu acervo</h2></div><ul class="acervo">${l.map(([t,p,u])=>`<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a><span>${esc(p)}</span></li>`).join('')}</ul>`:'';
}
function abre(n){
  if(tocando)para();st.d=n;s=Math.min(st.pos[n]||0,slides().length-1);f=-2;salva();desenha();pintaLista();aviso();
  const x=D[n-1];
  $('corpo').innerHTML=`<div class="conteudo"><div class="card"><h2>${esc(x.titulo)}</h2><p>${esc(x.intro)}</p><h3>Ao final, você deve conseguir</h3><ul class="obj">${x.objetivos.map(o=>`<li>${esc(o)}</li>`).join('')}</ul></div>
  <div class="card"><figure class="pic">${FIGURAS[n]}<figcaption>${esc(x.legenda)}</figcaption></figure></div></div>
  <p class="tip">${x.dica}</p>
  <div class="cabec"><h2>Jogo: ${esc(x.jogo.t)}</h2><span id="gs" class="small" aria-live="polite"></span></div><div class="game" id="game"></div>
  <div class="cabec"><h2>Texto da aula</h2><button class="b pri" id="treinar">Treinar esta disciplina</button></div>
  <div class="texto" style="--cor:${cor(n)}">${x.secoes.map(c=>`<div class="sec">${c.t.map((t,i)=>`<div class="t">${i?'':`<h3>${esc(c.h)}</h3>`}<h4>${esc(t[0])}</h4><p>${esc(t[1])}</p></div>`).join('')}</div>`).join('')}</div>${acervo(n)}`;
  jogo(x.jogo);
  $('treinar').onclick=()=>{$('fDis').value=n;$('fSit').value='';$('fTipo').value='';filtra();location.hash='treino'};
}
function jogo(j){
  const box=$('game');let ok=0,n=0;
  box.innerHTML=j.i.map((x,i)=>`<div class="grow" data-i="${i}"><span>${esc(x[0])}</span><span class="gb">${j.b.map((b,k)=>`<button data-k="${k}">${esc(b)}</button>`).join('')}</span></div>`).join('');
  box.onclick=e=>{const b=e.target.closest('button');if(!b)return;const r=b.closest('.grow'),x=j.i[r.dataset.i],c=+b.dataset.k===x[1];n++;ok+=c;
    r.classList.add(c?'ok':'bad');r.querySelector('.gb').remove();
    r.insertAdjacentHTML('beforeend',`<span class="why"><b>${c?'Isso.':'Era '+esc(j.b[x[1]])+'.'}</b> ${esc(x[2])}</span>`);
    $('gs').textContent=`${ok} de ${n} certas`+(n===j.i.length?'. Fim do jogo.':'')};
}

/* ---------- resumo ---------- */
$('pares').innerHTML=CURSO.pares.map(p=>`<div><span><b>${esc(p[0])}</b>${esc(p[1])}</span><span><b>${esc(p[2])}</b>${esc(p[3])}</span></div>`).join('');
$('res').innerHTML=D.map((x,i)=>`<div class="card" style="--cor:${cor(i+1)}"><h3>${i+1}. ${esc(x.titulo)}</h3><ul>${x.resumo.map(r=>`<li>${r}</li>`).join('')}</ul></div>`).join('');

/* ---------- treino ---------- */
let fila=[],qi=0,ops=[],resp=null;
const mistura=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
$('fDis').innerHTML='<option value="">Todas as disciplinas</option>'+D.map((x,i)=>`<option value="${i+1}">${i+1}. ${esc(x.titulo)}</option>`).join('');
function filtra(){
  const d=$('fDis').value,t=$('fTipo').value,z=$('fSit').value;
  fila=Q.filter(q=>(!d||q.d==d)&&(!t||(t==='ce')===!q.o)&&(!z||(z==='novas'?!(q.id in st.r):st.r[q.id]===0)));qi=0;questao();
}
function questao(){
  resp=null;const q=fila[qi];placar();
  if(!q){$('qcard').innerHTML='<p>Nenhuma questão com esse filtro. Mude a disciplina, o formato ou a situação.</p>';return}
  ops=q.o?mistura(q.o.map((t,i)=>({t,c:i===0}))):[{t:'Certo',c:q.g==='c'},{t:'Errado',c:q.g==='e'}];
  $('qcard').innerHTML=`<div class="small">Questão ${qi+1} de ${fila.length} · ${esc(D[q.d-1].titulo)}</div><p class="qtext">${esc(q.s)}</p>
  <div class="opts ${q.o?'':'ce'}">${ops.map((o,i)=>`<button class="opt" data-i="${i}">${q.o?`<b>${'ABCD'[i]}</b>`:''}<span>${esc(o.t)}</span></button>`).join('')}</div><div id="fb" aria-live="polite"></div>
  <div class="nav2"><button class="b" id="qa" ${qi?'':'disabled'}>Anterior</button><button class="b pri" id="qp">${qi+1<fila.length?'Próxima':'Recomeçar'}</button></div>`;
  $('qa').onclick=()=>{if(qi){qi--;questao()}};$('qp').onclick=passa;
  $('qcard').querySelector('.opts').onclick=e=>{const b=e.target.closest('.opt');if(b)responde(+b.dataset.i)};
}
function passa(){if(!fila.length)return;if(qi+1<fila.length){qi++;questao()}else filtra()}
function responde(i){
  if(resp!==null||!ops[i])return;resp=i;const q=fila[qi],c=ops[i].c;st.r[q.id]=c?1:0;salva();placar();erros();
  $('qcard').querySelectorAll('.opt').forEach((b,k)=>{b.disabled=true;if(ops[k].c)b.classList.add('ok');else if(k===i)b.classList.add('bad')});
  $('fb').innerHTML=`<div class="fb ${c?'ok':'bad'}"><strong>${c?'Você acertou.':'Resposta certa: '+esc(ops.find(o=>o.c).t)+'.'}</strong>${esc(q.c)}</div>`;
}
function placar(){
  const v=Q.filter(q=>q.id in st.r).map(q=>st.r[q.id]),a=v.filter(x=>x).length;
  $('sResp').textContent=`${v.length} de ${Q.length}`;$('sAc').textContent=a;$('sEr').textContent=v.length-a;$('sPct').textContent=v.length?Math.round(100*a/v.length)+'%':'–';
}
function erros(){
  const e=Q.filter(q=>st.r[q.id]===0);$('refazer').hidden=!e.length;
  $('revlist').innerHTML=e.length?e.map(q=>`<div class="card"><div class="small">${esc(D[q.d-1].titulo)}</div><p>${esc(q.s)}</p><p><b>${esc(q.o?q.o[0]:q.g==='c'?'Certo':'Errado')}.</b> ${esc(q.c)}</p></div>`).join(''):'<div class="card">Nada por aqui ainda. Quando você errar uma questão no treino, ela aparece com o comentário.</div>';
}
for(const i of['fDis','fTipo','fSit'])$(i).onchange=filtra;
$('shuf').onclick=()=>{mistura(fila);qi=0;questao()};
let certeza=0;$('zerar').onclick=()=>{if(!certeza){certeza=setTimeout(()=>{certeza=0;$('zerar').textContent='Zerar meu progresso'},4000);$('zerar').textContent='Toque de novo para zerar';return}clearTimeout(certeza);certeza=0;$('zerar').textContent='Zerar meu progresso';st.r={};salva();erros();filtra()};
$('refazer').onclick=()=>{$('fDis').value='';$('fTipo').value='';$('fSit').value='erradas';filtra();location.hash='treino'};

/* ---------- navegacao ---------- */
let aba='aula';
function rota(){
  const h=location.hash.slice(1),m=/^aula-(\d+)$/.exec(h);
  aba=['resumo','treino','erros'].includes(h)?h:'aula';
  if(aba!=='aula'&&tocando)para();
  if(m&&D[m[1]-1]&&+m[1]!==st.d)abre(+m[1]);
  for(const b of document.querySelectorAll('[role=tab]')){const on=b.dataset.tab===aba;b.setAttribute('aria-selected',on);$(b.dataset.tab).hidden=!on}
  if(aba==='erros')erros();
}
document.querySelector('nav').onclick=e=>{const b=e.target.closest('[data-tab]');if(b){location.hash=b.dataset.tab==='aula'?'aula-'+st.d:b.dataset.tab;scrollTo(0,0)}};
addEventListener('hashchange',rota);
addEventListener('keydown',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))return;
  const bt=e.target.tagName==='BUTTON';
  if(aba==='aula'){
    if(e.key==='ArrowRight'){e.preventDefault();pula(s+1)}else if(e.key==='ArrowLeft'){e.preventDefault();pula(s-1)}
    else if(e.key===' '&&!bt){e.preventDefault();$('play').click()}
  }else if(aba==='treino'){
    const q=fila[qi],k=e.key.toLowerCase();if(!q)return;
    if(e.key==='Enter'&&!bt&&resp!==null)passa();
    else if(!q.o){if(k==='c')responde(0);if(k==='e')responde(1)}
    else if('abcd'.includes(k)&&k.length===1)responde('abcd'.indexOf(k));
  }
});
const tot=Object.values(AUD).reduce((a,x)=>a+x.fim,0)/60,hora=tot?` em ${Math.floor(tot/60)}h${String(Math.round(tot%60)).padStart(2,'0')}`:'';
$('sub').textContent=`${D.reduce((a,x)=>a+x.slides.length,0)} slides narrados${hora}, um jogo por disciplina, resumo e ${Q.length} questões comentadas.`;
/* usado por gravar_videos.py */
window.cena=(d,ns,nf)=>{document.body.classList.add('gravar');if(st.d!==d||!$('corpo').firstChild)abre(d);s=ns;f=nf;desenha()};
const mm=/^#aula-(\d+)$/.exec(location.hash);if(mm&&D[mm[1]-1])st.d=+mm[1];
abre(st.d);filtra();erros();rota();
if('speechSynthesis'in window)speechSynthesis.getVoices();
}
