// Confere a margem de 90px: lista texto e elementos de conteúdo que saem da área 90..990 x 90..1260 de cada lâmina.
// Ignora o que sangra de propósito (fundos, estrelas de ligação, o presente que atravessa o corte 1|2).
import { createRequire } from 'node:module';
import http from 'node:http'; import path from 'node:path'; import fs from 'node:fs'; import { fileURLToPath } from 'node:url';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const dir = path.dirname(fileURLToPath(import.meta.url));
const server = http.createServer((req, res) => { const p = path.join(dir, decodeURIComponent(new URL(req.url, 'http://x').pathname)); if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); } fs.createReadStream(p).pipe(res); }).listen(0);
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 7560, height: 1350 } });
await pg.goto(`http://127.0.0.1:${server.address().port}/carrossel.html`); await pg.waitForFunction(() => window.READY === true);
const r = await pg.evaluate(() => {
  const out = [];
  document.querySelectorAll('#conteudos .lam').forEach((lam, k) => {
    const L = lam.getBoundingClientRect();
    const chk = (nome, q) => { const x0 = q.left - L.left, x1 = q.right - L.left, y0 = q.top - L.top, y1 = q.bottom - L.top;
      if (x0 < 89 || x1 > 991 || y0 < 89 || y1 > 1261) out.push(`lâmina ${k + 1}: ${nome} x ${x0 | 0}..${x1 | 0} y ${y0 | 0}..${y1 | 0}`); };
    const w = document.createTreeWalker(lam, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) { if (!n.data.trim() || n.parentElement.closest('svg')) continue; const rg = document.createRange(); rg.selectNodeContents(n); for (const q of rg.getClientRects()) if (q.width) chk(`"${n.data.trim().slice(0, 30)}"`, q); }
    lam.querySelectorAll('.handle, .pill, svg.stk, img').forEach((el) => { if (el.closest('[data-sangra]')) return; chk(el.className.baseVal ?? el.className ?? el.tagName, el.getBoundingClientRect()); });
  });
  return out;
});
console.log(r.length ? r.join('\n') : 'margem ok'); await b.close(); server.close();
