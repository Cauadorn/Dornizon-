# gera uma textura diferente para cada lâmina (tiles em escala de cinza, 128 = neutro p/ overlay)
import numpy as np, sys, os
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFilter
out = sys.argv[1]; rng = np.random.default_rng(12)
def salva(a, nome, alpha=None):
    a = np.clip(a, 0, 255).astype(np.uint8)
    im = Image.fromarray(a, 'L') if alpha is None else Image.fromarray(np.dstack([a, a, a, np.clip(alpha, 0, 255).astype(np.uint8)]), 'RGBA')
    im.save(os.path.join(out, nome)); print(nome, im.size)
# 1 capa: grão grosso de risografia
n = ndimage.gaussian_filter(rng.standard_normal((512, 512)), 1.3, mode='wrap'); n = n / n.std()
salva(128 + n * 55, 'tx-grao-grosso.png')
# 2 marfim pautado: fibras de papel (fios finos soltos)
W = 900; im = Image.new('L', (W, W), 128); d = ImageDraw.Draw(im)
for _ in range(1400):
    x, y = rng.uniform(0, W, 2); ang = rng.uniform(0, np.pi); L = rng.uniform(8, 46)
    pts = [(x, y)]
    for k in range(5):
        ang += rng.normal(0, .35); x += np.cos(ang) * L / 5; y += np.sin(ang) * L / 5; pts.append((x, y))
    d.line(pts, fill=int(rng.choice([88, 100, 112])), width=1)
im = im.filter(ImageFilter.GaussianBlur(.5)); a = np.array(im).astype(float)
a += ndimage.gaussian_filter(rng.standard_normal((W, W)), 6, mode='wrap') * 60
salva(a, 'tx-fibras.png')
# 3 ameixa: sarja (tecido em diagonal)
S = 256; y, x = np.mgrid[0:S, 0:S]
tw = np.sin((x + y) * 2 * np.pi / 8) * .6 + np.sin((x - y) * 2 * np.pi / 32) * .15
tw += ndimage.gaussian_filter(rng.standard_normal((S, S)), .8, mode='wrap') * .5
salva(128 + tw * 40, 'tx-sarja.png')
# 5 violeta: xerox (riscos horizontais de toner + pontinhos)
H, Wd = 1350, 1080
rows = ndimage.gaussian_filter(rng.standard_normal(H), 1.2); rows = rows / rows.std()
streak = np.repeat(rows[:, None], Wd, 1) * ndimage.gaussian_filter(rng.standard_normal((H, Wd)), (0.5, 40)) * 3
spk = (rng.random((H, Wd)) < .004) * rng.choice([-1, 1], (H, Wd)) * 160
spk = ndimage.gaussian_filter(spk.astype(float), .7) * 3
salva(128 + streak * 18 + spk, 'tx-xerox.png')
# 6 marfim: lona (trama de tecido grosso)
S = 300; y, x = np.mgrid[0:S, 0:S]
jx = ndimage.gaussian_filter(rng.standard_normal(S), 3, mode='wrap') * 1.5
jy = ndimage.gaussian_filter(rng.standard_normal(S), 3, mode='wrap') * 1.5
fx = np.sin((x + jy[y]) * 2 * np.pi / 6); fy = np.sin((y + jx[x]) * 2 * np.pi / 6)
weave = np.where(((x // 6 + y // 6) % 2) == 0, fx, fy) * .7 + ndimage.gaussian_filter(rng.standard_normal((S, S)), .7, mode='wrap') * .35
salva(128 + weave * 38, 'tx-lona.png')
# 7 ameixa escuro: glitter (pontos de brilho com halo), para screen
S = 600; g = np.zeros((S, S))
for _ in range(520):
    cx, cy = rng.integers(0, S, 2); r = rng.choice([1, 1, 1, 2]); g[cy, cx] = rng.uniform(.4, 1) * (3 if r == 2 else 1)
g = ndimage.gaussian_filter(g, .8, mode='wrap') * 1.6 + ndimage.gaussian_filter(g, 3, mode='wrap') * 6
salva(g * 255, 'tx-glitter.png')
