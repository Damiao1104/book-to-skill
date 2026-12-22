// Gera a capa do ebook (JPG 1600x2560) e a capa completa de impressão KDP (PDF).
// Uso, a partir de livro-devsecops/:  node ferramentas/capa/gerar_capa.js <paginas_do_miolo>
// Lombada KDP, papel branco, miolo P&B: paginas x 0,002252 pol. Sangria 0,125 pol.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const RAIZ = path.resolve(__dirname, '..', '..');
fs.mkdirSync(path.join(RAIZ, 'capa', 'v2'), { recursive: true });
const DIR_FONTES = path.join(RAIZ, 'estilo', 'fontes');
// fontes embutidas como data: URL (setContent não carrega file://)
const fonte = (n) => 'data:font/ttf;base64,' + fs.readFileSync(path.join(DIR_FONTES, n)).toString('base64');
const paginas = parseInt(process.argv[2] || '0', 10);
if (!paginas) { console.error('informe o número de páginas do miolo'); process.exit(2); }

const TRIM_W = 6.69, TRIM_H = 9.61, BLEED = 0.125;
const LOMBADA = +(paginas * 0.002252).toFixed(3);
const W = BLEED + TRIM_W + LOMBADA + TRIM_W + BLEED;
const H = BLEED + TRIM_H + BLEED;

const fontes = `
@font-face{font-family:Inter;src:url(${fonte('Inter-400.ttf')});font-weight:400}
@font-face{font-family:Inter;src:url(${fonte('Inter-600.ttf')});font-weight:600}
@font-face{font-family:Inter;src:url(${fonte('Inter-800.ttf')});font-weight:800}
@font-face{font-family:SSerif;src:url(${fonte('SourceSerif4-400.ttf')});font-weight:400}
@font-face{font-family:JMono;src:url(${fonte('JetBrainsMono-400.ttf')});font-weight:400}`;

