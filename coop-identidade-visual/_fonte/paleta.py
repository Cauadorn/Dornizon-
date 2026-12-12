"""Gera os arquivos de paleta em 02-cores-e-fontes/:
   paleta-coop.ase (Adobe), paleta-coop.txt, paleta-coop.png e a textura de grão."""
import os
import shutil
import struct
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(os.path.dirname(AQUI), '02-cores-e-fontes')
FONTES = os.path.join(DEST, 'fontes')

CORES = [  # nome, hex, cmyk aproximado
    ('Rosa REC', '#FF3D6E', (0, 76, 57, 0)),
    ('Amarelo Fita', '#FFD23F', (0, 18, 75, 0)),
    ('Papel', '#F6ECDC', (0, 4, 11, 4)),
    ('Tinta', '#141118', (17, 29, 0, 91)),
    ('Figurinha', '#FFFDF8', (0, 1, 3, 0)),
]


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def nome_ase(txt):
    t = (txt + '\0').encode('utf-16-be')
    return struct.pack('>H', len(t) // 2) + t


def ase(caminho):
    blocos = [struct.pack('>HI', 0xC001, len(nome_ase('CO-OP'))) + nome_ase('CO-OP')]
    for nome, h, _ in CORES:
        r, g, b = (v / 255 for v in rgb(h))
        corpo = nome_ase(nome) + b'RGB ' + struct.pack('>fffH', r, g, b, 0)
        blocos.append(struct.pack('>HI', 0x0001, len(corpo)) + corpo)
    blocos.append(struct.pack('>HI', 0xC002, 0))
    with open(caminho, 'wb') as f:
        f.write(b'ASEF' + struct.pack('>HHI', 1, 0, len(blocos)) + b''.join(blocos))


def txt(caminho):
    linhas = ['CO-OP · paleta', '', f"{'cor':<14}{'HEX':<10}{'RGB':<16}CMYK (aproximado)"]
    for nome, h, c in CORES:
        r, g, b = rgb(h)
        linhas.append(f"{nome:<14}{h:<10}{f'{r} {g} {b}':<16}{' '.join(map(str, c))}")
    linhas += ['', 'Proporção de uso: tinta 30%, papel 25%, rosa 25%, amarelo 15%, figurinha 5%.',
               'CMYK aproximado: peçam prova de cor na gráfica antes de imprimir.']
    open(caminho, 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')


def png(caminho):
    W, H = 2000, 900
    im = Image.new('RGB', (W, H), rgb('#F6ECDC'))
    d = ImageDraw.Draw(im)
    pixel = ImageFont.truetype(os.path.join(FONTES, 'COOPPixel-Regular.ttf'), 24)
    grot = ImageFont.truetype(os.path.join(FONTES, 'SpaceGrotesk[wght].ttf'), 46)
    grot.set_variation_by_axes([700])
    peq = ImageFont.truetype(os.path.join(FONTES, 'SpaceGrotesk[wght].ttf'), 28)
    peq.set_variation_by_axes([500])
    larg = (W - 120 - 4 * 30) // 5
    for i, (nome, h, c) in enumerate(CORES):
        x = 60 + i * (larg + 30)
        tinta = rgb('#141118')
        d.rectangle([x, 60, x + larg, H - 60], fill=rgb(h), outline=tinta if h in ('#FFFDF8', '#F6ECDC') else None, width=4)
        cor_txt = rgb('#F6ECDC') if h == '#141118' else tinta
        d.text((x + 30, 100), nome.upper(), font=pixel, fill=cor_txt)
        d.text((x + 30, H - 300), h, font=grot, fill=cor_txt)
        r, g, b = rgb(h)
        d.text((x + 30, H - 220), f'RGB {r} {g} {b}', font=peq, fill=cor_txt)
        d.text((x + 30, H - 175), 'CMYK ' + ' '.join(map(str, c)), font=peq, fill=cor_txt)
    im.save(caminho)


if __name__ == '__main__':
    ase(os.path.join(DEST, 'paleta-coop.ase'))
    txt(os.path.join(DEST, 'paleta-coop.txt'))
    png(os.path.join(DEST, 'paleta-coop.png'))
    shutil.copy(os.path.join(AQUI, 'textura-grao.png'), os.path.join(DEST, 'textura-grao.png'))
    print('paleta pronta')
