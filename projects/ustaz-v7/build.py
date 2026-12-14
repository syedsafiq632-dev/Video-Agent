# Ceramah khusyuk (helmet) -> 2 video b-roll + ikon animasi: suara ustaz + b-roll + kad ayat + point buku Khusyuk + karaoke + lagu
# Usage: python3 build.py <v1|v2|all> [preview "t1,t2"]
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..')
UP = '/root/.claude/uploads/e0ba40c1-2c4a-5e16-9af9-e71d799c13ce'
SRC = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('4a821698')][0]   # suara sahaja (visual ceramah tidak digunakan)
KB = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('a0831f39')][0]  # Kaabah 0-11.7
DO = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('c88af776')][0]  # s1 0-7.6 menangis, s2 7.6-11.8 baca buku, s3 11.8-16.7 tangan, s4 16.7-25.1 jemaah, s5 25.1-37 angkat tangan
SJ = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('10f3235d')][0]  # s1 0-15 lelaki sujud, s2 15-24.4 wanita berdoa, s3 24.4-28.6 lelaki duduk berdoa
NG = [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith('6b83e82d')][0]  # wanita menangis di Masjidil Haram (close 2.3-15)
MUSIC = f'{ROOT}/projects/ustaz-v6/build/music.mp3'  # guna semula lagu sedih (0 kredit)
AS = f'file://{ROOT}/projects/khusyuk-sempurna/assets'
W = [w for w in json.load(open(f'{ROOT}/projects/ustaz-v4/stt.json'))['words'] if w['type'] == 'word']
FIX = {'Haa.': '', 'Haa,': '', 'Haa': '', 'Eh.': '', 'Nak,': '', 'dak?': '', 'akad': 'angkat', 'apa': '', 'apa,': '', 'mintak.': 'minta.', 'mintak': 'minta', 'kepujianNya.': 'kepujian-Nya.', 'tadabur': 'tadabbur', 'ard."': 'ardh.'}
AR = dict(waj='وَجَّهْتُ وَجْهِيَ لِلَّذِي فَطَرَ السَّمٰوٰتِ وَالْأَرْضَ', ruk='سُبْحَانَ رَبِّيَ الْعَظِيمِ وَبِحَمْدِهِ')
SEG = dict(A=(1.3, 10.3), A2=(3.25, 7.95), I=(1.3, 2.95), B=(11.95, 16.4), C=(16.75, 23.5), D=(28.55, 35.3), E=(36.25, 44.7), G=(24.15, 26.6), F=(54.45, 57.8),
           H=(65.85, 69.3), J=(45.4, 53.0), K=(59.2, 64.5))
def plan(order, pad=3.5):
    off = {}; t = 0
    for k in order: off[k] = t; t += SEG[k][1] - SEG[k][0]
    o = lambda k, s: round(off[k] + s - SEG[k][0], 2); end = lambda k: round(off[k] + SEG[k][1] - SEG[k][0], 2)
    return off, round(t + pad, 2), o, end
