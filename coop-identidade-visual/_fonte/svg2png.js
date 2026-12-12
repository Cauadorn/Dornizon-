// Converte todos os SVG de uma pasta em PNG transparente com largura fixa.
// uso: node svg2png.js <pasta-svg> <pasta-png> [largura]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [, , dirIn, dirOut, largura = '2400'] = process.argv;
  fs.mkdirSync(dirOut, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 800, height: 800 } });
  for (const f of fs.readdirSync(dirIn).filter(f => f.endsWith('.svg')).sort()) {
    const svg = fs.readFileSync(path.join(dirIn, f), 'utf8');
    const vb = svg.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
    const w = +largura, h = Math.round(w * vb[3] / vb[2]);
    await page.setViewportSize({ width: w, height: h });
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg.replace(/width="[^"]+" height="[^"]+"/, `width="${w}" height="${h}"`)}</body></html>`);
    await page.screenshot({ path: path.join(dirOut, f.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
  }
  await browser.close();
  console.log('png:', fs.readdirSync(dirOut).length);
})();
