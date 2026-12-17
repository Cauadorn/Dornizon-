# EMS · "esse ano eu escrevi a cartinha pro papai noel por você"

Carrossel de natal da @itsemsdesign (7 lâminas, 1080 × 1350).

**Referência:** carrossel da @jessilima_designer, "coisas que eu desejo pra você, designer, neste final de ano" (`referencias/post-jessilima/`). De lá veio o tom de desejar coisas boas e o objeto fofo de natal, como a xícara com gorrinho de papai noel.

## Por que a v2

A v1 ("tirei a sua marca no amigo secreto", em `v1-vetor/`) era toda ilustração vetorial em adesivo. Ficou parecida com os outros posts e sem clima de natal. A v2 troca os vetores por **objetos fotográficos de natal** gerados por IA, recortados e com sombra, e usa um tom de cartinha desejando coisas boas.

## Lâminas

| # | Fundo | Texto | Objeto |
|---|---|---|---|
| 1 | violeta + linho | capa: esse ano eu escrevi a cartinha pro papai noel por *você.* | caneca de chocolate com gorrinho (atravessa o corte 1\|2) |
| 2 | marfim + fibra | desejo 01: que o seu cliente aprove de *primeira.* | biscoitos de estrela com check |
| 3 | ameixa + meio-tom | desejo 02: que a sua marca *brilhe.* | estrela dourada de árvore |
| 4 | lavanda-2 + papel amassado | desejo 03: uma marca que dá *orgulho* de mostrar | globo de neve com lojinha |
| 5 | violeta-2 + listrado | desejo 04: férias de *verdade.* | pantufas (uma de cada lado do corte 5\|6) |
| 6 | marfim + fibra | qual desses você quer pra *2027?* | (só tipografia e pílulas numeradas) |
| 7 | violeta + linho | chamada: é só *pedir.* / me chama na dm | presente roxo com laço manteiga |

## Técnica

- Objetos gerados no Figma (gerador de imagem), com fundo #E9E9E9 e cores da paleta no prompt. Originais em `projeto/natal/origem/`; recortes (rembg) em `projeto/natal/recortes/`.
- Arquivo Figma: https://www.figma.com/design/33QmVB2GWPkwhvXOjEKbhE
- Tipografia: Poppins 600 + Instrument Serif, uma palavra em itálico por título. Rosa como destaque em fundo claro e manteiga em fundo escuro. Pílulas vinho dão o calor de natal.
- Estrelas em retícula ligam os cortes; relevo de papel e grão contínuos por cima.

## Como renderizar

```
cd projeto
node render.mjs                 # entrega/lamina-0X.png + visao-geral.jpg
node render.mjs --saida previa  # prévia
node conferir-margem.mjs        # margem de 90 px
node scripts/conferir-palavra-curta.js carrossel.html
```
