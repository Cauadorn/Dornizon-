"""Transforma arte crua (PNG transparente) em figurinha de papel recortado.

Para cada arte: borda de papel cortada "à tesoura" (contorno em facetas), grão de papel,
sombra suave de papel sobre a mesa e uma leve rotação.

Uso:  python3 recorte.py <pasta-cru> <pasta-saida>
      (lê <pasta-cru>/manifesto.json gerado por render.js)
"""
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageFilter

TINTA = (32, 32, 32)      # preto da marca (sombra)
PAPEL_FIG = (255, 255, 255)  # branco (papel da figurinha)
ESCALA = 3  # as artes cruas são renderizadas em 3x


def disco(r):
    r = max(1, int(round(r)))
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def silhueta_recortada(alpha, borda, seed):
    """Máscara da figurinha: arte engrossada pela borda, sem buracos, contorno facetado."""
    m = (alpha > 110).astype(np.uint8) * 255
    m = cv2.dilate(m, disco(borda))
    # fecha reentrâncias pequenas (como um corte de tesoura que não entra em cada cantinho)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, disco(borda * 0.9))
    contornos, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = np.zeros_like(m)
    rng = np.random.default_rng(seed)
    for c in contornos:
        if cv2.contourArea(c) < 50:
            continue
        eps = max(1.5, borda * 0.16)
        poly = cv2.approxPolyDP(c, eps, True).reshape(-1, 2).astype(np.float32)
        # irregularidade leve nos vértices (mão de quem recorta)
        poly += rng.normal(0, borda * 0.035, poly.shape).astype(np.float32)
        # desenha em 4x e reduz: borda lisa e antisserrilhada
        big = np.zeros((m.shape[0] * 4, m.shape[1] * 4), np.uint8)
        cv2.fillPoly(big, [np.round(poly * 4).astype(np.int32)], 255, lineType=cv2.LINE_AA)
        small = cv2.resize(big, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA)
        out = np.maximum(out, small)
    return out


def grao(shape, seed, forca=5.0):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, shape[:2]).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), 0.7)
    return n * forca


def sombra(mask, borda, w, h):
    """Sombra de papel: uma larga e suave + uma curta de contato."""
    m = mask.astype(np.float32) / 255.0
    s1 = cv2.GaussianBlur(m, (0, 0), max(4.0, borda * 0.55))
    s1 = np.roll(np.roll(s1, int(borda * 0.22) + 2, axis=1), int(borda * 0.45) + 3, axis=0)
    s2 = cv2.GaussianBlur(m, (0, 0), 2.2)
    s2 = np.roll(s2, 2, axis=0)
    return np.clip(s1 * 0.30 + s2 * 0.22, 0, 1)


def processa(cru_path, saida_path, borda_px, rot, seed):
    img = np.array(Image.open(cru_path).convert('RGBA')).astype(np.float32)
    borda = borda_px * ESCALA
    folga = int(borda * 2.2 + 30)
    img = np.pad(img, ((folga, folga), (folga, folga), (0, 0)))
    h, w = img.shape[:2]
    a_arte = img[..., 3] / 255.0

    if borda > 0:
        mask = silhueta_recortada(img[..., 3].astype(np.uint8), borda, seed)
        m = mask.astype(np.float32) / 255.0
        papel = np.ones((h, w, 3), np.float32) * np.array(PAPEL_FIG, np.float32)
        papel += grao((h, w), seed)[..., None]
        # leve escurecido na beirada do papel (espessura)
        inner = cv2.erode(mask, disco(max(2, borda * 0.08))).astype(np.float32) / 255.0
        beirada = np.clip(m - inner, 0, 1)
        papel -= beirada[..., None] * 18
        base_rgb, base_a = papel, m
    else:
        base_rgb, base_a = np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32)
        mask = (img[..., 3] > 8).astype(np.uint8) * 255

    sh = sombra(mask if borda > 0 else img[..., 3].astype(np.uint8), max(borda, 14), w, h)

    # composição: sombra -> papel -> arte
    out_rgb = np.ones((h, w, 3), np.float32) * np.array(TINTA, np.float32)
    out_a = sh.copy()
    # papel por cima da sombra
    a2 = base_a
    out_rgb = base_rgb * a2[..., None] + out_rgb * (out_a * (1 - a2))[..., None] / np.maximum(1e-6, (a2 + out_a * (1 - a2)))[..., None] * 1.0
    out_a = a2 + out_a * (1 - a2)
    out_rgb = np.where(out_a[..., None] > 0, out_rgb, 0)
    # arte por cima de tudo (com grão sutil de impressão)
    arte_rgb = img[..., :3] + grao((h, w), seed + 1, 3.0)[..., None]
    a3 = a_arte
    tot = a3 + out_a * (1 - a3)
    out_rgb = (arte_rgb * a3[..., None] + out_rgb * (out_a * (1 - a3))[..., None]) / np.maximum(1e-6, tot)[..., None]
    out_a = tot

    rgba = np.dstack([np.clip(out_rgb, 0, 255), np.clip(out_a * 255, 0, 255)]).astype(np.uint8)
    im = Image.fromarray(rgba, 'RGBA')
    if rot:
        im = im.rotate(-rot, resample=Image.BICUBIC, expand=True)
    bbox = im.getchannel('A').point(lambda v: 255 if v > 3 else 0).getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        im = im.crop((max(0, x0 - 6), max(0, y0 - 6), min(im.width, x1 + 6), min(im.height, y1 + 6)))
    im.save(saida_path, optimize=True)


def main():
    cru, saida = sys.argv[1], sys.argv[2]
    manifesto = json.load(open(os.path.join(cru, 'manifesto.json')))
    for i, info in enumerate(manifesto):
        pasta = os.path.join(saida, info.get('pasta', ''))
        os.makedirs(pasta, exist_ok=True)
        processa(os.path.join(cru, info['out'] + '.png'), os.path.join(pasta, info['out'] + '.png'),
                 float(info.get('borda', 16)), float(info.get('rot', 0)), seed=1000 + i)
    print('figurinhas prontas:', len(manifesto))


if __name__ == '__main__':
    main()
