# Bina 2 versi dari ceramah "Fatihah tak betul" + klip buku.
# Usage: python3 build.py <v1|v2> <ceramah.mp4> <dir klip buku> [preview]
#   v1: ceramah + klip buku dengan suara AI menerangkan buku
#   v2: 100% suara ceramah ustaz, visual bertukar ke klip buku
import json, subprocess, sys, os, html
VER, CER, BK = sys.argv[1], sys.argv[2], sys.argv[3]
PREV = len(sys.argv) > 4
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/build_{VER}'; os.makedirs(f'{B}/ov', exist_ok=True)
book = lambda n: [os.path.join(BK, f) for f in os.listdir(BK) if f.endswith(f'IMG_{n}.mp4')][0]
CROP = 'crop=330:280:60:100,scale=1080:916'; FG_Y = 400   # buang bar caption repost, kekal muka ustaz
FIX = {'4': 'fardu', 'duain.': 'ain.', 'filati': 'fi riwayah', 'bil': 'bi', 'fatihati': 'fatihatil', 'lil': '', 'kerama,': 'keromo,', 'Haaa.': '', 'Eh.': ''}
SUBTXT = ['Sebab tu, buku Buat Ni Batal Solat Anda ni sangat membantu.', '84 perkara yang membatalkan solat, disusun satu per satu.',
  'Siap senarai kesalahan bacaan Al-Fatihah, ayat demi ayat. Senang nak semak huruf mana yang selalu tersasul.',
  'Sekarang RM29.90 je. Bayar bila sampai. Tekan beg kuning sekarang!']
HOOK = [dict(a=0.5, b=10.05), dict(a=15.5, b=24.6)]
if VER == 'v1':
    SEG = HOOK + [dict(a=42.95, b=51.8),
      dict(ai=0, vis=(7851, 0.3), lab='BUAT NI BATAL SOLAT ANDA'),
      dict(ai=1, vis=(7848, 0.0), lab='ISI KANDUNGAN'),
      dict(ai=2, vis=(7846, 1.0), lab='KESALAHAN BACAAN AL-FATIHAH'),
      dict(ai=3, vis=(7851, 1.0), lab='CTA')]
else:
    SEG = HOOK + [dict(a=26.3, b=32.75, vis=(7851, 0.3), lab='BUAT NI BATAL SOLAT ANDA'),
      dict(a=33.2, b=41.3, vis=(7848, 0.0), lab='ISI KANDUNGAN'),
      dict(a=42.95, b=51.8, vis=(7846, 1.0), lab='KESALAHAN BACAAN AL-FATIHAH'),
      dict(a=53.9, b=58.2, pad=1.6, vis=(7851, 1.0), lab='CTA')]
