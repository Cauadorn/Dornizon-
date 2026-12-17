# EMS · "ano que vem eu arrumo" (carrossel 6 × 1080 × 1350)

**Status:** v1, esperando a aprovação da Emi. Os arquivos finais estão em `entrega/`: `lamina-01` a `lamina-06`, `visao-geral.jpg` e `legenda.txt`.

## De onde veio

A referência é o post da @thaynarodriguespsi de 15/12/2026, salvo em `referencias/thaynarodriguespsi-dezembro.jpg`: "por que dezembro passa voando, mas alguns dias parecem não terminar?", com um relógio derretendo à la Dalí.

- **Da referência veio** a ideia: o fim do ano, o tempo que voa e a reflexão de dezembro. Da linguagem veio a tipografia gigante passando perto do objeto, o contraste entre a serifa enorme e o texto pequeno, a textura de tela no fundo e o "passa pro lado".
- **Da referência não veio:** o relógio (que é o objeto dela, e a pintura do Dalí não está em domínio público), a fonte manuscrita, o bloco de microtexto, o azul e as frases.

## Decisões de marca

- **Pilar:** oferta (identidade visual para começar 2027), com gancho de opinião. A regra de ouro pedia um post de oferta, porque os últimos (Muse e o ditado) foram de opinião e ferramenta.
- **Jogo de palavras:** "ano que vem eu arrumo", a promessa de ano novo, e a virada "promessa é pra academia. marca é *agenda.*"
- **Técnica:** tipografia em pôster sobre objetos de papel (a folhinha de parede, o caderno e a etiqueta de presente), sem 3D, sem colagem e sem foto gerada. O Muse foi 3D e o ditado foi colagem de obras.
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
