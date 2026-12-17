# EMS · "ano que vem eu arrumo" (carrossel 6 × 1080 × 1350)

**Status:** v6, esperando a aprovação da Emi. A v1 (vetor) e a v2 (foto de cena) foram reprovadas; a v3 "tá melhorando, mas falta um tchan". Os arquivos finais estão em `entrega/`: `lamina-01` a `lamina-06`, `visao-geral.jpg` e `legenda.txt`.

## De onde veio

A referência é o post da @thaynarodriguespsi de 15/12/2026, salvo em `referencias/thaynarodriguespsi-dezembro.jpg`: "por que dezembro passa voando, mas alguns dias parecem não terminar?", com um relógio derretendo à la Dalí.

- **Da referência veio** a ideia: o fim do ano, o tempo que voa e a reflexão de dezembro. Da linguagem veio a tipografia gigante passando perto do objeto, o contraste entre a serifa enorme e o texto pequeno, a textura de tela no fundo e o "passa pro lado".
- **Da referência não veio:** o relógio (que é o objeto dela, e a pintura do Dalí não está em domínio público), a fonte manuscrita, o bloco de microtexto, o azul e as frases.

## v6 (17/12/2026): sem viúva, escrita na linha, estrela rosa no claro

- **Sem viúva em nenhum texto.** `projeto/viuva.js` cola as duas últimas palavras de cada bloco, e `projeto/conferir-viuva.js` acusa qualquer linha com uma palavra só. Os apoios da 2 e da 4 foram quebrados à mão em blocos de sentido.
- **2:** as folhas foram geradas de novo, com a escrita e as caixinhas apoiadas nas linhas. O título ficou um pouco menor para as folhas crescerem.
- **Estrelas e brilhos nos cortes com lâmina clara** passaram de manteiga para rosa (2|3 e 4|5).

Para conferir antes de entregar: `node conferir-palavra-curta.js carrossel.html 6480 1350` e `node conferir-viuva.js carrossel.html`.

## v5 (17/12/2026): ajustes lâmina a lâmina

A Emi gostou da última lâmina; o resto estava "esquisitinho".

- **1:** "ano que vem" desceu e ficou mais perto do "eu arrumo".
- **2:** a fita de papel não se lia como lista. Entraram três folhas com a mesma lista, uma por ano (2025, 2026, 2027, `fotos/02-listas-anos.png`), e o cartão violeta virou texto solto.
- **3:** a ampulheta foi gerada de novo em fundo branco, com vidro translúcido, porque o recorte antigo tinha sobra de fundo (`fotos/03-ampulheta-limpa.png`). Ela passa só um pouco para a 4. O cartão virou texto solto, e "365 DIAS", "parada." e o apoio foram reencaixados sem buraco.
- **4:** a pílula e o cartão saíram. Agora são lead, "MARCA É", "agenda." centralizados, a agenda grande embaixo à esquerda e o apoio à direita.
- **5:** os papéis amassados não tinham sentido e foram trocados por um bolinho com vela de 3 (a meta fazendo aniversário, `fotos/05-bolinho.png`). O cartão virou texto solto com o xoxo.
- **6:** sem mudança.

## v4 (17/12/2026): o tchan

O que a Emi apontou na v3, e o que mudou:

- **"a ampulheta poderia estar claramente maior, passando pro lado":** voltou ao tamanho da v3, um pouco maior (450 px de largura), e passa da 3 para a 4. Com 1150 px e com 860 px ficou gigantesca. O recorte foi limpo (tinha sobra do fundo escuro na direita).
- **"a agenda tá flutuando, nem dá pra entender o que é":** virou uma agenda aberta em "janeiro 2027", com reunião, briefing e entrega anotados e o dia 12 circulado em rosa (`fotos/04-agenda-aberta.png`).
- **"o que a caixa de presente tem a ver com riscar a lista?":** saiu. A última lâmina mostra a mesma lista da 2, com só "arrumar a marca" marcado e riscado por um marcador rosa (`fotos/06-marcador.png`).
- **"a lista não tem cheque pra marcar":** as bolinhas viraram caixinhas. Na 2 ficam vazias e na 6 fecha a história.
- **"falta grafismo da marca":** em cada corte entra um grafismo da EMS (brilho rosa 1|2, estrela manteiga 2|3, brilho manteiga 4|5, estrela rosa 5|6). Também há brilhos ao lado do "arrumo.", o xoxo embaixo do "prometo não julgar" e a espiral (o ciclo) na 5.
- **"não é pra usar emilly silva · design gráfico em cima":** o cabeçalho saiu.

As regras novas ficaram gravadas no design system da EMS (49 a 53).

## v3 (17/12/2026): a linguagem das refs, com textura

Reprovação da v2: "não tem nada a ver com as refs que te mando, falta textura". Antes de redesenhar, li lado a lado as refs que a Emi já tinha mandado (Nicole Holz e LilyConts, na pasta do figurinhas raras, e esta de dezembro). Elas viraram as regras 41 a 48 do design system ("Conteúdo e ideias de post").

