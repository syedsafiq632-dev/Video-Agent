# Batal Solat — topik 1 (salah/laju baca Fatihah): suara ceramah (jom_kuliah) + b-roll + raw buku + karaoke + lagu + CTA link/free ebook
# Usage: python3 build.py <v1|v2|all> [preview "t1,t2"]
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..')
UP = '/root/.claude/uploads/e0ba40c1-2c4a-5e16-9af9-e71d799c13ce'
pick = lambda p: [f'{UP}/{f}' for f in sorted(os.listdir(UP)) if f.startswith(p)][0]
book = lambda n: sorted(f'{UP}/{f}' for f in os.listdir(UP) if f.endswith(f'IMG_{n}.mp4'))[0]
SRC = pick('e30f5d09')                       # suara ceramah sahaja (visual & nama tidak digunakan)
QR, TOP, QP, OLD = pick('6b307008'), pick('f7986be5'), pick('ec91c80d'), pick('723655ca')   # Quran dibelek, atas: baca Quran, penunjuk atas mushaf, pak cik baca
JM, QC, JS = pick('486ff818'), pick('2bcce6f2'), pick('681ea375')                            # jemaah rukuk/sujud, close-up mushaf, jemaah berdiri
# (4f1e9c2a ada logo pihak lain sepanjang klip -> tidak digunakan)
MUSIC = f'{H}/build/music.mp3'
COVER = f'file://{ROOT}/projects/menangis-solat/assets/cover.png'
W = [w for w in json.load(open(f'{ROOT}/projects/ustaz-anim6/stt2.json'))['words'] if w['type'] == 'word']
FIX = {'kerama,': 'keromo,', '4': 'fardu', 'duain.': 'ain.', 'Haaa.': '', 'Eh.': '', 'salata': 'solata', 'filati': '', 'bil': '', 'fatihati': '', 'lil': '', 'kitab.': 'kitab.', 'wa': ''}
HAD = 'لَا صَلَاةَ لِمَنْ لَمْ يَقْرَأْ بِفَاتِحَةِ الْكِتَابِ'
SEG = dict(a=(0.5, 10.05), b=(15.5, 24.6), c=(37.4, 42.8), d=(26.3, 29.3), e=(54.0, 55.65), f=(48.4, 51.75), g=(42.95, 48.35), a2=(0.5, 6.0), a3=(7.3, 10.05), d2=(31.3, 35.3))
def plan(order, pad=3.6):
    off = {}; t = 0
    for k in order: off[k] = t; t += SEG[k][1] - SEG[k][0]
    o = lambda k, s: round(off[k] + s - SEG[k][0], 2); end = lambda k: round(off[k] + SEG[k][1] - SEG[k][0], 2)
    return off, round(t + pad, 2), o, end