// Motivo gráfico (v2): escudo com verificação sobre o pipeline, cada estágio com seu ponto de verificação.
function escudo() {
  return `<svg viewBox="0 0 600 680" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="gE" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#1f5585" stop-opacity=".55"/><stop offset="1" stop-color="#0d2238" stop-opacity=".15"/></linearGradient>
    <filter id="brilho" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="18"/></filter>
  </defs>
  <path d="M300 30 L540 115 V330 C540 480 440 590 300 650 C160 590 60 480 60 330 V115 Z" fill="none" stroke="#3d7fb8" stroke-width="22" opacity=".45" filter="url(#brilho)"/>
  <path d="M300 30 L540 115 V330 C540 480 440 590 300 650 C160 590 60 480 60 330 V115 Z" fill="url(#gE)" stroke="#7fb3d9" stroke-width="9"/>
  <path d="M300 92 L486 158 V332 C486 450 408 536 300 584 C192 536 114 450 114 332 V158 Z" fill="none" stroke="#2f5d86" stroke-width="3"/>
  <path d="M200 340 l70 78 l140 -160" fill="none" stroke="#e07a35" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>`;
}
function motivo(larg) {
  const est = ['código', 'build', 'artefato', 'implantação', 'execução', 'IA'];
  const passo = larg / (est.length - 1);
  let s = `<svg viewBox="-70 -40 ${larg + 140} 140" xmlns="http://www.w3.org/2000/svg">`;
  s += `<line x1="0" y1="20" x2="${larg}" y2="20" stroke="#3d6f9c" stroke-width="5"/>`;
  est.forEach((e, i) => {
    const x = i * passo, cor = i === est.length - 1 ? '#e07a35' : '#7fb3d9';
    s += `<circle cx="${x}" cy="20" r="24" fill="#0d2238" stroke="${cor}" stroke-width="5"/>`;
    s += `<path d="M${x - 10} 20 l7 8 l14 -16" fill="none" stroke="${cor}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
    s += `<text x="${x}" y="88" fill="#b9cde0" font-family="JMono" font-size="31" text-anchor="middle">${e}</text>`;
  });
  return s + '</svg>';
}

const frente = (escala) => `
<div class="frente" style="font-size:${escala}px">
  <div class="topo">DEVSECOPS · SEGURANÇA DE SOFTWARE · IA</div>
  <h1>DevSecOps<br>em Profundidade</h1>
  <div class="barra"></div>
  <p class="sub">Do pipeline seguro à IA confiável: proteja e comprove a segurança do seu software</p>
  <div class="escudo">${escudo()}</div>
  <div class="motivo">${motivo(1000)}</div>
  <div class="selo"><span>COM LABORATÓRIOS PRÁTICOS</span> sete módulos · código executável</div>
  <div class="autor">Damião dos Santos</div>
</div>`;

const css = (escala) => `${fontes}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0d2238;color:#fff}
.frente{position:relative;width:100%;height:100%;padding:9% 10% 8%;
  background:radial-gradient(120% 70% at 85% 10%,#1d4a72 0%,#0d2238 55%,#081626 100%);display:flex;flex-direction:column}
.topo{font:600 1.05em Inter;letter-spacing:.22em;color:#e07a35}
h1{font:800 6.2em/1.02 Inter;letter-spacing:-.02em;margin-top:.9em;color:#fff}
.barra{width:22%;height:.32em;background:#e07a35;margin:1.2em 0 1.1em}
.sub{font:400 2.25em/1.3 SSerif;color:#e6eef6;max-width:96%}
.escudo{flex:1;display:flex;align-items:center;justify-content:center;min-height:0;padding:1.4em 0 .6em}
.escudo svg{height:100%;max-height:27em;display:block}
.motivo{margin-bottom:1.6em}
.motivo svg{width:100%;display:block}
.selo{font:400 1.15em JMono;color:#b9cde0;margin-bottom:2em;display:flex;align-items:center;gap:1em}
.selo span{font:800 1em Inter;letter-spacing:.08em;color:#0d2238;background:#e07a35;padding:.45em .8em;border-radius:.3em}
.autor{font:600 2em Inter;color:#fff;border-top:1px solid #2f5d86;padding-top:.8em}
`;

const htmlEbook = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css(26)}
html,body{width:1600px;height:2560px}</style></head><body>${frente(26)}</body></html>`;

const contra = `
<div class="contra">
  <h2>Segurança que se demonstra, não que se declara.</h2>
  <p>Um scanner que não encontra nada não prova que o software é seguro. Um pipeline verde não prova que o controle funciona. Este livro ensina a fazer a pergunta técnica certa, escolher um controle proporcional ao risco, produzir evidência e reconhecer o que essa evidência não demonstra.</p>
  <p>São sete módulos, do pipeline à IA: fundamentos e modelagem de ameaças, infraestrutura e nuvem, aplicações e APIs, detecção e resposta, conformidade e governança, segurança de sistemas de IA e, por fim, um único serviço executado de ponta a ponta, onde todas as camadas precisam encaixar.</p>
  <p class="lista-t">Você vai aprender a:</p>
  <ul>
    <li>proteger Terraform, contêineres e Kubernetes com políticas como código e artefatos assinados</li>
    <li>encontrar e priorizar vulnerabilidades com SAST, DAST, análise de dependências, EPSS, KEV e VEX</li>
    <li>detectar e responder com SIEM, detecção como código e recuperação testada</li>
    <li>produzir evidência para ISO 27001, SOC 2 e LGPD</li>
    <li>defender LLMs, pipelines de ML, agentes com MCP e assistentes de código</li>
  </ul>
  <p>Os laboratórios estão em um repositório público, com testes automatizados e um roteiro que valida tudo. O registro de validação informa o que foi executado, com quais versões, e o que ficou de fora.</p>
  <p class="publico"><b>Para quem é:</b> desenvolvedores, engenheiros de plataforma e profissionais de segurança que já escrevem código ou operam serviços. Não é um curso de programação do zero.</p>
  <div class="autor-c"><b>Damião dos Santos</b> é engenheiro de software e pós-graduado em Segurança da Informação. Trabalha entre a engenharia, que responde pelo prazo, e a segurança, que pede a prova de que o controle funciona.</div>
  <div class="codigo">Área reservada ao código de barras</div>
</div>`;

const htmlKdp = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css(0)}
@page{size:${W}in ${H}in;margin:0}
html,body{width:${W}in;height:${H}in}
.folha{display:flex;width:${W}in;height:${H}in;background:#0d2238}
.contra-w{width:${BLEED + TRIM_W}in;height:100%;padding:${BLEED}in 0 ${BLEED}in ${BLEED}in}
.lombada{width:${LOMBADA}in;height:100%;background:#081626;display:flex;align-items:center;justify-content:center;
  border-left:1px solid #1d4a72;border-right:1px solid #1d4a72}
.lombada span{writing-mode:vertical-rl;font:800 ${Math.min(0.34, LOMBADA * 0.42)}in Inter;color:#fff;white-space:nowrap}
.lombada em{font:600 ${Math.min(0.22, LOMBADA * 0.3)}in Inter;color:#e07a35;font-style:normal;margin-top:.5in}
.frente-w{width:${TRIM_W + BLEED}in;height:100%;padding:${BLEED}in ${BLEED}in ${BLEED}in 0}
.frente-w .frente{font-size:${(TRIM_W * 96) / 1600 * 26 * 1.0}px}
.contra{height:100%;padding:.55in .5in .45in .6in;color:#d6e3ee;font:400 10.5pt/1.45 SSerif;position:relative}
.contra h2{font:800 17pt/1.15 Inter;color:#fff;margin-bottom:14pt}
.contra p{margin-bottom:9pt}
.contra ul{margin:2pt 0 9pt 14pt;font:400 9pt/1.45 Inter;color:#b9cde0}
.contra li{margin-bottom:2pt}
.lista-t{font:600 9.5pt Inter;color:#fff;margin-bottom:3pt!important}
.publico{font:400 9.5pt/1.4 Inter;color:#d6e3ee}
.publico b{color:#e07a35}
.autor-c{font:400 9pt/1.4 Inter;color:#9fb8cf;border-top:1px solid #2f5d86;padding-top:9pt;max-width:3.4in}
.autor-c b{color:#fff}
.codigo{position:absolute;right:.25in;bottom:.25in;width:2in;height:1.2in;background:#fff;color:#999;
  font:400 7pt Inter;display:flex;align-items:center;justify-content:center}
</style></head><body><div class="folha">
<div class="contra-w">${contra}</div>
<div class="lombada"><span>DevSecOps em Profundidade<em>  Damião dos Santos</em></span></div>
<div class="frente-w">${frente((TRIM_W * 96) / 1600 * 26)}</div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 2560 }, deviceScaleFactor: 1 });
  await p.setContent(htmlEbook, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(RAIZ, 'capa', 'v2', 'capa-ebook.jpg'), type: 'jpeg', quality: 92 });
  const q = await b.newPage();
  await q.setContent(htmlKdp, { waitUntil: 'load' });
  await q.evaluate(() => document.fonts.ready);
  await q.pdf({ path: path.join(RAIZ, 'capa', 'v2', 'capa-kdp.pdf'), width: `${W}in`, height: `${H}in`, printBackground: true, pageRanges: '1' });
  await b.close();
  // O Chromium arredonda o tamanho da página; fixa a MediaBox no valor exato da KDP
  // (o excedente, menos de 0,01 pol, sai da sangria direita, sem conteúdo).
  require('child_process').execFileSync('python3', ['-I', '-c',
    'import sys\nfrom pypdf import PdfReader, PdfWriter\nr=PdfReader(sys.argv[1]);w=PdfWriter()\n' +
    'for pg in r.pages:\n  pg.mediabox.upper_right=(float(sys.argv[2]),float(sys.argv[3]));pg.cropbox=pg.mediabox;w.add_page(pg)\n' +
    'w.write(sys.argv[1])', path.join(RAIZ, 'capa', 'v2', 'capa-kdp.pdf'), String(W * 72), String(H * 72)]);
  fs.writeFileSync(path.join(RAIZ, 'capa', 'v2', 'LEIA-ME.txt'),
`Capa gerada para miolo de ${paginas} páginas (papel branco, P&B).
Lombada: ${LOMBADA} pol. Capa completa: ${W.toFixed(3)} x ${H.toFixed(3)} pol, sangria de ${BLEED} pol.
Se o número de páginas mudar, gere de novo: node ferramentas/capa/gerar_capa.js <paginas>
Confira o resultado com o Cover Calculator do KDP antes de enviar.
O retângulo branco da contracapa marca onde o KDP imprime o código de barras; com ISBN próprio, substitua-o.
`);
  console.log('capa ok', { paginas, LOMBADA, W, H });
})();
