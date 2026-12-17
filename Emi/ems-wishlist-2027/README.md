# EMS · wishlist 2027 (carrossel de 7, 1080 × 1350)

Versão 2. Segue o layout do post de referência (@gabsdesignerr, "Wishlist 2027 para designers", slides em `referencias/post-referencia/`), nas cores e fontes da EMS:

- palavra gigante em caixa alta condensada com o nome do produto (Anton, permitida pela regra 27 quando a referência pede);
- foto oficial do produto recortada como figurinha, com contorno e sombra;
- texto curto e sincero com o nome do item em negrito;
- capa com o selo da EMS no lugar da foto de rosto, e o @ repetido embaixo como na referência;
- última lâmina com a pergunta "o que tem na sua wishlist?".

Grafismos da marca (componentes do design system EMS), versão 3:
- estrela em retícula (HalftoneStar) cortada pela borda, no máximo duas por lâmina e longe do texto;
- balão de emojis (EmojiBubble) com emojis da Apple em `projeto/emoji/` (emoji-datasource-apple);
- número do item como sticker (StickerWord): 01 a 05;
- moldura de seleção do Figma (SelectionBox) em "2027" e em "valorizem";
- anotação curta com seta à mão.

Lâminas:
1. capa "minha wishlist 2027"
2. sony fx30
3. iphone 18 pro max (burgundy, imagem oficial da Apple)
4. hollyland lark m2s ultimate (kit combo oficial da Hollyland)
5. macbook pro com m5 pro (space black, imagem oficial da Apple)
6. claude e geração de imagem ilimitados
7. clientes que valorizem meu trabalho

As fotos de produto estão em `projeto/produtos/` (são imagens oficiais, recortadas). As duas fotos da lâmina 6 (`projeto/fotos/cetim.png` e `caixa.png`) foram geradas com IA no Figma e representam a "geração de imagem".

Para exportar: `node projeto/render.mjs`. Gera `entrega/wishlist-2027-01..07.png` e `visao-geral.jpg`.

## Versão animada

`node projeto/video.mjs` gera `entrega/animado/wishlist-2027-01..07.mp4` (1080 × 1350, 30 fps, 6 s, em loop), um vídeo por lâmina pra subir no carrossel.
- capa: a Emi pisca um olho só a cada 1,5 s, a primeira logo no começo (pálpebra desenhada por cima do selo só no vídeo; o selo em si não muda), o selo flutua, o balão de emojis dá um pulinho e o 2027 balança;
- sony fx30: a câmera dá duas balançadinhas pro lado;
- produtos: flutuam devagar; a estrela atrás gira; os números e os balões balançam; as setas se desenham;
- último slide: "valorizem" pulsa e a pergunta flutua.
As imagens paradas (`node projeto/render.mjs`) continuam iguais.
