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
| Duração | **até 15 s** por story. Mais longo → divide sozinho em partes (`-parte1`, `-parte2`), cortando nas pausas da fala |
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

Linguagem comum: cor quente e cinematográfica, muito detalhe + reação, marca discreta, quase nenhum texto. Sugestões extras para o evento: abrir com plano do telão/backdrop, inserir "cartela" do evento no fim, usar o crachá/kit como detalhe, close de aplauso na virada da música.

Trilhas das refs são **só referência de ritmo** (direitos autorais). Para postar com música dessas, adicionar pelo adesivo de música do próprio Instagram. Trilha própria: as que o Cauã subir em "03 Músicas", ou gerar com Freepik/Magnific (`audio_music_generate`).

## Drive

Pasta do cliente: **Quero+ Crédito** `1Dw4NrYebNXKjMQW1JmxngcaZfQSGwBe6`
- `01 Brutos` `1AqDAKvK3CwROljeGF1rWvnn98-OHJryg` — o Cauã joga os vídeos do iPhone aqui
- `02 Finalizados` `1T8GEITclt_6RTEFbNfQcvkyTHu5uyztO` — entregar aqui
- `03 Músicas` `1lPl3vRjFae9rQpT7iMGQgLLFkAwnXCVV` — trilhas dele
- `LUT` `13tUjm8vL6Y0Ce137HZYZ_PJ2QDJxsOxA` — se tiver `.cube`, aplicar com `--lut`

Baixar: `search_files` com `parentId = '<01 Brutos>'` e `orderBy: modifiedTime desc`, pegar o mais recente (ou o nome que ele disser) → `download_file_content` salva o binário em `tool-results/...bin`; copiar para o scratchpad com a extensão certa.
Subir: `create_file` com `parentId` = 02 Finalizados, `contentMimeType: video/mp4`, `disableConversionToGoogleType: true`, `base64Content: "sha256:<hash>:<caminho absoluto>"` (referência de arquivo; nunca colar base64).
Nome: `AAAA-MM-DD HHhMM <comando> <assunto> 1080x1920.mp4` (ex.: `2026-12-03 10h15 story-legenda abertura 1080x1920.mp4`).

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
| **story completo** | `--silencio --legenda --zoom --cartela` |
| **corta o começo** / "começa em 3s" | `--inicio 3` (sem número: `--silencio` já tira o silêncio do início) |
| **corta o fim** / "termina em 12s" / "tira 2s do fim" | `--fim 12` / `--tira-fim 2` |
| **acelera 1.2x** | `--vel 1.2` |
| **zoom** | `--zoom` (punch 1.0/1.12 alternado a cada corte) |
| **texto: ...** | `--texto "Frase com *destaque*"` (`|` quebra linha); data/rótulo: `--apoio "2 e 3 de dezembro"`; só no começo: `--texto-tempo 0-3` |
| **música** / "música X" | `--musica <arquivo>` (fundo a 22% com ducking na fala); sem fala: `--mudo` (90%) |
| **junta esses clipes** | todos os clipes na ordem, corte seco; com "transição": `--transicao` (fade 0,25 s) |
| **aftermovie** / "clipe do evento" | `--aftermovie --musica <trilha> --cartela` (cortes na batida, ≤15 s) |
| **com cartela** / "fecha com o evento" | `--cartela` |
| **sem selo** / "com logo" | `--assinatura nenhuma` / `--assinatura logo` |
| **sem cor** / "com a LUT" | `--cor nenhuma` / `--lut <arquivo.cube>` |
| **inteiro** / "não divide" | `--max 0` |
| **prévia** | `--rapido` (encode ultrafast, só pra olhar) |

Combina livre: "story com legenda, acelera 1.2, música" = `--silencio --legenda --vel 1.2 --musica X`.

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
