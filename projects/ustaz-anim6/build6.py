# 6 video Jenis D: animasi + suara ustaz + raw buku. Tiada nama/kredit penceramah dalam video.
# Usage: python3 build6.py <id|all> [preview "t1,t2"]   (id: 1a 1b 2a 2b 3b)
import json, subprocess, sys, os, html
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..')
UP = '/root/.claude/uploads/e0ba40c1-2c4a-5e16-9af9-e71d799c13ce'
SRC = {1: '/mnt/user-data/uploads/ab03aa2d-dac0-4119-8576-18e945a9f7f4/dE2h21G4s6WdbVPsu3IJ+zWFTKdRJIC4.mp4',
       2: f'{UP}/e30f5d09-cpZem8zg3iuUtk21e7IE_8qKejQHhZs8.mp4', 3: f'{UP}/bbdc033a-telegram-cloud-document-5-6118166469176992080.mp4'}
STT = {k: [w for w in json.load(open(f'{H}/stt{k}.json'))['words'] if w['type'] == 'word'] for k in SRC}
book = lambda n: sorted(os.path.join(UP, f) for f in os.listdir(UP) if f.endswith(f'IMG_{n}.mp4'))[0]
FIX = {'Haaa.': '', 'Eh.': '', 'Ha': '', '4': 'fardu', 'duain.': 'ain.', 'kerama,': 'keromo,', 'liman': 'liman', 'mu': 'kamu'}
COVER, ISI = 'BUAT NI BATAL SOLAT ANDA', 'ISI KANDUNGAN'
HAD_AR = 'لَا صَلَاةَ لِمَنْ لَمْ يَقْرَأْ بِفَاتِحَةِ الْكِتَابِ'
V = {
 '1a': dict(theme='light', header=['FATIHAH', 'SALAH?'], story=[(2, .5, 10.05), (2, 15.5, 24.6)], scenes=[
   dict(type='hook', a=0, b=3.5, pill='SATU SURAH, FARDU AIN', l1='SALAH BACA', l2='AL-FATIHAH', tag='SOLAT TAK SAH?', tagAt=1.6, pose='fast'),
   dict(type='headline', a=3.5, b=5.9, pill='NAMA SURAHNYA', text='*AL-FATIHAH*', size=150, textAt=4.4, pose='fast'),
   dict(type='card', a=5.9, b=9.55, kind='no', title='TAK BETUL', sub='Fatihah salah sebutan', verses=[dict(ar='الْحَمْدُ لِلَّهِ', at=6.4, shake=2)], stamp='TAK SAH!', stampAt=8.9, pose='fast'),
   dict(type='quote', a=9.55, b=18.65, pill='SABDA NABI S.A.W.', ar=HAD_AR, arAt=10.25, tr='Tidak sah solat bagi orang yang tidak membaca Al-Fatihah', trAt=14.6, arSize=72, h=600, src='Hadis riwayat al-Bukhari dan Muslim')],
   raw=[(2, 26.3, 32.75, 7851, .3, COVER), (2, 33.2, 41.3, 7848, 0, ISI), (2, 42.95, 51.8, 7846, 0, 'KESALAHAN BACAAN AL-FATIHAH'), (2, 53.9, 58.2, 7851, 1.0, 'CTA', 1.6)]),
 '1b': dict(theme='dark', header=['FATIHAH', 'TAK BETUL?'], story=[(2, .5, 10.05), (2, 42.95, 51.8)], scenes=[
   dict(type='hook', a=0, b=3.5, pill='SOALAN PENTING', l1='FATIHAH', l2='TAK BETUL', tag='SOLAT TAK SAH?', tagAt=1.6, pose='fast'),
   dict(type='fact', a=3.5, b=9.55, pill='YANG WAJIB BETUL', big='1', bigAt=3.9, unit='SURAH SAHAJA', sub='*Al-Fatihah* — rukun solat', subAt=5.0),
   dict(type='card', a=9.55, b=15.0, kind='ok', title='DIMAAFKAN', sub='Dah berguru, masih belum mahir', verses=[dict(ar='بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ', at=10.3, size=72)], stamp='DIMAAFKAN', stampAt=13.75, pose='loud'),
   dict(type='card', a=15.0, b=18.4, kind='no', title='BATAL', sub='Tak berguru, baca hentam keromo', verses=[dict(ar='الْحَمْدُ لِلَّهِ', at=15.4, shake=2)], stamp='BATAL!', stampAt=17.7, pose='fast')],
   raw=[(2, 26.3, 32.75, 7851, .3, COVER), (2, 33.2, 35.7, 7848, 0, ISI), (2, 37.5, 41.3, 7846, 0, 'KESALAHAN BACAAN AL-FATIHAH'), (2, 53.9, 58.2, 7851, 1.0, 'CTA', 1.6)]),
 '2a': dict(theme='light', header=['FATIHAH', 'DALAM HATI?'], story=[(1, 1.55, 3.85), (1, 16.0, 26.45), (1, 35.8, 47.85)], scenes=[
   dict(type='hook', a=0, b=2.3, pill='RAMAI BUAT TANPA SEDAR', l1='BACA FATIHAH', l2='DALAM HATI', tag='BATAL SOLAT?', tagAt=1.1, pose='silent', s1=110),
   dict(type='quote', a=2.3, b=12.75, pill='SABDA NABI S.A.W.', ar=HAD_AR, arAt=3.1, tr='Tidak sah solat bagi orang yang tidak membaca Al-Fatihah', trAt=8.3, arSize=72, h=600, src='Hadis riwayat al-Bukhari dan Muslim'),
   dict(type='card', a=12.75, b=21.45, kind='ok', title='CARA BETUL', sub='Keluar suara, sampai ke telinga', verses=[dict(ar='يَقْرَأْ', at=13.5, size=110)], stamp='SAH', stampAt=19.9, pose='loud'),
   dict(type='card', a=21.45, b=24.8, kind='no', title='DALAM HATI', sub='Bukan dikira "membaca"', verses=[dict(ar='الْحَمْدُ لِلَّهِ', at=21.8, shake=1)], stamp='TAK SAH!', stampAt=23.85, pose='silent')],
   raw=[(1, 93.15, 98.15, 7851, .3, COVER), (1, 98.15, 105.75, 7848, 0, ISI), (1, 117.5, 120.8, 7850, 0, 'PERKARA NO. 20'), (1, 152.2, 153.62, 7850, 3.3, 'PERKARA NO. 20'),
        (1, 220.7, 225.5, 7852, 0, 'PERKARA NO. 21'), (1, 227.1, 233.6, 7851, 1.0, 'CTA')]),
 '2b': dict(theme='dark', header=['FATIHAH', 'DALAM HATI?'], story=[(1, 1.55, 3.85), (1, 35.8, 47.85), (1, 93.15, 105.75)], scenes=[
   dict(type='hook', a=0, b=2.3, pill='BOLEH KE?', l1='BACA FATIHAH', l2='DALAM HATI', tag='BATAL SOLAT?', tagAt=1.1, pose='silent', s1=110),
   dict(type='headline', a=2.3, b=10.95, pill='APA MAKNA "BACA"?', text='MESTI<br>*KELUAR SUARA*', size=120, textAt=3.4, sub='Setiap huruf sampai ke *telinga*', subAt=7.5, subTop=690, pose='loud'),
   dict(type='card', a=10.95, b=14.35, kind='no', title='DALAM HATI', sub='Itu bukan "membaca"', verses=[dict(ar='الْحَمْدُ لِلَّهِ', at=11.3, shake=1)], stamp='TAK DIKIRA', stampAt=13.4, pose='silent'),
   dict(type='fact', a=14.35, b=26.95, pill='DALAM AL-FATIHAH ADA', big='156', bigAt=17.6, unit='HURUF', sub='Semua kena *dengar di telinga*', subAt=19.0)],
   raw=[(1, 117.5, 120.8, 7851, .3, COVER), (1, 152.2, 153.62, 7848, 0, ISI, .4), (1, 220.7, 225.5, 7850, 0, 'PERKARA NO. 20'), (1, 227.1, 233.6, 7851, 1.0, 'CTA')]),
 '3b': dict(theme='dark', header=['MENANGIS', 'BATAL?'], story=[(3, 1.9, 26.8)], scenes=[
   dict(type='hook', a=0, b=4.3, pill='MENANGIS KETIKA SOLAT', l1='MENANGIS', l2='SEBAB DOSA', tag='BATAL TAK?', tagAt=2.0, pose='cry'),
   dict(type='headline', a=4.3, b=8.7, pill='JAWAPANNYA', text='TENGOK<br>*JENIS* MENANGIS', size=110, textAt=5.3, sub='Sikit → tak batal', subAt=7.1, subTop=670, pose='cry'),
   dict(type='card', a=8.7, b=20.9, kind='ok', title='TAK BATAL', sub='Menangis sedikit, sebutan masih jelas', verses=[dict(ar='مَالِكِ يَوْمِ الدِّينِ', at=10.2), dict(ar='إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ', at=14.3, size=64)], stamp='DIMAAFKAN', stampAt=19.75, pose='cry'),
   dict(type='card', a=20.9, b=24.9, kind='no', title='BATAL', sub='Teresak sampai huruf rosak', verses=[dict(ar='مَالِكِ يَوْمِ الدِّينِ', at=21.4, shake=2)], stamp='BATAL!', stampAt=23.85, pose='sob')],
   raw=[(1, 227.1, 229.95, 7851, .3, COVER), (1, 230.05, 232.85, 7848, 0, ISI), (2, 33.2, 35.8, 7854, .5, 'PERKARA NO. 17'), (2, 53.9, 55.7, 7851, 1.0, 'CTA', 2.6)]),
}
# v2: konsep animasi berbeza (2B 3D huruf & gelombang suara, 3A kuiz, 3B 3D air mata)
V['2b']['html'] = 'anim_2b.html'
V['3b']['html'] = 'anim_3b.html'
V['3a'] = dict(html='anim_3a.html', story=[(3, 1.9, 26.8)],
   raw=[(1, 227.1, 229.95, 7851, .3, COVER), (1, 230.05, 232.85, 7848, 0, ISI), (2, 33.2, 35.8, 7854, .5, 'PERKARA NO. 17'), (3, 27.1, 28.5, 7855, .5, 'PERKARA NO. 18', .8), (2, 53.9, 55.7, 7851, 1.0, 'CTA', 2.6)])
