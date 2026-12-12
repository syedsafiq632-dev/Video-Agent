# Menangis ketika solat — VERSI VIDEO: footage ustaz 100% + klip buku diselit di tengah.
# Usage: python3 build.py <ceramah1.mp4 (4 min)> <ceramah2.mp4 (jom_kuliah)> <ceramah3.mp4 (menangis)> <dir klip buku> [preview]
import json, subprocess, sys, os, html
C1, C2, C3, BK = sys.argv[1:5]; PREV = len(sys.argv) > 5
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/build_video'; os.makedirs(f'{B}/ov', exist_ok=True)
SRC = {1: C1, 2: C2, 3: C3}
STT = {k: [w for w in json.load(open(f'{H}/stt_ceramah{k}.json'))['words'] if w['type'] == 'word'] for k in SRC}
book = lambda n: sorted(os.path.join(BK, f) for f in os.listdir(BK) if f.endswith(f'IMG_{n}.mp4'))[0]
FIX = {'Haaa.': '', 'Eh.': '', 'Ha': '', 'tu': '', 'batal.': 'batal.'}
SEG = [dict(src=3, a=1.9, b=7.3, vis='ust', top='hook'),
  dict(src=3, a=7.3, b=10.6, vis=(7851, 0.3), lab='BUAT NI BATAL SOLAT ANDA'),
  dict(src=3, a=10.6, b=21.4, vis='ust', top='ok'),
  dict(src=3, a=21.4, b=22.82, vis=(7848, 0.0), lab='ISI KANDUNGAN'),
  dict(src=3, a=22.82, b=26.8, vis='ust', top='no'),
  dict(src=3, a=27.1, b=28.5, pad=.4, vis=(7854, 0.5), lab='PERKARA NO. 17'),
  dict(src=1, a=227.1, b=232.85, vis=(7855, 0.3), lab='PERKARA NO. 18'),
  dict(src=2, a=53.9, b=55.7, pad=2.6, vis=(7851, 1.0), lab='CTA')]
def run(*a): subprocess.run(a, check=True)
subs = []; t = 0.0
for s in SEG:
    a, b = s['a'], s['b']; s['d'] = b - a + s.get('pad', 0); s['t'] = t; s.setdefault('lab', None)
    ws = [w for w in STT[s['src']] if a <= w['start'] < b]; ch = []
    for i, w in enumerate(ws):
        ch.append(w); last = i == len(ws) - 1
        if len(ch) >= 4 or last or w['text'].rstrip('"')[-1] in '.?,':
            st = ch[0]['start'] - a + t; e = min((ws[i + 1]['start'] if not last else b) - a + t, ch[-1]['end'] - a + t + .6)
            txt = ' '.join(x for x in (FIX.get(x['text'], x['text']) for x in ch) if x)
            if txt.strip(' .'): subs.append((st, e, txt, s['lab'] == 'CTA'))
            ch = []
    t += s['d']
TOTAL = t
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
ov['hook'] = '''<div style="position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(0,0,0,.75),rgba(0,0,0,0))"></div>
<div class=c style="top:60px"><div style="font-family:Anton;font-size:96px;line-height:1;color:#fff;text-shadow:0 6px 0 #000">MENANGIS KETIKA SOLAT</div>
<div style="display:inline-block;margin-top:18px;font-family:Anton;font-size:110px;color:#111;background:#FFC21A;padding:4px 44px;border-radius:16px;border:5px solid #111;transform:rotate(-2deg)">BATAL KE?</div></div>'''
ov['ok'] = '''<div class=c style="top:90px"><span style="display:inline-block;font-family:Anton;font-size:70px;color:#fff;background:#1E9E5A;padding:10px 40px;border-radius:18px;border:5px solid #fff;box-shadow:0 8px 20px rgba(0,0,0,.4)">✓ MENANGIS SEDIKIT: TAK BATAL</span></div>'''
ov['no'] = '''<div class=c style="top:90px"><span style="display:inline-block;font-family:Anton;font-size:70px;color:#fff;background:#D7352B;padding:10px 40px;border-radius:18px;border:5px solid #fff;box-shadow:0 8px 20px rgba(0,0,0,.4)">✗ TERESAK BERBUNYI: BATAL</span></div>'''
ov['credit'] = '<div class=c style="top:1850px;font-size:30px;font-weight:600;color:rgba(255,255,255,.85);text-shadow:0 2px 4px #000">Kredit ceramah: Ustaz Azhar Idrus</div>'
tagk = lambda lab: 'tag_' + ''.join(ch for ch in lab if ch.isalnum())
for s in SEG:
    if s['lab'] and s['lab'] != 'CTA': ov[tagk(s['lab'])] = f'<div class=c style="top:110px"><span class=tag>{s["lab"]}</span></div>'
