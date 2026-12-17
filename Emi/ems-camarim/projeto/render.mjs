// Renderiza a faixa do carrossel e corta em 6 lâminas 1080 × 1350.
// uso: node render.mjs
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { fileURLToPath } from 'url';
import path from 'path';
import fs from 'fs';

const aqui = path.dirname(fileURLToPath(import.meta.url));
const saida = path.join(aqui, '..', 'entrega');
fs.mkdirSync(saida, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 6480, height: 1350 }, deviceScaleFactor: 1 });
await page.goto('file://' + path.join(aqui, 'carrossel.html'));
await page.waitForFunction(() => window.READY === true, null, { timeout: 30000 });
await page.waitForTimeout(300);
await page.locator('#faixa').screenshot({ path: path.join(saida, 'visao-geral.png') });
for (let i = 0; i < 6; i++) {
  await page.screenshot({
    path: path.join(saida, `lamina-0${i + 1}.png`),
    clip: { x: i * 1080, y: 0, width: 1080, height: 1350 },
  });
}
await browser.close();
console.log('ok', saida);
