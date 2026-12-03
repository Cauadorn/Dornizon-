---
name: story-maker
description: Edição rápida de stories em vídeo (9:16, 1080x1920, H.264, 30 fps) pelo chat, no padrão do Cauã para a Quero+ Crédito / 3º Encontro de Líderes 2026. Use sempre que ele mandar um vídeo (anexo ou na pasta "01 Brutos" do Drive) e pedir edição em poucas palavras, ou usar um comando curto como "story limpo", "story com legenda", "junta esses clipes", "aftermovie", "acelera", "corta o começo", "legenda", "música", "manda pro Drive".
---

# Story Maker (Quero+ Crédito)

Regra nº 1: **velocidade**. Não perguntar nada que dê para decidir sozinho. Editar, conferir 1 quadro e entregar. Só perguntar se faltar o vídeo.

## Padrão combinado (02/12/2026)

| Item | Padrão |
|---|---|
| Edições do dia a dia | cortes + legenda, texto na tela, música de fundo, velocidade/zoom/transição |
| Legenda | **palavra destacada**: 2–3 palavras em CAIXA ALTA, Ubuntu Bold 74 px, branca com sombra noite; a palavra falada acende em verde Brilho `#0FD090`. Centro, base a 470 px do rodapé |
| Duração | **~15 s** por story, **pode passar um pouco** (até ~20 s fica inteiro; a vinheta soma ~2 s por fora). Só divide em partes (`-parte1`, `-parte2`) acima de 20 s, cortando nas pausas da fala |
| Arquivo | MP4 H.264 High, 1080x1920, 30 fps, BT.709, AAC 48 kHz 192k, -14 LUFS, faststart. ~0,5–0,8 MB/s → 15 s ≈ 8–13 MB |
| Cliente | só Quero+ Crédito por enquanto (outros: ver "Novo cliente") |
| Assinatura | selo "3º Encontro de Líderes" pequeno (210 px), centro, 300 px acima da base |
| Cor | "leve": contraste +5%, saturação +7%, sombra levemente verde. Sem exagero. LUT `.cube` substitui |

Material bruto: iPhone 14, Blackmagic Camera, 1080x1920 9:16, 30 fps, HEVC, Rec.709 SDR, AAC 48 kHz. O script lida com HEVC/10-bit e rotação sozinho.

## Identidade visual (fonte: https://quero-encontro-lideres-2026.vercel.app/)

- Cores: Noite `#040A08` (fundo) · Verde Quero+ `#00805B` · Brilho `#0FD090` · Amarelo `#FFDD00` · Menta `#CFEFE2` · Cartão `#07120E`
- Fonte: **Ubuntu** — Light na frase, Bold no destaque, Medium em datas/rótulos (`assets/fonts/`)
- Grafismo: colunas de luz verde/amarelo com borda dura, **nunca sobre o texto**
- Tom: caloroso e direto, "a gente", metáfora da luz ("Cada líder é uma luz que chega.")
- Logos: `assets/logos/selo-encontro-lideres.png|svg` e `assets/logos/quero-logo-branco.png|svg`
- Cartela final: `assets/cartela-final.png` (story oficial do evento, 1080x1920)
- Evento: 3º Encontro de Líderes · São Paulo · 2 e 3 de dezembro de 2026 (02/12 tarde, 03/12 manhã, 03/12 19h30 happy hour)

**Sem exageros**: no máximo 1 texto na tela + legenda + selo. Verde para destaque, amarelo só em detalhe (data, "+"). Nada de emoji, sticker, glitch ou transição chamativa.

## Referências (guardadas em `referencias/`)

Pinterest (vídeos + folha de quadros em `referencias/pinterest/`, áudio em `referencias/trilhas/`):

| Ref | Link | O que pegar |
|---|---|---|
| By The Way (inauguração) | https://pin.it/4rpEcBH4X | aftermovie noturno, corte a cada **~0,5 s**, pessoas rindo/brindando, detalhes (garrafa, flores), logo pequeno; trilha 112 bpm |
| Perplan 360 (evento corporativo) | https://pin.it/7r7G1J3KQ | **a mais próxima da Quero+**: luz verde, plateia, palco, crachá, aplauso, close de reação; corte a cada **~1,4 s**; trilha 81 bpm |
| Baile do BB / Santa Lolla | https://pin.it/6Ahb3727b | detalhes (pés, bolsa, taça), retrato olhando pra câmera, motion blur como transição, assinatura fina no fim; corte ~0,6 s; 123 bpm |