for i, (s, e, txt, cta) in enumerate(subs):
    ov[f'sub{i:03d}'] = f'<div class=c style="top:{250 if cta else 1470}px"><span class=sub>{html.escape(txt)}</span></div>'
open(f'{B}/blank.html', 'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><body></body>')
open(f'{B}/ov.js', 'w').write(f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
const O={json.dumps(ov)};await p.goto('file://{B}/blank.html');for(const k in O){{await p.evaluate(h=>{{document.body.innerHTML=h}},O[k]);await p.evaluate(()=>document.fonts.ready.then(()=>0));await p.waitForTimeout(30);
await p.screenshot({{path:'{B}/ov/'+k+'.png',omitBackground:true}});}}await b.close();}})();''')
run('node', f'{B}/ov.js')
segs = []
enc = ['-r', '30', '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '192k']
for i, s in enumerate(SEG):
    o = f'{B}/s{i}.mp4'; segs.append(o); d = s['d']; ln = s['b'] - s['a']
    ain = ['-ss', str(s['a']), '-t', str(ln), '-i', SRC[s['src']]]
    af = f'[0:a]aresample=44100,afade=t=in:d=0.04,afade=t=out:st={ln - .06}:d=0.06,apad,atrim=0:{d}[au]'
    vin = ['-ss', str(s['a']), '-t', str(ln), '-i', SRC[s['src']]] if s['vis'] == 'ust' else ['-ss', str(s['vis'][1]), '-t', str(d), '-i', book(s['vis'][0])]
    vf = '[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=3[v];'
    run('ffmpeg', '-v', 'error', '-y', *ain, *vin, '-filter_complex', vf + af, '-map', '[v]', '-map', '[au]', '-t', str(d), *enc, o)
open(f'{B}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/list.txt', '-c', 'copy', f'{B}/raw.mp4')
items = []
for s in SEG:
    if s.get('top'): items.append((s['top'], s['t'], s['t'] + s['d'])); items.append(('credit', s['t'], s['t'] + s['d']))
for s in SEG:
    if s['lab'] == 'CTA': items.append(('cta', s['t'] + .2, s['t'] + s['d']))
    elif s['lab']: items.append((tagk(s['lab']), s['t'], s['t'] + s['d']))
items += [(f'sub{i:03d}', s, e) for i, (s, e, *_) in enumerate(subs)]
inp = []; fc = ''; prev = '0:v'
for j, (k, s, e) in enumerate(items):
    inp += ['-i', f'{B}/ov/{k}.png']; fc += f"[{prev}][{j + 1}:v]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[v{j}];"; prev = f'v{j}'
fc += '[0:a]loudnorm=I=-14:TP=-1.5[au]'
run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/raw.mp4', *inp, '-filter_complex', fc, '-map', f'[{prev}]', '-map', '[au]',
    '-c:v', 'libx264', '-preset', 'veryfast' if PREV else 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{H}/final_video.mp4')
print(f'OK {TOTAL:.1f}s')
for x in subs: print(f'{x[0]:5.1f}-{x[1]:5.1f} {x[2]}')
