// Gera um MP4 por disciplina a partir do site ja narrado (curso/gravar.py).
//   node curso/gravar_videos.js site-curso videos [disciplina]
// Precisa de playwright e ffmpeg.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const [site, saida, so] = [path.resolve(process.argv[2]), path.resolve(process.argv[3]), +process.argv[4] || 0];
  fs.mkdirSync(saida, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file://' + site + '/index.html');
  await p.evaluate(() => document.fonts.ready);
  const audio = await p.evaluate(() => CURSO.audio);
  for (const d of so ? [so] : Object.keys(audio).map(Number)) {
    const nn = String(d).padStart(2, '0'), tmp = fs.mkdtempSync(path.join(saida, '.q' + nn + '-'));
    const { t, fim } = audio[d], cenas = [];
    t.forEach((fr, s) => fr.forEach((ini, f) => cenas.push([s, f, ini])));
    let lista = '', n = 0;
    for (const [i, [s, f, ini]] of cenas.entries()) {
      await p.evaluate(a => cena(...a), [d, s, f]);
      const img = path.join(tmp, `${n++}.png`);
      await p.screenshot({ path: img });
      lista += `file '${img}'\nduration ${((cenas[i + 1]?.[2] ?? fim) - (i ? ini : 0)).toFixed(2)}\n`;
    }
    lista += `file '${path.join(tmp, n - 1 + '.png')}'\n`;
    fs.writeFileSync(path.join(tmp, 'l.txt'), lista);
    const mp4 = path.join(saida, `disciplina-${nn}.mp4`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'l.txt'),
      '-i', path.join(site, 'audio', nn + '.mp3'), '-r', '10', '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage',
      '-crf', '24', '-g', '100', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-shortest', '-movflags', '+faststart', mp4]);
    fs.rmSync(tmp, { recursive: true });
    console.log(mp4);
  }
  await b.close();
})();