| IBEVAR-FIA | https://pin.it/YzQUXgyyz | **chicote com desfoque**, flash de luz, câmera inclinada, corte ~0,7 s |
| Flexfunds (institucional) | https://pin.it/4t7kpZxJd | movimentos suaves, detalhes (brinde, crachá, comida), corte ~2,1 s |
| Psychiatry Journey | https://pin.it/1Z6vklpF4 | corte cravado a cada 1 s, plateia + palestrante, cor fria |
| Creative Conf | https://pin.it/1frojEBL4 | palco com luz azul, corte ~0,7 s, giro rápido com desfoque na plateia |
| Cerimonialista | https://pin.it/2vlvYewSZ | **abertura em flashes P&B de 0,1 s**, vazamento de luz laranja/verde |
| TikTok Awards | https://pin.it/2zxTohPz6 | vlog falado, legendinha discreta, planos longos |

Trilhas das refs em `referencias/trilhas/` (ref1–ref8, só música; a ref9 era fala e foi apagada).

Linguagem comum: cor quente e cinematográfica, muito detalhe + reação, marca discreta, quase nenhum texto. Sugestões extras para o evento: abrir com plano do telão/backdrop, inserir "cartela" do evento no fim, usar o crachá/kit como detalhe, close de aplauso na virada da música.

Trilhas das refs são **só referência de ritmo** (direitos autorais). Para postar com música dessas, adicionar pelo adesivo de música do próprio Instagram. Trilha própria: as que o Cauã subir em "03 Músicas", ou gerar com Freepik/Magnific (`audio_music_generate`).

## Transições e ritmo (nem todo story tem legenda: o ritmo é que segura)

| Tipo | O que faz | Ref |
|---|---|---|
| `rampa` | acelera 2,5x→6x com desfoque de movimento na saída e desacelera na entrada | IBEVAR, Creative Conf |
| `whip` | chicote: a imagem corre pro lado com desfoque horizontal | IBEVAR |
| `zoom` | zoom rápido de saída/entrada com leve desfoque | — |
| `flash` | a luz verde/amarela da ID (`assets/luz.png`) cresce, estoura em branco-menta por 2 quadros e revela a próxima cena | Cerimonialista |
| `corte` | seco | todas |

`--transicao mix` (padrão com 2+ clipes e no aftermovie) alterna rampa/corte/whip/zoom/flash. Com fala, a rampa vira whip (não distorce a voz) e cortes de pausa ficam secos.
`--abertura strobe`: 6 flashes P&B de 0,1 s no início.
`--vinheta`: vinheta animada (`assets/vinheta.mov`, 2,6 s, fonte em `vinheta/vinheta.html`): as colunas de luz crescem por cima da última cena, fundo escurece, selo sobe, data abre, logo entra. **Opcional**; o selo pequeno vai na maioria.
Música: `--musica-inicio auto` (padrão) pega o trecho mais forte; no aftermovie os cortes caem na batida.

## Storytelling do dia

Os stories contam o dia em sequência (chegada → credenciamento → abertura → palestras → intervalos → happy hour → encerramento). Quando o Cauã mandar o roteiro, registrar em `roteiro/` com a lista de momentos e, a cada vídeo, nomear `Story NN – momento`, manter o mesmo padrão visual e variar o ritmo entre stories seguidos.

## Perguntas rápidas (antes de editar)

Uma única `AskUserQuestion` com até 4 perguntas, opção recomendada primeiro, só do que não estiver no pedido:
1. Legenda? (sim / não)
2. Vinheta no fim? (não / sim)
3. Música? (trilha X das refs / suas músicas / sem música)
4. Estilo? (automático — rodízio / energia / cinema / metrônomo / elegante / colunas / destaque)
Se o pedido já disser tudo, não perguntar.

Obs.: o script aceita fotos misturadas no vídeo, mas os stories são só vídeo. Edição de fotos é outro fluxo (exemplos a receber).