- **Tipografia gigante e apertada como estrela:** Instrument Serif com falha de impressão, Anton em caixa alta onde a ref pede, uma palavra em itálico.
- **Fundo de cor única com textura de verdade:** tela, papel, linho e papel amassado, geradas como imagens em cinza médio (`projeto/texturas/`) e aplicadas em overlay por cima de tudo, inclusive da letra.
- **Objetos da v2 recortados e tratados em duotone** (`projeto/fotos/duotone/`), encaixados na letra.
- **Cabeçalho e rodapé de revista:** "emilly silva · *ems* · design gráfico" em cima; o @ e "passa pro lado →" embaixo.
- **Uma ref de diagramação por lâmina:** 1, a de dezembro (objeto em cima, pergunta e microtexto à direita, palavras gigantes embaixo); 2, Nicole 02 ("[a mesma]" com colchetes e lista com bolinhas); 3, LilyConts 04 (nota escura e "365 DIAS" condensado); 4, LilyConts 06 (pílula e "MARCA É" com o itálico atravessando); 5, Nicole 06 (título empilhado e cartão); 6, LilyConts 10 (título no alto, objeto e cartão rosa).

## v2 (17/12/2026): foto surreal no lugar dos vetores

A Emi reprovou a v1: "você está usando muitos vetores", "é para seguir as referências, sem sair da minha identidade visual", "não é só sobre o assunto". A v1 tinha pegado só o tema da ref; o que a ref tem de mais forte ficou de fora.

**O que a ref ensina, e agora está no post:**
- **Um objeto surreal fotografado que é a própria metáfora.** Na ref, o relógio derretendo é "o tempo que passa diferente". Aqui, cada lâmina tem a sua cena: a folhinha cujas folhas viram passarinhos ("dezembro passa voando"), a lista de metas sem fim, a ampulheta com poeira e teia (o tempo parado), o haltere de balão indo embora preso na agenda que fica firme (promessa x agenda), as bolas de papel amassado em fila (os anos da mesma meta) e a fita do presente desenhando um ✓ (riscar da lista).
- **Foto de cena inteira**, já com o fundo nas cores da marca, gerada no Figma (`gpt-image-2.5-sunburst`, arquivo "EMS · ano que vem eu arrumo (fotos)"). Fica em `projeto/fotos/`.
- **Tipografia que conversa com o objeto.** A serifa gigante passa por trás do objeto (recorte da mesma foto por cima, em `projeto/fotos/recortes/`, feito com rembg isnet), e o destaque em itálico fica na frente.
- **Estrutura da ref:** assinatura no topo ("emilly silva · designer gráfico"), pergunta em Poppins com peso misto, um parágrafo pequeno ao lado da palavra gigante e o rodapé com o @ à esquerda e "passa pro lado →" à direita.
- **Por cima de tudo:** textura de tela de pintura e grão.

**O que não veio da ref:** o relógio, a fonte manuscrita, o bloco de microtexto e o azul. A fonte manuscrita virou o itálico da Instrument Serif, e as cores são as da EMS.

**Conferido:** as palavras escondidas atrás do objeto ainda se leem de primeira. O haltere de látex murcho da primeira geração foi trocado pelo de balão, porque podia ser lido como outra coisa.

## Decisões de marca (v1, mantidas no texto)

- **Pilar:** oferta (identidade visual para começar 2027), com gancho de opinião. A regra de ouro pedia um post de oferta, porque os últimos (Muse e o ditado) foram de opinião e ferramenta.
- **Jogo de palavras:** "ano que vem eu arrumo", a promessa de ano novo, e a virada "promessa é pra academia. marca é *agenda.*"
- **Técnica (v2):** foto surreal de cena inteira com a tipografia passando por trás e pela frente. A v1 era tipografia sobre objetos de papel desenhados em código, e foi reprovada como "muito vetor".
- **Fundos:** uma família só (violeta, marfim 2, ameixa, violeta 2, lavanda 2 e violeta), fechando na cor em que o carrossel abriu.
- **Matéria:** uma por lâmina: tela, grão forte, retícula, listrado, papel amassado e linho. Por cima da faixa inteira vão o relevo de papel (soft-light 0,45) e o grão (overlay 0,28).
- **Ligação nos cortes:** as folhas arrancadas da folhinha nos cortes 1|2 ("30 dez") e 5|6 ("1 jan"), e a estrela em retícula nos cortes 2|3, 3|4 e 4|5.
- **Título:** uma palavra em itálico por título, com peso modular (Poppins 600 pequeno junto da Instrument Serif gigante).
- **Conferências:** margem de 90 px e nenhuma palavra curta sobrando no fim da linha (`conferir-palavra-curta.js` passou).

| # | lâmina | fundo / matéria | elemento |
|---|---|---|---|
| 01 | a frase mais dita em dezembro: ano que vem eu *arrumo.* | violeta / tela | folhinha no 31/12 (dia de são silvestre) e a pílula "spoiler: ele sempre chega." |
| 02 | a lista é a mesma todo *ano:* | marfim 2 / grão | caderno pautado com "metas pra ~~2024~~ ~~2025~~ ~~2026~~ 2027"; o texto senta na pauta |
| 03 | enquanto isso, a sua marca ficou 365 dias *parada.* | ameixa / retícula | "365" gigante |
| 04 | ~~promessa~~ é pra academia. marca é *agenda.* | violeta 2 / listrado | risco rosa e brilho |
| 05 | qual meta da sua lista já vai pro terceiro *ano?* | lavanda 2 / papel amassado | o item "arrumar a marca" com o cursor emi na caixinha |
| 06 | pra riscar da lista de *verdade:* | violeta / linho | etiqueta de presente "para: a sua marca / de: emi" e "me chama na dm" |

## Como é feito

O layout fica em `projeto/carrossel.html`, uma faixa de 6480 × 1350. Para exportar, rode `node projeto/render.mjs`, que salva em `entrega/`, ou `--saida previa` para testar.
