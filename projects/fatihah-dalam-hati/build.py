# Bina video: ceramah (hook) -> klip buku -> CTA. Usage: python3 build.py <ceramah.mp4> <stt.json> <dir klip buku> [preview]
import json, subprocess, sys, os, html
CER, STT, BK = sys.argv[1], sys.argv[2], sys.argv[3]
PREV = len(sys.argv) > 4
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/build'; os.makedirs(f'{B}/ov', exist_ok=True)
book = lambda n: [os.path.join(BK, f) for f in os.listdir(BK) if f.endswith(f'IMG_{n}.mp4')][0]
CLIPS = [(1.55, 3.85), (16.0, 26.5), (35.8, 47.85), (117.5, 120.8), (220.7, 225.5)]
VO = [l.split('|', 2)[2].strip() for l in open(f'{H}/vo.txt') if l.strip()]
SUBTXT = ['Semua ni ada dalam buku Buat Ni Batal Solat Anda.', '84 perkara yang membatalkan solat, disusun satu per satu.',
  'Perkara no. 20: bacaan yang tak didengari oleh diri sendiri.', 'Siap dengan contoh kesalahan bacaan yang boleh rosakkan makna.',
  'Sekarang RM29.90 je. Bayar bila sampai. Tekan beg kuning sekarang!']
BOOK = [  # (fail, mula, durasi, label, vo index)
  (book(7851), 0.3, 3.7, '84 PERKARA YANG MEMBATALKAN SOLAT', 0),
  (book(7848), 0.0, 5.2, 'ISI KANDUNGAN', 1),
  (book(7850), 0.5, 4.8, 'PERKARA NO. 20', 2),
  (book(7852), 0.3, 4.4, 'ISI BUKU', 3),
  (book(7851), 1.0, 6.6, None, 4)]
def run(*a): subprocess.run(a, check=True)
# ---- subtitles
words = [w for w in json.load(open(STT))['words'] if w['type'] == 'word']
subs = []; t = 0.0  # (start,end,text) in output time
for a, b in CLIPS:
    ws = [w for w in words if a <= w['start'] < b]; ch = []
    for i, w in enumerate(ws):
        ch.append(w); last = i == len(ws) - 1
        if len(ch) >= 4 or last or w['text'].rstrip('"')[-1] in '.?,':
            s = ch[0]['start'] - a + t; e = (ws[i + 1]['start'] if not last else b) - a + t
            subs.append((s, e, ' '.join(x['text'] for x in ch).replace('"', ''))); ch = []
    t += b - a
CER_END = t
for f, ss, d, lab, vi in BOOK:
    w = SUBTXT[vi].split(); n = 3 if vi == 4 else max(1, round(len(w) / 4)); k = -(-len(w) // n)
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{H}/vo/l{vi}.mp3']))
    for j in range(n):
        subs.append((t + .15 + dur * j / n, t + .15 + dur * (j + 1) / n, ' '.join(w[j * k:(j + 1) * k])))
    t += d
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
for i, (f, ss, d, lab, vi) in enumerate(BOOK):
    if lab: ov[f'tag{i}'] = f'<div class=c style="top:110px"><span class=tag>{lab}</span></div>'
ov['cta'] = '''<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.25) 40%,rgba(0,0,0,.85) 62%,rgba(0,0,0,.92) 100%)"></div>
<div class=c style="top:1060px;font-size:52px;font-weight:600;color:#fff">Harga biasa <s style="color:#ff8a7a">RM49.90</s></div>
<div class=c style="top:1120px;font-family:Anton;font-size:230px;color:#FFC21A;text-shadow:0 8px 0 #000">RM29.90</div>
<div class=c style="top:1420px;font-size:38px;font-weight:600;color:#fff">COD · Bayar bila sampai · Ebook doa PERCUMA</div>
<div class=c style="top:1530px"><span class=tag style="font-size:78px;padding:16px 50px">TEKAN BEG KUNING</span></div>
<div class=c style="top:1720px;font-size:38px;font-weight:600;color:#fff">Tawaran 99 naskhah pertama sahaja</div>'''
for i, (s, e, txt) in enumerate(subs):
    top = 1430 if s < CER_END else (250 if s > TOTAL - 6.7 else 1440)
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
for i, (a, b) in enumerate(CLIPS):
    o = f'{B}/c{i}.mp4'; segs.append(o)
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', CER, '-filter_complex',
        '[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];'
        '[b]crop=880:1080:560:0,scale=1080:1325[fg];[bg][fg]overlay=0:330,setsar=1[v];[0:a]afade=t=in:d=0.05,afade=t=out:st=' + str(b - a - .08) + ':d=0.08[au]',
        '-map', '[v]', '-map', '[au]', *enc, o)
for i, (f, ss, d, lab, vi) in enumerate(BOOK):
    o = f'{B}/b{i}.mp4'; segs.append(o)
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-i', f'{H}/vo/l{vi}.mp3', '-filter_complex',
        f'[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v];[1:a]adelay=150:all=1,apad,atrim=0:{d}[au]',
        '-map', '[v]', '-map', '[au]', *enc, o)
open(f'{B}/list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/list.txt', '-c', 'copy', f'{B}/raw.mp4')
# ---- overlays + loudness
items = [('hook', 0, CER_END)]; t = CER_END
for i, (f, ss, d, lab, vi) in enumerate(BOOK):
    if lab: items.append((f'tag{i}', t, t + d))
    else: items.append(('cta', t + .2, t + d))
    t += d
items += [(f'sub{i:03d}', s, e) for i, (s, e, _) in enumerate(subs)]
inp = []; fc = ''; prev = '0:v'
for j, (k, s, e) in enumerate(items):
    inp += ['-i', f'{B}/ov/{k}.png']; fc += f'[{prev}][{j + 1}:v]overlay=0:0:enable=\'between(t,{s:.2f},{e:.2f})\'[v{j}];'; prev = f'v{j}'
fc += '[0:a]loudnorm=I=-14:TP=-1.5[au]'
run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/raw.mp4', *inp, '-filter_complex', fc, '-map', f'[{prev}]', '-map', '[au]',
    '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{H}/final.mp4')
print(f'OK {TOTAL:.1f}s, {len(subs)} subtitle')
