// Captura a vinheta quadro a quadro e monta o MP4 com ffmpeg.
// uso: node vinheta.js <h|v> <abertura|encerramento> <segundos> <saida.mp4>
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

(async () => {
  const [, , formato, tipo, segs, saida] = process.argv;
  const [w, h] = formato === 'h' ? [1920, 1080] : [1080, 1920];
  const fps = 30, n = Math.round(+segs * fps);
  const dir = path.join(__dirname, 'build', `quadros-${tipo}-${formato}`);
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.goto('file://' + path.join(__dirname, 'vinheta.html') + `?f=${formato}&t=${tipo}`, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.irPara(t), i / fps);
    await page.screenshot({ path: path.join(dir, `q${String(i).padStart(4, '0')}.png`) });
  }
  await browser.close();
  fs.mkdirSync(path.dirname(saida), { recursive: true });
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(fps), '-i', path.join(dir, 'q%04d.png'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', saida]);
  console.log('vinheta:', saida, n, 'quadros');
})();
