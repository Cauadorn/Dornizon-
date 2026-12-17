// Exporta o carrossel: entrega/wishlist-2027-01..07.png + entrega/visao-geral.jpg
// uso: node render.mjs
import { chromium } from '/opt/node-tools/node_modules/playwright/index.mjs';
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';

const dir = path.dirname(fileURLToPath(import.meta.url));
const saida = path.join(dir, '..', 'entrega');
fs.mkdirSync(saida, { recursive: true });

const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
const p = await b.newPage({ viewport: { width: 7560, height: 1350 }, deviceScaleFactor: 1 });
await p.goto('file://' + path.join(dir, 'carrossel.html'));
await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
console.log((await p.evaluate(() => window.CENTRO)).join('\n')); console.log('largura txt iphone', await p.evaluate(() => { const r=document.getElementById('txt-iphone').getBoundingClientRect(); return [r.left-2160, r.right-2160]; }));
await p.waitForTimeout(300);
for (let i = 0; i < 7; i++) {
  const n = String(i + 1).padStart(2, '0');
  await p.screenshot({ path: path.join(saida, `wishlist-2027-${n}.png`), clip: { x: i * 1080, y: 0, width: 1080, height: 1350 } });
}
await p.setViewportSize({ width: 7560, height: 1350 });
await p.screenshot({ path: path.join(saida, 'visao-geral.jpg'), type: 'jpeg', quality: 80, clip: { x: 0, y: 0, width: 7560, height: 1350 } });
await b.close();
console.log('ok');