def run(*a): subprocess.run(a, check=True)
def story_html(vid, B):
    c = V[vid]; dur = sum(b - a for _, a, b in c['story'])
    cfg = dict(theme=c.get('theme'), header=c.get('header'), hdrSize=60, scenes=c.get('scenes'), dur=round(dur, 3))
    s = open(f'{H}/{c.get("html", "engine.html")}').read().replace('/*FONTS*/', open(f'{H}/fonts.css.txt').read())
    s = s.replace('../../node_modules', f'file://{ROOT}/node_modules').replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False))
    open(f'{B}/story.html', 'w').write(s); return f'{B}/story.html'
def build(vid, prev=None):
    B = f'{H}/build/{vid}'; os.makedirs(f'{B}/ov', exist_ok=True); c = V[vid]
    sh = story_html(vid, B)
    if prev: run('node', f'{H}/render.js', sh, 'preview', B, prev); return
    run('node', f'{H}/render.js', sh, f'{B}/story.mp4')
    SEG = []; off = 0
    for src, a, b in c['story']: SEG.append(dict(src=src, a=a, b=b, vis=('story', off), lab=None)); off += b - a
    for r in c['raw']: SEG.append(dict(src=r[0], a=r[1], b=r[2], vis=(r[3], r[4]), lab=r[5], pad=r[6] if len(r) > 6 else 0))
    subs = []; t = 0.0
    for s in SEG:
        a, b = s['a'], s['b']; s['d'] = b - a + s.get('pad', 0); s['t'] = t
        ws = [w for w in STT[s['src']] if a <= w['start'] < b]; ch = []
        for i, w in enumerate(ws):
            ch.append(w); last = i == len(ws) - 1
            if len(ch) >= 4 or last or w['text'].rstrip('"')[-1] in '.?,':
                st = ch[0]['start'] - a + t; e = min((ws[i + 1]['start'] if not last else b) - a + t, ch[-1]['end'] - a + t + .6)
                txt = ' '.join(x for x in (FIX.get(x['text'], x['text']) for x in ch) if x).replace('"', '')
                if txt.strip(' .'): subs.append((st, e, txt, s['lab'] == 'CTA'))
                ch = []
        t += s['d']
    css = f'''@font-face{{font-family:Anton;src:url(file://{ROOT}/node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:600;src:url(file://{ROOT}/node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:800;src:url(file://{ROOT}/node_modules/@fontsource/poppins/files/poppins-latin-800-normal.woff2)}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;font-family:Poppins}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.sub{{display:inline-block;max-width:960px;font-weight:800;font-size:62px;line-height:1.15;color:#fff;padding:10px 26px;border-radius:18px;background:rgba(0,0,0,.72);text-shadow:0 3px 0 #000}}
.tag{{display:inline-block;font-family:Anton;font-size:58px;letter-spacing:1px;color:#111;background:#FFC21A;padding:12px 36px;border-radius:14px;border:4px solid #111;box-shadow:0 8px 0 #111}}'''
    ov = {'cta': '''<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.25) 40%,rgba(0,0,0,.85) 62%,rgba(0,0,0,.92) 100%)"></div>
<div class=c style="top:1060px;font-size:52px;font-weight:600;color:#fff">Harga biasa <s style="color:#ff8a7a">RM49.90</s></div>
<div class=c style="top:1120px;font-family:Anton;font-size:230px;color:#FFC21A;text-shadow:0 8px 0 #000">RM29.90</div>
<div class=c style="top:1420px;font-size:38px;font-weight:600;color:#fff">COD · Bayar bila sampai · Ebook doa PERCUMA</div>
<div class=c style="top:1530px"><span class=tag style="font-size:78px;padding:16px 50px">TEKAN BEG KUNING</span></div>
<div class=c style="top:1720px;font-size:38px;font-weight:600;color:#fff">Tawaran 99 naskhah pertama sahaja</div>'''}
    tagk = lambda lab: 'tag_' + ''.join(ch for ch in lab if ch.isalnum())
    for s in SEG:
        if s['lab'] and s['lab'] != 'CTA': ov[tagk(s['lab'])] = f'<div class=c style="top:110px"><span class=tag>{s["lab"]}</span></div>'
    for i, (s, e, txt, cta) in enumerate(subs):
        ov[f'sub{i:03d}'] = f'<div class=c style="top:{250 if cta else 1500}px"><span class=sub>{html.escape(txt)}</span></div>'
    open(f'{B}/blank.html', 'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><body></body>')
    open(f'{B}/ov.js', 'w').write(f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
const O={json.dumps(ov)};await p.goto('file://{B}/blank.html');for(const k in O){{await p.evaluate(h=>{{document.body.innerHTML=h}},O[k]);await p.evaluate(()=>document.fonts.ready.then(()=>0));await p.waitForTimeout(30);
await p.screenshot({{path:'{B}/ov/'+k+'.png',omitBackground:true}});}}await b.close();}})();''')
    run('node', f'{B}/ov.js')
    segs = []
    enc = ['-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '192k']
    for i, s in enumerate(SEG):
        o = f'{B}/s{i}.mp4'; segs.append(o); d = s['d']; ln = s['b'] - s['a']
        ain = ['-ss', str(s['a']), '-t', str(ln), '-i', SRC[s['src']]]
        af = f'[0:a]aresample=44100,afade=t=in:d=0.04,afade=t=out:st={ln - .06}:d=0.06,apad,atrim=0:{d}[au]'
        vin = ['-ss', str(s['vis'][1]), '-t', str(d), '-i', f'{B}/story.mp4' if s['vis'][0] == 'story' else book(s['vis'][0])]
        vf = '[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=3[v];'
        run('ffmpeg', '-v', 'error', '-y', *ain, *vin, '-filter_complex', vf + af, '-map', '[v]', '-map', '[au]', '-t', str(d), *enc, o)
    open(f'{B}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in segs))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/list.txt', '-c', 'copy', f'{B}/raw.mp4')
    items = []
    for s in SEG:
        if s['lab'] == 'CTA': items.append(('cta', s['t'] + .2, s['t'] + s['d']))
        elif s['lab']: items.append((tagk(s['lab']), s['t'], s['t'] + s['d']))
    items += [(f'sub{i:03d}', s, e) for i, (s, e, *_) in enumerate(subs)]
    inp = []; fc = ''; p = '0:v'
    for j, (k, s, e) in enumerate(items):
        inp += ['-i', f'{B}/ov/{k}.png']; fc += f"[{p}][{j + 1}:v]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[v{j}];"; p = f'v{j}'
    fc += '[0:a]loudnorm=I=-14:TP=-1.5[au]'
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/raw.mp4', *inp, '-filter_complex', fc, '-map', f'[{p}]', '-map', '[au]',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{H}/video-{vid}.mp4')
    print(f'OK {vid} {t:.1f}s', flush=True)
if __name__ == '__main__':
    ids = list(V) if sys.argv[1] == 'all' else [sys.argv[1]]
    for v in ids: build(v, sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == 'preview' else None)
