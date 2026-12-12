"""Gera ruido-vhs.png: faixas de ruído de tracking (fita VHS) em fundo transparente, 1920x1080.
Usado por cima de vídeo, posts e vinhetas. Rodar: python3 texturas.py"""
import os
import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))


def faixa(alpha, y0, alt, forca, rng):
    W = alpha.shape[1]
    for y in range(y0, min(y0 + alt, alpha.shape[0])):
        t = (y - y0) / max(alt - 1, 1)
        env = np.sin(np.pi * t) ** .6 * forca
        # riscos horizontais compridos, de comprimentos variados
        linha = np.zeros(W)
        x = 0
        while x < W:
            comp = int(rng.integers(8, 140))
            if rng.random() < .55:
                linha[x:x + comp] = rng.uniform(.25, 1.0)
            x += comp + int(rng.integers(2, 60))
        alpha[y] = np.maximum(alpha[y], linha * env)
    # linha clara no topo da faixa
    alpha[y0:y0 + 2] = np.maximum(alpha[y0:y0 + 2], .55 * forca)


def main():
    rng = np.random.default_rng(7)
    W, H = 1920, 1080
    a = np.zeros((H, W))
    faixa(a, 742, 46, .9, rng)
    faixa(a, 812, 14, .55, rng)
    faixa(a, 120, 10, .35, rng)
    img = np.zeros((H, W, 4), np.uint8)
    img[..., :3] = 255
    img[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    im = Image.fromarray(img, 'RGBA').filter(ImageFilter.GaussianBlur(.6))
    im.save(os.path.join(AQUI, 'ruido-vhs.png'), optimize=True)
    print('ruido-vhs.png ok')


if __name__ == '__main__':
    main()