def V1():
    order = ['a', 'b', 'c', 'd', 'e']; off, dur, o, end = plan(order)
    vis = [(0, o('a', 4.0), 'broll', JM, 0.5), (o('a', 4.0), end('a'), 'broll', QP, 2.0), (end('a'), end('b'), 'blur', QC, 1.0),
           (end('b'), end('c'), 'raw', book(7846), 0.5), (end('c'), end('d'), 'raw', book(7851), 0.3), (end('d'), end('e'), 'raw', book(7848), 1.0), (end('e'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=o('a', 6.3), pill='SATU SURAH, FARDU AIN', pAt=0, pfx='none', lines=[dict(top=290, size=140, h='SALAH BACA FATIHAH', fx='none', at=0), dict(top=450, size=140, h='<span class=mkr>SOLAT TAK SAH?</span>', fx='none', shake=1, at=.1)],
               chips=[dict(top=640, h='SIAPA TAK BELAJAR = BERDOSA', fs=52, at=o('a', 2.2), bg='#fff')]),
          dict(type='text', a=o('a', 6.3), b=end('a'), pill='KENAPA?', lines=[dict(top=290, size=120, h='FATIHAH TAK BETUL', at=o('a', 8.1)), dict(top=430, size=130, h='<span class=mkr>TAK SAH SOLAT</span>', fx='slam', shake=1, at=o('a', 9.3))]),
          dict(type='card', a=end('a'), b=end('b'), pill='SABDA NABI S.A.W.', lab1='HADIS', lab2='MAKSUDNYA', ar=HAD, arSize=70, arAt=o('b', 16.2), tr='Tidak sah solat orang yang tidak membaca Al-Fatihah', trAt=o('b', 20.5), src='Hadis riwayat al-Bukhari dan Muslim'),
          dict(type='text', a=end('b'), b=end('c'), pill='TAK PERLU 30 JUZUK', lines=[dict(top=290, size=130, h='1 SURAH JE', at=o('c', 40.1)), dict(top=440, size=130, h='<span class=mk>WAJIB BETUL</span>', fx='slam', at=o('c', 40.9))],
               chips=[dict(top=640, h='✓ SEMAK KESALAHAN ANDA', fs=56, at=o('c', 41.8), bg='#12a383', col='#fff')]),
          dict(type='text', a=end('c'), b=end('d'), pill='BUAT NI BATAL SOLAT ANDA', lines=[dict(top=290, size=130, h='<span class=mk>84 PERKARA</span>', fx='pop', at=end('c') + .3)], chips=[dict(top=470, h='YANG MEMBATALKAN SOLAT', fs=56, at=end('c') + .7, bg='#fff')]),
          dict(type='text', a=end('d'), b=end('e'), pill='ISI KANDUNGAN', lines=[dict(top=290, size=130, h='<span class=mk>JADI BAIK BERGURU</span>', fx='slam', at=o('e', 54.6))]),
          dict(type='cta3', a=end('e'), b=dur, cover=COVER)]
    return order, dur, vis, sc
def V2():
    order = ['f', 'g', 'a2', 'a3', 'c', 'd2', 'e']; off, dur, o, end = plan(order)
    vis = [(0, end('f'), 'broll', QR, 3.0), (end('f'), end('g'), 'broll', TOP, 1.0), (end('g'), end('a2'), 'broll', JS, 1.0), (end('a2'), end('a3'), 'broll', OLD, 0.0),
           (end('a3'), end('c'), 'raw', book(7846), 3.0), (end('c'), o('d2', 33.3), 'raw', book(7851), 0.3), (o('d2', 33.3), end('d2'), 'raw', book(7848), 2.0),
           (end('d2'), end('e'), 'broll', QP, 10.0), (end('e'), dur, 'solid', None, 0)]
    sc = [dict(type='text', a=0, b=end('f'), pill='BELAJAR FATIHAH SENDIRI?', pAt=0, pfx='none', lines=[dict(top=290, size=140, h='HENTAM KEROMO', fx='none', at=0), dict(top=450, size=140, h='<span class=mkr>SALAH = BATAL!</span>', fx='slam', shake=1, at=o('f', 50.6))]),
          dict(type='text', a=end('f'), b=end('g'), pill='TAPI KALAU BERGURU', lines=[dict(top=290, size=110, h='BELUM MAHIR, TERSALAH', at=o('g', 44.4)), dict(top=430, size=140, h='<span class=mkg>DIMAAFKAN</span>', fx='slam', at=o('g', 47.2))]),
          dict(type='text', a=end('g'), b=end('a2'), pill='SATU SURAH, FARDU AIN', lines=[dict(top=290, size=120, h='SIAPA TAK BELAJAR', at=o('a2', 2.2)), dict(top=430, size=140, h='<span class=mkr>BERDOSA</span>', fx='slam', at=o('a2', 3.4))],
               chips=[dict(top=640, h='AL-FATIHAH', at=o('a2', 5.2))]),
          dict(type='text', a=end('a2'), b=end('a3'), pill='SEBAB', lines=[dict(top=290, size=120, h='FATIHAH TAK BETUL', at=o('a3', 8.1)), dict(top=430, size=130, h='<span class=mkr>TAK SAH SOLAT</span>', fx='slam', shake=1, at=o('a3', 9.3))]),
          dict(type='text', a=end('a3'), b=end('c'), pill='TAK PERLU 30 JUZUK', lines=[dict(top=290, size=130, h='1 SURAH JE', at=o('c', 40.1)), dict(top=440, size=130, h='<span class=mk>WAJIB BETUL</span>', fx='slam', at=o('c', 40.9))],
               chips=[dict(top=640, h='✓ SEMAK KESALAHAN ANDA', fs=56, at=o('c', 41.8), bg='#12a383', col='#fff')]),
          dict(type='text', a=end('c'), b=end('d2'), pill='LABUR SIKIT TAK APA', lines=[dict(top=290, size=120, h='HIDUP KITA UNTUK', at=o('d2', 33.3)), dict(top=430, size=150, h='<span class=mk>AKHIRAT</span>', fx='slam', at=o('d2', 34.8))]),
          dict(type='text', a=end('d2'), b=end('e'), pill='NASIHAT USTAZ', lines=[dict(top=290, size=130, h='<span class=mk>JADI BAIK BERGURU</span>', fx='slam', at=o('e', 54.6))]),
          dict(type='cta3', a=end('e'), b=dur, cover=COVER)]
    return order, dur, vis, sc
def chunks(order):
    out = []; t0 = 0
    for k in order:
        a, b = SEG[k]; ch = []
        ws = [dict(t=FIX.get(w['text'], w['text']), s=round(w['start'] - a + t0, 2), e=round(w['end'] - a + t0, 2)) for w in W if a <= w['start'] < b - .05]
        ws = [w for w in ws if w['t']]
        for i, w in enumerate(ws):
            ch.append(w); last = i == len(ws) - 1
            if len(ch) >= 3 or last or w['t'].rstrip('"')[-1] in '.?,!':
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
    parts = []
    for i, (a, b, kind, src, ss) in enumerate(vis):
        d = round(b - a, 3); o_ = f'{B}/bg{i}.mp4'; parts.append(o_)
        if kind == 'solid': run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x120d03:s=1080x1920:r=30:d={d}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', o_); continue
        z = 0.05 if kind == 'raw' else 0.08
        f = (f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=w='trunc(1080*(1+{z}*t/{d})/2)*2':h='trunc(1920*(1+{z}*t/{d})/2)*2':eval=frame,crop=1080:1920,setsar=1"
             + (',boxblur=22:2,eq=brightness=-0.12' if kind == 'blur' else ',eq=saturation=1.08'))
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', src, '-vf', f + ',fps=30,tpad=stop_mode=clone:stop_duration=4', '-t', str(d), '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', o_)
    open(f'{B}/bg.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/bg.txt', '-c', 'copy', f'{B}/bg.mp4')
    if prev:
        run('node', f'{H}/render_alpha.js', f'{B}/ov.html', 'preview', B, prev)
        from PIL import Image
        for t in prev.split(','):
            run('ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', f'{B}/bg.mp4', '-frames:v', '1', f'{B}/bg_{t}.png')
            p = f'{B}/ov_{float(t)}.png' if os.path.exists(f'{B}/ov_{float(t)}.png') else f'{B}/ov_{t}.png'
            bg = Image.open(f'{B}/bg_{t}.png').convert('RGBA'); bg.alpha_composite(Image.open(p).convert('RGBA')); bg.convert('RGB').save(f'{B}/pv_{t}.png')
        return
    run('node', f'{H}/render_alpha.js', f'{B}/ov.html', f'{B}/ov.mov')
    ap = []
    for i, k in enumerate(order):
        a, b = SEG[k]; o_ = f'{B}/a{i}.wav'; ap.append(o_); ln = b - a
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(ln), '-i', SRC, '-af', f'aresample=44100,afade=t=in:d=0.03,afade=t=out:st={ln - .06}:d=0.06', '-ac', '2', o_)
    open(f'{B}/al.txt', 'w').write(''.join(f"file '{x}'\n" for x in ap))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/al.txt', '-af', f'apad,atrim=0:{dur}', '-ar', '44100', f'{B}/voice.wav')
    fc = (f"[2:a]aresample=44100,volume='if(gte(t,{dur - 3.6:.2f}),0.75,0.36)':eval=frame,afade=t=in:d=0.8,afade=t=out:st={dur - 1.2:.2f}:d=1.2,atrim=0:{dur}[m];"
          f"[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.06:ratio=2.2:attack=30:release=400[md];[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a];"
          f"[0:v][3:v]overlay=0:0:format=auto,format=yuv420p[v]")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/bg.mp4', '-i', f'{B}/voice.wav', '-i', MUSIC, '-i', f'{B}/ov.mov', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-t', str(dur), '-movflags', '+faststart', f'{H}/batal-fatihah-{v}.mp4')
    print(f'OK {v} {dur}s', flush=True)
if __name__ == '__main__':
    for v in (['v1', 'v2'] if sys.argv[1] == 'all' else [sys.argv[1]]): build(v, sys.argv[3] if len(sys.argv) > 3 else None)
