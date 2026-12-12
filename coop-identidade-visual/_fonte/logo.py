"""Gera os arquivos de logo da co-op (SVG) e o logo-parts.js usado pelas páginas HTML.

O logo é o mesmo da apresentação de nomes: "CO-OP" na fonte pixelada Press Start 2P,
com uma sombra sólida deslocada (1/15 da altura da fonte para a direita e para baixo).
As letras lembram a tela do videocassete (OSD); a sombra laranja é a luz do REC.
As assinaturas trazem a palavra AGÊNCIA: o nome é Agência CO-OP.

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

LARANJA, PRETO, GRAFITE, CINZA, BRANCO = '#FF6200', '#202020', '#2D2D2D', '#E6E6E6', '#FFFFFF'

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


KICK_SIZE = EM * 0.45          # "AGÊNCIA" em Space Grotesk SemiBold, caixa alta
KICK_TRACK = 0.32 * KICK_SIZE  # espaçamento largo entre as letras
KICK_GAP = PX * 2              # distância até o logo (2 pixels da letra)


def kicker(color, x=0.0, baseline=0.0):
    """'AGÊNCIA' alinhada à esquerda em x, com a linha de base em `baseline`."""
    var = {'wght': 600}
    _, b0, _ = outline(GROTESK, 'AGÊNCIA', KICK_SIZE, var, tracking=KICK_TRACK)
    d, b, _ = outline(GROTESK, 'AGÊNCIA', KICK_SIZE, var, x=x - b0[0], baseline=baseline, tracking=KICK_TRACK)
    return f'<path d="{d}" fill="{color}"/>', b


def kicker_vertical(color):
    """AGÊNCIA em cima do logo, alinhada à esquerda."""
    return kicker(color, 0.0, -KICK_GAP)


def kicker_horizontal(color):
    """AGÊNCIA à esquerda, barra e depois o logo (o logo é deslocado para a direita)."""
    cap_h = -outline(GROTESK, 'AGNCIA', KICK_SIZE, {'wght': 600})[1][1]   # maiúscula sem acento
    baseline = LOGO_H / 2 + cap_h / 2
    path, b = kicker(color, 0.0, baseline)
    bar_x = b[2] + EM * 0.42
    logo_x = bar_x + PX * 0.5 + EM * 0.42
    bar = f'<rect x="{bar_x:.2f}" y="0" width="{PX * 0.5:.2f}" height="{LOGO_H:.2f}" fill="{color}"/>'
    return path + bar, logo_x


# versões de cor: (letras, sombra)
SCHEMES = {
    'principal': (CINZA, LARANJA),          # sobre preto ou grafite
    'claro': (PRETO, LARANJA),              # sobre cinza ou branco
    'sobre-laranja': (PRETO, CINZA),        # sobre laranja
    'laranja-e-preto': (LARANJA, PRETO),    # alternativa sobre cinza ou branco
    'branco-e-laranja': (BRANCO, LARANJA),  # alternativa sobre foto e vídeo
    'mono-preto': (PRETO, None),
    'mono-cinza': (CINZA, None),
    'mono-branco': (BRANCO, None),
    'mono-laranja': (LARANJA, None),
}
# assinaturas e monograma: (nome, letras, sombra, cor da palavra AGÊNCIA)
LOCKUPS = [('principal', CINZA, LARANJA, CINZA), ('claro', PRETO, LARANJA, PRETO),
           ('sobre-laranja', PRETO, CINZA, PRETO), ('mono-preto', PRETO, None, PRETO),
           ('mono-branco', BRANCO, None, BRANCO)]


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):          # apaga versões antigas
        if f.endswith('.svg'):
            os.remove(os.path.join(OUT, f))
    pad = PX * 1.5
    full_w, full_h = LOGO_W + SHADOW, LOGO_H + SHADOW

    for name, (fg, sh) in SCHEMES.items():
        save(f'coop-logo-{name}', svg_doc(logo_group(fg, sh), -pad, -pad, full_w + 2 * pad, full_h + 2 * pad))

    for name, fg, sh, txt in LOCKUPS:
        k, b = kicker_vertical(txt)
        top = b[1]
        save(f'coop-assinatura-vertical-{name}',
             svg_doc(k + logo_group(fg, sh), -pad, top - pad, full_w + 2 * pad, full_h - top + 2 * pad, 1200))
        k, logo_x = kicker_horizontal(txt)
        save(f'coop-assinatura-horizontal-{name}',
             svg_doc(k + logo_group(fg, sh, dx=logo_x), -pad, -pad, logo_x + full_w + 2 * pad, full_h + 2 * pad, 1600))

    # monograma empilhado (CO / OP) — para foto de perfil e ícones quadrados
    mono_d = MONO_D1 + ' ' + MONO_D2
    mw = max(MONO_B1[2], MONO_B2[2]) + SHADOW
    mh = MONO_B2[3] + SHADOW
    for name, fg, sh, _ in LOCKUPS:
        save(f'coop-monograma-{name}', svg_doc(logo_group(fg, sh, d=mono_d), -pad, -pad, mw + 2 * pad, mh + 2 * pad, 800))

    data = {
        'logo': {'d': LOGO_D, 'w': LOGO_W, 'h': LOGO_H},
        'mono': {'d': mono_d, 'w': mw - SHADOW, 'h': mh - SHADOW},
        'px': PX, 'shadow': SHADOW, 'em': EM,
        'colors': {'laranja': LARANJA, 'preto': PRETO, 'grafite': GRAFITE, 'cinza': CINZA, 'branco': BRANCO},
    }
    with open(os.path.join(ROOT, '_fonte', 'logo-parts.js'), 'w') as f:
        f.write('// gerado por logo.py\nwindow.COOP = ' + json.dumps(data) + ';\n')
    print('ok', len(os.listdir(OUT)), 'svgs; logo', LOGO_W, 'x', LOGO_H, 'unidades')


if __name__ == '__main__':
    main()
