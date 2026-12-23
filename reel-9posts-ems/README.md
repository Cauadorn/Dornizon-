# Reel EMS: "1 foto, 9 posts"

1080 × 1920, 30 fps, 18 s. Referência de formato: reel da @gabicaetano.design (Df94Ik6hfv8). Daqui só vem a ideia; foto, textos e as 9 composições são próprias.

- `entrega/reel-9posts-ems.mp4`: o vídeo. `entrega/posts/`: as 9 artes em 1080 × 1350.
- `index.html`: artes (`ARTES`), textos e tempos em batidas (`FOTO`, `SERVE`, `ART`, `GRADE`, `FIM`). Abra com `?play` para assistir.
- `trilha.py`: trilha original a 90 bpm, sem direito autoral. Gera `trilha.wav`.
- `recortes.py`: como saíram os recortes e a retícula (registro; caminhos do ambiente original).
- `assets/foto.jpg`: cereja gerada por IA (Nano Banana Pro). `assets/emi.webp`: foto do site emsdesign.com.br.

## Trocar a foto da Emi por um clipe filmado

```
node render.mjs --clipe emi.mov
```

Clipe vertical, câmera parada, 18 s (se for menor, repete), rosto no terço do meio e parede clara livre em cima.
