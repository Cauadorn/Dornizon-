"""Cria a fonte "CO-OP Pixel": a Press Start 2P com ajustes para o português.

Na original, as maiúsculas acentuadas (É, Ã, Ó...) são achatadas para caber no quadrado
de 8x8 e parecem minúsculas. Aqui elas ganham a letra em altura cheia com o acento por cima,
e a fonte ganha também ● (bolinha de REC), ✓ e ✗.

Licença: SIL Open Font License 1.1. "Press Start 2P" é Nome de Fonte Reservado, por isso a
versão modificada tem outro nome. Rodar:  python3 _fonte/fonte_pixel.py
"""
import os

from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTES = os.path.join(ROOT, '02-cores-e-fontes', 'fontes')
U = 125  # um pixel da fonte

# acentos: lista de (linhas de cima para baixo), cada linha = colunas preenchidas
ACENTOS = {
    'agudo': [[4, 5], [3, 4]],
    'grave': [[1, 2], [2, 3]],
    'circunflexo': [[2, 3, 4], [1, 2, 4, 5]],
    'til': [[1, 2, 5], [0, 3, 4]],
    'trema': [[1, 2, 4, 5]],
}
LETRAS = {
    'Á': ('A', 'agudo'), 'À': ('A', 'grave'), 'Â': ('A', 'circunflexo'), 'Ã': ('A', 'til'),
    'É': ('E', 'agudo'), 'Ê': ('E', 'circunflexo'), 'Í': ('I', 'agudo'),
    'Ó': ('O', 'agudo'), 'Ô': ('O', 'circunflexo'), 'Õ': ('O', 'til'),
    'Ú': ('U', 'agudo'), 'Ü': ('U', 'trema'),
}
EXTRAS = {  # novos símbolos (7 linhas, de cima para baixo, dentro da altura das maiúsculas)
    '●': ['..XXX..', '.XXXXX.', 'XXXXXXX', 'XXXXXXX', 'XXXXXXX', '.XXXXX.', '..XXX..'],
    '✓': ['.......', '......X', '.....XX', 'X...XX.', 'XX.XX..', '.XXX...', '..X....'],
    '✗': ['X.....X', 'XX...XX', '.XX.XX.', '..XXX..', '.XX.XX.', 'XX...XX', 'X.....X'],
}


def polys_do_glifo(gs, nome):
    """Lê o contorno original (só retas, é pixel art) e devolve um polígono shapely."""
    rec = RecordingPen()
    gs[nome].draw(rec)
    aneis, atual = [], []
    for op, pts in rec.value:
        if op == 'moveTo':
            atual = [pts[0]]
        elif op == 'lineTo':
            atual.append(pts[0])
        elif op in ('closePath', 'endPath'):
            if len(atual) >= 3:
                aneis.append(Polygon(atual))
            atual = []
        else:
            raise ValueError('curva inesperada em ' + nome)
    # contornos com sentidos opostos = furos: usa diferença simétrica
    geo = Polygon()
    for p in aneis:
        geo = geo.symmetric_difference(p.buffer(0))
    return geo


def celulas(linhas_de_cima, linha_topo):
    """Converte linhas (de cima para baixo) em quadrados; linha_topo = índice da linha mais alta."""
    q = []
    for i, cols in enumerate(linhas_de_cima):
        r = linha_topo - i
        q += [box(c * U, r * U, (c + 1) * U, (r + 1) * U) for c in cols]
    return q


def desenha(geo, glyph_set):
    pen = TTGlyphPen(glyph_set)
    geoms = getattr(geo, 'geoms', [geo])
    for g in geoms:
        if g.is_empty:
            continue
        ext = list(g.exterior.coords)[:-1]
        if Polygon(ext).exterior.is_ccw:  # TrueType: contorno externo no sentido horário
            ext = ext[::-1]
        pen.moveTo(ext[0])
        for p in ext[1:]:
            pen.lineTo(p)
        pen.closePath()
        for inter in g.interiors:
            pts = list(inter.coords)[:-1]
            if not Polygon(pts).exterior.is_ccw:
                pts = pts[::-1]
            pen.moveTo(pts[0])
            for p in pts[1:]:
                pen.lineTo(p)
            pen.closePath()
    return pen.glyph()


def main():
    f = TTFont(os.path.join(FONTES, 'PressStart2P-Regular.ttf'))
    for t in ('DSIG',):
        if t in f:
            del f[t]
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    glyf = f['glyf']

    for ch, (base, acento) in LETRAS.items():
        geo = polys_do_glifo(gs, cmap[ord(base)])
        geo = unary_union([geo] + celulas(ACENTOS[acento], 10 if len(ACENTOS[acento]) == 2 else 9))
        glyf[cmap[ord(ch)]] = desenha(geo, gs)

    novos = ['uni%04X' % ord(ch) for ch in EXTRAS]
    f.setGlyphOrder(f.getGlyphOrder() + novos)
    for ch, linhas in EXTRAS.items():
        nome = 'uni%04X' % ord(ch)
        cols = [[c for c, v in enumerate(l) if v == 'X'] for l in linhas]
        geo = unary_union(celulas(cols, 7))
        glyf[nome] = desenha(geo, gs)
        f['hmtx'][nome] = (1000, 0)
        for tabela in f['cmap'].tables:
            if tabela.isUnicode():
                tabela.cmap[ord(ch)] = nome

    # nomes (a original tem Nome de Fonte Reservado)
    for rec in f['name'].names:
        if rec.nameID in (1, 16):
            rec.string = 'CO-OP Pixel'
        elif rec.nameID == 4:
            rec.string = 'CO-OP Pixel Regular'
        elif rec.nameID == 6:
            rec.string = 'COOPPixel-Regular'
        elif rec.nameID == 3:
            rec.string = '1.0;COOP;COOPPixel-Regular'
        elif rec.nameID == 0:
            rec.string = (rec.toUnicode() + ' Modified for CO-OP (2026): full-height accented capitals, '
                          'REC dot, check and cross marks. Licensed under the SIL OFL 1.1.')
    f['OS/2'].usWinAscent = 1400  # acentos passam da altura original
    # ajusta o lsb (margem esquerda) de cada glifo desenhado aqui
    for ch in list(LETRAS) + list(EXTRAS):
        nome = cmap.get(ord(ch), 'uni%04X' % ord(ch))
        g = glyf[nome]
        g.recalcBounds(glyf)
        f['hmtx'][nome] = (1000, g.xMin)
    f.save(os.path.join(FONTES, 'COOPPixel-Regular.ttf'))
    print('ok: COOPPixel-Regular.ttf')


if __name__ == '__main__':
    main()