## Cor e qualidade (padrão em todo story)

**Regra do Cauã (03/12): sem filtro. Visual da câmera do iPhone.** Padrão `--cor natural` = só uma curva que segura o branco (nada de saturação/contraste/tom). Padronização entre clipes leve (`--forca-cor 0.45`), só pra igualar exposição/balanço de branco. Sem nitidez artificial. Estilos (`leve`, `sobrio`, `quente`...) só se ele pedir.
iPhone grava HLG (HDR): o motor converte pra SDR (`npl=400`, mobius) numa cópia 1080x1920 em cache e mede o estouro (alvo: <1% da imagem acima de 95%).
Teto/luz estourada: `--sem-teto 0.10`; clipe a clipe com `--ajuste 'NOME:teto=0.14,ancora=1,topo=0.24'` (topo escurecido em degradê, sem cortar cabeça).


- **Padronização automática entre ambientes** (sempre ligada): cada clipe é analisado (~10 quadros) e ganha um LUT próprio 33³ aplicado em 16 bits antes do estilo: tira parte da dominante de cor (menos em ambiente escuro, pra noite continuar quente), acerta preto/branco, puxa a exposição pro alvo (mediana 0,40) sem lavar o preto e iguala a saturação. Ambiente escuro ganha redução de ruído leve (`hqdn3d`). `--cor-ref <clipe>` iguala todos a um clipe modelo; `--forca-cor 0.5` suaviza; `--sem-padronizar` desliga.
- Depois vem o tratamento do estilo (`leve`, `quente`, `fria`, `contraste`, `pb`) ou a LUT da pasta do Drive.
- **Qualidade máxima** (padrão): escala lanczos com arredondamento preciso, H.264 High `preset faster`, CRF 17 (medium dava +50% de tempo pra 0,1% de ganho), `tune film`, aq-mode 3, até 20 Mb/s, nitidez leve no fim (o Instagram amolece). `--qualidade rapida` volta pro veryfast/CRF 19. Story de 15 s ≈ 25 s de edição.
- **No Instagram do Cauã**: Perfil → ☰ → Configurações e privacidade → Uso de dados e qualidade de mídia → ativar **Carregar com a mais alta qualidade**. Sem isso o Instagram comprime demais.
- **Na gravação** (Blackmagic Camera): travar balanço de branco por ambiente (não deixar no automático), exposição travada no rosto, ISO baixo; a padronização corrige o resto.

## Efeitos sonoros (`assets/sfx/`, 46 efeitos, Mixkit, licença livre)

O que as refs fazem (análise dos cortes): **clique seco no corte** (obturador/estalo) é o mais comum; **grave de impacto** no corte (Flexfunds 18/18, By The Way, Cerimonialista); **riser** antes da virada (Cerimonialista 12, Psychiatry 5); whoosh quase não aparece. Por isso o motor NÃO usa o whoosh genérico em tudo:

| Acontecimento | Efeito (rodízio entre variantes) |
|---|---|
| chicote (`whip`) | ar rápido, varrida curta, vácuo, whoosh stutter |
| rampa de aceleração | riser de trailer, fita rebobinando, riser espacial (o clímax cai no corte) |
| zoom | impacto de zoom, grave curto, grave futurista |
| flash de luz | obturador forte / vintage / Nikon |
| mergulho no preto | impacto de coração, sub batendo |
| abertura strobe | um clique de câmera em cada flash |
| congelado (`destaque`) | obturador + batida de coração |
| colunas | slide tecnológico em cada coluna |
| letreiro em neon | zumbido e glitch elétrico em cada piscada, energia ligando, brilho na faixa de luz |
| acender (letreiro filmado) | interruptor de luz + estalos elétricos |
| vinheta | brilho de abertura |
| `--sfx-happy` | agulha no vinil + brinde de taças |
| `--sfx intenso` | + grave/clique em 1 de cada 3 cortes secos |

Regras: no mínimo 0,9 s entre efeitos de transição (riser precisa de 2 s livres); com fala, efeitos a 60%; `--sfx nao` desliga; `--vol-sfx 0.7` abaixa. Cada arquivo tem o pico nivelado em -2 dB e o ponto de impacto medido em `assets/sfx/pontos.json`.
Também no banco (pra usar à mão): paparazzi com flashes (credenciamento/tapete), aplausos de auditório, gelo no copo, garrafas, vinil desacelerando/parando, DJ swipe, fita esticando, glitch digital/texto, zumbido elétrico de fundo.

