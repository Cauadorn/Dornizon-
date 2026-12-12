# Passagem de bastão: Agência CO-OP (para o Claude Code no computador)

Este arquivo é para o Claude Code que vai continuar o trabalho **no computador**, dentro da pasta **config artes**. Ele resume tudo o que foi feito numa conversa anterior na nuvem, o que já está aprovado e o que precisa mudar. Leia inteiro antes de mexer em qualquer arquivo.

---

## 1. Quem é o cliente

- Um casal está abrindo uma agência criativa do zero: a **Agência CO-OP**.
- Eles trabalham como storymakers, videomakers, fotógrafos e designers, sem nicho.
- Gostam de cinema, séries de suspense e policiais, Marvel, cultura pop, rock e emo, animação e jogos.
- Falam português e olham os arquivos **no iPhone**. Respostas em português, curtas e sem jargão.
- Eles já têm um sistema próprio para fazer artes nesta pasta (config artes). Use o que já existir aqui antes de inventar outro jeito.

---

## 2. Como chegamos até aqui

1. **v1 (rejeitada):** paleta rosa e amarela, com cara de arcade. Eles acharam "muito feminino, muito menininha" e com cara de videogame.
2. **v2 (atual, nesta pasta):** laranja, preto e cinza, com direção analógica (VHS, TV de tubo, barras de cor, fita de set). Está no caminho certo, mas ficou **exagerada**: é o que precisa ser corrigido agora (seção 5).

---

## 3. O que está aprovado e NÃO deve mudar

- **Nome:** Agência CO-OP. Sempre "CO-OP" em caixa alta e com hífen.
- **Logo:** o desenho em pixel do CO-OP com sombra sólida deslocada. **Não redesenhar.** Só cores.
  - A sombra é laranja sempre que o fundo deixa.
  - Os arquivos prontos estão em `01-logo/svg` e `01-logo/png` (24 versões). Para gerar de novo: `_fonte/logo.py`.
- **Paleta** (veio das anotações do projeto Ousa, que eles mesmos fizeram):

  | Cor | HEX | Uso |
  |---|---|---|
  | Laranja REC | `#FF6200` | 15%, destaque |
  | Preto | `#202020` | 40% |
  | Grafite | `#2D2D2D` | 15% |
  | Cinza | `#E6E6E6` | 25% |
  | Branco | `#FFFFFF` | 5% |

- **Contraste:** laranja sobre cinza (2,4:1) ou sobre branco (3:1) só em título grande. Preto sobre grafite e cinza sobre branco: evitar.
- **Fontes:**
  - CO-OP Pixel para o logo e as letras de tela (REC, PLAY, timecode);
  - Space Grotesk para títulos e textos;
  - Permanent Marker só em anotações curtas.

  A Space Grotesk e a Permanent Marker **não têm** ◀ ▶ ● ★ ✓ ✗: troque só o símbolo para a CO-OP Pixel (em `_fonte/analogico.js` existe `AN.simb()` para isso).
- **Textos:**
  - slogan: **"Ninguém cria sozinho."**;
  - descritor: "agência criativa";
  - Instagram: **@agencia.coop** (alternativas: @agenciacoop, @coop.agencia, @agencia.co.op);
  - lados da fita: "lado A / lado B", no lugar de P1/P2.

  Proibido usar termos de jogo ("zerar", "GG", "player", "pega o controle", "modo cooperativo"), corações, estrelas e brilhos.

---

## 4. O que eles pediram, nas palavras deles (resumo fiel)

- "Não é pra lembrar videogame. Não é pra lembrar mundo geek."
- "O analógico é o caminho": analógico misturado com contemporâneo e tecnologia.
- Não pode parecer infantil: "mais voltada para agência… pode parecer até uma coisa mais madura". Tem que "passar até uma seriedade".

**As 11 imagens de referência** que eles mandaram (peça para reenviarem; a descrição abaixo é só para guiar):
1. grade de cartões com cantos arredondados e ícones de pixel;
2. adesivo recortado com extrusão preta grossa (estilo "RUTA CULTA");
3. cartela de adesivos: selo redondo com texto em volta, pílula e escudo;
4. fita adesiva com texto repetido, fitas cruzadas e TVs de tubo;
5. pôster estilo VHS em laranja, creme e grafite, com título grotesco enorme, legendas editoriais pequenas nos cantos, ◀◀ e etiqueta escrita à mão;
6. **computador retrô com a tela "We're Live!"**;
7. pôster com logo em pixel e cartões de paleta com teclas 3D.

---

## 5. O que precisa mudar AGORA (feedback mais recente)

