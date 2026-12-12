# Versi suara ustaz sahaja (tiada suara AI): audio ceramah sepanjang video, visual bertukar ke klip buku.
# Usage: python3 build.py <ceramah.mp4> <stt.json> <dir klip buku> [preview]
import json, subprocess, sys, os, html
CER, STT, BK = sys.argv[1], sys.argv[2], sys.argv[3]
PREV = len(sys.argv) > 4
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/build'; os.makedirs(f'{B}/ov', exist_ok=True)
book = lambda n: [os.path.join(BK, f) for f in os.listdir(BK) if f.endswith(f'IMG_{n}.mp4')][0]
# (audio ceramah mula, tamat, visual: 'cer' atau (klip buku, mula), label/jenis)
SEG = [
  (1.55, 3.85, 'cer', None),
  (16.0, 26.45, 'cer', None),
  (35.8, 47.85, 'cer', None),
  (93.15, 98.15, (7851, 0.3), 'BUAT NI BATAL SOLAT ANDA'),
  (98.15, 105.75, (7848, 0.0), 'ISI KANDUNGAN'),
  (117.5, 120.8, (7850, 0.5), 'PERKARA NO. 20'),
  (152.2, 153.62, (7850, 3.8), 'PERKARA NO. 20'),
  (220.7, 225.5, (7852, 0.0), 'ISI BUKU'),
  (227.1, 233.6, (7851, 1.0), 'CTA')]
def run(*a): subprocess.run(a, check=True)
words = [w for w in json.load(open(STT))['words'] if w['type'] == 'word']
subs = []; t = 0.0; SPAN = []
for a, b, vis, lab in SEG:
    ws = [w for w in words if a <= w['start'] < b]; ch = []
    for i, w in enumerate(ws):
        ch.append(w); last = i == len(ws) - 1
        if len(ch) >= 4 or last or w['text'].rstrip('"')[-1] in '.?,':
            s = ch[0]['start'] - a + t; e = (ws[i + 1]['start'] if not last else b) - a + t
            subs.append((s, e, ' '.join(x['text'] for x in ch).replace('"', ''), lab == 'CTA')); ch = []
    SPAN.append((t, t + b - a)); t += b - a
TOTAL = t
# ---- overlays (transparent PNG via Playwright)
css = '''@font-face{font-family:Anton;src:url(../../../node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2)}
@font-face{font-family:Poppins;font-weight:600;src:url(../../../node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff2)}
@font-face{font-family:Poppins;font-weight:800;src:url(../../../node_modules/@fontsource/poppins/files/poppins-latin-800-normal.woff2)}
html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Poppins}
.c{position:absolute;left:0;right:0;text-align:center}
.sub{display:inline-block;max-width:960px;font-weight:800;font-size:62px;line-height:1.15;color:#fff;padding:10px 26px;border-radius:18px;background:rgba(0,0,0,.55);
 text-shadow:0 3px 0 #000,0 0 12px rgba(0,0,0,.8)}
.tag{display:inline-block;font-family:Anton;font-size:58px;letter-spacing:1px;color:#111;background:#FFC21A;padding:12px 36px;border-radius:14px;border:4px solid #111;box-shadow:0 8px 0 #111}'''
ov = {}
ov['hook'] = '''<div class=c style="top:40px"><div style="font-family:Anton;font-size:96px;line-height:1.02;color:#fff;text-shadow:0 6px 0 #000,0 0 20px #000">BACA FATIHAH<br>DALAM HATI</div>
<div style="display:inline-block;margin-top:14px;font-family:Anton;font-size:84px;color:#111;background:#FFC21A;padding:4px 36px;border-radius:16px;border:5px solid #111;transform:rotate(-2deg)">BATAL SOLAT?</div></div>
<div class=c style="top:1850px;font-size:30px;font-weight:600;color:rgba(255,255,255,.8)">Kredit ceramah: Ustaz Azhar Idrus</div>'''
for lab in sorted({x[3] for x in SEG if x[3] and x[3] != 'CTA'}):
    ov['tag_' + lab.replace(' ', '_').replace('.', '')] = f'<div class=c style="top:110px"><span class=tag>{lab}</span></div>'
