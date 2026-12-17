# EMS · "montei um calendário do advento com desejos pra sua marca"

Carrossel de natal da @itsemsdesign (7 lâminas, 1080 × 1350). **Versão atual: v5.**

## O conceito (v5)

O carrossel inteiro é **um painel de calendário do advento**, uma peça só de ponta a ponta. Cada lâmina é uma portinha de papel aberta, e pela porta aparece a cena do desejo, com a caneca de gorrinho dentro.

- **Formatos das portas:** retângulo, arco, círculo, cápsula e porta dupla.
- **Ligação entre as lâminas:** as abas abertas atravessam o corte pra lâmina vizinha (1→2 e 2→3; a da 5 cai na 4; a porta dupla da 6 encosta na 5 e na 7). As portas fechadas nº 7 e nº 12 ficam em cima dos cortes.
- **Capa:** a porta 01 entreaberta, com luz saindo.
- **Fecho:** a porta nº 24, fechada e embrulhada com fita, que "só abre na dm: uma marca nova".
- **Âncora:** "desejo" em Instrument Serif itálico manteiga, com a pílula "DESEJO Nº 0X".

| # | Desejo | Porta |
|---|---|---|
| 1 | capa: montei um calendário do advento com desejos pra sua *marca.* | 01 entreaberta |
| 2 | que o seu cliente aprove de primeira | retângulo, aba atravessa pra 3 |
| 3 | que a sua agenda de janeiro fique cheia | arco |
| 4 | muito pix caindo na sua conta, | círculo + notificação de pix |
| 5 | que a sua marca brilhe muito | cápsula, aba atravessa pra 4 |
| 6 | férias de verdade, | porta dupla |
| 7 | a porta nº 24 só abre na dm: uma marca *nova.* | fechada, com fita |

As portas são feitas em HTML/CSS 3D, com textura de papel. As fotos de dentro estão em `projeto/cenas/` e foram geradas no Figma com GPT Image.

## Versões anteriores

| Versão | Arquivo | Por que não foi |
|---|---|---|
| v1 | `v1-vetor/` | vetor demais |
| v2 | `projeto/carrossel-v2-recortes.html` | objetos soltos, sem conexão |
| v3 | `projeto/carrossel-v3-cenas.html` | copiou a fórmula do "caça com gato", tudo igual |
| v4 | `projeto/carrossel-v4-desejo.html` | só texto + imagem, sem um conceito que amarrasse |

## Imagens

- Fotos geradas no Figma com GPT Image (gpt-image-2.5-sunburst).
- Recortes em `projeto/natal/recortes/` e cenas em `projeto/cenas/`.
- Arquivo Figma: https://www.figma.com/design/33QmVB2GWPkwhvXOjEKbhE

## Como renderizar

```
cd projeto
node render.mjs                 # entrega/lamina-0X.png + visao-geral.jpg
node render.mjs --saida previa  # prévia
node conferir-margem.mjs
node scripts/conferir-palavra-curta.js carrossel.html
```
