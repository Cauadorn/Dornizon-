# EMS · "a sua marca escreveu uma cartinha pro papai noel e eu li"

Carrossel de natal da @itsemsdesign (7 lâminas, 1080 × 1350). **Versão atual: v6, feita do zero.**

## O conceito

Quem narra é a **marca do cliente**, numa cartinha pro papai noel. Cada pedido da carta é uma dor real de quem tem marca, contada como piada. Nas margens, a Emi "corrige" a carta com caneta rosa, como se estivesse revisando um briefing. A piada abre a porta e o argumento vende.

| # | Foto (flat lay em veludo violeta) | Texto |
|---|---|---|
| 1 | envelope com lacre | a sua marca escreveu uma cartinha pro papai noel e eu *li.* · "de: sua marca" · nota: *abri sem querer.* |
| 2 | carta + caneca com gorrinho | querido papai noel, esse ano eu me comportei. postei ~~todo dia~~ quase todo dia… · *(a gente viu.)* |
| 3 | carta + biscoitos e lápis rosa | 1. uma logo que não fosse ~~igual~~ parecida com a do concorrente · *anotado.* |
| 4 | carta + bolinhas e fita | 2. um feed que parecesse de uma marca só, e não de ~~três~~ quatro · *isso tem jeito.* |
| 5 | carta + bengala de doce | 3. que perguntassem "quem fez?" e não "quanto é?" · *essa é a minha favorita.* |
| 6 | carta + caneta-tinteiro e lacre | ps: se o trenó estiver lotado, pode mandar a emi mesmo. com carinho, *sua marca* · *pode deixar.* |
| 7 | caneca, celular e presente | o papai noel tá com a agenda lotada. a minha ainda tem vaga pra *janeiro.* · dm chegando no celular · me chama na dm |

## Técnica

- **Fotos:** em `projeto/carta/`, geradas no Figma com GPT Image, com o papel em branco. O texto da carta é aplicado em HTML: Instrument Serif em tinta, multiplicado sobre o papel.
- **Caneta da Emi:** Instrument Serif itálico rosa, com risco e sublinhado à mão.
- **Ligação entre as lâminas:** a própria carta, que vai virando de página (1/5 a 5/5), sempre sobre o mesmo veludo.

## Versões anteriores

| Versão | Arquivo | Por que não foi |
|---|---|---|
| v1 | `v1-vetor/` | vetor demais |
| v2 | `projeto/carrossel-v2-recortes.html` | objetos soltos, sem conexão |
| v3 | `projeto/carrossel-v3-cenas.html` | copiou a fórmula do "caça com gato", tudo igual |
| v4 | `projeto/carrossel-v4-desejo.html` | só texto + imagem, sem um conceito que amarrasse |
| v5 | `projeto/carrossel-v5-portas.html` | portas de calendário do advento: não funcionou |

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
