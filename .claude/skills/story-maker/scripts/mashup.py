#!/usr/bin/env python3
"""Mashup: emenda o melhor trecho de várias músicas (MPB + reggae + eletrônica...) numa trilha só,
cortando na batida, nivelando o volume e com uma virada entre elas (scratch, fita, riser ou seco).

  mashup.py musica1.mp3 musica2.mp3 musica3.mp3 -o trilha.m4a --dur 15 --virada scratch
  (depois: story.py ... --musica trilha.m4a --musica-inicio 0)
"""
import argparse, json, os, subprocess, sys, tempfile, shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import story  # noqa: E402  (batidas, melhor_trecho)

VIRADAS = {
    "scratch": ["vinil-dj-swipe.mp3", "vinil-vinil-parando.mp3"],
    "fita": ["fita-fita-rebobinando-rapido.mp3", "fita-fita-switch.mp3"],
    "riser": ["riser-riser-trailer.mp3"],
    "seco": [],
}


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("musicas", nargs="+")
    ap.add_argument("-o", "--saida", required=True)
    ap.add_argument("--dur", type=float, default=15.0, help="duração total")
    ap.add_argument("--virada", choices=list(VIRADAS), default="scratch")
    ap.add_argument("--inicios", help="início de cada música em s, separados por vírgula (padrão: trecho mais forte)")
    a = ap.parse_args()

    n = len(a.musicas)
    fade = 0.25
    parte = a.dur / n + fade
    inis = [float(x) for x in a.inicios.split(",")] if a.inicios else [None] * n
    pontos = json.load(open(os.path.join(story.SFX, "pontos.json")))
    tmp = tempfile.mkdtemp(prefix="mashup-")
    try:
        segs = []
        for i, m in enumerate(a.musicas):
            ini = inis[i] if inis[i] is not None else story.melhor_trecho(m, parte)
            bts, per = story.batidas(m, ini, parte + 2)
            if bts:                                   # começa e termina em batida
                ini += bts[0]
                nb = max(1, round((parte) / per))
                dur = nb * per
            else:
                dur = parte
            out = os.path.join(tmp, f"s{i}.wav")
            sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-t", f"{dur:.3f}", "-i", m,
                "-af", "aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=9,"
                       "aresample=48000", out])
            segs.append((out, dur))
            print(f"{os.path.basename(m)}: {ini:.1f}s → {dur:.1f}s ({60 / per if bts else 0:.0f} bpm)")

        # emenda com crossfade curto
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
        for s, _ in segs:
            cmd += ["-i", s]
        f, cur, t = [], "[0:a]", segs[0][1]
        juntas = []
        for i in range(1, n):
            f.append(f"{cur}[{i}:a]acrossfade=d={fade}:c1=tri:c2=tri[x{i}]")
            cur = f"[x{i}]"
            juntas.append(t - fade / 2)
            t += segs[i][1] - fade
        # viradas por cima de cada emenda
        vir = VIRADAS[a.virada]
        k = n
        for j, tj in enumerate(juntas):
            if not vir:
                break
            arq = vir[j % len(vir)]
            cmd += ["-i", os.path.join(story.SFX, arq)]
            st = max(0.0, tj - pontos.get(arq, 0.0))
            f.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.7,"
                     f"atrim=0:2.5,adelay={int(st * 1000)}:all=1[v{j}]")
            k += 1
        if juntas and vir:
            f.append(cur + "".join(f"[v{j}]" for j in range(len(juntas)))
                     + f"amix=inputs={len(juntas) + 1}:duration=first:normalize=0[mx]")
            cur = "[mx]"
        f.append(f"{cur}afade=t=out:st={max(0, t - 0.8):.3f}:d=0.8,loudnorm=I=-14:TP=-1.5[out]")
        cmd += ["-filter_complex", ";".join(f), "-map", "[out]", "-c:a", "aac", "-b:a", "256k", a.saida]
        sh(cmd)
        print(f"OK {a.saida}  {t:.1f}s  emendas em {', '.join(f'{x:.1f}s' for x in juntas)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
