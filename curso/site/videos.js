/* Aba Videos: um mp4 por disciplina, com capitulos. So aparece se houver videos/NN.mp4. */
const videos=(()=>{
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),D=CURSO.disciplinas,V=CURSO.videos||{},CHAVE='engia-videos';
let pos={},atual=0,v,baixando=null,url='';try{pos=JSON.parse(localStorage.getItem(CHAVE)||'{}')||{}}catch{}
const salva=()=>{try{localStorage.setItem(CHAVE,JSON.stringify(pos))}catch{}};
const nn=n=>String(n).padStart(2,'0'),rel=s=>{s=Math.floor(s);return`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`},diz=t=>{$('vAviso').textContent=t};
const ns=Object.keys(V).map(Number);
function pinta(){
  $('vLista').innerHTML=ns.map(n=>{const p=pos[n]||0;return`<li><button data-v="${n}" aria-current="${n===atual}"><img src="videos/${nn(n)}.jpg" alt="" loading="lazy" width="320" height="180"><span><b>${n}. ${esc(D[n-1].titulo)}</b><small>${rel(V[n].fim)}${p>5?p>V[n].fim-15?' · visto':` · parou em ${rel(p)}`:''}</small></span></button></li>`}).join('');
}
function marca(){let j=-1;V[atual].cap.forEach((c,i)=>{if(v.currentTime>=c[0]-.3)j=i});$('vCap').querySelectorAll('button').forEach((b,i)=>{b.toggleAttribute('data-ja',i===j)})}
/* Sem pedidos parciais no servidor, o navegador nao avanca: baixa o video inteiro e toca da memoria. */
async function inteiro(seg,toca){
  const n=atual;if(baixando?.n===n){baixando.seg=seg;baixando.toca=toca;return}
  baixando?.c.abort();const b=baixando={n,c:new AbortController(),seg,toca};
  try{
    const r=await fetch(`videos/${nn(n)}.mp4`,{signal:b.c.signal});if(!r.ok||!r.body)throw 0;
    const l=r.body.getReader(),ps=[];let k=0;
    for(;;){const{done,value}=await l.read();if(done)break;ps.push(value);k+=value.length;if(n===atual)diz(`Carregando o vídeo: ${Math.round(k/1e6)} de ${Math.round(V[n].b/1e6)} MB`)}
    if(n!==atual)return;
    const x=new Blob(ps,{type:'video/mp4'});if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(x);v.src=url;
    v.onloadedmetadata=()=>{v.currentTime=b.seg;diz('');if(b.toca)v.play().catch(()=>{})};
  }catch(e){if(e?.name!=='AbortError'&&n===atual)diz('Não consegui carregar este vídeo. Verifique a conexão e toque nele de novo.')}
  finally{if(baixando===b)baixando=null}
}
const avanca=()=>v.src.startsWith('blob:')||(v.seekable.length&&v.seekable.end(v.seekable.length-1)>1);
function vaiPara(seg,toca){
  if(v.readyState<1){v.addEventListener('loadedmetadata',()=>vaiPara(seg,false),{once:true});if(toca)v.play().catch(()=>{});return}
  if(seg>.5&&!avanca()){inteiro(seg,toca);return}
  v.currentTime=seg;if(toca)v.play().catch(()=>{});
}
function escolhe(n,toca){
  if(n===atual)return;
  atual=n;baixando?.c.abort();baixando=null;if(url){URL.revokeObjectURL(url);url=''}diz('');
  v.onloadedmetadata=null;v.poster=`videos/${nn(n)}.jpg`;v.src=`videos/${nn(n)}.mp4`;
  const p=pos[n]||0;if(p>5&&p<V[n].fim-15)vaiPara(p,toca);else if(toca)v.play().catch(()=>{});
  $('vTit').textContent=`${n}. ${D[n-1].titulo}`;
  $('vCap').innerHTML=V[n].cap.map(c=>`<li><button data-t="${c[0]}"><span>${esc(c[1])}</span><small>${rel(c[0])}</small></button></li>`).join('');
  $('vAula').href='#aula-'+n;const q=ns[ns.indexOf(n)+1];$('vProx').hidden=!q;if(q)$('vProx').href='#video-'+q;
  pinta();marca();
}
function monta(){
  $('videos').innerHTML=`<div class="vsala"><div><video id="v" controls playsinline preload="metadata"></video><p class="aviso" id="vAviso" role="status"></p>
   <div class="cabec"><h2 id="vTit"></h2><div class="nav2"><a class="b" id="vAula">Abrir a aula</a><a class="b pri" id="vProx">Próximo vídeo</a></div></div>
   <h3>Capítulos</h3><ol class="vcap" id="vCap"></ol></div><ul class="vlista" id="vLista"></ul></div>`;
  v=$('v');let ult=0;
  v.ontimeupdate=()=>{marca();if(Math.abs(v.currentTime-ult)>4&&!v.seeking&&v.currentTime>0){ult=v.currentTime;pos[atual]=Math.floor(ult);salva()}};
  v.onpause=()=>{if(v.currentTime>0){pos[atual]=Math.floor(v.currentTime);salva();pinta()}};
  v.onended=()=>{pos[atual]=Math.floor(V[atual].fim);salva();pinta()};
  v.onerror=()=>{if(v.src&&!v.src.startsWith('blob:'))inteiro(pos[atual]||0,false);else if(v.src)diz('Este navegador não conseguiu tocar o vídeo.')};
  $('vLista').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;const n=+b.dataset.v;if(n===atual){v.play().catch(()=>{});return}escolhe(n,true);location.hash='video-'+n;v.scrollIntoView({block:'nearest'})};
  $('vCap').onclick=e=>{const b=e.target.closest('[data-t]');if(b){vaiPara(+b.dataset.t+.05,true);v.scrollIntoView({block:'nearest'})}};
}
return{tem:n=>n?!!V[n]:ns.length>0,para:()=>v?.pause(),abre(n){if(!ns.length)return;if(!v)monta();escolhe(V[n]?n:atual||ns[0],false)}};
})();