ov['cta'] = '''<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.25) 40%,rgba(0,0,0,.85) 62%,rgba(0,0,0,.92) 100%)"></div>
<div class=c style="top:1060px;font-size:52px;font-weight:600;color:#fff">Harga biasa <s style="color:#ff8a7a">RM49.90</s></div>
<div class=c style="top:1120px;font-family:Anton;font-size:230px;color:#FFC21A;text-shadow:0 8px 0 #000">RM29.90</div>
<div class=c style="top:1420px;font-size:38px;font-weight:600;color:#fff">COD · Bayar bila sampai · Ebook doa PERCUMA</div>
<div class=c style="top:1530px"><span class=tag style="font-size:78px;padding:16px 50px">TEKAN BEG KUNING</span></div>
<div class=c style="top:1720px;font-size:38px;font-weight:600;color:#fff">Tawaran 99 naskhah pertama sahaja</div>'''
for i, (s, e, txt, cta) in enumerate(subs):
    top = 250 if cta else 1430
    ov[f'sub{i:03d}'] = f'<div class=c style="top:{top}px"><span class=sub>{html.escape(txt)}</span></div>'
js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
const O={json.dumps(ov)};for(const k in O){{await p.setContent('<style>{css.replace(chr(10),' ').replace("'",chr(92)+"'")}</style>'+O[k]);await p.goto('about:blank');
await p.goto('file://{B}/blank.html');await p.evaluate(h=>document.body.innerHTML=h,O[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(30);
await p.screenshot({{path:'{B}/ov/'+k+'.png',omitBackground:true}});}}await b.close();}})();'''
open(f'{B}/blank.html', 'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><body></body>')
open(f'{B}/ov.js', 'w').write(js); run('node', f'{B}/ov.js')
# ---- segments
segs = []
enc = ['-r', '30', '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '192k']
for i, (a, b, vis, lab) in enumerate(SEG):
    o = f'{B}/s{i}.mp4'; segs.append(o); d = b - a
    af = f'[0:a]afade=t=in:d=0.04,afade=t=out:st={d - .06}:d=0.06[au]'
    if vis == 'cer':
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(d), '-i', CER, '-filter_complex',
            '[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];'
            '[b]crop=880:1080:560:0,scale=1080:1325[fg];[bg][fg]overlay=0:330,setsar=1[v];' + af, '-map', '[v]', '-map', '[au]', *enc, o)
    else:
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(d), '-i', CER, '-ss', str(vis[1]), '-t', str(d), '-i', book(vis[0]), '-filter_complex',
            '[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=3[v];' + af,
            '-map', '[v]', '-map', '[au]', '-t', str(d), *enc, o)
open(f'{B}/list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/list.txt', '-c', 'copy', f'{B}/raw.mp4')
# ---- overlays + loudness
items = [('hook', 0, max(e for (s, e), x in zip(SPAN, SEG) if x[2] == 'cer'))]
for (s, e), (a, b, vis, lab) in zip(SPAN, SEG):
    if lab == 'CTA': items.append(('cta', s + .2, e))
    elif lab: items.append(('tag_' + lab.replace(' ', '_').replace('.', ''), s, e))
items += [(f'sub{i:03d}', s, e) for i, (s, e, *_ ) in enumerate(subs)]
inp = []; fc = ''; prev = '0:v'
for j, (k, s, e) in enumerate(items):
    inp += ['-i', f'{B}/ov/{k}.png']; fc += f'[{prev}][{j + 1}:v]overlay=0:0:enable=\'between(t,{s:.2f},{e:.2f})\'[v{j}];'; prev = f'v{j}'
fc += '[0:a]loudnorm=I=-14:TP=-1.5[au]'
run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/raw.mp4', *inp, '-filter_complex', fc, '-map', f'[{prev}]', '-map', '[au]',
    '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{H}/final.mp4')
print(f'OK {TOTAL:.1f}s, {len(subs)} subtitle')
for x in subs: print(f'{x[0]:5.1f}-{x[1]:5.1f} {x[2]}')
