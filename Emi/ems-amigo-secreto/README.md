# EMS · "esse ano eu escrevi a cartinha pro papai noel por você"

Carrossel de natal da @itsemsdesign (7 lâminas, 1080 × 1350).

**Referência:** carrossel da @jessilima_designer, "coisas que eu desejo pra você, designer, neste final de ano" (`referencias/post-jessilima/`). De lá vieram:
- a palavra-âncora **"desejo"** repetida grande em toda lâmina;
- o bloco centralizado com serifa apertada e pílulas embaixo;
- a xícara com gorrinho de papai noel.

## A v3, e por que houve três versões

| Versão | Onde está | Como era | O que a Emi achou |
|---|---|---|---|
| v1 | `v1-vetor/` | ilustração vetorial | vetor demais, sem clima de natal |
| v2 | `projeto/carrossel-v2-recortes.html` | objetos recortados soltos, cada lâmina de uma cor | sem conexão, muito espaço sobrando, longe dos posts recentes |
| v3 | atual | ver abaixo | — |

A v3 segue o que funcionou nos posts recentes ("caça com gato", "o muse no estúdio"):
- **um personagem fixo**: a mesma caneca lilás com gorrinho vinho, em cena fotográfica inteira;
- **só duas paredes alternando**: violeta e ameixa (com a praia na lâmina de férias);
- os mesmos elementos em todas as lâminas: âncora "desejo" em manteiga, texto em marfim, pílulas marfim + vinho.

## Lâminas

| # | Parede | Texto | Cena com a caneca |
|---|---|---|---|
| 1 | violeta | esse ano eu escrevi a cartinha pro papai noel por *você.* | cartinha no envelope com lacre |
| 2 | ameixa | *desejo* que a sua agenda de janeiro já comece cheia | calendário todo marcado |
| 3 | violeta | *desejo* que o seu cliente aprove de primeira | carimbo de coração com check |
| 4 | ameixa | *desejo* muito pix caindo na sua conta, | cofrinho, moedas e celular |
| 5 | violeta | *desejo* que a sua marca brilhe | estrela dourada acesa |
| 6 | céu lavanda | *desejo* férias de verdade, | praia, notebook coberto pela toalha |
| 7 | violeta | que o seu presente seja uma marca *nova.* / me chama na dm | presente com etiqueta "pra você" |

## Técnica

- **Fotos:** cenas inteiras geradas no Figma com GPT Image (gpt-image-2.5-sunburst), com as cores em hex no prompt. Estão em `projeto/cenas/`.
- **Arquivo Figma:** https://www.figma.com/design/33QmVB2GWPkwhvXOjEKbhE
- **Ligação entre lâminas:** é o próprio sistema (personagem, âncora e paleta), mais uma estrela em retícula em cada corte, no topo.

## Como renderizar

```
cd projeto
node render.mjs                 # entrega/lamina-0X.png + visao-geral.jpg
node render.mjs --saida previa  # prévia
node conferir-margem.mjs        # margem de 90 px
node scripts/conferir-palavra-curta.js carrossel.html
```
