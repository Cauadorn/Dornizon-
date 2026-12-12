"""Gera os arquivos de logo da co-op (SVG) e o logo-parts.js usado pelas páginas HTML.

O logo é o mesmo da apresentação de nomes: "CO-OP" na fonte pixelada Press Start 2P,
com uma sombra sólida deslocada (1/15 da altura da fonte para a direita e para baixo).
Aqui ele só ganha as cores da Mixtape.

Rodar:  python3 _fonte/logo.py
"""
import json
import os

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, '02-cores-e-fontes', 'fontes')
PIXEL = os.path.join(FONTS, 'PressStart2P-Regular.ttf')
GROTESK = os.path.join(FONTS, 'SpaceGrotesk[wght].ttf')
OUT = os.path.join(ROOT, '01-logo', 'svg')

ROSA, AMARELO, PAPEL, TINTA = '#FF3D6E', '#FFD23F', '#F6ECDC', '#141118'
BRANCO, FIGURINHA = '#FFFFFF', '#FFFDF8'

EM = 1000.0            # tamanho da fonte em unidades do SVG
PX = EM / 8            # um "pixel" da fonte
SHADOW = EM / 15       # deslocamento da sombra (igual ao da apresentação: 10px numa fonte de 150px)


def outline(font_path, text, size, variations=None, x=0.0, baseline=0.0, tracking=0.0):
    """Texto -> path SVG em curvas (kerning via harfbuzz). Retorna (d, bbox, avanço)."""
    blob = hb.Blob.from_file_path(font_path)
    face = hb.Face(blob)
    font = hb.Font(face)
    if variations:
        font.set_variations(variations)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {'kern': True, 'liga': True})
    tt = TTFont(font_path)
    gs = tt.getGlyphSet(location=variations) if variations else tt.getGlyphSet()
    order = tt.getGlyphOrder()
    s = size / face.upem
    pen, bpen = SVGPathPen(gs), BoundsPen(gs)
    cx = x
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        g = order[info.codepoint]
        m = (s, 0, 0, -s, cx + pos.x_offset * s, baseline - pos.y_offset * s)
        gs[g].draw(TransformPen(pen, m))
        gs[g].draw(TransformPen(bpen, m))
        cx += pos.x_advance * s + tracking
    return pen.getCommands(), bpen.bounds, cx - tracking - x


def pixel_text(text, x=0.0, top=0.0):
    """Texto na Press Start 2P com o topo da tinta em `top` (glifos ocupam 7 pixels de altura)."""
    return outline(PIXEL, text, EM, x=x, baseline=top + EM)


# ---------------------------------------------------------------- peças do logo
LOGO_D, LOGO_B, _ = pixel_text('CO-OP')          # tinta: x 0..4875, y 0..875
LOGO_W = LOGO_B[2] - LOGO_B[0]
LOGO_H = LOGO_B[3] - LOGO_B[1]
MONO_D1, MONO_B1, _ = pixel_text('CO', top=0)
LINE2 = LOGO_H + PX * 1.5
MONO_D2, MONO_B2, _ = pixel_text('OP', top=LINE2)


def logo_group(fg, shadow=None, d=LOGO_D, dx=0.0, dy=0.0):
    sh = f'<path d="{d}" fill="{shadow}" transform="translate({SHADOW:.2f} {SHADOW:.2f})"/>' if shadow else ''
    return f'<g transform="translate({dx:.2f} {dy:.2f})">{sh}<path d="{d}" fill="{fg}"/></g>'


def svg_doc(inner, x0, y0, w, h, px_width=1200, bg=None):
    rect = f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{bg}"/>' if bg else ''
    ph = px_width * h / w
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {y0:.2f} {w:.2f} {h:.2f}" '
            f'width="{px_width}" height="{ph:.0f}">{rect}{inner}</svg>\n')


def save(name, content):
    with open(os.path.join(OUT, name + '.svg'), 'w') as f:
        f.write(content)


def descriptor_vertical(color):
    """'ESTÚDIO CRIATIVO' em Space Grotesk, justificado na largura das letras do logo."""
    size = EM * 0.215
    text = 'ESTÚDIO CRIATIVO'
    var = {'wght': 600}
    _, b0, _ = outline(GROTESK, text, size, var)
    natural = b0[2] - b0[0]
    tracking = (LOGO_W - natural) / (len(text) - 1)
    cap_top = LOGO_H + SHADOW + EM * 0.24
    baseline = cap_top - b0[1]
    d, b, _ = outline(GROTESK, text, size, var, x=-b0[0], baseline=baseline, tracking=tracking)
    return f'<path d="{d}" fill="{color}"/>', b


