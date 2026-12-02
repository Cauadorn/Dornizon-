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
LUZ = os.path.join(SKILL, "assets", "luz.png")           # vazamento de luz nas cores da ID
VIN_DUR, VIN_SOBRE = 78 / 30, 0.55                       # duração da vinheta / quanto ela entra por cima do vídeo
FOTO_EXT = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp"}

W, H, FPS = 1080, 1920, 30
# Cores da ID (formato ASS = &HAABBGGRR)
BRANCO = "&H00FFFFFF"
BRILHO = "&H0090D00F"   # #0FD090
AMARELO = "&H0000DDFF"  # #FFDD00
SOMBRA = "&H8C080A04"   # noite #040A08 com transparência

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
Style: Apoio,Ubuntu Medium,40,{BRANCO},{BRANCO},{SOMBRA},{SOMBRA},0,0,0,0,100,100,0,0,1,0,2,8,90,90,300,1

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


def evento_titulo(texto, ini, fim, apoio=None):
    """'Cada líder é uma *luz*' -> Ubuntu Light com o trecho *entre asteriscos* em Ubuntu Bold verde."""
    t = ass_esc(texto)
    t = re.sub(r"\*(.+?)\*", lambda m: f"{{\\fnUbuntu\\b1\\c{BRILHO}}}{m.group(1)}{{\\fnUbuntu Light\\b0\\c{BRANCO}}}", t)
    t = t.replace("|", "\\N")
    anim = "{\\fad(250,200)\\move(540,370,540,330,0,300)}"
    out = [f"Dialogue: 2,{ass_tempo(ini)},{ass_tempo(fim)},Titulo,,0,0,0,,{anim}{t}"]
    if apoio:
        a = ass_esc(apoio).upper()
        out.append(f"Dialogue: 2,{ass_tempo(ini + 0.15)},{ass_tempo(fim)},Apoio,,0,0,0,,"
                   f"{{\\fad(250,200)\\pos(540,{330 + 90 * (texto.count('|') + 1) + 30})\\fsp6\\c{AMARELO}}}{a}")
    return out


# ---------------------------------------------------------------- montagem
def cor_filtro(args):
    if args.lut:
        return f",lut3d=file='{args.lut}':interp=tetrahedral"
    if args.cor == "nenhuma":
        return ""
    # leve: contraste/saturação discretos, sombra puxando de leve pro verde-noite, sem exagero
    return ",eq=contrast=1.05:saturation=1.07:gamma=0.98,colorbalance=rs=-0.02:gs=0.015:bs=0.005:rh=0.02:bh=-0.015"



FX = ("whip", "zoom", "flash")
MIX = ["rampa", "corte", "whip", "corte", "zoom", "rampa", "corte", "flash", "corte", "whip"]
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
        return f",scale=1350:2400,crop={W}:{H}:x='135+135*pow(t/{HF:.4f},2)':y=240,avgblur=sizeX=48:sizeY=1"
    if fx == "whip_in":
        return f",scale=1350:2400,crop={W}:{H}:x='135*pow(min(t/{HF:.4f},1),0.7)':y=240,avgblur=sizeX=40:sizeY=1"
    if fx == "zoom_out":
        return (f",zoompan=z='1+0.5*pow(on/{n},2)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
                ",gblur=sigma=4")
    if fx == "zoom_in":
        return (f",zoompan=z='1.5-0.5*pow(on/{n},0.5)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
                ",gblur=sigma=3")
    if fx == "flash_out":
        return f",fade=t=out:st={HF * 0.55:.4f}:d={HF * 0.45:.4f}:color=0xEAFBF3"
    if fx == "flash_in":
        return f",fade=t=in:st=0:d={HF * 0.6:.4f}:color=0xEAFBF3"
    return ""


