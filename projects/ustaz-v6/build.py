# Ceramah khusyuk tanpa ingat dunia -> 2 video: suara ustaz + b-roll + kad ayat + point buku Khusyuk + karaoke + lagu
# Usage: python3 build.py <v1|v2|all> [preview "t1,t2"]
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..')
UP = '/root/.claude/uploads/e0ba40c1-2c4a-5e16-9af9-e71d799c13ce'
SRC = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('24c88728')][0]   # suara sahaja (visual ceramah tidak digunakan)
KB = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('a0831f39')][0]  # Kaabah 0-11.7
DO = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('c88af776')][0]  # s1 0-7.6 menangis, s2 7.6-11.8 baca buku, s3 11.8-16.7 tangan, s4 16.7-25.1 jemaah, s5 25.1-37 angkat tangan
SJ = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('10f3235d')][0]  # s1 0-15 lelaki sujud, s2 15-24.4 wanita berdoa, s3 24.4-28.6 lelaki duduk berdoa
NG = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('6b83e82d')][0]  # wanita menangis di Masjidil Haram (close 2.3-15)
MUSIC = f'{H}/build/music.mp3'
AS = f'file://{ROOT}/projects/khusyuk-sempurna/assets'
W = [w for w in json.load(open(f'{H}/stt.json'))['words'] if w['type'] == 'word']
FIX = {'Nah,': '', 'yaumiddin",': 'Yaumiddin",', 'tadabburun.': 'tadabbur.', 'arti': 'erti', 'Liman': '', "yasyā',": ''}
AR = dict(mal='مَالِكِ يَوْمِ الدِّينِ', ala='سُبْحَانَ رَبِّيَ الْأَعْلَى', aqim='أَقِمِ الصَّلَاةَ لِذِكْرِي')
SEG = dict(Q=(0.3, 3.85), R=(4.2, 7.75), M=(8.95, 12.2), T=(13.0, 17.3), D=(18.5, 25.7), P=(26.55, 30.9), X=(32.3, 35.6), Y=(36.4, 41.1),
           Ml=(41.6, 47.25), S=(47.8, 51.95), Z=(52.35, 56.75), L=(56.95, 61.7), A=(62.05, 68.6))
def plan(order, pad=3.5):
    off = {}; t = 0
    for k in order: off[k] = t; t += SEG[k][1] - SEG[k][0]
    o = lambda k, s: round(off[k] + s - SEG[k][0], 2); end = lambda k: round(off[k] + SEG[k][1] - SEG[k][0], 2)
    return off, round(t + pad, 2), o, end
