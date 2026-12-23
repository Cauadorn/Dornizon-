// node render.mjs                      -> entrega/reel-9posts-ems.mp4 (fundo: foto da Emi)
// node render.mjs --clipe emi.mov      -> mesmo reel por cima do clipe filmado (vertical, 18 s)
// node render.mjs --stills 1,5,12      -> stills/*.png   |   node render.mjs --artes -> entrega/posts/*.png
import { createRequire } from 'node:module';
import { spawn } from 'node:child_process';
import path from 'node:path'; import fs from 'node:fs'; import os from 'node:os';
import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
const dir = path.dirname(fileURLToPath(import.meta.url)), args = process.argv.slice(2);
const opt = k => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null; };
const clipe = opt('--clipe'), FPS = 30, audio = path.join(dir, 'trilha.wav');
const out = opt('--out') || path.join(dir, 'entrega', clipe ? 'reel-9posts-ems-clipe.mp4' : 'reel-9posts-ems.mp4');
const br = await chromium.launch();
const abrir = async () => { const p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('console', m => m.type() === 'error' && console.log(m.text())); p.on('pageerror', e => console.log(String(e)));
  await p.goto('file://' + path.join(dir, 'index.html') + (clipe ? '?vazado' : '')); await p.waitForFunction(() => window.READY); return p; };
if (args.includes('--stills')) {
  const p = await abrir(); fs.mkdirSync(path.join(dir, 'stills'), { recursive: true });
  for (const s of opt('--stills').split(',')) { await p.evaluate(t => render(t), +s); await p.screenshot({ path: path.join(dir, 'stills', `t-${(+s).toFixed(2).padStart(5, '0')}.png`) }); }
} else if (args.includes('--artes')) {
  const p = await abrir(); fs.mkdirSync(path.join(dir, 'entrega/posts'), { recursive: true });
  for (let k = 0; k < 9; k++) { await p.evaluate(k => { const d = mk(k); d.id = 'solo'; d.style.zIndex = 9; d.style.left = d.style.top = 0; document.getElementById('solo')?.remove(); document.getElementById('stage').append(d); mover(d, 9, k); return Promise.all([...d.querySelectorAll('img')].map(i => i.decode())); }, k);
    await p.screenshot({ path: path.join(dir, `entrega/posts/post-${k + 1}.png`), clip: { x: 0, y: 0, width: 1080, height: 1350 } }); }
} else {
  const N = Math.round(18 * FPS), W = Math.min(4, os.cpus().length), per = Math.ceil(N / W), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'reel-')), ext = clipe ? 'png' : 'jpg';
  await Promise.all([...Array(W)].map(async (_, w) => { const p = await abrir(); for (let f = w * per; f < Math.min(N, (w + 1) * per); f++) { await p.evaluate(t => render(t), f / FPS);
    await p.screenshot({ path: path.join(tmp, String(f).padStart(4, '0') + '.' + ext), ...(clipe ? { omitBackground: true } : { type: 'jpeg', quality: 94 }) }); } }));
  const seq = ['-framerate', FPS, '-i', path.join(tmp, '%04d.' + ext)], cod = ['-t', '18', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out];
  const ff = clipe ? ['-stream_loop', '-1', '-i', clipe, ...seq, '-i', audio, '-filter_complex', `[0:v]fps=${FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920[b];[b][1:v]overlay[v]`, '-map', '[v]', '-map', '2:a', ...cod] : [...seq, '-i', audio, ...cod];
  await new Promise((ok, no) => spawn('ffmpeg', ['-y', '-loglevel', 'error', ...ff.map(String)], { stdio: 'inherit' }).on('exit', c => c ? no(Error('ffmpeg ' + c)) : ok()));
  fs.rmSync(tmp, { recursive: true }); console.log('ok', out);
}
await br.close();
