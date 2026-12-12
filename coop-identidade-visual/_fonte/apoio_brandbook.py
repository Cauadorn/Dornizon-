"""Gera as imagens de apoio do brand book (vão para _fonte/build/bb/).

  - cena-16x9.jpg / cena-9x16.jpg: "imagem de vídeo" desfocada (bokeh + silhueta),
    só para mostrar tarjas e sobreposições sem usar foto de banco
  - versões leves das figurinhas e das peças de social (o PDF fica pequeno)
  - quadros das vinhetas
"""
import os
import subprocess
import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
BB = os.path.join(AQUI, 'build', 'bb')
os.makedirs(BB, exist_ok=True)


def cena(w, h, seed, saida):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    u, v = x / w, y / h
    # luz quente vindo da esquerda, sombra azulada à direita
    quente = np.array([214, 150, 96], np.float32)
    frio = np.array([38, 52, 70], np.float32)
    t = np.clip(0.15 + 0.95 * u + 0.25 * (v - 0.5), 0, 1)[..., None]
    img = quente * (1 - t) + frio * t
    img *= (1.05 - 0.45 * ((u - 0.35) ** 2 + (v - 0.45) ** 2))[..., None]
    # bokeh
    cores = [(255, 196, 120), (255, 150, 110), (255, 226, 170), (180, 210, 255)]
    s = max(w, h)
    for _ in range(46):
        cx, cy = rng.uniform(0, w), rng.uniform(0, h * 0.75)
        r = rng.uniform(0.018, 0.06) * s
        a = rng.uniform(0.10, 0.32) * (1.15 - cx / w)
        c = np.array(cores[rng.integers(len(cores))], np.float32)
        d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2)
        m = np.clip((r - d) / (r * 0.12), 0, 1) * a
        img = img * (1 - m[..., None]) + c * m[..., None]
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    base = base.filter(ImageFilter.GaussianBlur(s * 0.004))
    img = np.asarray(base).astype(np.float32)
    # silhueta (pessoa de costas para a luz), um pouco fora de foco
    sil = Image.new('L', (w, h), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(sil)
    if w > h:
        cx, topo, r = w * 0.66, h * 0.20, h * 0.088
    else:
        cx, topo, r = w * 0.56, h * 0.30, w * 0.115
    d.ellipse([cx - r * 0.84, topo, cx + r * 0.84, topo + r * 2.15], fill=255)
    d.rectangle([cx - r * 0.42, topo + r * 1.8, cx + r * 0.42, topo + r * 2.75], fill=255)
    d.ellipse([cx - r * 2.75, topo + r * 2.45, cx + r * 2.75, topo + r * 5.6], fill=255)
    d.polygon([(cx - r * 2.75, topo + r * 4.0), (cx + r * 2.75, topo + r * 4.0), (cx + r * 3.1, h), (cx - r * 3.1, h)], fill=255)
    d.polygon([(cx - r * 1.4, topo + r * 2.5), (cx + r * 1.4, topo + r * 2.5), (cx, topo + r * 2.2)], fill=255)
    sil = sil.filter(ImageFilter.GaussianBlur(s * 0.006))
    m = np.asarray(sil).astype(np.float32)[..., None] / 255
    corpo = np.array([30, 26, 34], np.float32)
    img = img * (1 - m * 0.9) + corpo * (m * 0.9)
    # luz de recorte na borda esquerda da silhueta
    borda = np.asarray(sil.filter(ImageFilter.GaussianBlur(s * 0.004))).astype(np.float32) / 255
    rim = np.clip(borda - np.roll(borda, int(s * 0.006), axis=1), 0, 1)[..., None]
    img += rim * np.array([255, 190, 130], np.float32) * 0.8
    img += rng.normal(0, 4.0, img.shape[:2])[..., None]
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(saida, quality=88)


def leves():
    fig = os.path.join(RAIZ, '03-video', 'figurinhas')
    for pasta in sorted(os.listdir(fig)):
        for nome in sorted(os.listdir(os.path.join(fig, pasta))):
            im = Image.open(os.path.join(fig, pasta, nome))
            for tam, suf in ((420, 'p'), (720, 'm')):
                d = os.path.join(BB, 'fig-' + suf, pasta)
                os.makedirs(d, exist_ok=True)
                c = im.copy()
                c.thumbnail((tam, tam), Image.LANCZOS)
                c.save(os.path.join(d, nome), optimize=True)
    soc = os.path.join(RAIZ, '04-social')
    for pasta in ('feed', 'stories', 'destaques', 'perfil', 'modelos'):
        d = os.path.join(BB, 'social', pasta)
        os.makedirs(d, exist_ok=True)
        for nome in sorted(os.listdir(os.path.join(soc, pasta))):
            im = Image.open(os.path.join(soc, pasta, nome))
            im.thumbnail((540, 960), Image.LANCZOS)
            base = os.path.splitext(nome)[0]
            if im.mode == 'RGBA' and im.getextrema()[3][0] < 255:
                im.save(os.path.join(d, base + '.png'), optimize=True)
            else:
                im.convert('RGB').save(os.path.join(d, base + '.jpg'), quality=90)
    im = Image.open(os.path.join(soc, 'previa-do-perfil.png')).convert('RGB')
    im.save(os.path.join(BB, 'previa-do-perfil.jpg'), quality=92)


def video_leve():
    """Cópias menores dos PNG de vídeo, só para o PDF."""
    vid = os.path.join(RAIZ, '03-video')
    for sub in ('tarjas/quadro-inteiro', 'tarjas/soltas', 'visor-de-camera', 'marca-dagua', 'guias-de-edicao'):
        for nome in sorted(os.listdir(os.path.join(vid, sub))):
            if sub == 'tarjas/soltas' and 'exemplo' not in nome:
                continue
            im = Image.open(os.path.join(vid, sub, nome))
            lim = (720, 1280) if im.height > im.width else (1280, 720)
            if sub == 'tarjas/soltas':
                lim = (720, 720)
            im.thumbnail(lim, Image.LANCZOS)
            d = os.path.join(BB, 'video', sub)
            os.makedirs(d, exist_ok=True)
            im.save(os.path.join(d, nome), optimize=True)


def quadros():
    vin = os.path.join(RAIZ, '03-video', 'vinhetas')
    d = os.path.join(BB, 'vinheta')
    os.makedirs(d, exist_ok=True)
    tempos = {'abertura': [0.45, 0.95, 1.35, 2.6], 'encerramento': [0.7, 1.3, 2.1, 3.6]}
    for tipo, ts in tempos.items():
        for fmt in ('16x9', '9x16'):
            for i, t in enumerate(ts):
                out = os.path.join(d, f'{tipo}-{fmt}-{i}.jpg')
                larg = 960 if fmt == '16x9' else 540
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i',
                                os.path.join(vin, f'coop-vinheta-{tipo}-{fmt}.mp4'), '-frames:v', '1',
                                '-vf', f'scale={larg}:-2', '-q:v', '3', out], check=True)


if __name__ == '__main__':
    cena(1920, 1080, 7, os.path.join(BB, 'cena-16x9.jpg'))
    cena(1080, 1920, 11, os.path.join(BB, 'cena-9x16.jpg'))
    for n in ('cena-16x9.jpg', 'cena-9x16.jpg'):
        im = Image.open(os.path.join(BB, n))
        im.thumbnail((1280, 1280), Image.LANCZOS)
        im.save(os.path.join(BB, n), quality=84)
    leves()
    video_leve()
    quadros()
    print('apoio pronto')