def montar(args, pecas, fontes_info, com_video=True, musica_seg=None):
    """pecas: dict(src, a, d, vel, zoom, tin, tout, bw). Devolve (entradas, filtro, vout, aout, duração)."""
    entradas, f, vlab, alab = [], [], [], []
    for src, _dur, _aud, foto in fontes_info:
        entradas += (["-loop", "1", "-framerate", str(FPS), "-i", src] if foto else ["-i", src])
    extra = len(fontes_info)
    dur_total = 0.0
    kb = 0  # contador de fotos para alternar o Ken Burns
    for k, p in enumerate(pecas):
        si = p["src"]
        _, _, has_audio, foto = fontes_info[si]
        d = p["d"]
        if com_video:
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
                         f"scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,"
                         f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}")
                else:
                    sp = p["vel"] * mult
                    s0 = p["a"] + cons
                    s1 = s0 + out * sp
                    cons += out * sp
                    c = f"[{si}:v]trim=start={s0:.4f}:end={s1:.4f},setpts=(PTS-STARTPTS)/{sp:.4f}"
                    if mult > 2:
                        c += f",tmix=frames={int(min(6, mult))}"
                    c += f",scale={W}:{H}:force_original_aspect_ratio=increase:flags=bicubic,crop={W}:{H}"
                    z = p.get("zoom", 1.0)
                    if z != 1.0:
                        c += f",crop={int(W / z) // 2 * 2}:{int(H / z) // 2 * 2},scale={W}:{H}:flags=lanczos"
                c += (f",fps={FPS},tpad=stop_mode=clone:stop_duration=1,trim=end_frame={nfr},setpts=PTS-STARTPTS"
                      f",settb=1/{FPS},setsar=1" + fx_chain(fx, max(1, nfr - 1)))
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
            f.append(f"[{si}:a]atrim={p['a']:.4f}:{p['a'] + d * p['vel']:.4f},asetpts=PTS-STARTPTS"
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
        fo = max(0, tot - 0.9)
        f.append(f"[{mi}:a]atrim=0:{tot:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                 f"volume={args.vol_musica},afade=t=out:st={fo:.3f}:d=0.9[mus]")
        if args.mudo:
            f.append("[acp]anullsink"); f.append("[mus]anull[amix]")
        else:
            f.append("[acp]asplit=2[voz][sc]")
            f.append("[mus][sc]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[musd]")
            f.append("[voz][musd]amix=inputs=2:duration=first:normalize=0[amix]")
    else:
        f.append("[acp]anull[amix]")
    f.append("[amix]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")

    if not com_video:
        return entradas, f, None, "[aout]", dur_total

    v = "[vc]"
    f.append(f"{v}null{cor_filtro(args)}[vg]"); v = "[vg]"
    if args.ass:
        esc = args.ass.replace(":", "\\:").replace("'", "\\'")
        f.append(f"{v}ass='{esc}':fontsdir='{FONTES}'[vs]"); v = "[vs]"
    if args.assinatura != "nenhuma":
        png = SELO if args.assinatura == "selo" else LOGO
        lw = 210 if args.assinatura == "selo" else 150
        li = extra; extra += 1
        entradas += ["-loop", "1", "-framerate", str(FPS), "-i", png]
        f.append(f"[{li}:v]scale={lw}:-1,format=rgba,colorchannelmixer=aa=0.92[lg]")
        f.append(f"{v}[lg]overlay=(W-w)/2:H-h-{args.assinatura_y}:shortest=1[vl]"); v = "[vl]"
    if vin:
        vi = extra; extra += 1
        entradas += ["-i", VINHETA]
        off = dur_total - VIN_SOBRE
        f.append(f"{v}tpad=stop_mode=clone:stop_duration={VIN_DUR:.3f}[vp]")
        f.append(f"[{vi}:v]format=rgba,setpts=PTS-STARTPTS+{off:.4f}/TB[vn]")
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


def pontos_divisao(dur, maxd, palavras):
    if not maxd or dur <= maxd + 0.5:
        return []
    cortes, ini = [], 0.0
    while dur - ini > maxd + 0.5:
        alvo = ini + maxd
        gaps = [(palavras[i][1] + palavras[i + 1][0]) / 2 for i in range(len(palavras) - 1)
                if ini + maxd * 0.5 < (palavras[i][1] + palavras[i + 1][0]) / 2 <= alvo]
        c = max(gaps) if gaps else alvo
        cortes.append(round(c, 3)); ini = c
    return cortes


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
    ap.add_argument("--musica")
    ap.add_argument("--musica-inicio", default=None, help="segundos ou 'auto' (trecho mais forte)")
    ap.add_argument("--vol-musica", type=float, default=None)
    ap.add_argument("--mudo", action="store_true", help="tira o áudio original")
    ap.add_argument("--transicao", default=None,
                    help="mix (variado, padrão com 2+ arquivos) | rampa | whip | zoom | flash | corte")
    ap.add_argument("--aftermovie", action="store_true", help="cortes rápidos no ritmo (na batida se tiver música)")
    ap.add_argument("--corte", type=float, default=0.7, help="duração de cada corte no aftermovie sem música")
    ap.add_argument("--foto-dur", type=float, default=2.0, help="tempo de cada foto fora do aftermovie")
    ap.add_argument("--abertura", choices=["strobe"], help="abre com flashes P&B rápidos (0,1 s cada)")
    ap.add_argument("--assinatura", choices=["selo", "logo", "nenhuma"], default="selo")
    ap.add_argument("--assinatura-y", type=int, default=300, help="distância da assinatura até a base")
    ap.add_argument("--vinheta", "--cartela", dest="vinheta", action="store_true",
                    help="fecha com a vinheta animada do evento (colunas de luz + selo)")
    ap.add_argument("--cor", choices=["leve", "nenhuma"], default="leve")
    ap.add_argument("--lut", help="arquivo .cube (substitui a cor leve)")
    ap.add_argument("--max", type=float, default=15, help="divide em partes de até S segundos (0 = não divide)")
    ap.add_argument("--duracao", type=float, help="duração alvo do aftermovie")
    ap.add_argument("--modelo", default="small", help="modelo do whisper (tiny/base/small)")
    ap.add_argument("--rapido", action="store_true", help="prévia: encode ultrafast")
    args = ap.parse_args()
    args.ass = None

    tmp = tempfile.mkdtemp(prefix="story-")
    fontes_info = []
    for c in args.clipes:
        if os.path.splitext(c)[1].lower() in FOTO_EXT:
            fontes_info.append((preparar_foto(c, tmp), None, False, True))
        else:
            d, a = probe(c)
            fontes_info.append((c, d, a, False))
    tem_fala = any(x[2] for x in fontes_info) and not args.mudo and not args.aftermovie
    vel = args.vel

    ini = parse_tempo(args.inicio) or 0.0
    pecas = []
    if args.aftermovie:
        args.mudo = args.mudo or bool(args.musica)
        alvo = args.duracao or min(args.max or 15, 15)
        if args.vinheta:
            alvo -= VIN_DUR - VIN_SOBRE
        if args.musica:
            if args.musica_inicio in (None, "auto"):
                args.musica_inicio = melhor_trecho(args.musica, alvo + 3)
            args.musica_inicio = float(args.musica_inicio)
            bts, per = batidas(args.musica, args.musica_inicio, alvo + 5)
            passo = 1 if per >= 0.42 else 2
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
        for k, d in enumerate(durs):
            # na ordem dos arquivos; cada foto entra uma vez só
            for _ in range(len(fontes_info)):
                si = nxt % len(fontes_info); nxt += 1
                if fontes_info[si][1] is not None or si not in usadas or not tem_video:
                    break
            dsrc = fontes_info[si][1]
            if dsrc is None:
                usadas.add(si)
                pecas.append(dict(src=si, a=0.0, d=d, vel=1.0)); continue
            need = d * vel + 0.6  # folga para a rampa (consome mais fonte)
            if pos[si] + need > dsrc * 0.9:
                pos[si] = dsrc * 0.1
            a = min(pos[si], max(0, dsrc - need))
            pecas.append(dict(src=si, a=a, d=d, vel=vel)); pos[si] = a + need + d
        args.max = 0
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
        seq = MIX if rampa_ok else MIX_FALA
        j = 0
        for k in range(len(pecas) - 1):
            a_, b_ = pecas[k], pecas[k + 1]
            if a_.get("bw") or (tem_fala and a_["src"] == b_["src"]):
                continue  # dentro do strobe ou corte de silêncio: seco
            t = seq[j % len(seq)] if modo == "mix" else modo
            j += 1
            if t == "rampa" and (not rampa_ok or fontes_info[a_["src"]][3] or fontes_info[b_["src"]][3]):
                t = "whip"
            if t != "corte":
                a_["tout"] = t; b_["tin"] = t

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
        if args.legenda or args.texto:
            ass_lines = []
            if args.legenda:
                entradas, f, _, aout, dur = montar(args, pecas, fontes_info, com_video=False)
                wav = os.path.join(tmp, "voz.wav")
                sh(["ffmpeg", "-y", "-v", "error"] + entradas + ["-filter_complex", ";".join(f),
                    "-map", aout, "-ac", "1", "-ar", "16000", wav])
                palavras = transcrever(wav, args.modelo)
                ass_lines += eventos_legenda(palavras, not args.sem_caixa_alta)
            if args.texto:
                dur = sum(p["d"] for p in pecas)
                if args.texto_tempo:
                    t0, t1 = [float(x) for x in args.texto_tempo.split("-")]
                else:
                    t0, t1 = 0.0, dur
                ass_lines += evento_titulo(args.texto, t0, t1, args.apoio)
            args.ass = os.path.join(tmp, "story.ass")
            with open(args.ass, "w", encoding="utf-8") as fh:
                fh.write(cabecalho_ass() + "\n".join(ass_lines) + "\n")
            if palavras:
                with open(os.path.splitext(args.saida)[0] + ".txt", "w", encoding="utf-8") as fh:
                    fh.write(" ".join(w[2] for w in palavras) + "\n")

        entradas, f, vout, aout, dur = montar(args, pecas, fontes_info, com_video=True,
                                              musica_seg=args.musica_inicio if args.musica else None)
        cortes = pontos_divisao(dur, args.max, palavras) if not args.vinheta else []
        enc = ["-c:v", "libx264", "-preset", "ultrafast" if args.rapido else "veryfast", "-crf", "19",
               "-maxrate", "14M", "-bufsize", "28M", "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p",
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
