// Exporta o carrossel animado: entrega/animado/wishlist-2027-01..07.mp4 (1080x1350, 30 fps, 6 s em loop)
// uso: node video.mjs
import { chromium } from '/opt/node-tools/node_modules/playwright/index.mjs';
import path from 'node:path';
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const dir = path.dirname(fileURLToPath(import.meta.url));
const saida = path.join(dir, '..', 'entrega', 'animado');
const quadros = process.env.QUADROS || '/tmp/ems-quadros';
const FPS = 30, DUR = 6, N = FPS * DUR;
fs.mkdirSync(saida, { recursive: true });

const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
const p = await b.newPage({ viewport: { width: 7560, height: 1350 }, deviceScaleFactor: 1 });
await p.goto('file://' + path.join(dir, 'carrossel.html'));
await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
const so = process.argv[2] ? [Number(process.argv[2]) - 1] : [0, 1, 2, 3, 4, 5, 6];
for (const i of so) {
  const n = String(i + 1).padStart(2, '0');
  const pasta = path.join(quadros, n);
  fs.rmSync(pasta, { recursive: true, force: true }); fs.mkdirSync(pasta, { recursive: true });
  for (let f = 0; f < N; f++) {
    const t = (f / FPS) * 1000;
    await p.evaluate((t) => { for (const a of document.getAnimations()) { a.pause(); a.currentTime = t + 60000; } }, t);
    await p.screenshot({ path: path.join(pasta, `${String(f).padStart(4, '0')}.png`), clip: { x: i * 1080, y: 0, width: 1080, height: 1350 } });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(pasta, '%04d.png'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', path.join(saida, `wishlist-2027-${n}.mp4`)]);
  fs.rmSync(pasta, { recursive: true, force: true });
  console.log('lâmina', n, 'ok');
}
await b.close();