def V1():
    order = ['Q', 'R', 'T', 'D', 'X', 'Ml', 'Z', 'A']; off, dur, o, end = plan(order)
    vis = [(0, end('Q'), 'broll', NG, 3.0), (end('Q'), end('R'), 'broll', DO, 17.5), (end('R'), end('T'), 'broll', SJ, 1.0), (end('T'), end('D'), 'broll', DO, 26.0),
           (end('D'), end('X'), 'broll', KB, 0.5), (end('X'), end('Ml'), 'blur', SJ, 16.0), (end('Ml'), end('Z'), 'solid', None, 0),
           (end('Z'), o('A', 64.6), 'broll', DO, 0.3), (o('A', 64.6), end('A'), 'blur', KB, 6.0), (end('A'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=end('Q'), pill='JUJUR... ANDA PERNAH?', pAt=0, pfx='none', lines=[dict(top=290, size=150, h='SOLAT TAPI', fx='none', at=0), dict(top=450, size=150, h='<span class=mkr>INGAT DUNIA?</span>', fx='none', shake=1, at=.1)]),
          dict(type='text', a=end('Q'), b=end('R'), pill='KUNCI PERTAMA', lines=[dict(top=290, size=110, h='KURANG LIHAT DUNIA', at=end('Q') + .1), dict(top=430, size=120, h='<span class=mk>KURANG INGAT DUNIA</span>', fx='slam', at=o('R', 6.3))]),
          dict(type='text', a=end('R'), b=end('T'), pill='KENAPA SUSAH KHUSYUK?', lines=[dict(top=290, size=110, h='BANYAK TENGOK', at=o('T', 13.1)), dict(top=420, size=110, h='= BANYAK INGAT', at=o('T', 13.9))],
               chips=[dict(top=600, h='KURANG KHUSYUK', at=o('T', 16.6), bg='#ff3b3b', col='#fff')]),
          dict(type='text', a=end('T'), b=end('D'), pill='MAKA...', lines=[dict(top=290, size=120, h='BERDOA', at=o('D', 20.5)), dict(top=420, size=120, h='<span class=mk>MINTA KHUSYUK</span>', fx='slam', at=o('D', 21.2))],
               chips=[dict(top=620, h='ANUGERAH DARI ALLAH', at=o('D', 24.3), bg='#12a383', col='#fff')]),
          dict(type='text', a=end('D'), b=end('X'), pill='SEKURANG-KURANGNYA', lines=[dict(top=290, size=120, h='AMALKAN', at=end('D') + .1)],
               chips=[dict(top=520, h='TAMAKKUN', at=o('X', 34.6)), dict(top=660, h='TADABBUR', at=o('X', 35.3), bg='#12a383', col='#fff')]),
          dict(type='card', a=end('X'), b=end('Ml'), pill='CONTOH: AL-FATIHAH', ar=AR['mal'], arAt=o('Ml', 43.3), tr='Allah lah yang memerintah pada hari kiamat', trAt=o('Ml', 45.3)),
          dict(type='book', a=end('Ml'), b=end('Z'), pill='ITU DIPANGGIL KHUSYUK', pages=[dict(src=f'{AS}/page3.png', x=60, y=270, w=440, r=-6, at=end('Ml') + .05), dict(src=f'{AS}/page2.png', x=560, y=300, w=440, r=5, at=end('Ml') + .3)],
               points=[dict(h='Maksud <b>setiap bacaan</b> solat', top=1000, at=end('Ml') + .7), dict(h='<b>Solusi</b> bila hilang fokus', top=1130, at=end('Ml') + 1.5)]),
          dict(type='text', a=end('Z'), b=o('A', 64.6), pill='INGAT FIRMAN ALLAH', lines=[dict(top=290, size=110, h='SOLAT TU', at=end('Z') + .1), dict(top=420, size=120, h='<span class=mk>UNTUK INGAT ALLAH</span>', fx='slam', at=end('Z') + .6)]),
          dict(type='card', a=o('A', 64.6), b=end('A'), pill='SURAH TAHA: 14', lab1='FIRMAN ALLAH', lab2='MAKSUDNYA', ar=AR['aqim'], arSize=96, arAt=o('A', 64.65), tr='Dirikanlah solat untuk mengingati-Ku', trAt=o('A', 66.0)),
          dict(type='cta', a=end('A'), b=dur, cover=f'{AS}/cover_t.png')]
    return order, dur, vis, sc
def V2():
    order = ['M', 'T', 'Q', 'P', 'Y', 'S', 'Z', 'L']; off, dur, o, end = plan(order)
    vis = [(0, end('M'), 'broll', NG, 5.5), (end('M'), end('T'), 'broll', DO, 12.0), (end('T'), end('Q'), 'broll', SJ, 15.5), (end('Q'), end('P'), 'broll', KB, 4.0),
           (end('P'), end('Y'), 'broll', SJ, 5.0), (end('Y'), end('S'), 'blur', SJ, 9.0), (end('S'), end('Z'), 'solid', None, 0), (end('Z'), end('L'), 'broll', SJ, 24.4), (end('L'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=end('M'), pill='TAHU TAK?', pAt=0, pfx='none', lines=[dict(top=290, size=150, h='MATA KITA', fx='none', at=0), dict(top=450, size=140, h='<span class=mkr>SAMBUNG KE HATI!</span>', fx='slam', shake=1, at=o('M', 10.8))]),
          dict(type='text', a=end('M'), b=end('T'), pill='SEBAB TU...', lines=[dict(top=290, size=110, h='BANYAK TENGOK', at=o('T', 13.1)), dict(top=420, size=110, h='= BANYAK INGAT', at=o('T', 13.9))],
               chips=[dict(top=600, h='KURANG KHUSYUK', at=o('T', 16.6), bg='#ff3b3b', col='#fff')]),
          dict(type='text', a=end('T'), b=end('Q'), pill='SOALANNYA', lines=[dict(top=290, size=110, h='MACAM MANA NAK KHUSYUK', at=end('T') + .1), dict(top=430, size=120, h='<span class=mk>TANPA INGAT DUNIA?</span>', fx='slam', at=o('Q', 2.9))]),
          dict(type='text', a=end('Q'), b=end('P'), pill='INGAT', lines=[dict(top=290, size=120, h='KHUSYUK TU', at=end('Q') + .1), dict(top=420, size=120, h='<span class=mkg>ALLAH YANG PILIH</span>', fx='slam', at=o('P', 30.6))],
               chips=[dict(top=620, h='MINTA DENGAN DIA', at=o('P', 28.0))]),
          dict(type='text', a=end('P'), b=end('Y'), pill='CARANYA', lines=[dict(top=290, size=110, h='TAMAKKUN & TADABBUR', at=end('P') + .1)],
               chips=[dict(top=520, h='TAK BERGERAK', at=o('Y', 36.8)), dict(top=660, h='FAHAM BACAAN', at=o('Y', 39.4), bg='#12a383', col='#fff')]),
          dict(type='card', a=end('Y'), b=end('S'), pill='CONTOH: MASA SUJUD', ar=AR['ala'], arAt=o('S', 48.4), tr='Maha Suci Allah Yang Maha Tinggi', trAt=o('S', 50.4)),
          dict(type='book', a=end('S'), b=end('Z'), pill='ITU DIPANGGIL KHUSYUK', pages=[dict(src=f'{AS}/page1.png', x=60, y=270, w=440, r=-6, at=end('S') + .05), dict(src=f'{AS}/page3.png', x=560, y=300, w=440, r=5, at=end('S') + .3)],
               points=[dict(h='Kenal <b>tahap khusyuk</b> anda', top=1000, at=end('S') + .7), dict(h='Maksud <b>setiap bacaan</b> solat', top=1130, at=end('S') + 1.5)]),
          dict(type='text', a=end('Z'), b=end('L'), pill='WALAUPUN MARTABAT RENDAH', lines=[dict(top=290, size=120, h='TAPI DAH DIKIRA', at=o('L', 59.1)), dict(top=420, size=120, h='<span class=mkg>ORANG KHUSYUK</span>', fx='slam', at=o('L', 60.5))]),
          dict(type='cta', a=end('L'), b=dur, cover=f'{AS}/cover_t.png')]
    return order, dur, vis, sc
def chunks(order):
    out = []; t0 = 0
    for k in order:
        a, b = SEG[k]; ch = []
        ws = [dict(t=FIX.get(w['text'], w['text']), s=round(w['start'] - a + t0, 2), e=round(w['end'] - a + t0, 2)) for w in W if a <= w['start'] < b - .05]
        ws = [w for w in ws if w['t']]
        for i, w in enumerate(ws):
            ch.append(w); last = i == len(ws) - 1
            if len(ch) >= 3 or last or w['t'][-1] in '.?,!':
                e = min(ws[i + 1]['s'] if not last else b - a + t0, ch[-1]['e'] + .5)
                out.append(dict(s=ch[0]['s'], e=round(e, 2), w=[dict(t=x['t'].replace('"', '').rstrip(',.'), s=x['s']) for x in ch])); ch = []
        t0 += b - a
    return out
def run(*a): subprocess.run(a, check=True)
def build(v, prev=None):
    order, dur, vis, sc = {'v1': V1, 'v2': V2}[v](); B = f'{H}/build/{v}'; os.makedirs(B, exist_ok=True)
    cfg = dict(scenes=sc, chunks=chunks(order), dur=dur)
    s = open(f'{H}/overlay.html').read().replace('/*FONTS*/', open(f'{ROOT}/projects/ustaz-anim6/fonts.css.txt').read())
    open(f'{B}/ov.html', 'w').write(s.replace('../../node_modules', f'file://{ROOT}/node_modules').replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False)))
    # latar: b-roll (zoom perlahan) / b-roll kabur / kosong
    parts = []
    for i, (a, b, kind, src, ss) in enumerate(vis):
        d = round(b - a, 3); o = f'{B}/bg{i}.mp4'; parts.append(o)
        if kind == 'solid': run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x0d2b2a:s=1080x1920:r=30:d={d}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', o); continue
        z = f"scale=w='trunc(1080*(1+0.08*t/{d})/2)*2':h='trunc(1920*(1+0.08*t/{d})/2)*2':eval=frame,crop=1080:1920,setsar=1"
        f = z + (',boxblur=22:2,eq=brightness=-0.12' if kind == 'blur' else ',eq=saturation=1.08')
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', src, '-vf', f + ',fps=30,tpad=stop_mode=clone:stop_duration=3', '-t', str(d), '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', o)
    open(f'{B}/bg.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/bg.txt', '-c', 'copy', f'{B}/bg.mp4')
    if prev:
        run('node', f'{H}/render_alpha.js', f'{B}/ov.html', 'preview', B, prev)
        from PIL import Image
        for t in prev.split(','):
            run('ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', f'{B}/bg.mp4', '-frames:v', '1', f'{B}/bg_{t}.png')
            bg = Image.open(f'{B}/bg_{t}.png').convert('RGBA'); bg.alpha_composite(Image.open(f'{B}/ov_{float(t)}.png' if os.path.exists(f'{B}/ov_{float(t)}.png') else f'{B}/ov_{t}.png').convert('RGBA')); bg.convert('RGB').save(f'{B}/pv_{t}.png')
        return
    run('node', f'{H}/render_alpha.js', f'{B}/ov.html', f'{B}/ov.mov')
    ap = []
    for i, k in enumerate(order):
        a, b = SEG[k]; o = f'{B}/a{i}.wav'; ap.append(o); ln = b - a
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(ln), '-i', SRC, '-af', f'aresample=44100,afade=t=in:d=0.03,afade=t=out:st={ln - .06}:d=0.06', '-ac', '2', o)
    open(f'{B}/al.txt', 'w').write(''.join(f"file '{x}'\n" for x in ap))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/al.txt', '-af', f'apad,atrim=0:{dur}', '-ar', '44100', f'{B}/voice.wav')
    fc = (f"[2:a]aresample=44100,volume='if(gte(t,{dur - 3.6:.2f}),0.75,0.36)':eval=frame,afade=t=in:d=0.8,afade=t=out:st={dur - 1.2:.2f}:d=1.2,atrim=0:{dur}[m];"
          f"[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.06:ratio=2.2:attack=30:release=400[md];[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a];"
          f"[0:v][3:v]overlay=0:0:format=auto,format=yuv420p[v]")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/bg.mp4', '-i', f'{B}/voice.wav', '-i', MUSIC, '-i', f'{B}/ov.mov', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-t', str(dur), '-movflags', '+faststart', f'{H}/khusyuk-ebook-{v}.mp4')
    print(f'OK {v} {dur}s', flush=True)
if __name__ == '__main__':
    for v in (['v1', 'v2'] if sys.argv[1] == 'all' else [sys.argv[1]]): build(v, sys.argv[3] if len(sys.argv) > 3 else None)
