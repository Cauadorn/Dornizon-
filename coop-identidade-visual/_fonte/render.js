// Renderizador da CO-OP.
//   node render.js elementos <pagina.html> <pasta-saida> [escala]
//       -> salva cada [data-out] como PNG transparente + manifesto.json
//   node render.js pagina <pagina.html> <saida.png> <largura> <altura> [escala] [transparente]
//   node render.js paginas <pagina.html> <pasta-saida> <largura> <altura> [escala]
//       -> cada .pagina[data-out] vira um PNG do tamanho indicado
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [, , modo, html, saida, a, b, c, d] = process.argv;
  const browser = await chromium.launch();
  const url = 'file://' + path.resolve(html);
  if (modo === 'elementos') {
    const escala = +(a || 2);
    const page = await browser.newPage({ viewport: { width: 2400, height: 1600 }, deviceScaleFactor: escala });
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    fs.mkdirSync(saida, { recursive: true });
    const els = await page.$$('[data-out]');
    const manifesto = [];
    for (const el of els) {
      const info = await el.evaluate(e => ({ ...e.dataset }));
      await el.screenshot({ path: path.join(saida, info.out + '.png'), omitBackground: true });
      manifesto.push(info);
    }
    fs.writeFileSync(path.join(saida, 'manifesto.json'), JSON.stringify(manifesto, null, 1));
    console.log('elementos:', els.length);
  } else if (modo === 'pagina') {
    const [w, h, escala, transp] = [+a, +b, +(c || 1), d === '1'];
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: escala });
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    await page.screenshot({ path: saida, omitBackground: transp });
    console.log('pagina:', saida);
  } else if (modo === 'paginas') {
    const [w, h, escala] = [+a, +b, +(c || 1)];
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: escala });
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    fs.mkdirSync(saida, { recursive: true });
    const els = await page.$$('.pagina[data-out]');
    for (const el of els) {
      const info = await el.evaluate(e => ({ ...e.dataset }));
      const transp = info.transparente === '1';
      await el.screenshot({ path: path.join(saida, info.out + '.png'), omitBackground: transp });
    }
    console.log('paginas:', els.length);
  }
  await browser.close();
})();
