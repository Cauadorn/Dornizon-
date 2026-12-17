// Confere viúva: linha com uma palavra só em texto corrido (p, li, cartão, pílula) de mais de uma linha.
// Uso: node conferir-viuva.js <arquivo.html> [largura altura]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [arq, w = '6480', h = '1350'] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h } });
  await p.goto('file://' + path.resolve(arq));
  await p.waitForFunction(() => window.READY === true || !('READY' in window), null, { timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(300);
  const achados = await p.evaluate(() => {
    const SEL = 'p, li, .cartao, .cartao > div, .pilula';
    const out = [];
    document.querySelectorAll(SEL).forEach((el) => {
      const pal = [];
      const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      for (let n; (n = tw.nextNode());) {
        if (n.parentElement.closest(SEL) !== el) continue;
        const re = /[^\s\u00a0]+/g;
        for (let m; (m = re.exec(n.data));) {
          const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
          const rs = [...r.getClientRects()].filter((x) => x.width > 0);
          if (rs.length) pal.push({ t: m[0], y: Math.round(rs[0].top), h: rs[0].height });
        }
      }
      const linhas = [];
      pal.forEach((x) => { const l = linhas.find((l) => Math.abs(l.y - x.y) < x.h * 0.5); l ? l.p.push(x.t) : linhas.push({ y: x.y, p: [x.t] }); });
      if (linhas.length < 2) return;
      linhas.forEach((l, i) => { if (l.p.length === 1) out.push(`"${linhas.map((l) => l.p.join(' ')).join(' ⏎ ')}" (linha ${i + 1}: "${l.p[0]}")`); });
    });
    return out;
  });
  await b.close();
  if (!achados.length) console.log('nenhuma viúva (linha com uma palavra só)');
  else { console.log('viúva:'); achados.forEach((x) => console.log(' -', x)); process.exitCode = 1; }
})();
