# Menangis ketika solat — VERSI SUARA AI (selamat untuk iklan): animasi cerita + suara AI + raw buku. Tiada unsur tokoh awam.
# Usage: python3 build_ai.py <dir klip buku> [preview]
import json, subprocess, sys, os, html
BK = sys.argv[1]; PREV = len(sys.argv) > 2
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/build_ai'; os.makedirs(f'{B}/ov', exist_ok=True)
book = lambda n: sorted(os.path.join(BK, f) for f in os.listdir(BK) if f.endswith(f'IMG_{n}.mp4'))[0]
def run(*a, **k): subprocess.run(a, check=True, **k)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
SUBTXT = ['Tengah solat, tiba-tiba sebak teringat dosa... air mata pun mengalir. Batal ke solat kita?',
  'Jawapannya, tengok jenis menangis. Menangis yang sedikit, tak batal.',
  'Air mata mengalir perlahan, tapi bacaan Al-Fatihah tetap jelas, tanpa esakan yang berbunyi. Menangis macam ni, dimaafkan.',
  'Tapi kalau menangis teresak-esak, sampai terkeluar bunyi 2 huruf, solat boleh batal.',
  'Semua ni ada dalam buku Buat Ni Batal Solat Anda.', '84 perkara yang membatalkan solat, disusun satu per satu.',
  'Termasuk perkara no. 17: bunyi yang membatalkan solat, macam ketawa dan berdehem.',
  'Sekarang RM29.90 je. Bayar bila sampai. Tekan beg kuning sekarang!']
STORY_START = [0, 6.3, 10.9, 18.6]; STORY_D = 24.4
BOOKSEG = [(4, (7851, 0.3), 'BUAT NI BATAL SOLAT ANDA'), (5, (7848, 0.0), 'ISI KANDUNGAN'), (6, (7854, 0.5), 'PERKARA NO. 17'), (7, (7851, 1.0), 'CTA')]
vo = lambda i: f'{H}/vo_ai/l{i}.mp3'
subs = []
def addsubs(i, t0, cta=False):
    w = SUBTXT[i].split(); d = dur(vo(i)); n = 3 if cta else max(1, round(len(w) / 4)); k = -(-len(w) // n)
    for j in range(n): subs.append((t0 + .15 + d * j / n, t0 + .15 + d * (j + 1) / n, ' '.join(w[j * k:(j + 1) * k]), cta))
for i, st in enumerate(STORY_START): addsubs(i, st)
t = STORY_D; segs_meta = []
for i, vis, lab in BOOKSEG:
    d = dur(vo(i)) + .7; addsubs(i, t, lab == 'CTA'); segs_meta.append((i, vis, lab, t, d)); t += d
TOTAL = t
# story video + audio
if not (PREV and os.path.exists(f'{B}/story.mp4')):
    run('node', f'{H}/render.js', env={**os.environ, 'STORY': 'story_ai.html', 'OUT': 'build_ai/story.mp4'})
ins = []; fc = ''
for i, st in enumerate(STORY_START): ins += ['-i', vo(i)]; fc += f'[{i}]adelay={int((st + .15) * 1000)}:all=1[a{i}];'
fc += ''.join(f'[a{i}]' for i in range(4)) + f'amix=inputs=4:normalize=0,apad,atrim=0:{STORY_D}[au]'
enc = ['-r', '30', '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '192k']
segs = [f'{B}/s0.mp4']
run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/story.mp4', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[au]', '-t', str(STORY_D), *enc, segs[0])
for i, vis, lab, t0, d in segs_meta:
    o = f'{B}/b{i}.mp4'; segs.append(o)
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(vis[1]), '-t', str(d), '-i', book(vis[0]), '-i', vo(i), '-filter_complex',
        f'[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=3[v];[1:a]adelay=150:all=1,apad,atrim=0:{d}[au]',
        '-map', '[v]', '-map', '[au]', '-t', str(d), *enc, o)
open(f'{B}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/list.txt', '-c', 'copy', f'{B}/raw.mp4')
css = '''@font-face{font-family:Anton;src:url(../../../node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2)}
@font-face{font-family:Poppins;font-weight:600;src:url(../../../node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff2)}
@font-face{font-family:Poppins;font-weight:800;src:url(../../../node_modules/@fontsource/poppins/files/poppins-latin-800-normal.woff2)}
html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Poppins}
.c{position:absolute;left:0;right:0;text-align:center}
.sub{display:inline-block;max-width:960px;font-weight:800;font-size:62px;line-height:1.15;color:#fff;padding:10px 26px;border-radius:18px;background:rgba(0,0,0,.72);text-shadow:0 3px 0 #000}
.tag{display:inline-block;font-family:Anton;font-size:58px;letter-spacing:1px;color:#111;background:#FFC21A;padding:12px 36px;border-radius:14px;border:4px solid #111;box-shadow:0 8px 0 #111}'''
ov = {'cta': '''<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.25) 40%,rgba(0,0,0,.85) 62%,rgba(0,0,0,.92) 100%)"></div>
<div class=c style="top:1060px;font-size:52px;font-weight:600;color:#fff">Harga biasa <s style="color:#ff8a7a">RM49.90</s></div>
<div class=c style="top:1120px;font-family:Anton;font-size:230px;color:#FFC21A;text-shadow:0 8px 0 #000">RM29.90</div>
<div class=c style="top:1420px;font-size:38px;font-weight:600;color:#fff">COD · Bayar bila sampai · Ebook doa PERCUMA</div>
<div class=c style="top:1530px"><span class=tag style="font-size:78px;padding:16px 50px">TEKAN BEG KUNING</span></div>
<div class=c style="top:1720px;font-size:38px;font-weight:600;color:#fff">Tawaran 99 naskhah pertama sahaja</div>'''}
tagk = lambda lab: 'tag_' + ''.join(ch for ch in lab if ch.isalnum())
items = []
for i, vis, lab, t0, d in segs_meta:
    if lab == 'CTA': items.append(('cta', t0 + .2, t0 + d))
    else: ov[tagk(lab)] = f'<div class=c style="top:110px"><span class=tag>{lab}</span></div>'; items.append((tagk(lab), t0, t0 + d))
for i, (s, e, txt, cta) in enumerate(subs):
    ov[f'sub{i:03d}'] = f'<div class=c style="top:{250 if cta else 1470}px"><span class=sub>{html.escape(txt)}</span></div>'; items.append((f'sub{i:03d}', s, e))
open(f'{B}/blank.html', 'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><body></body>')
open(f'{B}/ov.js', 'w').write(f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
const O={json.dumps(ov)};await p.goto('file://{B}/blank.html');for(const k in O){{await p.evaluate(h=>{{document.body.innerHTML=h}},O[k]);await p.evaluate(()=>document.fonts.ready.then(()=>0));await p.waitForTimeout(30);
await p.screenshot({{path:'{B}/ov/'+k+'.png',omitBackground:true}});}}await b.close();}})();''')
run('node', f'{B}/ov.js')
inp = []; fc = ''; prev = '0:v'
for j, (k, s, e) in enumerate(items):
    inp += ['-i', f'{B}/ov/{k}.png']; fc += f"[{prev}][{j + 1}:v]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[v{j}];"; prev = f'v{j}'
fc += '[0:a]loudnorm=I=-14:TP=-1.5[au]'
run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/raw.mp4', *inp, '-filter_complex', fc, '-map', f'[{prev}]', '-map', '[au]',
    '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{H}/final_ai.mp4')
print(f'OK {TOTAL:.1f}s')
