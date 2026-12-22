// Captura as figuras desenhadas em HTML (ferramentas/figuras/*.html) para figuras/*.png.
// Largura de layout de 1454 px e deviceScaleFactor 2: 2908 px, cerca de 550 dpi na largura do texto.
// Uso, a partir de livro-devsecops/:  node ferramentas/figuras/capturar.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const RAIZ = path.resolve(__dirname, '..', '..');
const DIR = path.join(RAIZ, 'ferramentas', 'figuras');

(async () => {
  const b = await chromium.launch();
  for (const f of fs.readdirSync(DIR).filter((n) => n.endsWith('.html')).sort()) {
    const p = await b.newPage({ viewport: { width: 1454, height: 800 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(DIR, f));
    await p.evaluate(() => document.fonts.ready);
    // cada figura fixa largura e altura no <body>; captura exatamente essa caixa
    const caixa = await p.locator('body').boundingBox();
    await p.setViewportSize({ width: 1454, height: Math.ceil(caixa.height) });
    const saida = path.join(RAIZ, 'figuras', f.replace(/\.html$/, '.png'));
    await p.locator('body').screenshot({ path: saida });
    console.log(f, '->', path.basename(saida), `${caixa.width}x${caixa.height} css`);
    await p.close();
  }
  await b.close();
})();
