"""Copia o que foi renderizado em build/ para as pastas de entrega.

  python3 organizar.py video    -> build/video-cru  -> 03-video/(tarjas/quadro-inteiro, visor-de-camera, marca-dagua, guias-de-edicao)
  python3 organizar.py social   -> build/social-cru -> 04-social/(feed, stories, destaques, perfil, modelos)
"""
import os
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

VIDEO = {'tarja-': 'tarjas/quadro-inteiro', 'visor-': 'visor-de-camera', 'marca-dagua': 'marca-dagua', 'guia-': 'guias-de-edicao'}
SOCIAL = {'feed-': 'feed', 'story-': 'stories', 'destaque-': 'destaques', 'perfil-': 'perfil', 'modelo-': 'modelos'}
CARROSSEL = {'feed-03-carrossel-2': 'feed-03-carrossel-2-video', 'feed-03-carrossel-3': 'feed-03-carrossel-3-foto',
             'feed-03-carrossel-4': 'feed-03-carrossel-4-design', 'feed-03-carrossel-5': 'feed-03-carrossel-5-historias',
             'feed-03-carrossel-6': 'feed-03-carrossel-6-chama-no-direct'}


def copia(origem, destino_base, mapa, renomeia=None):
    n = 0
    for f in sorted(os.listdir(origem)):
        base, ext = os.path.splitext(f)
        for prefixo, pasta in mapa.items():
            if f.startswith(prefixo):
                d = os.path.join(destino_base, pasta)
                os.makedirs(d, exist_ok=True)
                shutil.copy(os.path.join(origem, f), os.path.join(d, (renomeia or {}).get(base, base) + ext))
                n += 1
                break
    print(f'{n} arquivos copiados para {destino_base}')


if __name__ == '__main__':
    qual = sys.argv[1] if len(sys.argv) > 1 else ''
    if qual == 'video':
        copia(os.path.join(AQUI, 'build', 'video-cru'), os.path.join(RAIZ, '03-video'), VIDEO)
    elif qual == 'social':
        copia(os.path.join(AQUI, 'build', 'social-cru'), os.path.join(RAIZ, '04-social'), SOCIAL, CARROSSEL)
    else:
        print(__doc__)
