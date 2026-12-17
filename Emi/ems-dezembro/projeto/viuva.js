// Sem viúva (regra da Emi, 17/12/2026): a última linha de um texto nunca fica com uma palavra só.
// Cola as duas últimas palavras de cada bloco de texto (p, li, cartão, pílula) com espaço inquebrável.
// Uso: <script src="viuva.js"></script> no fim do <body>, junto com palavra-curta.js.
// Conferir depois com: node conferir-viuva.js <arquivo.html> (pega também palavra sozinha no meio do texto).
(function () {
  const blocos = document.querySelectorAll('p, li, .cartao, .cartao > div, .pilula');
  blocos.forEach((el) => {
    const textos = [];
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) {
      // texto de um bloco filho (div dentro do cartão) é tratado no próprio filho
      if (n.parentElement.closest('p, li, .cartao, .cartao > div, .pilula') !== el) continue;
      if (n.data.trim()) textos.push(n);
    }
    for (let i = textos.length - 1; i >= 0; i--) {
      const n = textos[i];
      const d = n.data.replace(/[\s\u00a0]+$/, '');
      const k = d.search(/[ \t\n\r]+(?=[^ \t\n\r]+$)/);
      if (k > 0 && /\S/.test(d.slice(0, k))) { n.data = d.slice(0, k) + '\u00a0' + d.slice(k).trimStart() + n.data.slice(d.length); return; }
      // a última palavra está sozinha neste nó: cola com o espaço do fim do nó anterior
      const ant = textos[i - 1];
      if (ant && /[ \t\n\r]+$/.test(ant.data)) { ant.data = ant.data.replace(/[ \t\n\r]+$/, '\u00a0'); return; }
      if (/^[ \t\n\r]+/.test(n.data)) { n.data = n.data.replace(/^[ \t\n\r]+/, '\u00a0'); return; }
      return;
    }
  });
})();