def run(*a): subprocess.run(a, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
words = [w for w in json.load(open(f'{H}/ceramah_stt.json'))['words'] if w['type'] == 'word']
subs = []; t = 0.0
for s in SEG:
    s.setdefault('vis', 'cer'); s.setdefault('lab', None)
    if 'ai' in s:
        d = dur(f'{H}/vo/l{s["ai"]}.mp3'); s['d'] = d + .7
        w = SUBTXT[s['ai']].split(); n = 3 if s['lab'] == 'CTA' else max(1, round(len(w) / 4)); k = -(-len(w) // n)
        for j in range(n): subs.append((t + .15 + d * j / n, t + .15 + d * (j + 1) / n, ' '.join(w[j * k:(j + 1) * k]), s['lab'] == 'CTA'))
    else:
        a, b = s['a'], s['b']; s['d'] = b - a + s.get('pad', 0)
        ws = [w for w in words if a <= w['start'] < b]; ch = []
        for i, w in enumerate(ws):
            ch.append(w); last = i == len(ws) - 1
            if len(ch) >= 4 or last or w['text'].rstrip('"')[-1] in '.?,':
                st = ch[0]['start'] - a + t; e = (ws[i + 1]['start'] if not last else b) - a + t
                txt = ' '.join(x for x in (FIX.get(x['text'], x['text']) for x in ch) if x)
                (txt and subs.append((st, e, txt, s['lab'] == 'CTA'))); ch = []
    s['t'] = t; t += s['d']
TOTAL = t
# ---- overlays
css = '''@font-face{font-family:Anton;src:url(../../../node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2)}
@font-face{font-family:Poppins;font-weight:600;src:url(../../../node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff2)}
@font-face{font-family:Poppins;font-weight:800;src:url(../../../node_modules/@fontsource/poppins/files/poppins-latin-800-normal.woff2)}
html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Poppins}
.c{position:absolute;left:0;right:0;text-align:center}
.sub{display:inline-block;max-width:960px;font-weight:800;font-size:62px;line-height:1.15;color:#fff;padding:10px 26px;border-radius:18px;background:rgba(0,0,0,.55);text-shadow:0 3px 0 #000,0 0 12px rgba(0,0,0,.8)}
.tag{display:inline-block;font-family:Anton;font-size:58px;letter-spacing:1px;color:#111;background:#FFC21A;padding:12px 36px;border-radius:14px;border:4px solid #111;box-shadow:0 8px 0 #111}'''
ov = {'hook': '''<div class=c style="top:50px"><div style="font-family:Anton;font-size:112px;line-height:1;color:#fff;text-shadow:0 6px 0 #000,0 0 20px #000">SALAH BACA FATIHAH</div>
<div style="display:inline-block;margin-top:18px;font-family:Anton;font-size:104px;color:#111;background:#FFC21A;padding:4px 40px;border-radius:16px;border:5px solid #111;transform:rotate(-2deg)">SOLAT TAK SAH?</div></div>
<div class=c style="top:1850px;font-size:30px;font-weight:600;color:rgba(255,255,255,.8)">Kredit ceramah: Ustaz Azhar Idrus</div>''',
'cta': '''<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.25) 40%,rgba(0,0,0,.85) 62%,rgba(0,0,0,.92) 100%)"></div>
<div class=c style="top:1060px;font-size:52px;font-weight:600;color:#fff">Harga biasa <s style="color:#ff8a7a">RM49.90</s></div>
<div class=c style="top:1120px;font-family:Anton;font-size:230px;color:#FFC21A;text-shadow:0 8px 0 #000">RM29.90</div>
<div class=c style="top:1420px;font-size:38px;font-weight:600;color:#fff">COD · Bayar bila sampai · Ebook doa PERCUMA</div>
<div class=c style="top:1530px"><span class=tag style="font-size:78px;padding:16px 50px">TEKAN BEG KUNING</span></div>
<div class=c style="top:1720px;font-size:38px;font-weight:600;color:#fff">Tawaran 99 naskhah pertama sahaja</div>'''}
tagk = lambda lab: 'tag_' + ''.join(ch for ch in lab if ch.isalnum())
for s in SEG:
    if s['lab'] and s['lab'] != 'CTA': ov[tagk(s['lab'])] = f'<div class=c style="top:110px"><span class=tag>{s["lab"]}</span></div>'
for i, (s, e, txt, cta) in enumerate(subs):
    ov[f'sub{i:03d}'] = f'<div class=c style="top:{250 if cta else (1370 if s < SEG[0]["t"] + sum(x["d"] for x in SEG if x["vis"] == "cer") else 1440)}px"><span class=sub>{html.escape(txt)}</span></div>'
open(f'{B}/blank.html', 'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><body></body>')
open(f'{B}/ov.js', 'w').write(f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
const O={json.dumps(ov)};await p.goto('file://{B}/blank.html');for(const k in O){{await p.evaluate(h=>document.body.innerHTML=h,O[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(30);
await p.screenshot({{path:'{B}/ov/'+k+'.png',omitBackground:true}});}}await b.close();}})();''')
run('node', f'{B}/ov.js')
# ---- segments
segs = []
enc = ['-r', '30', '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '192k']
for i, s in enumerate(SEG):
    o = f'{B}/s{i}.mp4'; segs.append(o); d = s['d']
    if 'ai' in s: ain = ['-i', f'{H}/vo/l{s["ai"]}.mp3']; af = f'[0:a]adelay=150:all=1,apad,atrim=0:{d}[au]'
    else:
        ln = s['b'] - s['a']; ain = ['-ss', str(s['a']), '-t', str(ln), '-i', CER]
        af = f'[0:a]afade=t=in:d=0.04,afade=t=out:st={ln - .06}:d=0.06,apad,atrim=0:{d}[au]'
    if s['vis'] == 'cer':
        vf = f'[0:v]split[a][b];[a]crop=330:280:60:100,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];[b]{CROP}[fg];[bg][fg]overlay=0:{FG_Y},setsar=1,tpad=stop_mode=clone:stop_duration=3[v];'
        run('ffmpeg', '-v', 'error', '-y', *ain, '-filter_complex', vf + af, '-map', '[v]', '-map', '[au]', '-t', str(d), *enc, o)
    else:
        vin = ['-ss', str(s['vis'][1]), '-t', str(d), '-i', book(s['vis'][0])]
        vf = '[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=3[v];'
        run('ffmpeg', '-v', 'error', '-y', *ain, *vin, '-filter_complex', vf + af, '-map', '[v]', '-map', '[au]', '-t', str(d), *enc, o)
open(f'{B}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/list.txt', '-c', 'copy', f'{B}/raw.mp4')
items = [('hook', 0, max(s['t'] + s['d'] for s in SEG if s['vis'] == 'cer'))]
for s in SEG:
    if s['lab'] == 'CTA': items.append(('cta', s['t'] + .2, s['t'] + s['d']))
    elif s['lab']: items.append((tagk(s['lab']), s['t'], s['t'] + s['d']))
items += [(f'sub{i:03d}', s, e) for i, (s, e, *_) in enumerate(subs)]
inp = []; fc = ''; prev = '0:v'
for j, (k, s, e) in enumerate(items):
    inp += ['-i', f'{B}/ov/{k}.png']; fc += f"[{prev}][{j + 1}:v]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[v{j}];"; prev = f'v{j}'
fc += '[0:a]loudnorm=I=-14:TP=-1.5[au]'
run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/raw.mp4', *inp, '-filter_complex', fc, '-map', f'[{prev}]', '-map', '[au]',
    '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{H}/final_{VER}.mp4')
print(f'OK {VER} {TOTAL:.1f}s')
for x in subs: print(f'{x[0]:5.1f}-{x[1]:5.1f} {x[2]}')