def descriptor_horizontal(color):
    """barra + 'ESTÚDIO' / 'CRIATIVO' em duas linhas, na altura das letras do logo."""
    var = {'wght': 600}
    size = EM * 0.30
    bar_x = LOGO_W + SHADOW + EM * 0.42
    text_x = bar_x + EM * 0.40
    _, b1, _ = outline(GROTESK, 'ESTÚDIO', size, var)
    _, b2, _ = outline(GROTESK, 'CRIATIVO', size, var)
    # 'ESTÚDIO' encosta no topo, 'CRIATIVO' na base das letras do logo
    target = max(b1[2] - b1[0], b2[2] - b2[0])
    tr1 = (target - (b1[2] - b1[0])) / (len('ESTÚDIO') - 1)
    tr2 = (target - (b2[2] - b2[0])) / (len('CRIATIVO') - 1)
    d1, bb1, _ = outline(GROTESK, 'ESTÚDIO', size, var, x=text_x - b1[0], baseline=0 - b1[1], tracking=tr1)
    d2, bb2, _ = outline(GROTESK, 'CRIATIVO', size, var, x=text_x - b2[0], baseline=LOGO_H - b2[3], tracking=tr2)
    bar = (f'<rect x="{bar_x:.2f}" y="0" width="{PX * 0.5:.2f}" height="{LOGO_H:.2f}" fill="{color}"/>')
    right = max(bb1[2], bb2[2])
    return bar + f'<path d="{d1}" fill="{color}"/><path d="{d2}" fill="{color}"/>', right


# versões de cor: (letras, sombra)
SCHEMES = {
    'principal': (ROSA, AMARELO),        # sobre tinta (fundo escuro)
    'claro': (ROSA, TINTA),              # sobre papel, branco ou amarelo
    'sobre-rosa': (PAPEL, TINTA),        # sobre rosa
    'papel-e-rosa': (PAPEL, ROSA),       # alternativa sobre tinta
    'amarelo-e-rosa': (AMARELO, ROSA),   # alternativa sobre tinta
    'mono-tinta': (TINTA, None),
    'mono-papel': (PAPEL, None),
    'mono-branco': (BRANCO, None),
    'mono-rosa': (ROSA, None),
}


def main():
    os.makedirs(OUT, exist_ok=True)
    pad = PX * 1.5
    full_w, full_h = LOGO_W + SHADOW, LOGO_H + SHADOW

    for name, (fg, sh) in SCHEMES.items():
        save(f'coop-logo-{name}', svg_doc(logo_group(fg, sh), -pad, -pad, full_w + 2 * pad, full_h + 2 * pad))

    lockups = [('principal', ROSA, AMARELO, PAPEL), ('claro', ROSA, TINTA, TINTA),
               ('sobre-rosa', PAPEL, TINTA, TINTA), ('mono-tinta', TINTA, None, TINTA),
               ('mono-branco', BRANCO, None, BRANCO)]
    for name, fg, sh, txt in lockups:
        desc, b = descriptor_vertical(txt)
        save(f'coop-assinatura-vertical-{name}',
             svg_doc(logo_group(fg, sh) + desc, -pad, -pad, full_w + 2 * pad, b[3] + 2 * pad, 1200))
        desc, right = descriptor_horizontal(txt)
        save(f'coop-assinatura-horizontal-{name}',
             svg_doc(logo_group(fg, sh) + desc, -pad, -pad, right + 2 * pad, full_h + 2 * pad, 1600))

    # monograma empilhado (CO / OP) — para foto de perfil e ícones quadrados
    mono_d = MONO_D1 + ' ' + MONO_D2
    mw = max(MONO_B1[2], MONO_B2[2]) + SHADOW
    mh = MONO_B2[3] + SHADOW
    for name, (fg, sh) in [('principal', (ROSA, AMARELO)), ('claro', (ROSA, TINTA)),
                           ('sobre-rosa', (PAPEL, TINTA)), ('mono-tinta', (TINTA, None)),
                           ('mono-branco', (BRANCO, None))]:
        save(f'coop-monograma-{name}', svg_doc(logo_group(fg, sh, d=mono_d), -pad, -pad, mw + 2 * pad, mh + 2 * pad, 800))

    data = {
        'logo': {'d': LOGO_D, 'w': LOGO_W, 'h': LOGO_H},
        'mono': {'d': mono_d, 'w': mw - SHADOW, 'h': mh - SHADOW},
        'px': PX, 'shadow': SHADOW, 'em': EM,
        'colors': {'rosa': ROSA, 'amarelo': AMARELO, 'papel': PAPEL, 'tinta': TINTA, 'figurinha': FIGURINHA},
    }
    with open(os.path.join(ROOT, '_fonte', 'logo-parts.js'), 'w') as f:
        f.write('// gerado por logo.py\nwindow.COOP = ' + json.dumps(data) + ';\n')
    print('ok', len(os.listdir(OUT)), 'svgs; logo', LOGO_W, 'x', LOGO_H, 'unidades')


if __name__ == '__main__':
    main()
