// Elementos analógicos da Agência CO-OP: fita VHS, TV de tubo, barras de cor, fita de set,
// etiqueta escrita à mão, letras de tela (OSD), legendas editoriais e selo redondo.
// Tudo em vetor/HTML para sair nítido em PNG e PDF. Depende de brand.css (e de logo-parts.js para o logo).
(function () {
  const K = '#202020', G = '#2D2D2D', P = '#E6E6E6', W = '#FFFFFF', O = '#FF6200';
  let n = 0;
  const uid = p => `${p}${++n}`;
  /* Space Grotesk e Permanent Marker não têm ◀ ▶ ● ★ ✓ ✗: esses saem na fonte pixel */
  const simb = t => String(t).replace(/([◀▶●★✓✗]+)/g, '<span style="font-family:var(--pixel);font-size:.78em;letter-spacing:0;vertical-align:.06em">$1</span>');

  /* fita VHS vista de cima (proporção real 187 x 103 mm) */
  const vhs = ({ w = 600, titulo = 'CO-OP', sub = '', faixa = 'AGÊNCIA CO-OP', papel = W, cor = O, rot = 0, extra = '' } = {}) => {
    const id = uid('vhs');
    const H = 1030, s = w / 1870;
    const costelas = (x0) => Array.from({ length: 9 }, (_, i) =>
      `<rect x="${x0 + i * 34}" y="612" width="14" height="262" rx="7" fill="#141414"/><rect x="${x0 + i * 34 + 16}" y="612" width="4" height="262" fill="#fff" fill-opacity=".05"/>`).join('');
    const carretel = (cx, r) => `
      <circle cx="${cx}" cy="742" r="${r}" fill="url(#${id}r)"/>
      <circle cx="${cx}" cy="742" r="${r * .8}" fill="none" stroke="#fff" stroke-opacity=".04" stroke-width="3"/>
      <circle cx="${cx}" cy="742" r="${r * .62}" fill="none" stroke="#fff" stroke-opacity=".035" stroke-width="3"/>
      <circle cx="${cx}" cy="742" r="58" fill="#cfcfcf"/><circle cx="${cx}" cy="742" r="44" fill="${P}"/>
      ${Array.from({ length: 6 }, (_, i) => `<rect x="${cx - 5}" y="${742 - 44}" width="10" height="20" fill="#9a9a9a" transform="rotate(${i * 60} ${cx} 742)"/>`).join('')}
      <circle cx="${cx}" cy="742" r="17" fill="#1a1a1a"/>`;
    const parafuso = (x, y) => `<circle cx="${x}" cy="${y}" r="19" fill="#151515" stroke="#3a3a3a" stroke-width="4"/><rect x="${x - 11}" y="${y - 2.5}" width="22" height="5" fill="#3a3a3a" transform="rotate(35 ${x} ${y})"/>`;
    const linhas = [228, 292, 356, 420, 484].map(y => `<line x1="300" x2="1570" y1="${y}" y2="${y}" stroke="#d4d4d4" stroke-width="3"/>`).join('');
    return `<svg viewBox="0 0 1870 ${H}" width="${w}" height="${(H * s).toFixed(1)}" style="display:block;overflow:visible;${rot ? `transform:rotate(${rot}deg);` : ''}${extra}">
      <defs>
        <clipPath id="${id}k"><rect width="1870" height="${H}" rx="46"/></clipPath>
        <linearGradient id="${id}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#363636"/><stop offset="1" stop-color="#1d1d1d"/></linearGradient>
        <linearGradient id="${id}j" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090909"/><stop offset="1" stop-color="#191919"/></linearGradient>
        <radialGradient id="${id}r"><stop offset="0" stop-color="#2d2622"/><stop offset=".6" stop-color="#1a1613"/><stop offset="1" stop-color="#100e0c"/></radialGradient>
        <linearGradient id="${id}b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".09"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
        <linearGradient id="${id}v" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/></linearGradient>
      </defs>
      <g clip-path="url(#${id}k)">
        <rect width="1870" height="${H}" fill="url(#${id}c)"/>
        <rect width="1870" height="20" fill="#fff" fill-opacity=".05"/>
        <rect y="930" width="1870" height="100" fill="#000" fill-opacity=".25"/><rect y="930" width="1870" height="4" fill="#fff" fill-opacity=".05"/>
        <rect x="250" y="66" width="1370" height="478" rx="24" fill="#171717"/>
        <rect x="272" y="86" width="1326" height="438" rx="10" fill="${papel}"/>
        <path d="M282 86h1306a10 10 0 0 1 10 10v74H272V96a10 10 0 0 1 10-10z" fill="${cor}"/>
        <text x="306" y="146" font-family="CO-OP Pixel" font-size="38" fill="${K}">${faixa}</text>
        <text x="1564" y="146" font-family="CO-OP Pixel" font-size="38" fill="${K}" text-anchor="end">VHS · SP</text>
        ${linhas}
        <text x="318" y="${sub ? 352 : 400}" font-family="Permanent Marker" font-size="${sub ? 118 : 150}" fill="${K}" transform="rotate(-2 318 352)">${titulo}</text>
        ${sub ? `<text x="322" y="470" font-family="Permanent Marker" font-size="66" fill="${K}" transform="rotate(-2 322 470)">${sub}</text>` : ''}
        <rect x="430" y="590" width="1010" height="304" rx="40" fill="url(#${id}j)" stroke="#0c0c0c" stroke-width="6"/>
        ${carretel(690, 150)}${carretel(1180, 104)}
        <path d="M440 600 L760 600 L620 884 L440 884 Z" fill="url(#${id}v)"/>
        ${costelas(96)}${costelas(1490)}
        ${parafuso(64, 62)}${parafuso(1806, 62)}${parafuso(64, 968)}${parafuso(1806, 968)}${parafuso(935, 968)}
        <rect width="1870" height="${H}" fill="url(#${id}b)"/>
      </g>
    </svg>`;
  };

  /* TV de tubo de frente. `tela` é o HTML de dentro da tela (fica atrás das linhas de varredura) */
  const crt = ({ w = 700, tela = '', fundoTela = '#0f0f0f', corpo = ['#3c3c3c', '#262626'], marca = 'CO-OP' } = {}) => {
    const id = uid('crt'), s = w / 1400, H = 1100;
    const grelha = Array.from({ length: 8 }, (_, i) => `<rect x="1150" y="${650 + i * 30}" width="150" height="14" rx="7" fill="#151515"/>`).join('');
    const botao = (cy, r, ang) => `<circle cx="1225" cy="${cy}" r="${r}" fill="url(#${id}k)" stroke="#111" stroke-width="5"/>
      <circle cx="1225" cy="${cy}" r="${r * .72}" fill="none" stroke="#fff" stroke-opacity=".06" stroke-width="4"/>
      <rect x="1220" y="${cy - r + 12}" width="10" height="${r * .55}" rx="5" fill="${P}" transform="rotate(${ang} 1225 ${cy})"/>`;
    return `<div style="position:relative;width:${w}px;height:${(H * s).toFixed(1)}px">
      <svg viewBox="0 0 1400 ${H}" width="${w}" height="${(H * s).toFixed(1)}" style="position:absolute;left:0;top:0;display:block">
        <defs>
          <linearGradient id="${id}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${corpo[0]}"/><stop offset="1" stop-color="${corpo[1]}"/></linearGradient>
          <radialGradient id="${id}k" cx=".4" cy=".35"><stop offset="0" stop-color="#4e4e4e"/><stop offset="1" stop-color="#1c1c1c"/></radialGradient>
          <linearGradient id="${id}b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".08"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient>
        </defs>
        <rect x="150" y="1030" width="180" height="56" rx="12" fill="#151515"/><rect x="1070" y="1030" width="180" height="56" rx="12" fill="#151515"/>
        <rect width="1400" height="1044" rx="84" fill="url(#${id}c)"/>
        <rect x="8" y="8" width="1384" height="1028" rx="78" fill="none" stroke="#fff" stroke-opacity=".07" stroke-width="6"/>
        <rect width="1400" height="1044" rx="84" fill="url(#${id}b)"/>
        <rect x="70" y="70" width="1010" height="884" rx="74" fill="#141414"/>
        <rect x="96" y="96" width="958" height="832" rx="62" fill="#1c1c1c"/>
        <text x="1225" y="168" font-family="CO-OP Pixel" font-size="40" fill="${P}" text-anchor="middle">${marca}</text>
        ${botao(320, 80, -35)}${botao(520, 64, 50)}
        ${grelha}
        <rect x="1150" y="928" width="96" height="44" rx="10" fill="#1a1a1a"/>
        <circle cx="1294" cy="950" r="30" fill="${O}" fill-opacity=".22"/><circle cx="1294" cy="950" r="15" fill="${O}"/>
      </svg>
      <div style="position:absolute;left:${(120 * s).toFixed(1)}px;top:${(120 * s).toFixed(1)}px;width:${(910 * s).toFixed(1)}px;height:${(784 * s).toFixed(1)}px;
                  border-radius:${(86 * s).toFixed(1)}px / ${(104 * s).toFixed(1)}px;overflow:hidden;background:${fundoTela}">
        ${tela}<div class="scan"></div><div class="vinheta-crt"></div><div class="reflexo"></div>
      </div>
    </div>`;
  };

  /* barras de cor (teste de vídeo) com a paleta da marca */
  const barras = ({ w = 700, h = 480 } = {}) => {
    const cima = [W, P, '#B3B3B3', O, '#7A7A7A', G, K], meio = [K, '#141414', O, '#141414', '#B3B3B3', '#141414', W];
    const bw = 700 / 7;
    return `<svg viewBox="0 0 700 480" width="${w}" height="${h}" preserveAspectRatio="none" style="display:block">
      ${cima.map((c, i) => `<rect x="${i * bw}" y="0" width="${bw + .5}" height="320" fill="${c}"/>`).join('')}
      ${meio.map((c, i) => `<rect x="${i * bw}" y="320" width="${bw + .5}" height="40" fill="${c}"/>`).join('')}
      <rect x="0" y="360" width="125" height="120" fill="${G}"/><rect x="125" y="360" width="125" height="120" fill="${W}"/>
      <rect x="250" y="360" width="125" height="120" fill="${O}"/><rect x="375" y="360" width="325" height="120" fill="${K}"/>
      <rect x="500" y="360" width="33" height="120" fill="#141414"/><rect x="566" y="360" width="33" height="120" fill="#2a2a2a"/>
    </svg>`;
  };

  /* fita de set (gaffer) com texto repetido e pontas rasgadas */
  const fitaSet = ({ comp = 900, alt = 84, cor = O, fundo = null, corTxt = K, txt = 'AGÊNCIA CO-OP', sep = '●', fs = null, rot = -8, x = 0, y = 0, sombra = true, extra = '' } = {}) => {
    const f = fs || Math.round(alt * .46), a = Math.max(6, alt * .09), dentes = 10;
    const esq = [], dir = [];
    for (let i = 0; i <= dentes; i++) {
      const yy = (alt * i / dentes).toFixed(1);
      esq.push(`${i % 2 ? a.toFixed(1) : 0}px ${yy}px`);
      dir.unshift(`${(comp - (i % 2 ? a : 0)).toFixed(1)}px ${yy}px`);
    }
    const item = `<span>${simb(txt)}</span><span style="margin:0 .55em;font-size:.7em">${simb(sep)}</span>`;
    const reps = Math.ceil(comp / (f * txt.length * .62 + f * 1.6)) + 2;
    return `<div style="position:absolute;left:${x}px;top:${y}px;width:${comp}px;height:${alt}px;transform:rotate(${rot}deg);
                ${sombra ? 'filter:drop-shadow(0 10px 12px rgba(0,0,0,.35));' : ''}${extra}">
      <div style="position:relative;width:100%;height:100%;background:${fundo || cor};clip-path:polygon(${esq.join(',')},${dir.join(',')});overflow:hidden">
        ${txt ? `<div style="position:absolute;left:${f * .3}px;top:0;bottom:0;display:flex;align-items:center;white-space:nowrap;
                    font:700 ${f}px/1 var(--grotesk);letter-spacing:.03em;text-transform:uppercase;color:${corTxt}">${item.repeat(reps)}</div>` : ''}
        <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,0) 40%,rgba(0,0,0,.10))"></div>
      </div></div>`;
  };

  /* etiqueta de fita escrita à mão (papel branco, faixa laranja, pautas) */
  const etiqueta = ({ txt, w = null, fs = 64, cor = K, faixa = O, papel = W, rot = -2, linhas = true, extra = '' }) => {
    const passo = Math.round(fs * .95);
    return `<div style="position:relative;display:inline-block;${w ? `width:${w}px;` : ''}background:${papel};padding:${fs * .42}px ${fs * .55}px ${fs * .36}px ${fs * .92}px;transform:rotate(${rot}deg);${extra}">
      <div style="position:absolute;left:0;top:0;bottom:0;width:${fs * .4}px;background:${faixa}"></div>
      ${linhas ? `<div style="position:absolute;left:${fs * .4}px;right:0;top:${fs * .2}px;bottom:0;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0 ${passo - 2}px,#d2d2d2 ${passo - 2}px ${passo}px)"></div>` : ''}
      <div style="position:relative;font-family:var(--mao);font-size:${fs}px;line-height:.98;color:${cor};white-space:nowrap">${simb(txt)}</div>
    </div>`;
  };

  /* lombada de fita VHS (para pilhas e estantes de fitas) */
  const lombada = ({ titulo, w = 760, h = 96, cor = O, papel = W, extra = '' }) =>
    `<div style="position:relative;width:${w}px;height:${h}px;border-radius:${(h * .12).toFixed(1)}px;background:linear-gradient(180deg,#3a3a3a,#1c1c1c);
                 box-shadow:inset 0 2px 0 rgba(255,255,255,.07),inset 0 -4px 0 rgba(0,0,0,.35);${extra}">
      <div style="position:absolute;left:${(h * .55).toFixed(1)}px;right:${(h * .55).toFixed(1)}px;top:${(h * .17).toFixed(1)}px;bottom:${(h * .17).toFixed(1)}px;
                  background:${papel};border-radius:4px;overflow:hidden;display:flex;align-items:center">
        <div style="width:${(h * .2).toFixed(1)}px;align-self:stretch;background:${cor}"></div>
        <div style="font-family:var(--mao);font-size:${(h * .4).toFixed(1)}px;line-height:1;color:${K};padding:0 0 0 ${(h * .24).toFixed(1)}px;white-space:nowrap">${simb(titulo)}</div>
        <div style="margin-left:auto;margin-right:${(h * .22).toFixed(1)}px;font-family:var(--pixel);font-size:${(h * .15).toFixed(1)}px;color:${K}">VHS</div>
      </div>
      ${[0, 1].map(i => `<div style="position:absolute;${i ? 'right' : 'left'}:${(h * .17).toFixed(1)}px;top:${(h * .32).toFixed(1)}px;bottom:${(h * .32).toFixed(1)}px;width:${(h * .14).toFixed(1)}px;border-radius:3px;background:#111"></div>`).join('')}
    </div>`;

  /* letras de tela do videocassete (OSD): pixel com sombra dura */
  const osd = (txt, fs = 30, cor = P, sombra = K, extra = '') =>
    `<span style="font-family:var(--pixel);font-size:${fs}px;line-height:1;color:${cor};${sombra ? `text-shadow:${(fs * .0667).toFixed(1)}px ${(fs * .0667).toFixed(1)}px 0 ${sombra};` : ''}white-space:nowrap;${extra}">${txt}</span>`;

  /* legenda editorial: caixa alta, pequena, espaçada */
  const leg = (txt, fs = 20, cor = P, extra = '') =>
    `<div style="font:600 ${fs}px/1.3 var(--grotesk);letter-spacing:.07em;text-transform:uppercase;color:${cor};${extra}">${simb(txt)}</div>`;

  /* selo redondo com texto em volta */
  const selo = ({ d = 360, txt = 'AGÊNCIA CO-OP • VÍDEO • FOTO • DESIGN • HISTÓRIAS • ', fundo = K, cor = P, anel = O, centro = '' } = {}) => {
    const id = uid('selo'), r = d / 2, rt = r * .76, fs = d * .072;
    return `<div style="position:relative;width:${d}px;height:${d}px">
      <svg width="${d}" height="${d}" viewBox="0 0 ${d} ${d}" style="position:absolute;inset:0">
        <defs><path id="${id}" d="M ${r} ${r} m -${rt} 0 a ${rt} ${rt} 0 1 1 ${2 * rt} 0 a ${rt} ${rt} 0 1 1 -${2 * rt} 0"/></defs>
        <circle cx="${r}" cy="${r}" r="${r}" fill="${fundo}"/>
        <circle cx="${r}" cy="${r}" r="${r * .6}" fill="none" stroke="${anel}" stroke-width="${d * .012}"/>
        <text font-family="Space Grotesk" font-weight="700" font-size="${fs}" fill="${cor}" dy="${fs * .36}">
          <textPath href="#${id}" textLength="${(2 * Math.PI * rt * .985).toFixed(1)}" lengthAdjust="spacing">${txt}</textPath></text>
      </svg>
      <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">${centro}</div>
    </div>`;
  };

  /* logo desenhado na página (letras + sombra), a partir do logo-parts.js */
  const marca = (fg = P, sh = O, w = 400, extra = '') => {
    const L = window.COOP.logo, SH = window.COOP.shadow;
    return `<svg viewBox="0 0 ${L.w + SH} ${L.h + SH}" width="${w}" height="${(w * (L.h + SH) / (L.w + SH)).toFixed(1)}" style="display:block;overflow:visible;${extra}">
      ${sh ? `<path d="${L.d}" fill="${sh}" transform="translate(${SH} ${SH})"/>` : ''}<path d="${L.d}" fill="${fg}"/></svg>`;
  };
  const monograma = (fg = P, sh = O, w = 200) => {
    const M = window.COOP.mono, SH = window.COOP.shadow;
    return `<svg viewBox="0 0 ${M.w + SH} ${M.h + SH}" width="${w}" style="display:block;overflow:visible">
      ${sh ? `<path d="${M.d}" fill="${sh}" transform="translate(${SH} ${SH})"/>` : ''}<path d="${M.d}" fill="${fg}"/></svg>`;
  };
  /* "AGÊNCIA" + logo, como nas assinaturas */
  const assinatura = (fg = P, sh = O, w = 400, corKick = fg) =>
    `<div style="display:inline-flex;flex-direction:column;align-items:flex-start;gap:${(w * .05).toFixed(1)}px">
      <div style="font:600 ${(w * .0911).toFixed(1)}px/1 var(--grotesk);letter-spacing:.32em;color:${corKick}">AGÊNCIA</div>${marca(fg, sh, w)}</div>`;

  window.AN = { K, G, P, W, O, simb, lombada, vhs, crt, barras, fitaSet, etiqueta, osd, leg, selo, marca, monograma, assinatura };
})();
