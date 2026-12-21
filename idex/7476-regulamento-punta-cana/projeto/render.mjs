// Exporta o regulamento em PDF (1920x1080 por página) e PNGs de conferência.
// uso: node render.mjs
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';

const dir = path.dirname(fileURLToPath(import.meta.url));
const saida = path.join(dir, '..', 'entrega');
const prev = path.join(dir, 'previews');
fs.mkdirSync(saida, { recursive: true });
fs.mkdirSync(prev, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
await page.goto('file://' + path.join(dir, 'regulamento.html'));
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(300);

const nome = '#7476 - Regulamento atualizado Campanha Punta Cana [IDEX] - PDF 1920x1080.pdf';
await page.pdf({ path: path.join(saida, nome), width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });

const s = await page.$$('section.s');
for (let i = 0; i < s.length; i++) {
  await s[i].screenshot({ path: path.join(prev, `lamina-${String(i + 1).padStart(2, '0')}.png`) });
}
await browser.close();
console.log('ok', s.length, 'lâminas');