1. **Menos informação.** O social media está com coisa demais em cada peça. Cada post com uma ideia só, com mais respiro.
2. **Margem de segurança de 150 px** em todas as peças. Nada encostado na borda; tudo mais centralizado. Hoje as peças usam de 64 a 90 px.
3. **Grafismo de fundo.** Falta um grafismo atrás das peças para dar cara de agência. Algumas ideias: grid fino, padrão com o módulo de pixel do logo, faixas de barras de cor bem sutis, linhas de varredura ou a forma do monograma em grande escala. Deve ser discreto e ficar atrás do conteúdo.
4. **A fita VHS** está desenhada demais. Deixe-a mais próxima da referência 5: mais limpa e mais gráfica.
5. **Troque a TV de tubo por um computador retrô**, como na referência 6 ("We're Live!"). Vale para o post "Prazer, CO-OP", para o story da agenda e para a capa do manual.
6. **"Prazer, CO-OP" (feed-01)** é a referência boa: partir dele.
7. **Mais criatividade:** composições menos óbvias, sem repetir a mesma fórmula em todos os posts.
8. **Social media no jeito da Emily.** Eles querem que o social siga a forma como a Emily faz o dela. Existe a skill `marca-ems` neste computador: use-a como referência de **método** (organização do feed, ritmo, tipos de post, carrosséis e legendas), **não** copie o visual nem a marca dela.
9. **Tudo roda neste computador.** Não publicar nada na nuvem.

**Combine o processo:** mostre 2 ou 3 posts refeitos primeiro (em PNG, para eles verem no iPhone) e só depois refaça o kit inteiro e o manual.

---

## 6. Onde está cada coisa

```
coop-identidade-visual/
├── 00-brandbook/coop-brandbook.pdf   manual v2 (35 páginas). Refazer depois do social.
├── 01-logo/                          logo aprovado (não mexer no desenho)
├── 02-cores-e-fontes/                fontes, paleta e textura de grão
├── 03-video/                         84 figurinhas, tarjas, visor, marca d'água, vinhetas
├── 04-social/                        posts, stories, destaques, perfil, legendas.md
├── LEIA-ME.md                        mapa do pacote e todos os comandos
└── _fonte/                           código que gera tudo
```

**Arquivos de código mais importantes (`_fonte/`):**

| Arquivo | O que faz |
|---|---|
| `brand.css` | variáveis de cor e fonte, grão (`.grao`) e varredura (`.scan`) |
| `analogico.js` | componentes em `window.AN`: `vhs`, `crt` (TV), `barras`, `fitaSet`, `etiqueta`, `lombada`, `osd`, `leg`, `selo`, `marca`, `monograma`, `assinatura`, `simb`. **É aqui que entra o novo `AN.computador()`.** |
| `pixel-icones.js` | ícones de pixel (`ICONES`, `pix()`) |
| `social.html` | as 32 artes do Instagram (feed, stories, destaques, perfil, modelos). **Principal arquivo a refazer.** |
| `previa-perfil.html` | prévia do perfil (grade do feed num iPhone) |
| `figurinhas.html` e `recorte.py` | figurinhas recortadas |
| `video.html`, `tarjas.html`, `vinheta.html` e `vinheta.js` | peças de vídeo (a vinheta usa a TV: trocar pelo computador também) |
| `brandbook.html` e `apoio_brandbook.py` | o manual, montado a partir de miniaturas em `build/bb` |
| `render.js` e `pdf.js` | renderização com Playwright (PNG por `.pagina[data-out]` e PDF 1920×1080) |

---

## 7. Como gerar (rodar de dentro de `_fonte`)

**Precisa ter:**
- Node 18+ com `npm install playwright` e `npx playwright install chromium`;
- Python 3.10+ com `pip install pillow numpy opencv-python-headless fonttools uharfbuzz shapely`;
- ffmpeg.

```bash
# social (1080×1350)
node render.js paginas social.html build/social-cru 1080 1350 1
python3 organizar.py social
node render.js paginas previa-perfil.html ../04-social 1920 1080 1

# manual (depois de todo o resto)
python3 apoio_brandbook.py
node pdf.js brandbook.html ../00-brandbook/coop-brandbook.pdf
```

A lista completa, na ordem, está no `LEIA-ME.md`. Para testar um post só, renderize e abra o PNG antes de seguir.

---

## 8. Cuidados técnicos (aprendidos no caminho)

- **PDF no iPhone:** não use `background-clip:text`, `mix-blend-mode`, `backdrop-filter` nem `-webkit-text-stroke`; eles quebram no iPhone. Evite também `filter`/`box-shadow` com desfoque no manual, porque viram imagem pesada no PDF. Use sombras sólidas.
- Confira as fontes do PDF com `pdffonts`: só podem aparecer Space Grotesk, CO-OP Pixel, Permanent Marker e Press Start 2P.
- Sempre revise o resultado **olhando as imagens** (folha de contato com miniaturas), não só pelo código. Os erros mais comuns foram texto sobreposto, símbolo caindo em fonte errada e elemento cortado na borda.
- **Não gaste créditos** de geração de imagem por IA (Higgsfield, Freepik etc.) sem perguntar antes. Objetos em vetor/HTML são o padrão.
- Não coloque nome, e-mail ou telefone reais deles em nenhuma peça: use textos de exemplo.

---

## 9. Pendências que continuam valendo

- Conferir se o @agencia.coop está livre.
- Pesquisar "Coop" no INPI (existe a rede de supermercados Coop em São Paulo); registro da marca mista nas classes 35, 41 e 42.
- Preencher [nome 1] e [nome 2] na legenda do post 04 (`04-social/legendas.md`).
- As vinhetas não têm áudio.
