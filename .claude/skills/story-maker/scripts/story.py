#!/usr/bin/env python3
"""Story Maker: edita stories 1080x1920 (H.264, 30 fps) com ffmpeg, no padrão da Quero+.

Uso rápido:
  story.py clipe.mov -o saida.mp4 --legenda
  story.py a.mov b.mov c.mov -o junta.mp4 --transicao
  story.py *.mov -o after.mp4 --aftermovie --musica trilha.mp3
Veja --help para todas as opções.
"""
import argparse, json, math, os, re, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(AQUI)
FONTES = os.path.join(SKILL, "assets", "fonts")
SELO = os.path.join(SKILL, "assets", "logos", "selo-encontro-lideres.png")
LOGO = os.path.join(SKILL, "assets", "logos", "quero-logo-branco.png")
CARTELA = os.path.join(SKILL, "assets", "cartela-final.png")
VINHETA = os.path.join(SKILL, "assets", "vinheta.mov")   # colunas de luz animadas + selo (com alfa)
LUZ = os.path.join(SKILL, "assets", "luz.png")
LETREIRO = os.path.join(SKILL, "assets", "abertura-letreiro.mov")  # selo acendendo em neon + luz atravessando (2,3 s)           # vazamento de luz nas cores da ID
VIN_DUR, VIN_SOBRE = 78 / 30, 0.55                       # duração da vinheta / quanto ela entra por cima do vídeo
SFX = os.path.join(SKILL, "assets", "sfx")
FOTO_EXT = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp"}

W, H, FPS = 1080, 1920, 30
# Cores da ID (formato ASS = &HAABBGGRR)
BRANCO = "&H00FFFFFF"
BRILHO = "&H0090D00F"   # #0FD090
AMARELO = "&H0000DDFF"  # #FFDD00
SOMBRA = "&H8C080A04"
AZUL_4D = "&H00FF5A2E"   # #2E5AFF (azul 4D #003FFF clareado pra ler sobre vídeo)
AZUL_DAYCOVAL = "&H00DB6F2F"  # #2F6FDB (azul Daycoval clareado pra ler sobre vídeo)   # noite #040A08 com transparência

# Nomes que a transcrição precisa acertar (ajuda o whisper e corrige depois)
PROMPT_WHISPER = "Quero+ Crédito, 3º Encontro de Líderes, São Paulo, Matriz, líderes, correspondentes."
GLOSSARIO = [(r"\bquero mais\b", "Quero+"), (r"^cr[ée]gito", "Crédito")]


def sh(cmd, quiet=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(" ".join(cmd) + "\n" + r.stderr[-3000:] + "\n")
        raise SystemExit(f"falhou: {cmd[0]}")
    return r


def probe(path):
    r = sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path])
    j = json.loads(r.stdout)
    dur = float(j["format"].get("duration", 0))
    has_audio = any(s["codec_type"] == "audio" for s in j["streams"])
    return dur, has_audio


def parse_tempo(v):
    """'1.5' ou '0:01.5' -> segundos."""
    if v is None:
        return None
    v = str(v)
    if ":" in v:
        m, s = v.split(":", 1)
        return int(m) * 60 + float(s)
    return float(v)


