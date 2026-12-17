# EMS · "lista de desejos pra sua marca em 2027"

Carrossel de natal da @itsemsdesign (7 lâminas, 1080 × 1350). **Versão atual: v7.**

## De onde veio

Montado em cima do que os posts aprovados e as referências têm em comum (figurinhas raras, 5 direções pet, contabilidade "antes de janeiro", psicóloga):

- **conteúdo de verdade:** cada desejo vem com um "como chegar lá" prático;
- **cada lâmina num suporte diferente** (etiqueta de presente, cartão, celular, direct, checklist em papel, e-mail, enquete), com a mesma paleta e a mesma tipografia;
- **tipo grande com objeto real interagindo:** a bolinha pendurada no "reconhecida", a bengala no celular, o biscoito com check no checklist;
- Anton + Instrument Serif itálico + Poppins.

| # | Fundo | Suporte | Desejo |
|---|---|---|---|
| 1 | violeta + estrelas em retícula | caneca com gorrinho + etiqueta "para: sua marca" | capa: lista de desejos pra sua marca em *2027* |
| 2 | marfim pautado | bolinha no título + cartão "como chegar lá" | reconhecida *de longe* (2 fontes, 3 cores, 1 elemento) |
| 3 | ameixa | celular com o feed + papel com fita | um feed com cara de *uma* marca só (o teste do print) |
| 4 | lavanda | conversa com avatares e reação (sem mockup) | "quem fez?" e não "quanto é?" |
| 5 | violeta | checklist em papel + calendário de mesa "JAN 1" | antes de janeiro: (checklist de 5 itens) |
| 6 | marfim | notebook com a resposta automática + post-it | descanse *de verdade* |
| 7 | ameixa | "a lista tá feita. agora me conta: QUAL DESSES você *quer* pra 2027?" + enquete + estrela de natal grande com pisca-pisca no canto de baixo + etiqueta @itsemsdesign com cursor no alto (sem o presente e sem o selo) | qual desses você *quer* pra 2027? comenta o número |

Ligações entre as lâminas: a caneca da capa pega no título e passa pra lâmina 2; nos cortes 1|2, 3|4 e 5|6 (quando a próxima lâmina é clara) a estrela em retícula vira **rosa** e atravessa o corte.

Ajustes da v7.1 (feedback da Emi): caneca maior encaixada no título; cursor e caixa de seleção do Figma de volta (`emi`, `seu cliente`, `você`); títulos sem ponto final e mais juntos; "marca só" sem viúva; celular maior com o perfil completo; biscoitos ao lado do "antes de"; e-mail de resposta automática dentro de um notebook, com post-it; estrela maior na enquete.

Ajustes da v7.2: a seleção do "de longe" é medida pela tinta da letra (sempre abraça o texto); celular mais perto e mais reto, sem a bengala; "quem fez?" sem seleção, com a conversa ancorada em avatares; o calendário "JAN 1" no lugar dos biscoitos.

Texturas de fundo, **uma diferente por lâmina** (geradas por `projeto/scripts/gerar-texturas.py` em `assets/tx-*.png`):

| # | Textura |
|---|---|
| 1 | grão grosso de risografia |
| 2 | fibras de papel, sobre a pauta |
| 3 | sarja (tecido em diagonal) |
| 4 | meio-tom em degradê (pontos que crescem pro canto) |
| 5 | xerox (riscos de toner e pontinhos) |
| 6 | lona (trama de tecido grosso) |
| 7 | glitter (pontos de brilho) |

Por cima de tudo, em comum:
- **tinta irregular** de página em tudo (`--tx-mancha`, manchas grandes em soft-light);
- **grão de filme** fino em tudo (`--tx-fino`, overlay + multiply pra aparecer também nos fundos claros);
- **trama de linho** nos fundos marfim e nos papéis (`--trama`);
- **retícula de risografia** no fundo lavanda e no ameixa (`--riso`);
- **títulos com textura, só alguns:** "lista de desejos" e "antes de janeiro" com impressão gasta (`.gasto`, máscara `assets/tx-gasto.png`); "reconhecida" com retícula dentro da letra (`.tit-reticula`); "descanse" com grão de riso dentro (`.tit-riso`). "Quem fez?" e os títulos em serifa ficam lisos.

## Versões anteriores

| Versão | Arquivo | Por que não foi |
|---|---|---|
| v1 | `v1-vetor/` | vetor demais |
| v2 | `projeto/carrossel-v2-recortes.html` | objetos soltos, sem conexão |
| v3 | `projeto/carrossel-v3-cenas.html` | copiou a fórmula do "caça com gato", tudo igual |
| v4 | `projeto/carrossel-v4-desejo.html` | só texto + imagem, sem um conceito que amarrasse |
| v5 | `projeto/carrossel-v5-portas.html` | portas de calendário do advento: não funcionou |
| v6 | `projeto/carrossel-v6-carta.html` | cartinha pro papai noel: piada sem conteúdo |

## Imagens

- Fotos geradas no Figma com GPT Image (gpt-image-2.5-sunburst).
- Recortes em `projeto/natal/recortes/` (bolinha, bengala e pinho novos na v7) e cenas em `projeto/cenas/`.
- Arquivo Figma: https://www.figma.com/design/33QmVB2GWPkwhvXOjEKbhE

## Como renderizar

```
cd projeto
node render.mjs                 # entrega/lamina-0X.png + visao-geral.jpg
node render.mjs --saida previa  # prévia
node conferir-margem.mjs
node scripts/conferir-palavra-curta.js carrossel.html
```
