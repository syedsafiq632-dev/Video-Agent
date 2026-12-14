# Ceramah khusyuk (tadabbur & tamakkun) -> 2 video: suara ustaz + b-roll + kad ayat + point buku Khusyuk + karaoke + lagu
# Usage: python3 build.py <v1|v2|all> [preview "t1,t2"]
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..')
UP = '/root/.claude/uploads/e0ba40c1-2c4a-5e16-9af9-e71d799c13ce'
SRC = f'{UP}/b34aa25d-fngij4GwQ8ghtm9gmPfA_3raMikklwwY.mp4'   # suara sahaja (visual ceramah tidak digunakan)
KB = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('b43f8413')][0]  # Kaabah 0-11.7
DO = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('c4a3af78')][0]  # s1 0-7.6 menangis, s2 7.6-11.8 baca buku, s3 11.8-16.7 tangan, s4 16.7-25.1 jemaah, s5 25.1-37 angkat tangan
MUSIC = f'{ROOT}/projects/ustaz-v4/build/music.mp3'
AS = f'file://{ROOT}/projects/khusyuk-sempurna/assets'
W = [w for w in json.load(open(f'{H}/stt.json'))['words'] if w['type'] == 'word']
FIX = {'Nah': '', 'Nak': '', 'Dah': '', 'Haaa': '', 'tadabburun': 'tadabbur', 'maliki': 'Maliki', 'yaumiddin.': 'Yaumiddin.', 'subhana': 'Subhana', 'rabbiyal': 'Rabbiyal',
       'azim': 'Azim', 'rabbighfirli': 'Rabbighfirli', 'gelepor.': 'gelupur.'}
AR = dict(mal='مَالِكِ يَوْمِ الدِّينِ', ruk='سُبْحَانَ رَبِّيَ الْعَظِيمِ', rab='رَبِّ اغْفِرْ لِي')
SEG = dict(K=(59.0, 63.7), A=(3.0, 4.5), B=(4.95, 8.5), C=(8.85, 10.8), D=(11.85, 15.3), E=(16.45, 20.7), F=(21.35, 28.2), J=(29.4, 33.85), G=(35.8, 40.5), Hh=(41.35, 42.4), I=(47.05, 48.5))
def plan(order, pad=3.0):
    off = {}; t = 0
    for k in order: off[k] = t; t += SEG[k][1] - SEG[k][0]
    o = lambda k, s: round(off[k] + s - SEG[k][0], 2); end = lambda k: round(off[k] + SEG[k][1] - SEG[k][0], 2)
    return off, round(t + pad, 2), o, end
