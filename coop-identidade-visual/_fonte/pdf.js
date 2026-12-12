// Gera o PDF do brand book:  node pdf.js brandbook.html ../00-brandbook/coop-brandbook.pdf
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [, , html, saida] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('file://' + path.resolve(html), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
  await page.waitForTimeout(500);
  await page.pdf({ path: saida, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true,
                   margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await browser.close();
  console.log('pdf:', saida);
})();