COV = f'{AS}/cover_t.png'
def V1():
    order = ['A', 'B', 'C', 'D', 'E', 'G', 'F']; off, dur, o, end = plan(order)
    vis = [(0, o('A', 5.0), 'broll', DO, 17.0), (o('A', 5.0), end('A'), 'broll', SJ, 1.0), (end('A'), end('B'), 'broll', KB, 0.5), (end('B'), end('C'), 'broll', DO, 26.0),
           (end('C'), o('D', 32.3), 'broll', DO, 7.7), (o('D', 32.3), end('D'), 'broll', SJ, 24.4), (end('D'), end('E'), 'blur', NG, 3.0), (end('E'), end('G'), 'solid', None, 0),
           (end('G'), end('F'), 'broll', NG, 7.0), (end('F'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=end('A'), pill='JUJUR, ANDA PERNAH?', pAt=0, pfx='none', lines=[dict(top=290, size=150, h='TAKBIR JE...', fx='none', at=0), dict(top=450, size=130, h='<span class=mkr>FIKIRAN MELAYANG!</span>', fx='none', shake=1, at=.1)],
               icons=[dict(k='car', x=200, y=820, at=o('A', 5.3)), dict(k='tree', x=880, y=820, at=o('A', 6.3)), dict(k='fuel', x=200, y=1100, at=o('A', 7.4)), dict(k='q', x=880, y=1100, at=o('A', 8.7))]),
          dict(type='text', a=end('A'), b=end('B'), pill='RAHSIA PERTAMA', lines=[dict(top=290, size=120, h='KHUSYUK TU', at=o('B', 13.9)), dict(top=430, size=120, h='<span class=mkg>ALLAH YANG BAGI</span>', fx='slam', at=o('B', 14.9))],
               chips=[dict(top=620, h='MINTA DENGAN ALLAH', at=o('B', 15.7))]),
          dict(type='text', a=end('B'), b=end('C'), pill='TIP 1', lines=[dict(top=290, size=130, h='<span class=mk>BERDOA</span>', fx='pop', at=o('C', 17.9)), dict(top=440, size=110, h='SEBELUM TAKBIR', at=o('C', 17.2))],
               chips=[dict(top=640, h='“YA ALLAH, BERIKAN AKU KHUSYUK”', at=o('C', 18.4), bg='#fff')]),
          dict(type='text', a=end('C'), b=end('D'), pill='TIP 2', lines=[dict(top=290, size=120, h='FAHAMKAN', at=end('C') + .15), dict(top=430, size=120, h='<span class=mk>APA YANG DIBACA</span>', fx='slam', at=o('D', 32.5))],
               chips=[dict(top=620, h='TADABBUR', at=o('D', 32.6), bg='#12a383', col='#fff'), dict(top=760, h='LATIH SELALU!', at=o('D', 34.7))]),
          dict(type='card', a=end('D'), b=end('E'), pill='CONTOH: DOA IFTITAH', ar=AR['waj'], arSize=64, arAt=o('E', 36.3), tr='Ku hadapkan wajahku kepada Allah yang mencipta langit dan bumi', trAt=o('E', 39.7)),
          dict(type='book', a=end('E'), b=end('G'), pill='TIP KHUSYUK DARI ULAMA', pages=[dict(src=f'{AS}/page3.png', x=60, y=270, w=440, r=-6, at=end('E') + .05), dict(src=f'{AS}/page2.png', x=560, y=300, w=440, r=5, at=end('E') + .3)],
               points=[dict(h='Maksud <b>setiap bacaan</b> solat', top=1000, at=end('E') + .6), dict(h='<b>Solusi</b> bila hilang fokus', top=1130, at=end('E') + 1.2)]),
          dict(type='text', a=end('G'), b=end('F'), pill='MAIN DENGAN BACAAN DALAM HATI', lines=[dict(top=290, size=130, h='INSYAALLAH', at=end('G') + .1), dict(top=440, size=150, h='<span class=mkg>KHUSYUK</span>', fx='slam', at=o('F', 57.3))]),
          dict(type='cta', a=end('F'), b=dur, cover=COV)]
    return order, dur, vis, sc
def V2():
    order = ['H', 'I', 'A2', 'B', 'D', 'J', 'K', 'F']; off, dur, o, end = plan(order)
    vis = [(0, end('H'), 'broll', SJ, 2.0), (end('H'), end('A2'), 'broll', DO, 19.0), (end('A2'), end('B'), 'broll', KB, 5.0), (end('B'), o('D', 32.3), 'broll', DO, 7.7),
           (o('D', 32.3), end('D'), 'broll', SJ, 25.0), (end('D'), end('J'), 'blur', SJ, 16.0), (end('J'), end('K'), 'solid', None, 0), (end('K'), end('F'), 'broll', NG, 8.0), (end('F'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=end('H'), pill='SEMUA PERNAH KENA', pAt=0, pfx='none', lines=[dict(top=290, size=150, h='TAKBIR JE...', fx='none', at=0), dict(top=450, size=130, h='<span class=mkr>TERINGAT HELMET!</span>', fx='slam', shake=1, at=o('H', 67.5))],
               icons=[dict(k='helmet', x=860, y=860, at=o('H', 67.6)), dict(k='q', x=220, y=860, at=o('H', 68.3))]),
          dict(type='text', a=end('H'), b=end('A2'), pill='MASALAH RAMAI ORANG', lines=[dict(top=290, size=110, h='MACAM MANA NAK', at=o('I', 1.4)), dict(top=420, size=140, h='<span class=mk>KHUSYUK?</span>', fx='slam', at=o('I', 2.1))],
               icons=[dict(k='car', x=200, y=820, at=o('A2', 5.3)), dict(k='tree', x=880, y=820, at=o('A2', 6.3)), dict(k='fuel', x=200, y=1100, at=o('A2', 7.4)), dict(k='helmet', x=880, y=1100, at=o('A2', 7.7))]),
          dict(type='text', a=end('A2'), b=end('B'), pill='JAWAPAN USTAZ', lines=[dict(top=290, size=120, h='KHUSYUK TU', at=o('B', 13.9)), dict(top=430, size=120, h='<span class=mkg>ALLAH YANG BAGI</span>', fx='slam', at=o('B', 14.9))],
               chips=[dict(top=620, h='MINTA DENGAN ALLAH', at=o('B', 15.7))]),
          dict(type='text', a=end('B'), b=end('D'), pill='CARANYA', lines=[dict(top=290, size=120, h='FAHAMKAN', at=end('B') + .15), dict(top=430, size=120, h='<span class=mk>APA YANG DIBACA</span>', fx='slam', at=o('D', 32.5))],
               chips=[dict(top=620, h='TADABBUR', at=o('D', 32.6), bg='#12a383', col='#fff'), dict(top=760, h='LATIH SELALU!', at=o('D', 34.7))]),
          dict(type='card', a=end('D'), b=end('J'), pill='CONTOH: MASA RUKUK', ar=AR['ruk'], arSize=70, arAt=o('J', 46.2), tr='Maha Suci Tuhanku Yang Maha Agung dan dengan pujian-Nya', trAt=o('J', 48.5)),
          dict(type='book', a=end('J'), b=end('K'), pill='KHUSYUK ADA PERINGKAT', pages=[dict(src=f'{AS}/page1.png', x=60, y=270, w=440, r=-6, at=end('J') + .05), dict(src=f'{AS}/page3.png', x=560, y=300, w=440, r=5, at=end('J') + .3)],
               points=[dict(h='Kenal <b>tahap khusyuk</b> anda', top=1000, at=o('K', 60.7)), dict(h='Maksud <b>setiap bacaan</b> solat', top=1130, at=o('K', 62.4))]),
          dict(type='text', a=end('K'), b=end('F'), pill='MAIN DENGAN BACAAN DALAM HATI', lines=[dict(top=290, size=130, h='INSYAALLAH', at=end('K') + .1), dict(top=440, size=150, h='<span class=mkg>KHUSYUK</span>', fx='slam', at=o('F', 57.3))]),
          dict(type='cta', a=end('F'), b=dur, cover=COV)]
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
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-t', str(dur), '-movflags', '+faststart', f'{H}/khusyuk-helmet-{v}.mp4')
    print(f'OK {v} {dur}s', flush=True)
if __name__ == '__main__':
    for v in (['v1', 'v2'] if sys.argv[1] == 'all' else [sys.argv[1]]): build(v, sys.argv[3] if len(sys.argv) > 3 else None)
