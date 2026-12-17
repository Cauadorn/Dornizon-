// Exporta as lâminas com o Chromium do Playwright.
// uso: node render.mjs                  -> ../entrega/lamina-01..08.png + visao-geral.jpg
//      node render.mjs --saida previa   -> em ../previa/
//      node render.mjs --video          -> também lamina-0X.mp4 (8 s, 30 fps) das lâminas com animação
import { createRequire } from 'node:module';
import http from 'node:http';
import path from 'node:path';
import fs from 'node:fs';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const dir = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const N = 6, W = 1080, H = 1350;
const saida = path.join(dir, '..', opt('--saida', 'entrega'));
fs.mkdirSync(saida, { recursive: true });

const tipos = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.jpg': 'image/jpeg', '.png': 'image/png', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml' };
const server = http.createServer((req, res) => {
  const p = path.join(dir, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(dir) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': tipos[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
}).listen(0);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: N * W, height: H }, deviceScaleFactor: 1 });
page.on('pageerror', (e) => console.error('erro na página:', e.message));
page.on('requestfailed', (r) => console.error('falhou:', r.url()));
await page.goto(`http://127.0.0.1:${server.address().port}/carrossel.html${args.includes('--guia') ? '?guia' : ''}`);
await page.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
// para a foto parada: congela as animações num instante bonito (vela acesa)
const congela = (ms) => page.evaluate((t) => document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t; }), ms);
await congela(2600);
for (let k = 0; k < N; k++) {
  await page.screenshot({ path: path.join(saida, `lamina-${String(k + 1).padStart(2, '0')}.png`), clip: { x: k * W, y: 0, width: W, height: H } });
}
await page.screenshot({ path: path.join(saida, 'visao-geral.jpg'), type: 'jpeg', quality: 86, clip: { x: 0, y: 0, width: N * W, height: H } });
if (args.includes('--video')) {
  const FPS = 30, CICLO = 4000;
  // lâminas com algo animado e visível dentro delas
  const lista = await page.evaluate(() => {
    const lams = [...document.querySelectorAll('.lamina')];
    const ks = new Set();
    document.getAnimations().forEach((a) => {
      const el = a.effect && a.effect.target; if (!el) return;
      const l = el.closest('.lamina'); const r = el.getBoundingClientRect(), b = l.getBoundingClientRect();
      if (r.right > b.left + 4 && r.left < b.right - 4) ks.add(lams.indexOf(l));
    });
    return [...ks].sort((x, y) => x - y);
  });
  for (const k of lista) {
    const base = path.join(saida, `lamina-${String(k + 1).padStart(2, '0')}`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'slow', '-movflags', '+faststart', base + '-ciclo.mp4']);
    for (let f = 0; f < (CICLO / 1000) * FPS; f++) {
      await congela((f * 1000) / FPS);
      const buf = await page.screenshot({ type: 'jpeg', quality: 95, clip: { x: k * W, y: 0, width: W, height: H } });
      if (!ff.stdin.write(buf)) await new Promise((ok) => ff.stdin.once('drain', ok));
    }
    ff.stdin.end(); await new Promise((ok) => ff.on('close', ok));
    await new Promise((ok) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-stream_loop', '1', '-i', base + '-ciclo.mp4', '-c', 'copy', base + '.mp4']).on('close', ok));
    fs.rmSync(base + '-ciclo.mp4');
    console.log('vídeo', base + '.mp4');
  }
}
await browser.close();
server.close();
console.log('ok', saida);
