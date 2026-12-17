# EMS · tirei a sua marca no amigo secreto (carrossel 8 × 1080 × 1350)

**Status:** v1, esperando aprovação da Emi. Finais em `entrega/` (`lamina-01..08.png`, `visao-geral.jpg`, `legenda.txt`).

## De onde veio

Referência: carrossel da @jessilima_designer (04/12/2026, `referencias/post-jessilima/`): "coisas que eu desejo pra você, designer, neste final de ano". Cada lâmina tem um "Desejo" em script e um objeto (xícara, contrato, notificações de pix, calendário, praia). A legenda diz: "se eu pudesse embrulhar um presente pra cada designer que me acompanha...".

- **O que veio da ref:** o intuito (presente de fim de ano pra quem segue) e a linguagem: serifa gigante e apertada, texto de apoio em pílulas de cor, um objeto por lâmina e tecido por cima.
- **O que não veio:** o "Desejo" em script repetido, a diagramação, as frases, as fotos de pessoa e o vermelho.

## Decisões de marca

- **Público:** a ref fala com designers; a EMS fala com o dono de marca pequena, que é quem contrata a Emi. Por isso os presentes são os serviços.
- **Jogo de palavras:** amigo secreto. "tirei a sua marca no amigo *secreto.*" O presente é ela deixar de ser secreta: "marca assim é amigo secreto o ano todo".
- **Pilar:** opinião de branding e oferta. Os 4 presentes são os serviços (identidade visual, social media, web design & ux/ui, fotografia & storymaker), e a chamada é um vale-presente.
- **Técnica: ilustração chapada estilo adesivo**, desenhada em SVG no próprio HTML: contorno `tinta` grosso, preenchimento chapado da paleta, borda marfim e sombra dura. Os últimos posts foram o mascote 3D do muse, a colagem do ditado e as cenas geradas do gato. Este não usa 3D, foto, colagem nem gato.
- **Fundos** na família de cor da regra 19: violeta, marfim, ameixa, violeta-2, lavanda-2, creative-purple, marfim e violeta. Rosa e manteiga só de acento.
- **Uma matéria por lâmina:** linho, papel com fibra, meio-tom, listrado tom sobre tom, papel quadriculado, grão forte, papel de presente (estrelinhas da marca a 0,07) e linho. Por cima de tudo, relevo de papel (soft-light 0,45) e grão (overlay 0,28) contínuos.
- **Ligação nos cortes:** o presente atravessa o corte 1|2 de verdade, metade de cada lado. Nos outros cortes, estrela em retícula (`HalftoneStar`) em tamanhos, cores e opacidades diferentes (0,35 a 0,55).
- Peso modular nos títulos (Poppins 600 46px colado na serifa gigante), uma palavra em itálico por título, `HandleTag` em toda lâmina, margem de 90px conferida e nenhuma palavra curta sobrando no fim da linha.

| # | Fundo · matéria | Título | Peça principal |
|---|---|---|---|
| 1 | violeta · linho | tirei a sua marca no amigo *secreto.* | presente com etiqueta "para: sua marca", atravessando para a 2 |
| 2 | marfim · fibra | do jeito que tá, ninguém sabe *quem* ela é. | crachá "olá! meu nome é ???" + pílulas (logo de template, a cor da moda, post de qualquer um) |
| 3 | ameixa · meio-tom | presente 01 · uma cara *própria.* | carimbo e a estrela carimbada com falha de impressão |
| 4 | violeta-2 · listrado | presente 02 · um feed que não *some.* | celular com o grid + notificação "+1.284" |
| 5 | lavanda-2 · quadriculado | presente 03 · um site que *atende* por você. | navegador "suamarca.com.br" com a placa "aberto 24 horas" |
| 6 | creative-purple · grão | presente 04 · fotos que dá vontade de ver de *perto.* | câmera + brilho, pílulas produto / bastidor / e stories |
| 7 | marfim · papel de presente | qual presente a sua marca tá *pedindo?* | 4 etiquetas numeradas 01 a 04 |
| 8 | violeta · linho | e esse aqui já tá *embrulhado.* | vale-presente com o selo EMS no canhoto, "uma marca que ninguém confunde", validade 2027, resgate na dm |

## Como é feito

- `projeto/carrossel.html`: a faixa inteira (8640 × 1350), com os desenhos em SVG.
- `node projeto/render.mjs` gera `entrega/` (use `--saida previa` para testar e `--guia` para ver a margem de 90px).
- `node projeto/conferir-margem.mjs` lista o texto ou elemento que sai da área de 90px. Dois avisos são de propósito: a estrela de fundo da capa e a sombra da câmera.
- `node projeto/scripts/conferir-palavra-curta.js projeto/carrossel.html`
- `assets/i-xoxo-ivory.png` e `assets/i-brilho-manteiga.png` são os ícones da marca tingidos na paleta, para aparecerem no violeta.

## Legenda

Em `entrega/legenda.txt`.
