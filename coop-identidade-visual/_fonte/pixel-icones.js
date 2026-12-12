// Ícones em pixel da Agência CO-OP (compartilhado pelas páginas de produção).
// O pixel vem da tela do videocassete e da câmera (OSD), não de videogame.
// letras: k preto, g grafite, p cinza, w branco, r laranja
window.C = { k: '#202020', g: '#2D2D2D', p: '#E6E6E6', w: '#FFFFFF', r: '#FF6200' };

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
  vhs: { s: 14, sombra: C.r, m: [
    '.kkkkkkkkkkkkkkkk.', 'kkwwwwwwwwwwwwwwkk', 'kkrrrrrrrrrrrrrrkk', 'kkwwwwwwwwwwwwwwkk', 'kkwkkwkkkwwkkwwwkk',
    'kkwwwwwwwwwwwwwwkk', 'kkkkkkkkkkkkkkkkkk', 'kkkkpppkkkkpppkkkk', 'kkkpkkkpkkpkkkpkkk', 'kkkkpppkkkkpppkkkk',
    '.kkkkkkkkkkkkkkkk.'] },
  tv: { s: 15, sombra: C.r, m: [
    'kkkkkkkkkkkkkkkk', 'kpppppppppppkkkk', 'kpwrrrrrrrrpkkpk', 'kprrrrrrrrrpkkkk', 'kprrrrrrrrrpkkpk',
    'kprrrrrrrrrpkkkk', 'kprrrrrrrrrpkkkk', 'kprrrrrrrrrpkrrk', 'kpppppppppppkkkk', 'kkkkkkkkkkkkkkkk',
    '.kk..........kk.'] },
  cassete: { s: 14, sombra: C.k, m: [
    '.kkkkkkkkkkkkkk.', 'kppppppppppppppk', 'kprrrrrrrrrrrrpk', 'kprkkkkkkkkkkrpk', 'kprkpkkkkkkpkrpk',
    'kprkkkkkkkkkkrpk', 'kprrrrrrrrrrrrpk', 'kppppppppppppppk', 'kppkkppppppkkppk', '.kkkkkkkkkkkkkk.'] },
  foco: { s: 15, sombra: C.r, m: [
    'kkkk....kkkk', 'k..........k', 'k..........k', 'k..........k', '............', '.....kk.....',
    '.....kk.....', '............', 'k..........k', 'k..........k', 'k..........k', 'kkkk....kkkk'] },
  balao: { s: 15, sombra: C.r, m: [
    '.kkkkkkkkkk.', 'kppppppppppk', 'kppppppppppk', 'kppkppkppkpk', 'kppppppppppk', 'kppppppppppk',
    '.kkkkkkkkkk.', '..kpk.......', '..kk........', '..k.........'] },
  'bolinha-rec': { s: 16, sombra: C.k, m: [
    '...rrrr...', '.rrrrrrrr.', '.rwwrrrrr.', 'rrwrrrrrrr', 'rrrrrrrrrr', 'rrrrrrrrrr', 'rrrrrrrrrr',
    '.rrrrrrrr.', '.rrrrrrrr.', '...rrrr...'] },
  check: { s: 15, sombra: C.k, m: [
    'wwwwwwwwww', 'wwwwwwwwkw', 'wwwwwwwkkw', 'wwwwwwkkww', 'wkwwwkkwww', 'wkkwkkwwww', 'wwkkkwwwww',
    'wwwkwwwwww', 'wwwwwwwwww'] },
  xis: { s: 15, sombra: C.k, m: [
    'rrrrrrrrrr', 'rprrrrrrpr', 'rrprrrrprr', 'rrrprrprrr', 'rrrrpprrrr', 'rrrrpprrrr',
    'rrrprrprrr', 'rrprrrrprr', 'rprrrrrrpr', 'rrrrrrrrrr'] },
  raio: { s: 15, sombra: C.k, m: [
    '.....rrrr', '....rrrr.', '...rrrr..', '..rrrr...', '.rrrrrrrr', 'rrrrrrrr.', '...rrrr..', '..rrrr...',
    '.rrrr....', '.rrr.....', 'rr.......'] },
  lampada: { s: 14, sombra: C.r, m: [
    '...kkkkk...', '..kwwwwwk..', '.kwwpwwwwk.', '.kwpwwwwwk.', '.kwwwwwwwk.', '.kwwwwwwwk.', '..kwwwwwk..',
    '...kwwwk...', '...kkkkk...', '...kpppk...', '...kkkkk...', '....kkk....'] },
  microfone: { s: 14, sombra: C.r, m: [
    '....kkkk....', '...kppppk...', '...kpkkpk...', '...kppppk...', '...kpkkpk...', '...kppppk...',
    '.k..kkkk..k.', '.k........k.', '..kk....kk..', '....kkkk....', '.....kk.....', '...kkkkkk...'] },
  'nota-musical': { s: 15, sombra: C.k, m: [
    '....rrrrrr', '....rrrrrr', '....r....r', '....r....r', '....r....r', '....r....r', '..rrr..rrr',
    '.rrrr.rrrr', '.rrrr.rrrr', '..rr...rr.'] },
  'camera-foto': { s: 15, sombra: C.r, m: [
    '..kkk........', '.kkkkkkkkkkk.', 'kkkkkkkkkkkkk', 'kkkkkpppkkkrk', 'kkkkpkkkpkkkk', 'kkkkpkrkpkkkk',
    'kkkkpkkkpkkkk', 'kkkkkpppkkkkk', 'kkkkkkkkkkkkk', '.kkkkkkkkkkk.'] },
  'botao-play': { s: 15, sombra: C.k, m: [
    'rr..........', 'rrrr........', 'rrrrrr......', 'rrrrrrrr....', 'rrrrrrrrrr..', 'rrrrrrrrrrrr',
    'rrrrrrrrrrrr', 'rrrrrrrrrr..', 'rrrrrrrr....', 'rrrrrr......', 'rrrr........', 'rr..........'] },
  pause: { s: 15, sombra: C.r, m: [
    'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk', 'kkk..kkk'] },
};