def V1():
    order = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'Hh', 'I']; off, dur, o, end = plan(order)
    vis = [(0, end('A'), 'broll', DO, 0.3), (end('A'), end('B'), 'broll', KB, 0.0), (end('B'), end('C'), 'broll', DO, 7.8),
           (end('C'), o('E', 19.3), 'blur', DO, 11.9), (o('E', 19.3), end('E'), 'solid', None, 0), (end('E'), end('F'), 'blur', DO, 17.0),
           (end('F'), end('G'), 'broll', DO, 25.3), (end('G'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=end('A'), pill='SOLAT HARI-HARI, TAPI...', pAt=0, pfx='none', lines=[dict(top=290, size=170, h='<span class=mkr>HATI KOSONG?</span>', fx='none', shake=1, at=.1)]),
          dict(type='text', a=end('A'), b=end('B'), pill='USTAZ KONGSI', lines=[dict(top=280, size=110, h='CARA PALING MUDAH', at=end('A') + .1), dict(top=410, size=140, h='<span class=mk>NAK KHUSYUK</span>', fx='slam', at=end('A') + .5)],
               chips=[dict(top=640, h='TADABBUR', at=o('B', 6.7)), dict(top=780, h='TAMAKKUN', at=o('B', 7.6), bg='#12a383', col='#fff')]),
          dict(type='text', a=end('B'), b=end('C'), pill='TADABBUR =', lines=[dict(top=280, size=120, h='FAHAM APA', at=end('B') + .1), dict(top=410, size=120, h='<span class=mk>YANG DIBACA</span>', fx='slam', at=o('C', 9.9))]),
          dict(type='card', a=end('C'), b=o('E', 19.3), pill='CONTOH: AL-FATIHAH', ar=AR['mal'], arAt=o('D', 14.2), tr='Allah yang memerintah pada hari kiamat', trAt=o('E', 18.2)),
          dict(type='book', a=o('E', 19.3), b=end('E'), pill='ADA DALAM BUKU NI', pages=[dict(src=f'{AS}/page3.png', x=300, y=260, w=480, r=-3, at=o('E', 19.35))],
               points=[dict(h='Maksud <b>setiap bacaan</b> solat', top=1060, at=o('E', 19.7))]),
          dict(type='card', a=end('E'), b=end('F'), pill='CONTOH: MASA RUKUK', ar=AR['ruk'], arAt=o('F', 22.5), tr='Maha Suci Allah Yang Maha Agung', trAt=o('F', 26.5)),
          dict(type='text', a=end('F'), b=end('G'), pill='SAMPAI HABIS SOLAT', lines=[dict(top=280, size=105, h='MAIN DENGAN TERJEMAHAN', at=end('F') + .1), dict(top=400, size=140, h='<span class=mk>DALAM HATI</span>', fx='slam', at=o('G', 38.7))],
               chips=[dict(top=640, h='ITULAH KHUSYUK', at=o('G', 39.8), bg='#12a383', col='#fff')]),
          dict(type='book', a=end('G'), b=end('I'), pill='NAK TAHU TERJEMAHANNYA?', pages=[dict(src=f'{AS}/page3.png', x=60, y=270, w=440, r=-6, at=end('G') + .05), dict(src=f'{AS}/page2.png', x=560, y=300, w=440, r=5, at=end('G') + .3)],
               points=[dict(h='Maksud <b>setiap bacaan</b>', top=1000, at=end('G') + .6), dict(h='<b>Bacaan rumi</b> mudah ikut', top=1130, at=end('G') + 1.0)]),
          dict(type='cta', a=end('I'), b=dur, cover=f'{AS}/cover_t.png')]
    return order, dur, vis, sc
def V2():
    order = ['K', 'A', 'B', 'C', 'F', 'J', 'G', 'Hh', 'I']; off, dur, o, end = plan(order)
    vis = [(0, end('K'), 'broll', DO, 17.0), (end('K'), end('B'), 'broll', KB, 1.0), (end('B'), end('C'), 'broll', DO, 8.0),
           (end('C'), end('F'), 'blur', DO, 12.0), (end('F'), end('J'), 'blur', KB, 7.0), (end('J'), end('G'), 'solid', None, 0),
           (end('G'), end('I'), 'broll', DO, 27.0), (end('I'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=end('K'), pill='SOLAT MACAM NAK CEPAT HABIS?', pAt=0, pfx='none', lines=[dict(top=290, size=150, h='SOLAT LAJU?', fx='none', at=0), dict(top=455, size=140, h='<span class=mkr>JANGAN GELUPUR!</span>', fx='slam', shake=1, at=o('K', 60.6))],
               chips=[dict(top=700, h='TENANG SAMPAI SELESAI', at=o('K', 61.5), bg='#12a383', col='#fff')]),
          dict(type='text', a=end('K'), b=end('B'), pill='USTAZ KONGSI', lines=[dict(top=280, size=110, h='CARA PALING MUDAH', at=end('K') + .1), dict(top=410, size=140, h='<span class=mk>NAK KHUSYUK</span>', fx='slam', at=end('K') + .5)],
               chips=[dict(top=640, h='TADABBUR', at=o('B', 6.7)), dict(top=780, h='TAMAKKUN', at=o('B', 7.6), bg='#12a383', col='#fff')]),
          dict(type='text', a=end('B'), b=end('C'), pill='TADABBUR =', lines=[dict(top=280, size=120, h='FAHAM APA', at=end('B') + .1), dict(top=410, size=120, h='<span class=mk>YANG DIBACA</span>', fx='slam', at=o('C', 9.9))]),
          dict(type='card', a=end('C'), b=end('F'), pill='CONTOH: MASA RUKUK', ar=AR['ruk'], arAt=o('F', 22.5), tr='Maha Suci Allah Yang Maha Agung', trAt=o('F', 26.5)),
          dict(type='card', a=end('F'), b=end('J'), pill='DUDUK ANTARA DUA SUJUD', ar=AR['rab'], arSize=110, arAt=o('J', 30.1), tr='Wahai Tuhanku, ampunkan dosaku', trAt=o('J', 32.0)),
          dict(type='book', a=end('J'), b=end('G'), pill='SEMUA ADA DALAM BUKU NI', pages=[dict(src=f'{AS}/page1.png', x=60, y=270, w=440, r=-6, at=end('J') + .05), dict(src=f'{AS}/page3.png', x=560, y=300, w=440, r=5, at=end('J') + .3)],
               points=[dict(h='Kenal <b>tahap khusyuk</b> anda', top=1000, at=end('J') + .7), dict(h='Maksud <b>setiap bacaan</b> solat', top=1130, at=end('J') + 1.4)]),
          dict(type='text', a=end('G'), b=end('I'), pill='SENANG JE SEBENARNYA', lines=[dict(top=280, size=110, h='NAK TAHU TERJEMAHAN', at=end('G') + .1), dict(top=410, size=120, h='<span class=mk>BACAAN SOLAT?</span>', fx='slam', at=o('I', 47.6))]),
          dict(type='cta', a=end('I'), b=dur, cover=f'{AS}/cover_t.png')]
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
                out.append(dict(s=ch[0]['s'], e=round(e, 2), w=[dict(t=x['t'].rstrip(',.'), s=x['s']) for x in ch])); ch = []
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
    fc = (f"[2:a]aresample=44100,volume='if(gte(t,{dur - 3.2:.2f}),0.55,0.16)':eval=frame,afade=t=in:d=0.8,afade=t=out:st={dur - 1.2:.2f}:d=1.2,atrim=0:{dur}[m];"
          f"[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a];"
          f"[0:v][3:v]overlay=0:0:format=auto,format=yuv420p[v]")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/bg.mp4', '-i', f'{B}/voice.wav', '-i', MUSIC, '-i', f'{B}/ov.mov', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-t', str(dur), '-movflags', '+faststart', f'{H}/khusyuk-broll-{v}.mp4')
    print(f'OK {v} {dur}s', flush=True)
if __name__ == '__main__':
    for v in (['v1', 'v2'] if sys.argv[1] == 'all' else [sys.argv[1]]): build(v, sys.argv[3] if len(sys.argv) > 3 else None)
