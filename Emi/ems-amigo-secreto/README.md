# EMS · "coisas que eu desejo pra você que tem marca, neste natal"

Carrossel de natal da @itsemsdesign (7 lâminas, 1080 × 1350).

**Referência:** carrossel da @jessilima_designer, "coisas que eu desejo pra você, designer, neste final de ano" (`referencias/post-jessilima/`).

## O que se repete e o que varia (v4)

Este é o meio-termo da referência:

- **Repete em todas as lâminas:**
  - a âncora "desejo" em Instrument Serif itálico;
  - o bloco centralizado em serifa apertada;
  - as pílulas;
  - a paleta curta alternando marfim, violeta, ameixa e lavanda.
- **Varia em cada lâmina:** o recurso visual.

| # | Fundo | Texto | Recurso |
|---|---|---|---|
| 1 | marfim + fibra | coisas que eu desejo *pra você,* que tem marca, neste natal. | xícara com gorrinho (foto recortada) encostando no título |
| 2 | violeta + linho | *desejo* que o seu cliente aprove tudo de primeira | só tipografia e pílulas |
| 3 | ameixa + grão | *desejo* que a sua agenda de janeiro fique cheia | calendário de janeiro 2027 marcado |
| 4 | lavanda-2 + papel amassado | *desejo* muito pix caindo na sua conta, | notificações de pix empilhadas |
| 5 | violeta + linho | *desejo* que a sua marca brilhe muito | um objeto só: a estrela dourada |
| 6 | foto inteira | *desejo* férias de verdade, | a praia ocupando a lâmina (como a referência) |
| 7 | marfim + fibra | que o seu presente seja uma marca *nova.* | presente + chamada pra dm e pergunta |

A **ligação entre as lâminas** são as estrelas em retícula atravessando os cortes, que fazem o papel da flor apagada da referência, cada uma num lugar.

## Versões anteriores

| Versão | Arquivo | Por que não foi |
|---|---|---|
| v1 | `v1-vetor/` | vetor demais |
| v2 | `projeto/carrossel-v2-recortes.html` | objetos soltos, sem conexão |
| v3 | `projeto/carrossel-v3-cenas.html` | copiou a fórmula do "caça com gato", tudo igual |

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
