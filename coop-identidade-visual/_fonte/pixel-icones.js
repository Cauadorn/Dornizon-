// Ícones em pixel art da CO-OP (compartilhado pelas páginas de produção)
window.C = { k: '#141118', r: '#FF3D6E', y: '#FFD23F', p: '#F6ECDC', w: '#FFFDF8' };

/* pixel art: matriz de letras -> SVG (com sombra deslocada de meio pixel, como no logo) */
window.pix = function pix(rows, size, sombra) {
  const h = rows.length, w = Math.max(...rows.map(r => r.length));
  const off = size * 0.5;
  let rects = '', sh = '';
  rows.forEach((row, y) => [...row].forEach((ch, x) => {
    if (ch === '.' || ch === ' ') return;
    rects += `<rect x="${x * size}" y="${y * size}" width="${size + .5}" height="${size + .5}" fill="${C[ch]}"/>`;
    if (sombra) sh += `<rect x="${x * size + off}" y="${y * size + off}" width="${size + .5}" height="${size + .5}" fill="${sombra}"/>`;
  }));
  return `<svg width="${w * size + off}" height="${h * size + off}" viewBox="0 0 ${w * size + off} ${h * size + off}" shape-rendering="crispEdges">${sh}${rects}</svg>`;
}
/* bolinha de REC em pixel, para usar dentro das caixas */
window.recDot = (s = 5) => pix(['.rrrr.', 'rrrrrr', 'rrrrrr', 'rrrrrr', 'rrrrrr', '.rrrr.'], s);

window.ICONES = {
  camera: { s: 16, sombra: C.r, m: [
    '..............', '.kkkkkkkkk....', '.kkkkkkkkk...k', '.krrkkkkkk..kk', '.krrkkkkkk.kkk', '.kkkkkkkkkkkkk',
    '.kkkkkkkkkkkkk', '.kkkkkkkkk.kkk', '.kkkkkkkkk..kk', '.kkkkkkkkk...k', '.kkkkkkkkk....'] },
  claquete: { s: 15, sombra: C.r, m: [
    'kkkkkkkkkkkkk', 'kppkkppkkppkk', 'kkppkkppkkppk', 'kkkkkkkkkkkkk', '.............', 'kkkkkkkkkkkkk',
    'kppkkppkkppkk', 'kkkkkkkkkkkkk', 'kkkkkkkkkkkkk', 'kprrrrkpppppk', 'kkkkkkkkkkkkk', 'kpppppppppppk', 'kkkkkkkkkkkkk'] },
  cassete: { s: 14, sombra: C.k, m: [
    '.kkkkkkkkkkkkkk.', 'kppppppppppppppk', 'kprrrrrrrrrrrrpk', 'kprkkkkkkkkkkrpk', 'kprkpkkkkkkpkrpk',
    'kprkkkkkkkkkkrpk', 'kprrrrrrrrrrrrpk', 'kppppppppppppppk', 'kppkkppppppkkppk', '.kkkkkkkkkkkkkk.'] },
  balao: { s: 15, sombra: C.r, m: [
    '.kkkkkkkkkk.', 'kppppppppppk', 'kppppppppppk', 'kppkppkppkpk', 'kppppppppppk', 'kppppppppppk',
    '.kkkkkkkkkk.', '..kpk.......', '..kk........', '..k.........'] },
  'bolinha-rec': { s: 16, sombra: C.k, m: [
    '...rrrr...', '.rrrrrrrr.', '.rwwrrrrr.', 'rrwrrrrrrr', 'rrrrrrrrrr', 'rrrrrrrrrr', 'rrrrrrrrrr',
    '.rrrrrrrr.', '.rrrrrrrr.', '...rrrr...'] },
  check: { s: 15, sombra: C.k, m: [
    'yyyyyyyyyy', 'yyyyyyyyky', 'yyyyyyykky', 'yyyyyykkyy', 'ykyyykkyyy', 'ykkykkyyyy', 'yykkkyyyyy',
    'yyykyyyyyy', 'yyyyyyyyyy'] },
  xis: { s: 15, sombra: C.k, m: [
    'rrrrrrrrrr', 'rprrrrrrpr', 'rrprrrrprr', 'rrrprrprrr', 'rrrrpprrrr', 'rrrrpprrrr',
    'rrrprrprrr', 'rrprrrrprr', 'rprrrrrrpr', 'rrrrrrrrrr'] },
  raio: { s: 15, sombra: C.k, m: [
    '.....yyyy', '....yyyy.', '...yyyy..', '..yyyy...', '.yyyyyyyy', 'yyyyyyyy.', '...yyyy..', '..yyyy...',
    '.yyyy....', '.yyy.....', 'yy.......'] },
  brilho: { s: 14, sombra: C.r, m: [
    '.....y.....', '.....y.....', '....yyy....', '....yyy....', '..yyyyyyy..', 'yyyyyyyyyyy', '..yyyyyyy..',
    '....yyy....', '....yyy....', '.....y.....', '.....y.....'] },
  lampada: { s: 14, sombra: C.r, m: [
    '...kkkkk...', '..kyyyyyk..', '.kyywyyyyk.', '.kywyyyyyk.', '.kyyyyyyyk.', '.kyyyyyyyk.', '..kyyyyyk..',
    '...kyyyk...', '...kkkkk...', '...kpppk...', '...kkkkk...', '....kkk....'] },
  microfone: { s: 14, sombra: C.r, m: [
    '....kkkk....', '...kppppk...', '...kpkkpk...', '...kppppk...', '...kpkkpk...', '...kppppk...',
    '.k..kkkk..k.', '.k........k.', '..kk....kk..', '....kkkk....', '.....kk.....', '...kkkkkk...'] },
  estrela: { s: 15, sombra: C.k, m: [
    '......y......', '.....yyy.....', '.....yyy.....', '....yyyyy....', 'yyyyyyyyyyyyy', '.yyyyyyyyyyy.',
    '..yyyyyyyyy..', '...yyyyyyy...', '..yyyyyyyyy..', '..yyyy.yyyy..', '.yyy.....yyy.', '.yy.......yy.'] },
  'nota-musical': { s: 15, sombra: C.k, m: [
    '....rrrrrr', '....rrrrrr', '....r....r', '....r....r', '....r....r', '....r....r', '..rrr..rrr',
    '.rrrr.rrrr', '.rrrr.rrrr', '..rr...rr.'] },
  'camera-foto': { s: 15, sombra: C.r, m: [
    '..kkk........', '.kkkkkkkkkkk.', 'kkkkkkkkkkkkk', 'kkkkkpppkkkrk', 'kkkkpkkkpkkkk', 'kkkkpkrkpkkkk',
    'kkkkpkkkpkkkk', 'kkkkkpppkkkkk', 'kkkkkkkkkkkkk', '.kkkkkkkkkkk.'] },
  pause: { s: 15, sombra: C.r, m: [
    'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk'] },
};