## Estabilização e formato de tela

- `--estabilizar`: vid.stab em 2 passadas na cópia de edição (tremida da mão), com zoom mínimo pra esconder bordas. Fica em cache.
- **Story de vídeo: 1080x1920 (padrão, sem `--tela`).** Em 03/12 o Cauã pediu: "o tamanho ta errado pra story… faz em 1080x1920".
- `--tela` (1080x2340, tela do iPhone) só se ele pedir de novo. Imagens/grades já entregues em 2160x4680.
- Take com zoom da câmera durante a gravação: `--ajuste "IMG_X:estab=0"` (a estabilização aproxima demais e corta cabeça).
- Final suave sem perder ritmo: `--fim-suave 0.8` a `1.6` (último take fica mais, escurece 0,7 s, música baixa). Panorâmica de grupo no fim: `vel=2.2` pra pegar todo mundo.
- Selo maior: `--assinatura-larg 270`. Textos extras ao longo do vídeo: `--textos "ini-fim@Texto *destaque*"`.
- Vídeo torto: `--ajuste 'NOME:girar=-27'` endireita no 4K (zoom mínimo sem canto preto). Vídeo horizontal: `encaixar=1` (quadro inteiro no centro + fundo desfocado).
- **Colunas com quem fala** (pedido do Cauã): `--colunas-de 'IMG_A:ini,IMG_B:ini,IMG_C:ini' --colunas-pos 1 --colunas-dur 4` monta 3 colunas entrando uma a uma (0,55 s entre elas); `cx=` centra a pessoa na coluna; `so_colunas=1` tira o clipe do resto da sequência.
- **Enquadramento de quem apresenta**: da cintura pra cima, com zoom tirado do 4K (`pz=1.9,x=..,ya=0.25`), não corpo inteiro.
- **Nunca cortar cabeça**: a aproximação lenta mira o terço de cima; clipe endireitado usa `rz=1.15,ry=-1` (folga pra cima); conferir 1 quadro/segundo do vídeo final antes de mandar.
- **Nunca usar take com tela/slide com conteúdo (dado sensível) nem take feio (mão no rosto, olhando celular, câmera girando).** Revisar a folha de quadros com o tempo em cada quadro e escolher `ini=` do trecho limpo.
- Seleção: quando ele pede "pega os melhores" de uma pasta, olhar a folha de quadros de cada clipe e descartar torto/inclinado demais, fora do tema e arquivos quebrados; dizer quais entraram e por quê.

## Aberturas

- `--abertura letreiro` (`assets/abertura-letreiro.mov`, 2,3 s, fonte `vinheta/letreiro.html`): o selo "Líderes" **acende piscando como neon** sobre o vídeo escurecido, uma faixa de luz atravessa o letreiro e ele se abre revelando a cena. Ref do Cauã: Reel Money20/20 Middle East (instagram.com/reel/DdR33MyAWIC — "amei esse início brilhando o letreiro"; o vídeo não baixa sem login, só a capa).
- `--acender`: quando o 1º plano é o **letreiro/backdrop filmado**, ele acende piscando (3 piscadas em 0,36 s) e estoura um brilho que baixa em ~2 s.
- `--abertura strobe`: flashes P&B de 0,1 s (ref Cerimonialista).

## Músicas de happy hour

**Regra do Cauã: só música de verdade (faixa produzida, limpa). Nunca gerar por IA e nunca tirar áudio de vídeo com gente falando, gritando ou cantando junto.** Antes de salvar qualquer trilha tirada de vídeo, rodar o whisper: se tiver voz/plateia, descartar.