# ---------------------------------------------------------------- silêncio
def falas(path, a, b, thr="-32dB", minsil=0.35, pad=0.12):
    """Trechos com fala dentro de [a,b] (detecção de silêncio do ffmpeg)."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(a), "-to", str(b), "-i", path, "-vn",
                        "-af", f"silencedetect=noise={thr}:d={minsil}", "-f", "null", "-"],
                       capture_output=True, text=True)
    sil, ini = [], None
    for ln in r.stderr.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", ln)
        if m:
            ini = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+)", ln)
        if m and ini is not None:
            sil.append((ini, float(m.group(1))))
            ini = None
    if ini is not None:
        sil.append((ini, b - a))
    segs, t = [], 0.0
    for s0, s1 in sil:
        if s0 - t > 0.15:
            segs.append((t, s0))
        t = s1
    if (b - a) - t > 0.15:
        segs.append((t, b - a))
    out = []
    for s0, s1 in segs:
        s0, s1 = max(0, s0 - pad), min(b - a, s1 + pad)
        if out and s0 <= out[-1][1]:
            out[-1] = (out[-1][0], s1)
        else:
            out.append((s0, s1))
    return [(a + s0, a + s1) for s0, s1 in out] or [(a, b)]


# ---------------------------------------------------------------- batida
def batidas(musica, inicio=0.0, dur=60.0):
    """Grade de batidas (segundos, relativos ao início usado da música)."""
    import numpy as np
    sr = 22050
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(inicio), "-t", str(dur), "-i", musica,
                          "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    if len(x) < sr:
        return [], 0.5
    hop, n = 512, 2048
    frames = 1 + (len(x) - n) // hop
    idx = np.arange(n)[None, :] + hop * np.arange(frames)[:, None]
    spec = np.abs(np.fft.rfft(x[idx] * np.hanning(n), axis=1))
    spec = np.log1p(spec)
    flux = np.maximum(0, np.diff(spec, axis=0)).sum(axis=1)
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fps = sr / hop
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
    lo, hi = int(fps * 60 / 180), int(fps * 60 / 70)
    lag = lo + int(np.argmax(ac[lo:hi]))
    per = lag / fps
    fase = max(range(lag), key=lambda p: flux[p::lag].sum())
    t0 = fase / fps
    return [t0 + k * per for k in range(int((len(x) / sr - t0) / per) + 1)], per


def melhor_trecho(musica, dur):
    """Início do trecho de dur segundos com mais energia (o 'drop')."""
    import numpy as np
    sr = 8000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", musica, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    blk = sr // 4
    n = len(x) // blk
    if n * 0.25 <= dur + 1:
        return 0.0
    e = np.sqrt((x[:n * blk].reshape(n, blk) ** 2).mean(axis=1))
    w = int(dur / 0.25)
    soma = np.convolve(e, np.ones(w), "valid")
    # leve preferência pelo começo da música (intro curta é melhor que o fim)
    soma = soma * (1 - 0.15 * np.arange(len(soma)) / len(soma))
    return float(np.argmax(soma) * 0.25)


# ---------------------------------------------------------------- cor (padronização entre ambientes)
ALVO_COR = dict(mediana=0.30, preto=0.02, branco=0.92, croma=0.16)


def analisar_cor(path, dur):
    """Amostra ~10 quadros e mede balanço de branco, níveis, exposição e saturação."""
    import numpy as np
    fps = max(0.2, min(2.0, 10.0 / max(dur, 1.0)))
    hdr = ("," + HDR_SDR) if transferencia(path) in ("arib-std-b67", "smpte2084") else ""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={fps:.3f},scale=180:320{hdr}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3).astype(np.float32) / 255.0
    if len(x) < 1000:
        return None
    y = x @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    mx, mn = x.max(1), x.min(1)
    meio = (y > 0.12) & (y < 0.88) & ((mx - mn) < 0.35)
    ref = x[meio] if meio.sum() > 500 else x
    m = ref.mean(0)
    ganhos = m.mean() / np.maximum(m, 1e-3)
    escuro = float(np.median(y)) < 0.25
    ganhos = 1 + (0.25 if escuro else 0.45) * (ganhos - 1)   # tira parte da dominante, mantém o clima (noite fica quente)
    ganhos = np.clip(ganhos, 0.92, 1.09)
    xw = np.clip(x * ganhos, 0, 1)
    yw = xw @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    p_lo, p_hi = np.percentile(yw, 0.5), np.percentile(yw, 99.5)
    croma = (xw.max(1) - xw.min(1))[(yw > 0.15) & (yw < 0.85)]
    return dict(ganhos=ganhos.tolist(), preto=float(p_lo), branco=float(p_hi),
                mediana=float(np.median(yw)), croma=float(croma.mean()) if len(croma) else 0.2)


def cube_cor(st, out, forca=1.0):
    """Gera um .cube 33³ que leva o clipe ao ALVO_COR (níveis, exposição, saturação, balanço de branco)."""
    import numpy as np
    a = ALVO_COR
    g = np.array(st["ganhos"], dtype=np.float64)
    g = 1 + forca * (g - 1)
    b = min(st["preto"], 0.12)                           # não esmaga preto que já está bom
    w = max(st["branco"], 0.6)
    b_alvo = a["preto"] if st["preto"] > a["preto"] else st["preto"]
    w_alvo = a["branco"] if st["branco"] < a["branco"] else st["branco"]
    esc = min((w_alvo - b_alvo) / max(w - b, 1e-3), 1.08)
    med = (st["mediana"] - b) * esc + b_alvo
    med = min(max(med, 0.05), 0.95)
    gama = np.log(a["mediana"]) / np.log(med)
    gama = float(np.clip(1 + 0.5 * forca * (gama - 1), 0.93, 1.25))   # quase não clareia; escurece se preciso
    sat = float(np.clip(1 + 0.6 * forca * (a["croma"] / max(st["croma"] * esc, 1e-3) - 1), 0.96, 1.03))
    n = 33
    v = np.linspace(0, 1, n)
    bb, gg, rr = np.meshgrid(v, v, v, indexing="ij")    # r varia mais rápido no .cube
    c = np.stack([rr, gg, bb], -1).reshape(-1, 3) * g
    c = (c - b) * esc + b_alvo
    c = np.clip(c, 0, 1)
    c = c ** gama
    if gama < 1:  # segura o preto denso (evita o aspecto lavado ao clarear)
        toe = b_alvo + 0.06
        c = np.where(c < toe, c * (c / toe) ** (1 - gama) , c)
    yy = (c @ np.array([0.2126, 0.7152, 0.0722]))[:, None]
    c = np.clip(yy + (c - yy) * sat, 0, 1)
    with open(out, "w") as fh:
        fh.write(f"LUT_3D_SIZE {n}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n")
        fh.write("\n".join(f"{r:.6f} {g_:.6f} {b_:.6f}" for r, g_, b_ in c))
        fh.write("\n")
    return dict(gama=round(gama, 3), sat=round(sat, 3), esc=round(esc, 3), ganhos=[round(x, 3) for x in g])


# ---------------------------------------------------------------- legenda
def transcrever(wav, modelo="small"):
    from faster_whisper import WhisperModel
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32).copy()
    segs, _ = m.transcribe(audio, language="pt", initial_prompt=PROMPT_WHISPER, word_timestamps=True, vad_filter=True, beam_size=1)
    palavras = []
    for s in segs:
        for w in s.words or []:
            t = w.word.strip()
            for errado, certo in GLOSSARIO:
                t = re.sub(errado, certo, t, flags=re.I)
            if t and palavras and t.startswith("-"):
                a0, _, t0 = palavras[-1]; palavras[-1] = (a0, w.end, t0 + t); continue
            if t:
                palavras.append((w.start, w.end, t))
    return palavras


def ass_tempo(t):
    t = max(0, t)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass_esc(t):
    return t.replace("\\", "").replace("{", "(").replace("}", ")")


def grupos(palavras, maxp=3, maxc=18):
    gs, cur = [], []
    for i, p in enumerate(palavras):
        if cur and (len(cur) >= maxp or len(" ".join(w[2] for w in cur + [p])) > maxc
                    or p[0] - cur[-1][1] > 0.45):
            gs.append(cur); cur = []
        cur.append(p)
        if re.search(r"[.!?,;:]$", p[2]):
            gs.append(cur); cur = []
    if cur:
        gs.append(cur)
    return gs


def cabecalho_ass():
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Legenda,Ubuntu,74,{BRANCO},{BRANCO},{SOMBRA},{SOMBRA},-1,0,0,0,100,100,0,0,1,0,3,2,90,90,470,1
Style: Titulo,Ubuntu Light,78,{BRANCO},{BRANCO},{SOMBRA},{SOMBRA},0,0,0,0,100,100,0,0,1,0,2,8,90,90,330,1
Style: Apoio,Ubuntu Medium,46,{BRANCO},{BRANCO},{SOMBRA},{SOMBRA},0,0,0,0,100,100,0,0,1,0,2,8,90,90,300,1
Style: Discreta,Ubuntu Medium,46,{BRANCO},{BRANCO},{SOMBRA},{SOMBRA},0,0,0,0,100,100,0,0,1,0,2,2,120,120,520,1
Style: CapRotulo,Ubuntu Medium,44,{AMARELO},{AMARELO},{SOMBRA},{SOMBRA},0,0,0,0,100,100,9,0,1,0,2,5,90,90,0,1
Style: CapTitulo,Ubuntu Light,96,{BRANCO},{BRANCO},{SOMBRA},{SOMBRA},0,0,0,0,100,100,0,0,1,0,3,5,90,90,0,1
Style: Nome,Ubuntu,52,{BRANCO},{BRANCO},{SOMBRA},{SOMBRA},-1,0,0,0,100,100,0,0,1,0,2,7,0,0,0,1
Style: Cargo,Ubuntu Medium,34,{BRILHO},{BRILHO},{SOMBRA},{SOMBRA},0,0,0,0,100,100,2,0,1,0,2,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def eventos_legenda(palavras, caixa_alta=True):
    linhas = []
    gs = grupos(palavras)
    for gi, g in enumerate(gs):
        txt = [ass_esc(w[2].upper() if caixa_alta else w[2]) for w in g]
        fim_grupo = g[-1][1] + 0.15
        if gi + 1 < len(gs):
            fim_grupo = min(fim_grupo, gs[gi + 1][0][0])
        for i, w in enumerate(g):
            ini = w[0] if i else g[0][0]
            fim = g[i + 1][0] if i + 1 < len(g) else fim_grupo
            partes = [(f"{{\\c{BRILHO}}}{t}{{\\c{BRANCO}}}" if j == i else t) for j, t in enumerate(txt)]
            pop = "{\\fscx104\\fscy104\\t(0,80,\\fscx100\\fscy100)}" if i == 0 else ""
            linhas.append(f"Dialogue: 1,{ass_tempo(ini)},{ass_tempo(fim)},Legenda,,0,0,0,,{pop}{' '.join(partes)}")
    return linhas


def eventos_discreta(palavras):
    """Legenda pequena, frase inteira, sem destaque (estilo vlog / ref TikTok Awards)."""
    linhas = []
    gs = grupos(palavras, maxp=7, maxc=34)
    for gi, g in enumerate(gs):
        fim = g[-1][1] + 0.2
        if gi + 1 < len(gs):
            fim = min(fim, gs[gi + 1][0][0])
        txt = ass_esc(" ".join(w[2] for w in g))
        linhas.append(f"Dialogue: 1,{ass_tempo(g[0][0])},{ass_tempo(fim)},Discreta,,0,0,0,,{{\\fad(80,80)}}{txt}")
    return linhas


def evento_capitulo(cap, ini=0.15, fim=2.4):
    """'14h|Credenciamento' -> rótulo amarelo espaçado + título grande (capítulo do dia)."""
    rot, _, tit = cap.partition("|")
    if not tit:
        rot, tit = "", rot
    out = []
    if rot:
        out.append(f"Dialogue: 3,{ass_tempo(ini)},{ass_tempo(fim)},CapRotulo,,0,0,0,,"
                   f"{{\\fad(200,250)\\pos(540,850)}}{ass_esc(rot).upper()}")
    out.append(f"Dialogue: 3,{ass_tempo(ini + 0.12)},{ass_tempo(fim)},CapTitulo,,0,0,0,,"
               f"{{\\fad(250,250)\\move(540,975,540,945,0,350)}}{ass_esc(tit)}")
    return out


def evento_nome(nome, ini, fim):
    """'Fulano|Diretor comercial' -> nome + cargo com barra amarela, canto inferior esquerdo."""
    n, _, c = nome.partition("|")
    x, y = 120, 1180
    out = [f"Dialogue: 3,{ass_tempo(ini)},{ass_tempo(fim)},Nome,,0,0,0,,"
           f"{{\\fad(200,200)\\move({x - 30},{y},{x},{y},0,300)}}{ass_esc(n)}",
           f"Dialogue: 3,{ass_tempo(ini + 0.1)},{ass_tempo(fim)},Cargo,,0,0,0,,"
           f"{{\\fad(200,200)\\move({x - 30},{y + 66},{x},{y + 66},0,300)}}{ass_esc(c).upper()}",
           f"Dialogue: 3,{ass_tempo(ini)},{ass_tempo(fim)},Cargo,,0,0,0,,"
           f"{{\\fad(150,200)\\pos({x - 34},{y + 6})\\c{AMARELO}\\p1}}m 0 0 l 8 0 8 104 0 104{{\\p0}}"]
    return out


TEXTO_Y = 0.5   # altura do centro do texto "meio" (fração da tela); --texto-y muda


def evento_titulo(texto, ini, fim, apoio=None, meio=False):
    """'Cada líder é uma *luz*' -> Ubuntu Light com o trecho *entre asteriscos* em Ubuntu Bold verde."""
    t = ass_esc(texto)
    t = re.sub(r"\*(.+?)\*", lambda m: f"{{\\fnUbuntu\\b1\\c{BRILHO}}}{m.group(1)}{{\\fnUbuntu Light\\b0\\c{BRANCO}}}", t)
    t = re.sub(r"~(.+?)~", lambda m: f"{{\\fnUbuntu\\b1\\c{AZUL_4D}}}{m.group(1)}{{\\fnUbuntu Light\\b0\\c{BRANCO}}}", t)   # ~x~ = azul 4D
    t = t.replace("|", "\\N")
    nl = texto.count("|") + 1
    alt = 120 + 95 * nl
    if meio:   # texto centralizado na tela (vertical e horizontal)
        y0 = int(H * TEXTO_Y) - 95 * nl // 2
        anim = f"{{\\an8\\fad(250,200)\\move(540,{y0 + 40},540,{y0},0,300)}}"
        topo_placa = y0 - 60
    else:
        anim = "{\\fad(250,200)\\move(540,370,540,330,0,300)}"
        topo_placa = 250
    placa = (f"Dialogue: 1,{ass_tempo(ini)},{ass_tempo(fim)},Titulo,,0,0,0,,"
             f"{{\\an7\\pos(0,{topo_placa})\\p1\\blur40\\bord0\\shad0\\1c&H080A04&\\1a&H70&\\fad(300,250)}}"
             f"m 0 0 l {W} 0 {W} {alt} 0 {alt}{{\\p0}}")   # sombra suave atrás do texto
    out = [placa, f"Dialogue: 2,{ass_tempo(ini)},{ass_tempo(fim)},Titulo,,0,0,0,,{anim}{t}"]
    if apoio:
        a = ass_esc(apoio).upper()
        cor_base = AMARELO if "[" not in apoio else BRANCO
        a = (a.replace("[VERDE]", f"{{\\c{BRILHO}}}").replace("[AZUL]", f"{{\\c{AZUL_DAYCOVAL}}}")
              .replace("[AMARELO]", f"{{\\c{AMARELO}}}").replace("[/]", f"{{\\c{cor_base}}}"))
        out.append(f"Dialogue: 2,{ass_tempo(ini + 0.15)},{ass_tempo(fim)},Apoio,,0,0,0,,"
                   f"{{\\fad(250,200)\\pos(540,{330 + 90 * (texto.count('|') + 1) + 30})\\fsp6\\c{cor_base}}}{a}")
    return out


# ---------------------------------------------------------------- montagem
def cor_filtro(args):
    if args.lut:
        return f",lut3d=file='{args.lut}':interp=tetrahedral"
    if args.cor == "nenhuma":
        return ""
    return CORES.get(args.cor, CORES["leve"])


# Tratamentos de cor (todos discretos)
CORES = {
    # leve: contraste/saturação discretos, sombra puxando de leve pro verde-noite
    "leve": ",eq=contrast=1.04:saturation=1.02:gamma=0.99,colorbalance=rs=-0.015:gs=0.01:bs=0.005",
    # quente: cinema noturno (refs By The Way / Baile)
    "quente": ",eq=contrast=1.07:saturation=1.03:gamma=0.97,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02:rh=0.03:bh=-0.03",
    # fria: institucional limpo (refs Psychiatry / Creative Conf)
    "fria": ",eq=contrast=1.04:saturation=0.95:brightness=0.01,colorbalance=rs=-0.03:bs=0.03:rh=-0.02:bh=0.02",
    # contraste: energia, preto mais denso e verde da ID nas sombras
    "contraste": ",eq=contrast=1.12:saturation=1.1:gamma=0.95,colorbalance=gs=0.02:bs=0.01",
    "pb": ",hue=s=0,eq=contrast=1.15:gamma=0.97",
    # natural (padrão, regra do Cauã): visual da câmera do iPhone, sem filtro; só segura o branco pra não estourar
    "natural": ",curves=all='0/0 0.82/0.82 1/0.95'",
    # sóbrio: corporativo/sério — menos saturação, contraste firme, sombra levemente fria (pedido do Cauã no V01)
    "sobrio": (",eq=contrast=1.06:saturation=0.82:gamma=0.97,colorbalance=rs=-0.02:bs=0.02:rh=-0.01:bh=0.01,"
               "curves=all='0/0 0.5/0.47 0.8/0.74 1/0.9'"),   # segura os claros: branco nunca estoura
}



FX = ("whip", "zoom", "flash", "preto")
SEQS = {
    "mix": ["rampa", "corte", "whip", "corte", "zoom", "rampa", "corte", "flash", "corte", "whip"],
    "suave": ["preto", "corte", "corte", "preto", "corte"],            # cinema: mergulho no preto
    "seco": ["corte", "corte", "whip", "corte", "corte", "zoom"],      # metrônomo institucional
    "flashes": ["flash", "corte", "corte", "flash", "corte", "rampa"],  # elegante / cerimônia
}
MIX_FALA = ["whip", "zoom", "flash", "whip"]
HF = 5 / FPS          # duração de cada lado da transição (5 quadros)
RP = 4 / FPS          # cada degrau da rampa de aceleração (4 quadros)


def qf(x):
    """arredonda para quadro inteiro."""
    return round(x * FPS) / FPS


def partes(p):
    """Divide a peça em (dur_saida, multiplicador_vel, efeito) para cabeça, corpo e rabo."""
    d, head, tail = p["d"], [], []
    tin, tout = p.get("tin"), p.get("tout")
    if tin == "rampa":
        head = [(RP, 6.0, "rampa"), (RP, 2.5, "rampa")]
    elif tin in FX:
        head = [(HF, 1.0, tin + "_in")]
    if tout == "rampa":
        tail = [(RP, 2.5, "rampa"), (RP, 6.0, "rampa")]
    elif tout in FX:
        tail = [(HF, 1.0, tout + "_out")]
    ho, to = sum(x[0] for x in head), sum(x[0] for x in tail)
    if d - ho - to < 4 / FPS:
        return [(d, 1.0, None)]
    return head + [(qf(d - ho - to), 1.0, None)] + tail


def fx_chain(fx, n):
    if fx == "whip_out":
        return (f",scale={int(W * 1.25)}:{int(H * 1.25)},crop={W}:{H}:x='{W // 8}+{W // 8}*pow(t/{HF:.4f},2)':y={H // 8}"
                ",avgblur=sizeX=48:sizeY=1")
    if fx == "whip_in":
        return (f",scale={int(W * 1.25)}:{int(H * 1.25)},crop={W}:{H}:x='{W // 8}*pow(min(t/{HF:.4f},1),0.7)':y={H // 8}"
                ",avgblur=sizeX=40:sizeY=1")
    if fx == "zoom_out":
        return (f",zoompan=z='1+0.5*pow(on/{n},2)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
                ",gblur=sigma=4")
    if fx == "zoom_in":
        return (f",zoompan=z='1.5-0.5*pow(on/{n},0.5)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
                ",gblur=sigma=3")
    if fx == "preto_out":
        return f",fade=t=out:st={HF * 0.2:.4f}:d={HF * 0.8:.4f}:color=0x040A08"
    if fx == "preto_in":
        return f",fade=t=in:st=0:d={HF * 0.9:.4f}:color=0x040A08"
    if fx == "flash_out":
        return f",fade=t=out:st={HF * 0.55:.4f}:d={HF * 0.45:.4f}:color=0xEAFBF3"
    if fx == "flash_in":
        return f",fade=t=in:st=0:d={HF * 0.6:.4f}:color=0xEAFBF3"
    return ""


# HLG do iPhone -> SDR: branco de referência a 203 nits (padrão HLG), mobius suave, um pouco de dessaturação
# nos realces e saturação -8% (evita pele laranja e realce estourado; ajuste do Cauã no V01)
HDR_SDR = ("zscale=t=linear:npl=400,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=tonemap=mobius:param=0.5:desat=2,zscale=t=bt709:m=bt709:r=tv,format=yuv420p10le")


def transferencia(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=color_transfer", "-of", "csv=p=0", path], capture_output=True, text=True)
    return r.stdout.strip()


_FPS_CACHE = {}


def fps_fonte(path):
    if path not in _FPS_CACHE:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate",
                            "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
        try:
            a, b = r.split("/"); _FPS_CACHE[path] = float(a) / float(b)
        except (ValueError, ZeroDivisionError):
            _FPS_CACHE[path] = 30.0
    return _FPS_CACHE[path]


def ajuste_clipe(args, caminho):
    """--ajuste 'IMG_7395:teto=0.14,ancora=1,brilho=-0.06,topo=0.22' (vale p/ clipes cujo nome contém a chave)."""
    out = {}
    for a in getattr(args, "ajuste", None) or []:
        chave, _, kv = a.partition(":")
        if chave and chave in os.path.basename(caminho):
            for par in kv.split(","):
                k, _, v = par.partition("=")
                if k and v:
                    out[k.strip()] = float(v)
    return out


def cor_clipe(args, si):
    """Correção própria do clipe (HDR→SDR do iPhone, ruído em ambiente escuro, LUT de padronização em 16 bits)."""
    c = ""
    if si in getattr(args, "hdr", set()):
        c += "," + HDR_SDR
    if si in getattr(args, "ruido", set()):
        c += ",hqdn3d=1.5:1.2:5:5"
    cube = getattr(args, "cubes", {}).get(si)
    if cube:
        c += f",format=gbrp16le,lut3d=file='{cube}':interp=tetrahedral"
    return c


def colunas_chain(k, p, fontes_info, args=None):
    """Três colunas de vídeo (eco das colunas de luz da ID) entrando em sequência, alternando cima/baixo."""
    d = p["d"]; nfr = max(1, round(d * FPS))
    gap = 12
    cw = (W - gap * (len(p["colunas"]) - 1)) // len(p["colunas"]) // 2 * 2   # 2 ou 3 colunas ocupando a largura
    f = [f"color=c=0x040A08:s={W}x{H}:r={FPS}:d={d + 0.5:.3f},format=yuv420p[cbg{k}]"]
    cur = f"[cbg{k}]"
    passo = p.get("passo_col", 0.12)
    if getattr(args, "empilhadas", False):
        return faixas_chain(k, p, fontes_info, args, cur, f, gap, passo, nfr)
    for i, (si, a) in enumerate(p["colunas"]):
        cx = ajuste_clipe(args, fontes_info[si][0]).get("cx", 0.5) if args else 0.5
        x0 = int(min(max(cx * W - cw / 2, 0), W - cw))
        f.append(f"[{si}:v]trim=start={a:.4f}:end={a + d + 0.2:.4f},setpts=PTS-STARTPTS,"
                 f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},crop={cw}:{H}:{x0}:0"
                 f"{cor_clipe(args, si)},"
                 f"fps={FPS},tpad=stop_mode=clone:stop_duration=1,format=yuv420p[cc{k}_{i}]")
        sinal = "-" if i % 2 == 0 else ""
        t0 = passo * i
        y = f"{sinal}{H}*pow(min(1,max(0,1-(t-{t0:.2f})/0.32)),3)"
        f.append(f"{cur}[cc{k}_{i}]overlay=x={i * (cw + gap)}:y='{y}':eof_action=pass[co{k}_{i}]")
        cur = f"[co{k}_{i}]"
    f.append(f"{cur}trim=end_frame={nfr},setpts=PTS-STARTPTS,settb=1/{FPS},setsar=1,format=yuv420p[v{k}]")
    return f


def faixas_chain(k, p, fontes_info, args, cur, f, gap, passo, nfr):
    """Colunas empilhadas: faixas horizontais (uma por pessoa, do topo do tronco pra cima), entrando pelas laterais."""
    d = p["d"]; n = len(p["colunas"])
    bh = (H - gap * (n - 1)) // n // 2 * 2
    for i, (si, a) in enumerate(p["colunas"]):
        cy = ajuste_clipe(args, fontes_info[si][0]).get("cy", 0.3) if args else 0.3
        y0 = int(min(max(cy * H - bh / 2, 0), H - bh)) // 2 * 2
        f.append(f"[{si}:v]trim=start={a:.4f}:end={a + d + 0.2:.4f},setpts=PTS-STARTPTS,"
                 f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},crop={W}:{bh}:0:{y0}"
                 f"{cor_clipe(args, si)},"
                 f"fps={FPS},tpad=stop_mode=clone:stop_duration=1,format=yuv420p[cc{k}_{i}]")
        sinal = "-" if i % 2 == 0 else ""
        t0 = passo * i
        x = f"{sinal}{W}*pow(min(1,max(0,1-(t-{t0:.2f})/0.32)),3)"
        f.append(f"{cur}[cc{k}_{i}]overlay=x='{x}':y={i * (bh + gap)}:eof_action=pass[co{k}_{i}]")
        cur = f"[co{k}_{i}]"
    f.append(f"{cur}trim=end_frame={nfr},setpts=PTS-STARTPTS,settb=1/{FPS},setsar=1,format=yuv420p[v{k}]")
    return f


def montar(args, pecas, fontes_info, com_video=True, musica_seg=None):
    """pecas: dict(src, a, d, vel, zoom, tin, tout, bw). Devolve (entradas, filtro, vout, aout, duração)."""
    entradas, f, vlab, alab = [], [], [], []
    # cada vídeo entra só com o trecho usado (-ss/-t): com muitos takes, abrir tudo inteiro estoura a memória
    tem_col = any(p_.get("colunas") for p_ in pecas)
    off_src = {}
    for si_, (src, _dur, _aud, foto) in enumerate(fontes_info):
        ps_ = [p_ for p_ in pecas if p_["src"] == si_]
        if foto or not ps_ or tem_col:
            off_src[si_] = 0.0
            entradas += (["-loop", "1", "-framerate", str(FPS), "-i", src] if foto else ["-i", src])
            continue
        a0 = max(0.0, min(p_["a"] for p_ in ps_) - 0.2)
        a1 = max(p_["a"] + sum(o_ * m_ for o_, m_, _ in partes(p_)) * p_["vel"] + 0.3 for p_ in ps_)
        off_src[si_] = a0
        entradas += ["-ss", f"{a0:.3f}", "-t", f"{a1 - a0:.3f}", "-i", src]
    extra = len(fontes_info)
    dur_total = 0.0
    kb = 0  # contador de fotos para alternar o Ken Burns
    for k, p in enumerate(pecas):
        si = p["src"]
        _, _, has_audio, foto = fontes_info[si]
        d = p["d"]
        if com_video and p.get("colunas"):
            f += colunas_chain(k, p, fontes_info, args)
            vlab.append(f"[v{k}]")
        if com_video and not p.get("colunas"):
            subs, cons, quadro0 = [], 0.0, 0
            ntot = max(1, round(d * FPS))
            if foto:
                kb += 1
            for j, (out, mult, fx) in enumerate(partes(p)):
                nfr = max(1, round(out * FPS))
                lab = f"p{k}_{j}"
                if foto:
                    z = (f"1+0.08*({quadro0}+on)/{ntot}" if kb % 2 else f"1.08-0.08*({quadro0}+on)/{ntot}")
                    c = (f"[{si}:v]trim=end_frame={nfr},setpts=PTS-STARTPTS,"
                         f"scale={int(W * 1.5)}:{int(H * 1.5)}:force_original_aspect_ratio=increase,crop={int(W * 1.5)}:{int(H * 1.5)},"
                         f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}")
                else:
                    sp = p["vel"] * mult
                    s0 = p["a"] - off_src.get(si, 0.0) + cons
                    s1 = s0 + out * sp
                    cons += out * sp
                    if p.get("freeze"):
                        s1 = s0 + 1.5 / FPS
                    c = f"[{si}:v]trim=start={s0:.4f}:end={s1:.4f},setpts=(PTS-STARTPTS)/{sp:.4f}"
                    if sp < 0.9 and fx is None and fps_fonte(fontes_info[si][0]) * sp < FPS * 1.5:
                        # câmera lenta de vídeo 30 fps: cria os quadros que faltam (fica liso, sem engasgo)
                        c += f",minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"
                    if mult > 2:
                        c += f",tmix=frames={int(min(6, mult))}"
                    c += (f",scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd+full_chroma_int"
                          f",crop={W}:{H}")
                    c += cor_clipe(args, si)
                    aj = ajuste_clipe(args, fontes_info[si][0])
                    fz = aj.get("teto", args.sem_teto)
                    if fz > 0 and not p.get("placa"):
                        anc = aj.get("ancora", 0.55)   # 0,55: tira mais do topo que da base, sem cortar cabeça
                        cw_, ch_ = int(W * (1 - fz)) // 2 * 2, int(H * (1 - fz)) // 2 * 2
                        c += f",crop={cw_}:{ch_}:{(W - cw_) // 2}:{int((H - ch_) * anc)},scale={W}:{H}:flags=lanczos"
                    if aj.get("brilho"):
                        # exposição em RGB igual nos 3 canais: escurece sem puxar a pele pro laranja
                        b_ = aj['brilho']
                        c += f",curves=all='0/0 0.55/{0.55 + b_:.3f} 1/{1 + 2 * b_:.3f}'"
                    if aj.get("sombra"):
                        sb = aj["sombra"]   # levanta só as sombras (ex.: sombra da mão sobre a comida)
                        c += (f",format=gbrp,curves=all='0/{sb * 0.5:.3f} 0.2/{0.2 + sb:.3f} 0.45/{0.45 + sb * 0.5:.3f} 0.7/0.7 1/1'"
                              ",format=yuv420p")
                    if aj.get("topo"):
                        tp = aj["topo"]   # escurece o topo em degradê (teto/luz) sem cortar cabeça
                        c += (f",format=yuv420p,geq=lum='if(lt(Y,H*{tp}),p(X,Y)*(0.35+0.65*Y/(H*{tp})),p(X,Y))'"
                              ":cb='cb(X,Y)':cr='cr(X,Y)'")
                    z = p.get("zoom", 1.0)
                    if z != 1.0:
                        c += f",crop={int(W / z) // 2 * 2}:{int(H / z) // 2 * 2},scale={W}:{H}:flags=lanczos"
                c += (f",fps={FPS},tpad=stop_mode=clone:stop_duration={max(1, d + 1):.1f},trim=end_frame={nfr},"
                      f"setpts=PTS-STARTPTS,settb=1/{FPS},setsar=1")
                if (p.get("push") or p.get("freeze")) and fx is None and not foto:
                    amp = 0.07 if p.get("freeze") else 0.05
                    zexp = (f"1+{amp}*({quadro0}+on)/{ntot}" if k % 2 == 0 or p.get("freeze")
                            else f"1+{amp}-{amp}*({quadro0}+on)/{ntot}")   # alterna zoom in / zoom out
                    # aproxima mirando o terço de cima (rostos), nunca o centro: não corta cabeça
                    c += (f",scale={int(W * 1.25)}:{int(H * 1.25)},zoompan=z='{zexp}'"
                          f":x='iw/2-iw/zoom/2':y='(ih-ih/zoom)*0.22':d=1:s={W}x{H}:fps={FPS}")
                c += fx_chain(fx, max(1, nfr - 1))
                if p.get("bw"):
                    c += ",hue=s=0,eq=contrast=1.15"
                c += ",format=yuv420p"
                if fx in ("flash_in", "flash_out"):
                    # vazamento de luz da ID entrando (saída) ou saindo (entrada) por cima do clarão
                    li = extra; extra += 1
                    entradas += ["-loop", "1", "-framerate", str(FPS), "-t", f"{HF + 0.2:.3f}", "-i", LUZ]
                    fd = "in" if fx == "flash_out" else "out"
                    xx = f"-160+160*t/{HF:.3f}" if fx == "flash_out" else f"-160*t/{HF:.3f}"
                    f.append(c + f"[{lab}b]")
                    f.append(f"[{li}:v]format=rgba,fade=t={fd}:st=0:d={HF:.3f}:alpha=1[{lab}l]")
                    f.append(f"[{lab}b][{lab}l]overlay=x='{xx}':y=0:shortest=1,format=yuv420p[{lab}]")
                else:
                    f.append(c + f"[{lab}]")
                subs.append(f"[{lab}]")
                quadro0 += nfr
            if len(subs) == 1:
                f.append(f"{subs[0]}null[v{k}]")
            else:
                f.append("".join(subs) + f"concat=n={len(subs)}:v=1:a=0[v{k}]")
            vlab.append(f"[v{k}]")
        if has_audio and not args.mudo and not foto and not p.get("bw"):
            at = ",".join(atempo_chain(p["vel"]))
            a_o = p['a'] - off_src.get(si, 0.0)
            f.append(f"[{si}:a]atrim={a_o:.4f}:{a_o + d * p['vel']:.4f},asetpts=PTS-STARTPTS"
                     + (f",{at}" if at else "")
                     + f",aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:{d:.4f},"
                       f"afade=t=in:d=0.015,afade=t=out:st={max(0, d - 0.02):.4f}:d=0.02[a{k}]")
        else:
            f.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d:.4f}[a{k}]")
        alab.append(f"[a{k}]")
        dur_total += d

    n = len(pecas)
    if com_video:
        f.append("".join(v + a for v, a in zip(vlab, alab)) + f"concat=n={n}:v=1:a=1[vc][ac]")
    else:
        f.append("".join(alab) + f"concat=n={n}:v=0:a=1[ac]")

    vin = com_video and args.vinheta
    tot = dur_total + (VIN_DUR - VIN_SOBRE if vin else 0)

    # áudio: voz + música com ducking
    f.append(f"[ac]apad=whole_dur={tot:.4f}[acp]")
    if args.musica and musica_seg is not None:
        mi = extra; extra += 1
        entradas += ["-stream_loop", "-1", "-ss", f"{musica_seg:.3f}", "-i", args.musica]
        fdur = 1.6 if getattr(args, "fim_suave", 0) else 0.9
        fo = max(0, tot - fdur)
        f.append(f"[{mi}:a]atrim=0:{tot:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                 f"volume={args.vol_musica},afade=t=out:st={fo:.3f}:d={fdur}:curve=qsin[mus]")
        if args.mudo:
            f.append("[acp]anullsink"); f.append("[mus]anull[amix]")
        else:
            f.append("[acp]asplit=2[voz][sc]")
            f.append("[mus][sc]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[musd]")
            f.append("[voz][musd]amix=inputs=2:duration=first:normalize=0[amix]")
    else:
        f.append("[acp]anull[amix]")
    sfx = getattr(args, "sfx_ev", []) if com_video else []
    if sfx:
        labs = []
        for n_, (th, arq, g, pt) in enumerate(sfx):
            ini = th - pt                      # alinha o impacto do efeito ao instante pedido
            off = max(0.0, -ini)
            ms = int(max(0.0, ini) * 1000)
            si_ = extra; extra += 1
            entradas += ["-i", arq]
            f.append(f"[{si_}:a]atrim=start={off:.3f}:end={off + 3.5:.3f},asetpts=PTS-STARTPTS,"
                     f"aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.3f},"
                     f"afade=t=out:st={3.2:.2f}:d=0.3,adelay={ms}:all=1[sx{n_}]")
            labs.append(f"[sx{n_}]")
        f.append("[amix]" + "".join(labs) + f"amix=inputs={len(labs) + 1}:duration=first:normalize=0[amix2]")
        f.append("[amix2]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    else:
        f.append("[amix]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")

    if not com_video:
        return entradas, f, None, "[aout]", dur_total

    v = "[vc]"
    f.append(f"{v}null{cor_filtro(args)}" + (",unsharp=5:5:0.35:5:5:0" if args.nitidez else "") + "[vg]"); v = "[vg]"
    if getattr(args, "acender", False):
        # letreiro filmado acendendo: pisca como neon e estoura um brilho que vai baixando
        f.append(f"{v}format=gbrp,split[am][ab]")   # em RGB: brilho sem tingir a cor
        f.append("[ab]trim=end=2.2,setpts=PTS-STARTPTS,curves=all='0/0 0.55/0 0.8/0.6 1/1',gblur=sigma=30,"
                 "fade=t=out:st=0.7:d=1.3[abl]")
        f.append("[am][abl]blend=all_mode=screen:eof_action=pass,format=yuv420p,"
                 f"drawbox=x=0:y=0:w={W}:h={H}:color=0x040A08:t=fill:enable='lt(t,0.10)+between(t,0.15,0.24)+between(t,0.27,0.36)',"
                 "format=yuv420p[vac]"); v = "[vac]"
    if getattr(args, "cinema", False):
        f.append(f"{v}drawbox=x=0:y=0:w={W}:h=250:color=0x040A08:t=fill,"
                 f"drawbox=x=0:y={H - 250}:w={W}:h=250:color=0x040A08:t=fill[vcb]"); v = "[vcb]"
    if args.ass:
        esc = args.ass.replace(":", "\\:").replace("'", "\\'")
        f.append(f"{v}ass='{esc}':fontsdir='{FONTES}'[vs]"); v = "[vs]"
    for n_, sp in enumerate(getattr(args, "sobrepor", []) or []):
        # imagem por cima (logo, parceria): 'arquivo.png@ini-fim@cy@largura', centralizada, com fade e leve subida
        arq, tt, cy_, lw_ = (sp.split("@") + ["0.4", "600"])[:4]
        a0, a1 = [float(x) for x in tt.split("-")]
        cy_, lw_ = float(cy_), int(lw_)
        li = extra; extra += 1
        entradas += ["-loop", "1", "-framerate", str(FPS), "-t", f"{a1 + 0.5:.2f}", "-i", arq]
        f.append(f"[{li}:v]scale={lw_}:-1:flags=lanczos,format=rgba,fade=t=in:st={a0:.2f}:d=0.35:alpha=1,"
                 f"fade=t=out:st={a1 - 0.3:.2f}:d=0.3:alpha=1[sp{n_}]")
        f.append(f"{v}[sp{n_}]overlay=(W-w)/2:'{int(H * cy_)}-h/2+18*max(0,1-(t-{a0:.2f})/0.35)':"
                 f"enable='between(t,{a0:.2f},{a1:.2f})':eof_action=pass,format=yuv420p[vsp{n_}]"); v = f"[vsp{n_}]"
    if args.abertura == "letreiro":
        li = extra; extra += 1
        entradas += ["-i", LETREIRO]
        f.append(f"[{li}:v]format=rgba,setpts=PTS-STARTPTS[let]")
        f.append(f"{v}[let]overlay=0:0:eof_action=pass,format=yuv420p[vlt]"); v = "[vlt]"
    if args.assinatura != "nenhuma":
        png = SELO if args.assinatura == "selo" else LOGO
        lw = args.assinatura_larg or (210 if args.assinatura == "selo" else 150)
        li = extra; extra += 1
        entradas += ["-loop", "1", "-framerate", str(FPS), "-i", png]
        f.append(f"[{li}:v]scale={lw}:-1,format=rgba,colorchannelmixer=aa=0.92[lg]")
        en = (":enable='gte(t,2.2)'" if args.abertura == "letreiro"
              else ":enable='gte(t,0.4)'" if getattr(args, "acender", False) else "")
        f.append(f"{v}[lg]overlay=(W-w)/2:H-h-{args.assinatura_y}:shortest=1{en}[vl]"); v = "[vl]"
    if getattr(args, "fim_suave", 0) and not vin:
        f.append(f"{v}fade=t=out:st={max(0, tot - 0.7):.3f}:d=0.7:color=black[vfs]"); v = "[vfs]"
    if vin:
        vi = extra; extra += 1
        entradas += ["-i", VINHETA]
        off = dur_total - VIN_SOBRE
        f.append(f"{v}tpad=stop_mode=clone:stop_duration={VIN_DUR:.3f}[vp]")
        cob = "" if H == 1920 else f",scale=-2:{H}:flags=lanczos,crop={W}:{H}"   # formato tela: cobre o quadro todo
        f.append(f"[{vi}:v]format=rgba{cob},setpts=PTS-STARTPTS+{off:.4f}/TB[vn]")
        f.append(f"[vp][vn]overlay=0:0:eof_action=pass,format=yuv420p[vfin]"); v = "[vfin]"
    return entradas, f, v, "[aout]", tot


def atempo_chain(v):
    if abs(v - 1) < 1e-3:
        return []
    out = []
    while v > 2.0:
        out.append("atempo=2.0"); v /= 2
    while v < 0.5:
        out.append("atempo=0.5"); v /= 0.5
    out.append(f"atempo={v:.4f}")
    return out


FOLGA = 5.0  # pode passar até 5 s do alvo sem dividir (combinado com o Cauã)


def pontos_divisao(dur, maxd, palavras):
    if not maxd or dur <= maxd + FOLGA:
        return []
    cortes, ini = [], 0.0
    while dur - ini > maxd + FOLGA:
        alvo = ini + maxd
        gaps = [(palavras[i][1] + palavras[i + 1][0]) / 2 for i in range(len(palavras) - 1)
                if ini + maxd * 0.5 < (palavras[i][1] + palavras[i + 1][0]) / 2 <= alvo]
        c = max(gaps) if gaps else alvo
        cortes.append(round(c, 3)); ini = c
    return cortes


# Estilos de edição (para os stories do dia não saírem iguais). Só preenchem o que não foi pedido.
ESTILOS = {   # sem fala (aftermovie / b-roll com música)
    "energia":   dict(ritmo="batida", transicao="mix", abertura="strobe"),
    "cinema":    dict(ritmo="meia", transicao="suave", push=True, cinema=True),
    "metronomo": dict(ritmo="fixo", corte=1.0, transicao="seco", push=True),
    "elegante":  dict(ritmo="meia", transicao="flashes", pb_inicio=True),
    "colunas":   dict(ritmo="batida", transicao="mix", colunas=True),
    "destaque":  dict(ritmo="meia", transicao="mix", freeze=True),
}
ESTILOS_FALA = {   # com fala (depoimento, palestrante, bastidor)
    "palavra":  dict(legenda_estilo="palavra", zoom=True),
    "discreta": dict(legenda_estilo="discreta", push=True),
    "cinema":   dict(legenda_estilo="discreta", cinema=True, push=True),
}
HIST = os.path.join(SKILL, "historico.json")


def escolher_estilo(tipo, nomes):
    """Rodízio: o próximo estilo que não foi usado nos últimos stories do mesmo tipo."""
    try:
        h = json.load(open(HIST))
    except Exception:
        h = {}
    ult = h.get(tipo, [])
    janela = max(1, min(len(nomes) - 1, 3))
    ordem = sorted(nomes, key=lambda n: (n in ult[-janela:], ult.index(n) if n in ult else -1))
    e = ordem[0]
    h[tipo] = (ult + [e])[-10:]
    try:
        json.dump(h, open(HIST, "w"), ensure_ascii=False, indent=1)
    except Exception:
        pass
    return e


# Efeitos sonoros por acontecimento (variantes em rodízio). Padrão tirado das refs: clique seco e grave
# no corte, riser antes da virada; whoosh só no chicote. Ganho relativo (a trilha toca a ~0,9).
SFX_MAPA = {
    "whip":     (["ar-ar-transicao-rapida", "ar-varrida-curta", "ar-ar-zoom-vacuo", "ar-whoosh-stutter"], 0.55),
    "rampa":    (["riser-riser-trailer", "fita-fita-rebobinando-rapido", "riser-riser-espacial-stutter"], 0.5),
    "zoom":     (["grave-impacto-zoom", "grave-grave-curto", "grave-grave-futurista"], 0.6),
    "flash":    (["clique-obturador-forte", "clique-obturador-vintage", "clique-obturador-nikon"], 0.55),
    "preto":    (["grave-coracao-impacto", "grave-sub-batendo"], 0.55),
    "corte":    (["grave-grave-curto", "clique-obturador-antigo", "grave-sub-batendo"], 0.4),
    "strobe":   (["clique-obturador-nikon", "clique-obturador-antigo", "clique-clique-camera-classica"], 0.4),
    "freeze":   (["clique-obturador-forte", "grave-batida-coracao"], 0.6),
    "colunas":  (["ar-slide-tecnologia"], 0.35),
    "vinheta":  (["brilho-brilho-abertura", "grave-impacto-cinema-profundo"], 0.55),
    "letreiro": (["neon-neon-zumbido-glitch", "neon-neon-glitch-curto", "neon-energia-ligando", "brilho-brilho-hibrido"], 0.5),
    "acender":  (["neon-interruptor-luz", "neon-neon-glitch-curto"], 0.55),
    "happy":    (["vinil-agulha-no-vinil", "happy-tacas-brindando", "vinil-dj-swipe", "happy-gelo-no-copo"], 0.5),
}


def planejar_sfx(args, pecas):
    """Lista de (instante_do_impacto, arquivo, ganho). O ponto de impacto de cada efeito vem de sfx/pontos.json."""
    if args.sfx == "nao":
        return []
    try:
        pontos = json.load(open(os.path.join(SFX, "pontos.json")))
    except Exception:
        pontos = {}
    cont, ev = {}, []

    def add(tipo, t, ganho=1.0, var=None):
        nomes, g = SFX_MAPA[tipo]
        i = cont.get(tipo, 0) if var is None else var
        cont[tipo] = i + 1
        arq = nomes[i % len(nomes)] + ".mp3"
        fala = 0.6 if getattr(args, "tem_fala", False) else 1.0
        ev.append((t, os.path.join(SFX, arq), g * ganho * fala * args.vol_sfx, pontos.get(arq, 0.0)))

    t, n_corte, ult = 0.0, 0, [-9.0]
    for k, p in enumerate(pecas):
        if p.get("bw") and p["d"] < 0.2:
            add("strobe", t)
        if k == 0 and p.get("colunas"):
            for i in range(3):
                add("colunas", t + 0.12 * i + 0.1)
        if p.get("freeze"):
            add("freeze", t + 0.02, var=0); add("freeze", t + 0.05, 0.7, var=1)
        t += p["d"]
        if k + 1 < len(pecas):
            tr = p.get("tout")
            if tr in ("whip", "zoom", "flash", "preto", "rampa"):
                # sem exagero: pelo menos 0,9 s entre efeitos de transição (riser precisa de 2 s livres)
                folga = 2.0 if tr == "rampa" else 0.9
                if t - ult[0] >= folga or tr == "flash":
                    add(tr, t); ult[0] = t
            elif args.sfx == "intenso" and not pecas[k + 1].get("bw"):
                n_corte += 1
                if n_corte % 3 == 0:
                    add("corte", t)
    if args.abertura == "letreiro":
        for i, tt in enumerate((0.10, 0.24, 0.36)):
            add("letreiro", tt, 0.8, var=i % 2)
        add("letreiro", 0.46, var=2); add("letreiro", 0.72, 0.8, var=3)
    if getattr(args, "acender", False):
        add("acender", 0.10, var=0); add("acender", 0.24, 0.8, var=1); add("acender", 0.36, 0.8, var=1)
    if args.vinheta:
        add("vinheta", t - VIN_SOBRE + 0.6, var=0)
    if args.sfx_happy:
        add("happy", 0.0, var=0); add("happy", 0.15, 0.8, var=1)
    return ev


CACHE = os.path.expanduser("~/.cache/story-maker")


def mascara_pessoa(fx, fy, out):
    """Máscara (branco = nítido) no formato de pessoa em pé: cabeça em (fx, fy) + corpo abaixo, bordas suaves."""
    from PIL import Image, ImageDraw, ImageFilter
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    cx, cy, r = fx * W, fy * H, 0.085 * W
    d.ellipse([cx - r, cy - r * 1.25, cx + r, cy + r * 1.15], fill=255)                 # cabeça
    d.ellipse([cx - 0.23 * W, cy + 0.04 * H, cx + 0.23 * W, cy + 0.62 * H], fill=255)  # tronco e pernas
    m.filter(ImageFilter.GaussianBlur(28)).save(out)
    return out


def proxy(path, estab=False, encaixar=False, girar=0.0, foco=None, xa=0.5, rz=1.0, rx=0.0, ry=0.0, pz=1.0, ya=0.5, faixa=1.0, suave=45):
    """Clipe 4K/HDR do iPhone -> cópia 1080x1920 SDR (CRF 12) em cache. Evita estourar memória com
    vários 4K abertos e deixa as reexportações (troca de texto/música) muito mais rápidas."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,color_transfer", "-of", "csv=p=0", path], capture_output=True, text=True)
    try:
        w_, h_, tr = (r.stdout.strip().split(",") + ["", "", ""])[:3]
        w_, h_ = int(w_), int(h_)
    except ValueError:
        return path
    hdr = tr in ("arib-std-b67", "smpte2084")
    if max(w_, h_) <= 1920 and not hdr and not estab and not encaixar and not girar and not foco and xa == 0.5 and pz == 1 and H == 1920:
        return path
    os.makedirs(CACHE, exist_ok=True)
    st = os.stat(path)
    # estabilização no quadro 1,5x maior: o zoom do vid.stab sai do 4K, não de 1080 ampliado (fica nítido)
    hq = estab and not (girar or encaixar or foco)
    out = os.path.join(CACHE, f"{os.path.basename(path)}-{st.st_size}-{int(st.st_mtime)}-v4-{W}x{H}{('-stab3' if hq else '-stab2') if estab else ''}{f'-s{suave:g}' if estab and suave != 45 else ''}{'-fit' if encaixar else ''}{f'-rot{girar:g}c{f'z{rz:g}x{rx:g}y{ry:g}' if rz != 1 else ''}' if girar else ''}{f'-foco{foco[0]:g}_{foco[1]:g}' if foco else ''}{f'-x{xa:g}' if xa != 0.5 else ''}{f'-pz{pz:g}y{ya:g}' if pz != 1 else ''}{f'-faixa{faixa:g}' if faixa != 1 else ''}.mp4")
    if os.path.exists(out):
        return out
    # pz: zoom feito no 4K (enquadra mais fechado sem perder nitidez); xa/ya: posição do recorte
    W_, H_ = ((int(W * 1.5) // 2 * 2, int(H * 1.5) // 2 * 2) if hq else (W, H))
    vf = (f"scale={int(W_ * pz)}:{int(H_ * pz)}:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd+full_chroma_int,"
          f"crop={W_}:{H_}:(iw-{W_})*{xa:.3f}:(ih-{H_})*{ya:.3f}"
          + ("," + HDR_SDR if hdr else "") + ",format=yuv420p")
    if girar:
        # endireita vídeo gravado torto: gira no 4K e dá o zoom mínimo pra não aparecer canto preto
        import math
        a = math.radians(girar)
        hf = int(H * faixa) // 2 * 2   # faixa < 1: recorte mais largo, para uma faixa empilhada (fica no topo do quadro)
        c_, s_, r_ = abs(math.cos(a)), abs(math.sin(a)), W / hf
        rr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                             "stream_side_data=rotation", "-of", "csv=p=0", path], capture_output=True, text=True).stdout
        wd, hd = (h_, w_) if any(x.strip() in ("90", "-90", "270", "-270") for x in rr.split(",")) else (w_, h_)
        # maior retângulo W:H que cabe dentro do quadro girado (sem canto preto), em pixels do quadro original
        ch = min(wd / (r_ * c_ + s_), hd / (r_ * s_ + c_))
        cw = ch * r_
        vf = (f"rotate={a:.5f}:ow='rotw({a:.5f})':oh='roth({a:.5f})':fillcolor=black,"
              f"crop={int(cw / rz) // 2 * 2}:{int(ch / rz) // 2 * 2}:"
              f"'(iw-{int(cw / rz)})/2+{rx}*{(cw - cw / rz) / 2:.1f}':'(ih-{int(ch / rz)})/2+{ry}*{(ch - ch / rz) / 2:.1f}',"
              f"scale={W}:{hf}:flags=lanczos+accurate_rnd+full_chroma_int"
              + (f",pad={W}:{H}:0:0:black" if hf != H else "")
              + ("," + HDR_SDR if hdr else "") + ",format=yuv420p")
    if encaixar:
        # vídeo horizontal: quadro inteiro no centro + cópia desfocada e escurecida no fundo
        hd = ("," + HDR_SDR) if hdr else ""
        vf = (f"scale=1920:-2{hd},format=yuv420p,split[a][b];"
              f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.12:saturation=0.85[fundo];"
              f"[b]scale={W}:-2:flags=lanczos[frente];[fundo][frente]overlay=0:(H-h)/2,format=yuv420p")
    tmp_out = out + ".tmp.mp4"
    if foco:
        # desfoca tudo menos a pessoa (ex.: tela com dado sensível atrás de quem apresenta)
        mk = mascara_pessoa(foco[0], foco[1], out + ".mask.png")
        sh(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", path, "-loop", "1", "-i", mk, "-filter_complex",
            f"[0:v]{vf},split[a][b];[b]gblur=sigma=26[bb];[1:v]format=gray[m];[a][m]alphamerge[fg];"
            f"[bb][fg]overlay=0:0:shortest=1,format=yuv420p[v]", "-map", "[v]", "-map", "0:a?",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-c:a", "aac", "-b:a", "256k",
            "-movflags", "+faststart", tmp_out])
        vf = "null"
        path_ = tmp_out + ".src.mp4"
        os.replace(tmp_out, path_)
        path = path_
    sh(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", path, "-vf", vf, "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "12", "-c:a", "aac", "-b:a", "256k", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-colorspace", "bt709", "-movflags", "+faststart", tmp_out])
    if estab:
        # estabilização em 2 passadas (vid.stab): suaviza tremida da mão, zoom mínimo pra esconder bordas
        trf = out + ".trf"
        sh(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", tmp_out, "-vf",
            f"vidstabdetect=shakiness=10:accuracy=15:stepsize=4:result={trf}", "-f", "null", "-"])
        tmp2 = out + ".tmp2.mp4"
        sh(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", tmp_out, "-vf",
            f"vidstabtransform=input={trf}:smoothing={int(suave)}:optzoom=1:interpol=bicubic"
            + (f",scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int,unsharp=5:5:0.25:5:5:0" if hq else ",unsharp=5:5:0.3:5:5:0"),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-c:a", "copy", "-movflags", "+faststart", tmp2])
        os.replace(tmp2, tmp_out)
        os.remove(trf)
    os.replace(tmp_out, out)
    return out


def preparar_foto(path, tmp):
    """HEIC/WEBP/JPG do iPhone -> JPG na orientação certa."""
    from PIL import Image, ImageOps
    try:
        import pillow_heif
        pillow_heif.register_heif_opener()
    except ImportError:
        pass
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    out = os.path.join(tmp, f"foto{abs(hash(path))}.jpg")
    im.save(out, quality=95)
    return out


def main():
    ap = argparse.ArgumentParser(description="Story Maker (Quero+)")
    ap.add_argument("clipes", nargs="+", help="vídeos e/ou fotos, na ordem")
    ap.add_argument("-o", "--saida", required=True)
    ap.add_argument("--inicio", help="corta o começo: começa em S segundos (ex.: 1.2)")
    ap.add_argument("--fim", help="termina em S segundos do clipe (ex.: 14)")
    ap.add_argument("--tira-fim", type=float, default=0, help="tira S segundos do final")
    ap.add_argument("--vel", type=float, default=1.0, help="velocidade (ex.: 1.2)")
    ap.add_argument("--silencio", action="store_true", help="tira pausas/respiros da fala")
    ap.add_argument("--zoom", action="store_true", help="zoom punch alternado nos cortes (1.0/1.12)")
    ap.add_argument("--legenda", action="store_true", help="legenda automática palavra destacada")
    ap.add_argument("--sem-caixa-alta", action="store_true")
    ap.add_argument("--texto", help="texto na tela; *destaque* em verde; | quebra linha")
    ap.add_argument("--apoio", help="linha de apoio amarela abaixo do texto (ex.: '2 e 3 de dezembro')")
    ap.add_argument("--texto-tempo", default=None, help="janela do texto, ex.: 0-3 (padrão: vídeo todo)")
    ap.add_argument("--texto-pos", choices=["topo", "meio"], default="topo", help="posição do texto na tela")
    ap.add_argument("--musica")
    ap.add_argument("--musica-inicio", default=None, help="segundos ou 'auto' (trecho mais forte)")
    ap.add_argument("--vol-musica", type=float, default=None)
    ap.add_argument("--mudo", action="store_true", help="tira o áudio original")
    ap.add_argument("--transicao", default=None,
                    help="mix | suave | seco | flashes (sequências) ou rampa | whip | zoom | flash | preto | corte")
    ap.add_argument("--estilo", default="auto",
                    help="auto (rodízio) | energia | cinema | metronomo | elegante | colunas | destaque "
                         "| fala: palavra | discreta | cinema | nenhum")
    ap.add_argument("--ritmo", choices=["batida", "meia", "fixo"], help="corte a cada batida, a cada 2, ou fixo")
    ap.add_argument("--legenda-estilo", choices=["palavra", "discreta"], default=None)
    ap.add_argument("--capitulo", help="cartão de momento no início, ex.: '14h|Credenciamento'")
    ap.add_argument("--fim-suave", type=float, default=0,
                    help="segundos a mais no último take + escurecer e baixar a música devagar no final")
    ap.add_argument("--texto-y", type=float, default=0.5,
                    help="com --texto-pos meio: altura do texto (0.5 = meio; 0.6 = um pouco mais baixo)")
    ap.add_argument("--sobrepor", action="append", default=[],
                    help="imagem por cima: 'arquivo.png@ini-fim@altura(0-1)@largura_px' (repita)")
    ap.add_argument("--textos", action="append", default=[],
                    help="textos extras ao longo do vídeo: 'ini-fim@Texto com *destaque*' (repita a opção)")
    ap.add_argument("--nome", help="nome na tela, ex.: 'Fulano|Diretor comercial'")
    ap.add_argument("--nome-tempo", help="janela do nome, ex.: 1-4")
    ap.add_argument("--cinema", action="store_true", help="faixas pretas em cima e embaixo")
    ap.add_argument("--estabilizar", action="store_true", help="estabiliza a tremida da mão (vid.stab, 2 passadas)")
    ap.add_argument("--colunas-de", help="bloco de colunas com clipes escolhidos: 'NOME:ini,NOME:ini,NOME:ini'")
    ap.add_argument("--colunas-pos", type=int, default=1, help="posição do bloco de colunas na sequência")
    ap.add_argument("--empilhadas", action="store_true",
                    help="colunas viram faixas horizontais empilhadas (topo do tronco de cada pessoa); ajuste cy = centro vertical")
    ap.add_argument("--colunas-dur", type=float, default=4.0, help="duração do bloco de colunas")
    ap.add_argument("--tela", action="store_true", help="formato da tela do iPhone (1080x2340) em vez de 9:16")
    ap.add_argument("--sem-teto", type=float, default=0.0,
                    help="reenquadra mais baixo cortando o topo (teto/luzes estouradas): 0.15 = corta 15%%")
    ap.add_argument("--placa-primeiro", action="store_true", help="1º clipe (placa/letreiro) não recebe o corte do teto")
    ap.add_argument("--ajuste", action="append",
                    help="ajuste por clipe: 'NOME:teto=0.14,ancora=1,brilho=-0.06,topo=0.22' (pode repetir)")
    ap.add_argument("--push", action="store_true", help="aproximação lenta em cada plano")
    ap.add_argument("--aftermovie", action="store_true", help="cortes rápidos no ritmo (na batida se tiver música)")
    ap.add_argument("--corte", type=float, default=None, help="duração de cada corte no aftermovie sem música")
    ap.add_argument("--foto-dur", type=float, default=2.0, help="tempo de cada foto fora do aftermovie")
    ap.add_argument("--abertura", choices=["strobe", "letreiro"],
                    help="strobe: flashes P&B de 0,1 s | letreiro: selo acende em neon com luz atravessando")
    ap.add_argument("--acender", action="store_true", help="o 1º plano (letreiro filmado) acende piscando como neon")
    ap.add_argument("--sfx", choices=["auto", "intenso", "nao"], default="auto",
                    help="efeitos sonoros nas transições/aberturas (intenso: + grave em 1 de cada 3 cortes secos)")
    ap.add_argument("--vol-sfx", type=float, default=1.0)
    ap.add_argument("--sfx-happy", action="store_true", help="abre com agulha no vinil + brinde de taças")
    ap.add_argument("--assinatura", choices=["selo", "logo", "nenhuma"], default="selo")
    ap.add_argument("--assinatura-larg", type=int, default=0, help="largura do selo/logo em px (padrão 210 selo, 150 logo)")
    ap.add_argument("--assinatura-y", type=int, default=300, help="distância da assinatura até a base")
    ap.add_argument("--vinheta", "--cartela", dest="vinheta", action="store_true",
                    help="fecha com a vinheta animada do evento (colunas de luz + selo)")
    ap.add_argument("--cor", choices=["natural", "leve", "sobrio", "quente", "fria", "contraste", "pb", "nenhuma"], default=None)
    ap.add_argument("--lut", help="arquivo .cube (substitui a cor leve)")
    ap.add_argument("--sem-padronizar", action="store_true", help="não iguala a cor entre os clipes")
    ap.add_argument("--forca-cor", type=float, default=0.45, help="força da padronização (0–1,3); padrão leve: só iguala")
    ap.add_argument("--cor-ref", help="iguala a exposição/saturação de todos a este clipe (o 'clipe modelo')")
    ap.add_argument("--nitidez", dest="nitidez", action="store_true", help="nitidez leve (desligada: visual do iPhone)")
    ap.add_argument("--qualidade", choices=["maxima", "rapida"], default="maxima")
    ap.add_argument("--max", type=float, default=15, help="divide em partes de até S segundos (0 = não divide)")
    ap.add_argument("--duracao", type=float, help="duração alvo do aftermovie")
    ap.add_argument("--modelo", default="small", help="modelo do whisper (tiny/base/small)")
    ap.add_argument("--rapido", action="store_true", help="prévia: encode ultrafast")
    args = ap.parse_args()
    global TEXTO_Y
    TEXTO_Y = args.texto_y
    args.ass = None
    global H
    if args.tela:
        H = 2340

    if args.texto:
        npal = len(re.sub(r"[*|]", " ", args.texto).split())
        if npal > 6:
            print(f"AVISO: texto com {npal} palavras (padrão: até 6)")
    tmp = tempfile.mkdtemp(prefix="story-")
    from concurrent.futures import ThreadPoolExecutor
    vids_ = [c for c in args.clipes if os.path.splitext(c)[1].lower() not in FOTO_EXT]
    with ThreadPoolExecutor(3) as ex:
        prox = dict(zip(vids_, ex.map(lambda c_: proxy(c_, args.estabilizar and bool(ajuste_clipe(args, c_).get("estab", 1)),
                                                       bool(ajuste_clipe(args, c_).get("encaixar")),
                                                       ajuste_clipe(args, c_).get("girar", 0.0),
                                                       ((ajuste_clipe(args, c_).get("fx", 0.5), ajuste_clipe(args, c_).get("fy", 0.27))
                                                        if ajuste_clipe(args, c_).get("foco") else None),
                                                       ajuste_clipe(args, c_).get("x", 0.5),
                                                       ajuste_clipe(args, c_).get("rz", 1.0),
                                                       ajuste_clipe(args, c_).get("rx", 0.0),
                                                       ajuste_clipe(args, c_).get("ry", 0.0),
                                                       ajuste_clipe(args, c_).get("pz", 1.0),
                                                       ajuste_clipe(args, c_).get("ya", 0.5),
                                                       ajuste_clipe(args, c_).get("faixa", 1.0),
                                                       ajuste_clipe(args, c_).get("suave", 45)), vids_)))
    fontes_info = []
    for c in args.clipes:
        c = prox.get(c, c)
        if os.path.splitext(c)[1].lower() in FOTO_EXT:
            fontes_info.append((preparar_foto(c, tmp), None, False, True))
        else:
            d, a = probe(c)
            fontes_info.append((c, d, a, False))
    tem_fala = any(x[2] for x in fontes_info) and not args.mudo and not args.aftermovie

    # padronização de cor: analisa cada vídeo em paralelo e gera um LUT próprio
    args.cubes, args.ruido = {}, set()
    args.hdr = {i for i, x in enumerate(fontes_info) if not x[3] and transferencia(x[0]) in ("arib-std-b67", "smpte2084")}
    if args.hdr:
        print(f"HDR (iPhone) convertido para SDR em {len(args.hdr)} clipe(s)")
    if not args.sem_padronizar and not args.lut:
        from concurrent.futures import ThreadPoolExecutor
        vids = [(i, x) for i, x in enumerate(fontes_info) if not x[3]]
        if args.cor_ref:
            d_ref, _ = probe(args.cor_ref)
            st_ref = analisar_cor(args.cor_ref, d_ref)
            if st_ref:
                ALVO_COR.update(mediana=min(max(st_ref["mediana"], 0.25), 0.55), croma=st_ref["croma"])
        with ThreadPoolExecutor(4) as ex:
            sts = list(ex.map(lambda ix: analisar_cor(ix[1][0], ix[1][1] or 5), vids))
        for (i, x), st in zip(vids, sts):
            if not st:
                continue
            cb = os.path.join(tmp, f"cor{i}.cube")
            info = cube_cor(st, cb, args.forca_cor)
            args.cubes[i] = cb
            if st["mediana"] < 0.22:
                args.ruido.add(i)
            if os.environ.get("STORY_DEBUG"):
                print("cor", os.path.basename(x[0]), {k: round(v, 3) if isinstance(v, float) else v for k, v in st.items()}, info)
    vel = args.vel

    # estilo: preenche só o que não foi pedido explicitamente
    args.pb_inicio = args.colunas = args.freeze = False
    sem_fala = args.aftermovie or not tem_fala
    tabela = ESTILOS if args.aftermovie else ESTILOS_FALA
    estilo = None
    if args.estilo == "auto":
        estilo = escolher_estilo("aftermovie" if args.aftermovie else "fala", list(tabela))
    elif args.estilo in tabela:
        estilo = args.estilo
    for kk, vv in (tabela.get(estilo, {}) if estilo else {}).items():
        if getattr(args, kk, None) in (None, False):
            setattr(args, kk, vv)
    args.cor = args.cor or "natural"
    args.ritmo = args.ritmo or "batida"
    args.legenda_estilo = args.legenda_estilo or "palavra"
    if args.corte is None:
        args.corte = {"batida": 0.6, "meia": 1.2, "fixo": 1.0}[args.ritmo]

    ini = parse_tempo(args.inicio) or 0.0
    pecas = []
    if args.aftermovie:
        args.mudo = args.mudo or bool(args.musica)
        alvo = args.duracao or min(args.max or 15, 15)
        if args.musica:
            if args.musica_inicio in (None, "auto"):
                args.musica_inicio = melhor_trecho(args.musica, alvo + 3)
            args.musica_inicio = float(args.musica_inicio)
            bts, per = batidas(args.musica, args.musica_inicio, alvo + 5)
            if args.ritmo == "fixo":
                passo = max(1, round(args.corte / per))
            else:
                passo = (1 if per >= 0.42 else 2) * (2 if args.ritmo == "meia" else 1)
            cortes = [b for b in bts[::passo] if b <= alvo + 0.01]
            if bts and bts[0] > 0.02:
                args.musica_inicio += bts[0]; cortes = [c - bts[0] for c in cortes]
        else:
            cortes = [i * args.corte for i in range(int(alvo / args.corte) + 1)]
        # durações em quadros inteiros, sem acumular erro
        qs = [round(c * FPS) for c in cortes]
        durs = [(qs[i + 1] - qs[i]) / FPS for i in range(len(qs) - 1)] or [args.corte]
        pos = [(d or 0) * 0.15 for _, d, _, _ in fontes_info]
        usadas, nxt = set(), 0
        tem_video = any(x[1] for x in fontes_info)
        k_ = 0
        while k_ < len(durs):
            d = durs[k_]; k_ += 1
            # na ordem dos arquivos; cada foto entra uma vez só
            for _ in range(len(fontes_info)):
                si = nxt % len(fontes_info); nxt += 1
                if ajuste_clipe(args, fontes_info[si][0]).get("so_colunas"):
                    continue
                if fontes_info[si][1] is not None or si not in usadas or not tem_video:
                    break
            # longo=N: o take fica N cortes seguidos (bom pra câmera lenta), sem sair da batida
            for _ in range(int(ajuste_clipe(args, fontes_info[si][0]).get("longo", 1)) - 1):
                if k_ < len(durs):
                    d += durs[k_]; k_ += 1
            dsrc = fontes_info[si][1]
            if dsrc is None:
                usadas.add(si)
                pecas.append(dict(src=si, a=0.0, d=d, vel=1.0)); continue
            vel_c = ajuste_clipe(args, fontes_info[si][0]).get("vel", vel)
            need = d * vel_c + 0.6  # folga para a rampa (consome mais fonte)
            if pos[si] + need > dsrc * 0.9:
                pos[si] = dsrc * 0.1
            a = min(pos[si], max(0, dsrc - need))
            aj_ = ajuste_clipe(args, fontes_info[si][0])
            if "ini" in aj_ and not any(p_["src"] == si for p_ in pecas):
                a = min(aj_["ini"], max(0, dsrc - d * vel_c))
            pecas.append(dict(src=si, a=a, d=d, vel=vel_c)); pos[si] = a + need + d
        fs = getattr(args, "fim_suave", 0) or 0
        if fs and pecas:
            # final sem susto: o último take fica mais e o quadro escurece devagar
            ult = pecas[-1]; ult["d"] = round((ult["d"] + fs) * FPS) / FPS
            dsrc = fontes_info[ult["src"]][1]
            if dsrc:
                ult["a"] = max(0.0, min(ult["a"], dsrc - ult["d"] * ult["vel"] - 0.05))
        args.max = 0
        if getattr(args, "placa_primeiro", False):
            for p_ in pecas:
                if p_["src"] == 0:
                    p_["placa"] = True
    else:
        for si, (src, d, aud, foto) in enumerate(fontes_info):
            if foto:
                pecas.append(dict(src=si, a=0.0, d=qf(args.foto_dur), vel=1.0)); continue
            a = ini if si == 0 else 0.0
            b = d
            if si == len(fontes_info) - 1:
                if args.fim:
                    b = parse_tempo(args.fim)
                b = b - args.tira_fim
            b = min(b, d)
            trechos = falas(src, a, b) if args.silencio and aud else [(a, b)]
            for t0, t1 in trechos:
                pecas.append(dict(src=si, a=t0, d=qf((t1 - t0) / vel), vel=vel))
        if args.zoom:
            for k, p in enumerate(pecas):
                p["zoom"] = 1.12 if k % 2 else 1.0

    if args.push:
        for p in pecas:
            p["push"] = True
    if args.pb_inicio:
        for p in pecas[: max(2, int(len(pecas) * 0.35))]:
            p["bw"] = True
    if args.colunas and args.aftermovie and len(pecas) > 2:
        # junta as primeiras batidas num bloco de 3 colunas de vídeo (>= 1,2 s)
        d0, n0 = 0.0, 0
        while n0 < len(pecas) - 1 and d0 < 1.2:
            d0 += pecas[n0]["d"]; n0 += 1
        vids = [i for i, x in enumerate(fontes_info) if x[1]]
        cols = []
        for i in range(3):
            si = vids[i % len(vids)]
            dsrc = fontes_info[si][1]
            cols.append((si, min(dsrc * (0.3 + 0.15 * i), max(0, dsrc - d0 - 0.3))))
        pecas = [dict(src=cols[0][0], a=cols[0][1], d=d0, vel=1.0, colunas=cols)] + pecas[n0:]

    if getattr(args, "colunas_de", None):
        cols = []
        for item in args.colunas_de.split(","):
            nome, _, ini_c = item.partition(":")
            for i_, x_ in enumerate(fontes_info):
                if nome and nome in os.path.basename(x_[0]) or nome in os.path.basename(args.clipes[i_]):
                    cols.append((i_, float(ini_c or 0)))
                    break
        if len(cols) >= 2:
            pecas.insert(min(args.colunas_pos, len(pecas)),
                         dict(src=cols[0][0], a=cols[0][1], d=qf(args.colunas_dur), vel=1.0, colunas=cols, passo_col=0.55))

    # abertura strobe: 6 flashes P&B de 0,1 s (no aftermovie ocupam a 1ª batida)
    if args.abertura == "strobe":
        nflash = 6
        if args.aftermovie and pecas:
            nflash = max(3, round(pecas[0]["d"] / 0.1)); pecas.pop(0)
        fl = []
        for i in range(nflash):
            si = (i * 7 + 3) % len(fontes_info)
            dsrc = fontes_info[si][1]
            a = 0.0 if dsrc is None else dsrc * (0.2 + 0.6 * ((i * 0.37) % 1))
            fl.append(dict(src=si, a=a, d=3 / FPS, vel=1.0, bw=True))
        pecas = fl + pecas

    # transições
    modo = args.transicao or ("mix" if (args.aftermovie or len(fontes_info) > 1) else None)
    if modo and modo != "corte":
        rampa_ok = not tem_fala
        seq = SEQS.get(modo, SEQS["mix"]) if rampa_ok else MIX_FALA
        j, t_acum, ult_rampa = 0, 0.0, -99.0
        for k in range(len(pecas) - 1):
            a_, b_ = pecas[k], pecas[k + 1]
            t_acum += a_["d"]
            if a_.get("bw") and b_.get("bw"):
                continue
            if a_.get("colunas") or (tem_fala and a_["src"] == b_["src"]):
                continue  # dentro do strobe ou corte de silêncio: seco
            t = seq[j % len(seq)] if modo in SEQS else modo
            j += 1
            if t == "rampa" and (not rampa_ok or fontes_info[a_["src"]][3] or fontes_info[b_["src"]][3]
                                 or t_acum - ult_rampa < 12.0):   # pesquisa: no máx. 2 rampas a cada 30 s
                t = "whip" if modo == "mix" else "corte"
            if t == "rampa":
                ult_rampa = t_acum
            if t != "corte":
                a_["tout"] = t; b_["tin"] = t

    # congelado com flash (momento de destaque / palestrante)
    t_freeze = None
    if args.freeze and len(pecas) > 3:
        i = max(1, int(len(pecas) * 0.45))
        while i < len(pecas) - 1 and (pecas[i].get("bw") or pecas[i].get("colunas")):
            i += 1
        pecas[i]["freeze"] = True
        pecas[i]["d"] = qf(max(pecas[i]["d"], 1.2))
        pecas[i - 1]["tout"] = pecas[i]["tin"] = "flash"
        pecas[i]["tout"] = pecas[i + 1]["tin"] = "whip"
        t_freeze = sum(p["d"] for p in pecas[:i])
    if estilo:
        print("estilo:", estilo)
    args.tem_fala = tem_fala
    args.sfx_ev = planejar_sfx(args, pecas)

    if args.vol_musica is None:
        args.vol_musica = 0.9 if args.mudo or args.aftermovie else 0.22
    if args.musica and args.musica_inicio in (None, "auto"):
        args.musica_inicio = melhor_trecho(args.musica, sum(p["d"] for p in pecas) + 3)
    args.musica_inicio = float(args.musica_inicio or 0.0)

    if os.environ.get("STORY_DEBUG"):
        t = 0.0
        for k, p in enumerate(pecas):
            print(f"{k:2d} t={t:6.3f} d={p['d']:.3f} src={p['src']} a={p['a']:.2f} in={p.get('tin')} out={p.get('tout')} partes={partes(p)}")
            t += p["d"]
    palavras = []
    try:
        if args.legenda or args.texto or args.capitulo or args.nome or args.textos:
            ass_lines = []
            if args.legenda:
                entradas, f, _, aout, dur = montar(args, pecas, fontes_info, com_video=False)
                wav = os.path.join(tmp, "voz.wav")
                sh(["ffmpeg", "-y", "-v", "error"] + entradas + ["-filter_complex", ";".join(f),
                    "-map", aout, "-ac", "1", "-ar", "16000", wav])
                palavras = transcrever(wav, args.modelo)
                if args.legenda_estilo == "discreta":
                    ass_lines += eventos_discreta(palavras)
                else:
                    ass_lines += eventos_legenda(palavras, not args.sem_caixa_alta)
            if args.capitulo:
                ass_lines += evento_capitulo(args.capitulo)
            if args.nome:
                if args.nome_tempo:
                    n0, n1 = [float(x) for x in args.nome_tempo.split("-")]
                elif t_freeze is not None:
                    n0, n1 = t_freeze + 0.1, t_freeze + 2.2
                else:
                    n0, n1 = 0.6, 3.8
                ass_lines += evento_nome(args.nome, n0, n1)
            if args.texto:
                dur = sum(p["d"] for p in pecas)
                if args.texto_tempo:
                    t0, t1 = [float(x) for x in args.texto_tempo.split("-")]
                else:
                    t0, t1 = 0.0, dur
                ass_lines += evento_titulo(args.texto, t0, t1, args.apoio, meio=(args.texto_pos == "meio"))
            for tx in args.textos:
                tt, _, corpo = tx.partition("@")
                a0, a1 = [float(x) for x in tt.split("-")]
                ass_lines += evento_titulo(corpo, a0, a1, None, meio=(args.texto_pos == "meio"))
            args.ass = os.path.join(tmp, "story.ass")
            with open(args.ass, "w", encoding="utf-8") as fh:
                fh.write(cabecalho_ass() + "\n".join(ass_lines) + "\n")
            if palavras:
                with open(os.path.splitext(args.saida)[0] + ".txt", "w", encoding="utf-8") as fh:
                    fh.write(" ".join(w[2] for w in palavras) + "\n")

        entradas, f, vout, aout, dur = montar(args, pecas, fontes_info, com_video=True,
                                              musica_seg=args.musica_inicio if args.musica else None)
        cortes = pontos_divisao(dur, args.max, palavras)
        preset = "ultrafast" if args.rapido else ("medium" if args.qualidade == "maxima" else "veryfast")
        enc = ["-c:v", "libx264", "-preset", preset, "-crf", "15" if args.qualidade == "maxima" else "19",
               "-tune", "film", "-x264-params", "aq-mode=3",
               "-maxrate", "20M", "-bufsize", "40M", "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p",
               "-fps_mode", "cfr", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{dur:.3f}"]
        if cortes:
            enc += ["-force_key_frames", ",".join(str(c) for c in cortes)]
        alvo = args.saida if not cortes else os.path.join(tmp, "inteiro.mp4")
        sh(["ffmpeg", "-y", "-v", "error", "-filter_complex_threads", "4"] + entradas
           + ["-filter_complex", ";".join(f), "-map", vout, "-map", aout] + enc + [alvo])
        saidas = [args.saida]
        if cortes:
            # corta no quadro-chave forçado mais próximo de cada ponto (cópia direta, sem reencode)
            r = sh(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=pts_time,flags",
                    "-of", "csv=p=0", alvo])
            kfs = [float(l.split(",")[0]) for l in r.stdout.splitlines() if ",K" in l]
            pts = [min(kfs, key=lambda k: abs(k - c)) for c in cortes]
            limites = [0.0] + pts + [None]
            base, ext = os.path.splitext(args.saida)
            saidas = []
            for i in range(len(limites) - 1):
                out = f"{base}-parte{i + 1}{ext}"
                cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{limites[i]:.4f}", "-i", alvo]
                if limites[i + 1] is not None:
                    cmd += ["-t", f"{limites[i + 1] - limites[i]:.4f}"]
                sh(cmd + ["-c", "copy", "-map", "0", "-movflags", "+faststart", "-avoid_negative_ts", "make_zero", out])
                saidas.append(out)
        trans = [p.get("tout") for p in pecas if p.get("tout")]
        if trans:
            print("transições:", " ".join(trans))
        for s_ in saidas:
            d_, _ = probe(s_)
            print(f"OK {s_}  {d_:.1f}s  {os.path.getsize(s_) / 1e6:.1f} MB")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