Fonte: **Mixkit** (Envato) — músicas de artistas, licença gratuita com uso comercial, sem crédito obrigatório (https://mixkit.co/license/#musicFree). Drive: `03 Músicas/Happy Hour` (`16wuH_JV7uFWKwzdrMdP2f_ubIUGZJNkk`). No container, baixar na hora: `curl -s -o hhNN.mp3 <url>`. "Trecho forte" = onde o script começa sozinho (`--musica-inicio auto`).

| Cód. | Música | Artista | Gênero | Duração | Trecho forte | MP3 |
|---|---|---|---|---|---|---|
| HH01 | Deep Urban | Eugenio Mininni | Deep House | 4:49 | 167 s | `https://assets.mixkit.co/music/623/623.mp3` |
| HH02 | Cat Walk | Arulo | House | 2:04 | 29 s | `https://assets.mixkit.co/music/371/371.mp3` |
| HH03 | House Vibez | Lily J | House | 1:51 | 30 s | `https://assets.mixkit.co/music/745/745.mp3` |
| HH04 | Deep House | Arulo | Deep House | 2:37 | 15 s | `https://assets.mixkit.co/music/196/196.mp3` |
| HH05 | Summer Dream | Eugenio Mininni | House | 2:56 | 42 s | `https://assets.mixkit.co/music/628/628.mp3` |
| HH06 | A Night to Remember | Michael Ramir C. | House | 1:41 | 3 s | `https://assets.mixkit.co/music/864/864.mp3` |
| HH07 | The Clique | Michael Ramir C. | House | 1:50 | 15 s | `https://assets.mixkit.co/music/1156/1156.mp3` |
| HH08 | Friday Routine | Michael Ramir C. | Dance | 1:41 | 69 s | `https://assets.mixkit.co/music/1062/1062.mp3` |
| HH09 | Disco Ain't Old School | Michael Ramir C. | Disco | 1:38 | 24 s | `https://assets.mixkit.co/music/935/935.mp3` |
| HH10 | Life is a Dream | Michael Ramir C. | Disco | 1:39 | 13 s | `https://assets.mixkit.co/music/837/837.mp3` |
| HH11 | Funkee Monkeee | Michael Ramir C. | Funk | 1:38 | 14 s | `https://assets.mixkit.co/music/1140/1140.mp3` |
| HH12 | Dry Gin | Michael Ramir C. | Funk | 1:49 | 6 s | `https://assets.mixkit.co/music/868/868.mp3` |
| HH13 | Midnight Funk | Michael Ramir C. | Funk Pop | 1:47 | 35 s | `https://assets.mixkit.co/music/1147/1147.mp3` |
| HH14 | Groovy Jazz | Francisco Alvear | Lounge | 2:16 | 24 s | `https://assets.mixkit.co/music/646/646.mp3` |
| HH15 | Funk Jazz | Francisco Alvear | Lounge | 2:16 | 13 s | `https://assets.mixkit.co/music/643/643.mp3` |
| HH16 | Hip Latin Jazz Groove | Alejandro Magaña | Latin Jazz | 1:49 | 26 s | `https://assets.mixkit.co/music/112/112.mp3` |
| HH17 | House One | Francisco Alvear | Chill House | 1:56 | 30 s | `https://assets.mixkit.co/music/662/662.mp3` |
| HH18 | My Last Mojito | Michael Ramir C. | Reggae | 2:02 | 7 s | `https://assets.mixkit.co/music/814/814.mp3` |

HH01 não está no Drive (11 MB, acima do limite do conector); baixar pelo link. Mais faixas: páginas `mixkit.co/free-stock-music/<gênero>/` têm a lista em JSON-LD (nome, artista, duração, MP3). Música famosa/remix de hit: só pelo adesivo de música do próprio Instagram (não dá pra baixar legalmente).

## Mashup / "tradução remixada" (estilo do Eduardo no Reel da CREDFRANCO Japaratinga)

O que o Cauã chama de "tradução"/"remixada": **mashup** — pedaço de um clássico brasileiro (ex.: "Morena Tropicana", Alceu Valença — "da manga rosa quero o gosto e o sumo") + reggae + eletrônica, emendados com virada.
`scripts/mashup.py musica1 musica2 musica3 -o trilha.m4a --dur 15 --virada scratch|fita|riser|seco [--inicios 30,12,55]` → pega o trecho mais forte de cada uma, corta na batida, nivela o volume (-14 LUFS cada), cruza em 0,25 s e põe a virada (vinil/fita/riser do banco de efeitos) em cada emenda. Depois: `story.py ... --musica trilha.m4a --musica-inicio 0`.
**Música famosa não se baixa daqui** (sem fonte legal). Ou o Cauã manda o arquivo (ex.: pedir pro Eduardo o MP3 do mix/das faixas que ele usa) e eu monto o mashup, ou ele põe a música pelo adesivo de música do Instagram. Story com música famosa embutida pode ser silenciado pelo Instagram.

## Estilos (pra nenhum story sair igual)

`--estilo auto` (padrão) faz rodízio e não repete os últimos estilos do mesmo tipo (`historico.json`). Pode forçar com `--estilo <nome>`; qualquer opção pedida explicitamente vence o estilo.

**Sem fala (aftermovie / b-roll com música)**

| Estilo | Linguagem | Melhor momento | Refs |
|---|---|---|---|
| `energia` | corte em toda batida, rampa/chicote/zoom/flash, abre com flashes P&B, cor contraste | abertura do dia, entrada no palco, encerramento | IBEVAR, Creative Conf |
| `cinema` | corte a cada 2 batidas, mergulho no preto, aproximação lenta, faixas pretas, cor quente | chegada, revelação do espaço, happy hour | By The Way, Baile |
| `metronomo` | corte cravado ~1 s, quase tudo seco com chicote/zoom pontual, aproximação lenta, cor fria | credenciamento, palestras, plateia | Psychiatry Journey, Flexfunds |
| `elegante` | começa P&B e vira cor, flashes de luz, ritmo médio | jantar, premiação, momentos emocionantes | Cerimonialista |
| `colunas` | abre com 3 colunas de vídeo entrando (eco das colunas de luz da ID), depois cortes na batida | painéis, vários palestrantes, networking | pesquisa (split screen) |
| `destaque` | congela o melhor momento com flash + aproximação + nome na tela | palestrante principal, premiação, aperto de mão | pesquisa (freeze frame) |

**Com fala**: `palavra` (legenda palavra destacada + zoom punch) · `discreta` (legenda pequena frase inteira, aproximação lenta, cor fria — ref TikTok Awards) · `cinema` (faixas pretas, legenda discreta, cor quente).

**Elementos que combinam com qualquer estilo**
- `--capitulo "14h|Credenciamento"`: cartão de momento do dia (rótulo amarelo + título Ubuntu Light). Base do storytelling.
- `--nome "Fulano|Cargo"`: nome + cargo com barra amarela (no `destaque` entra sozinho no congelado).
- `--texto`, `--apoio`, `--vinheta`, `--abertura strobe`, `--cinema`, `--push`, `--cor quente|fria|contraste|pb|leve`, `--ritmo batida|meia|fixo`, `--transicao mix|suave|seco|flashes|<tipo>`.

Regras de variação (da pesquisa): nunca o mesmo estilo em 2 stories seguidos; alternar ritmo rápido / médio / lento; `energia` e rampas no máximo ~4 de 15 stories no dia.

**Formatos de story pra propor no roteiro** (pesquisa 2025–26): agenda/contagem ("Faltam 2h", com o adesivo de contagem do Instagram), nome do palestrante, frase do palestrante (fala de 6–12 s + cartão final), bastidores crus, vox-pop ("O que você leva daqui?", 3–5 pessoas, nome na tela), números do dia ("3º Encontro · X líderes · Y palestras"), "O que rolou hoje" em capítulos (08h, 10h, 14h…), enquete/quiz.

Mais refs da pesquisa: pins 796926096600997685, 528258231308842434, 739153357566944226 (abertura em LED, convenção Porto Seguro SP), 586945763955565429; quadros pmcreativestudios/corporate-event-recap e eihasz0131/event-recaps-highlights-promo-instagram-reel; Shorts Nucleate Summit 2025 (6XXaOQtTObk), RAISE Summit 2025 (qs5GJ7-2j2M), Elevate 2025 (tqZCwItzdRU); aftermovie Bis Sigma 2025 (vimeo 1076371694).

## Drive

Pasta do cliente: **Quero+ Crédito** `1Dw4NrYebNXKjMQW1JmxngcaZfQSGwBe6`
- `01 Brutos` `1AqDAKvK3CwROljeGF1rWvnn98-OHJryg` — o Cauã joga os vídeos do iPhone aqui
- `02 Finalizados` `1T8GEITclt_6RTEFbNfQcvkyTHu5uyztO` — entregar aqui
- `03 Músicas` `1lPl3vRjFae9rQpT7iMGQgLLFkAwnXCVV` — trilhas dele
  - `Referências Pinterest` `1T0mYNyzLGje_xMCxyY8x2K0Z1fqWewat` — as 9 trilhas das refs (`refN Nome (bpm).m4a`)
- `04 Referências` `1DSyzuA9umxJGCyPEN_4xf3ALja4P4BeX` — vídeos de referência que ele baixar ou gravar da tela (Instagram não baixa daqui)
- `LUT` `13tUjm8vL6Y0Ce137HZYZ_PJ2QDJxsOxA` — se tiver `.cube`, aplicar com `--lut`

**Limite do conector: só baixa arquivo de até 10 MB** (vídeo do iPhone passa disso). Por isso a pasta `01 Brutos` fica com "qualquer pessoa com o link pode ver" (o Cauã libera no app do Drive; o conector não consegue mudar compartilhamento por link). Com o link liberado, baixar direto, sem limite:
`curl -L -o bruto.mov "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` (o ID vem do `search_files`). Se voltar página de login (302 pra accounts.google.com), a pasta não está liberada: pedir pra ele liberar ou mandar pelo chat.
Baixar: `search_files` com `parentId = '<01 Brutos>'` e `orderBy: modifiedTime desc`, pegar o mais recente (ou o nome que ele disser) → `download_file_content` salva o binário em `tool-results/...bin`; copiar para o scratchpad com a extensão certa.
Subir: `create_file` com `parentId` = 02 Finalizados, `contentMimeType: video/mp4`, `disableConversionToGoogleType: true`, `base64Content: "sha256:<hash>:<caminho absoluto>"` (referência de arquivo; nunca colar base64).
Nome: `AAAA-MM-DD HHhMM <comando> <assunto> 1080x1920.mp4` (ex.: `2026-12-03 10h15 story-legenda abertura 1080x1920.mp4`).

## Texto sugerido: sempre junto (regra do Cauã)

**Por padrão NÃO colocar texto no vídeo.** Todo vídeo que ele manda volta com um **texto sugerido escrito na resposta**, pra ele digitar no Instagram:
1. Olhar 4–6 quadros do bruto e entender a cena; cruzar com o momento do dia (`roteiro/README.md`).
2. Escrever **até 6 palavras**, tom Quero+ (caloroso, direto, "a gente"); indicar o destaque (ex.: "celebrar" em verde) e o adesivo do Instagram que combina (menção @, local, enquete, contagem, link). Nada de número interno nem da fala pronta dos depoimentos. Não repetir texto no dia.
3. **Só aplicar no vídeo quando ele pedir** ("põe o texto", "capítulo 14h Credenciamento", "nome do palestrante"): aí usar `--texto` / `--apoio` / `--capitulo` / `--nome`.
Ideias por momento: chegada "Hoje é dia de Encontro de Líderes"; abertura "Começou!"; marca "Marca forte é marca padronizada"; plateia "Pronto para 2027?"; foto oficial "Família Quero+ 2026"; depoimentos "Bastidores: gravando 2027"; happy hour "Agora é celebrar", "Um brinde a 2026"; fechamento "Obrigado, time. Até 2027.".

## Fluxo (cada pedido)

1. **Pegar o vídeo**: anexo do chat (usar o caminho que vier) ou o mais recente de `01 Brutos`. Vários clipes = na ordem do nome/horário.
2. **Traduzir o pedido** em opções do script (tabela de comandos abaixo). Pedido vago = usar o padrão do comando "story com legenda".
3. **Rodar** (scratchpad; o script já faz tudo num passo):
   ```bash
   python3 .claude/skills/story-maker/scripts/story.py <clipes...> -o <saida.mp4> [opções]
   ```
4. **Conferir rápido**: 1 folha de 4 quadros (`ffmpeg ... tile=4x1`) e ler o `.txt` da transcrição para pegar erro de nome. Erro de palavra → corrigir em `GLOSSARIO` no script ou refazer.
5. **Entregar**: subir em `02 Finalizados` e mandar o arquivo no chat (`SendUserFile`) + link do Drive. Mensagem curta: duração, tamanho, o que foi feito.
6. Apagar nada do Drive. Não commitar vídeos de cliente no git.

## Comandos curtos → opções

| Ele diz | Opções |
|---|---|
| **story limpo** | `--silencio` (corta pausas, cor leve, selo) |
| **story com legenda** / "legenda" | `--silencio --legenda` |
| **story completo** | `--silencio --legenda --zoom --vinheta` |
| **corta o começo** / "começa em 3s" | `--inicio 3` (sem número: `--silencio` já tira o silêncio do início) |
| **corta o fim** / "termina em 12s" / "tira 2s do fim" | `--fim 12` / `--tira-fim 2` |
| **acelera 1.2x** | `--vel 1.2` |
| **zoom** | `--zoom` (punch 1.0/1.12 alternado a cada corte) |
| **texto: ...** | `--texto "Frase com *destaque*"` (`|` quebra linha); data/rótulo: `--apoio "2 e 3 de dezembro"`; só no começo: `--texto-tempo 0-3` |
| **música** / "música X" | `--musica <arquivo>` (fundo a 22% com ducking na fala); sem fala: `--mudo` (90%) |
| **junta esses clipes** | todos os clipes na ordem com `--transicao mix` (padrão); seco: `--transicao corte` |
| **aftermovie** / "clipe do evento" | `--aftermovie --musica <trilha>` (+ `--abertura strobe`, `--vinheta`) |
| **com vinheta** / "fecha com o evento" | `--vinheta` |
| **dinâmico** / **calmo** | `--estilo energia` / `--estilo cinema` ou `metronomo` |
| **estilo X** (energia, cinema, metrônomo, elegante, colunas, destaque) | `--estilo X` |
| **capítulo: 14h Credenciamento** | `--capitulo "14h|Credenciamento"` |
| **nome: Fulano, cargo** | `--nome "Fulano|Cargo"` |
| **abre com flash** | `--abertura strobe` |
| **abre com o letreiro** / "letreiro brilhando" | `--abertura letreiro` |
| **acende o letreiro** (vídeo começa no letreiro filmado) | `--acender` |
| **música de happy hour** / "happy hour 9" | baixar HHNN da tabela e `--musica hhNN.mp3` |
| **sem selo** / "com logo" | `--assinatura nenhuma` / `--assinatura logo` |
| **sem cor** / "com a LUT" | `--cor nenhuma` / `--lut <arquivo.cube>` |
| **inteiro** / "não divide" | `--max 0` |
| **prévia** | `--rapido` (encode ultrafast, só pra olhar) |

Combina livre: "story com legenda, acelera 1.2, música" = `--silencio --legenda --vel 1.2 --musica X`.

Divisão em partes: o vídeo inteiro é gerado com quadro-chave forçado nos pontos de corte e cada parte sai por cópia direta (sem reencode).
Depuração: `STORY_DEBUG=1` imprime a tabela de peças (tempo, origem, transições).

## Tempos medidos (container, 4 CPUs)

- Story com legenda (15 s de bruto HEVC): ~20 s
- Aftermovie 15 s com 3 clipes, batida e texto: ~23 s
- Modelo do whisper: `small` (já baixado em cache após o 1º uso; ~10 s pra 15 s de fala)

## Instalação (container novo)

```bash
pip install -q faster-whisper   # legenda
# ffmpeg já vem no container; fontes e logos estão em assets/
```

Obs.: no `faster-whisper`, o script passa o áudio como array numpy (evita erro de versão do PyAV).

## Novo cliente

Copiar a seção "Identidade visual" para o cliente (cores, fonte, logo em `assets/logos/`), trocar `SELO/LOGO/CARTELA` e as cores `BRILHO/AMARELO` no topo do `story.py` (ou criar um bloco por cliente) e criar as pastas 01/02/03 no Drive dele.

- **Colunas empilhadas** (`--empilhadas`): as colunas viram faixas horizontais, uma pessoa em cima da outra, do peito pra cima. Enquadrar cada uma com `pz=2,x=..,ya=..` e `cy` (centro vertical da faixa). Preferir quando a coluna em pé corta cabeça.
