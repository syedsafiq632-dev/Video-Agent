# Khusyuk (ceramah) -> 2 video viral: animasi + suara ustaz + karaoke subtitle + buku Khusyuk RM20.90
# Usage: python3 build.py <v1|v2|all> [preview "t1,t2"]
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..')
SRC = '/root/.claude/uploads/e0ba40c1-2c4a-5e16-9af9-e71d799c13ce/37baa89d-qsSmvsU7i6bQY4630Cs1_NC8cFewV2gI.mp4'
AS = f'file://{ROOT}/projects/khusyuk-sempurna/assets'
W = [w for w in json.load(open(f'{H}/stt.json'))['words'] if w['type'] == 'word']
FIX = {'Haa.': '', 'Haa,': '', 'Haa': '', 'Eh.': '', 'Nak,': '', 'dak?': '', 'akad': 'angkat', 'apa': '', 'apa,': '', 'mintak.': 'minta.', 'mintak': 'minta',
       'kepujianNya.': 'kepujian-Nya.', 'tadabur': 'tadabbur', 'mu': 'kamu', 'Allah': 'Allah'}
KEY = {'khusyuk', 'khusyuk?', 'khusyuk,', 'khusyuk.', 'khusyuk."', 'allah', 'allah.', 'helmet', 'kereta', 'minyak', 'pokok', 'berdoa,', 'tadabbur', 'hati,', 'memadai.'}
AR_WAJ = 'وَجَّهْتُ وَجْهِيَ لِلَّذِي فَطَرَ السَّمٰوٰتِ وَالْأَرْضَ'
AR_SUB = 'سُبْحَانَ رَبِّيَ الْعَظِيمِ وَبِحَمْدِهِ'
def mk(segs, pad):
    off = {}; t = 0
    for k, a, b in segs: off[k] = (t, a); t += b - a
    return off, t + pad
def V1():
    segs = [('A', 1.3, 10.3), ('B', 11.95, 16.4), ('C', 16.75, 23.5), ('D', 28.55, 35.3), ('E', 36.25, 44.7), ('G', 24.15, 26.6), ('F', 54.45, 57.8)]
    off, dur = mk(segs, 3.0); o = lambda k, s: round(off[k][0] + s - off[k][1], 2); end = lambda k: o(k, dict((x[0], x[2]) for x in segs)[k])
    sc = [
     dict(type='title', a=0, b=end('A'), man='distract', pill='JUJUR, ANDA PERNAH?', lines=[dict(top=230, size=120, h='TAKBIR JE...', at=0), dict(top=365, size=130, h='<span class=mk>FIKIRAN MELAYANG!</span>', fx='slam', at=.25)],
          icons=[dict(k='car', x=190, y=700, at=o('A', 5.3)), dict(k='tree', x=890, y=700, at=o('A', 6.3)), dict(k='fuel', x=190, y=1010, at=o('A', 7.4)), dict(k='q', x=890, y=1010, at=o('A', 8.7))]),
     dict(type='title', a=end('A'), b=end('B'), man='heart', pill='RAHSIA PERTAMA', lines=[dict(top=230, size=120, h='KHUSYUK TU', at=o('B', 13.9)), dict(top=365, size=120, h='<span class=mkg>ALLAH YANG BAGI</span>', fx='slam', at=o('B', 14.9))],
          bubble=dict(x=330, y=500, h='Minta dengan Allah', at=o('B', 15.7))),
     dict(type='title', a=end('B'), b=end('C'), man='doa', pill='TIP 1', lines=[dict(top=230, size=120, h='<span class=mk>BERDOA</span>', fx='pop', at=o('C', 17.9)), dict(top=365, size=100, h='SEBELUM TAKBIR', at=o('C', 17.2))],
          bubble=dict(x=170, y=480, h='“Ya Allah, berikan aku khusyuk kali ini”', at=o('C', 18.4))),
     dict(type='title', a=end('C'), b=end('D'), man='none', pill='TIP 2', lines=[dict(top=230, size=120, h='FAHAMKAN', at=end('C')+.15), dict(top=365, size=120, h='<span class=mk>APA YANG DIBACA</span>', fx='slam', at=o('D', 32.5))],
          chips=[dict(h='BACA', x=40, y=640, w=280, at=o('D', 33.4)), dict(h='FAHAM', x=400, y=640, w=280, at=o('D', 33.8)), dict(h='RASA', x=760, y=640, w=280, at=o('D', 34.2), bg='#12a383', col='#fff'),
                 dict(h='LATIH SELALU!', x=240, y=880, w=600, at=o('D', 34.7), bg='#FFD22E'), dict(h='LEPAS BERDOA ✓', x=240, y=1010, w=600, at=o('D', 28.9), bg='#12a383', col='#fff')],
          arrows=[dict(x=325, y=650, at=o('D', 33.7)), dict(x=685, y=650, at=o('D', 34.1))]),
     dict(type='split', a=end('D'), b=end('E'), pill='CONTOH: DOA IFTITAH', ar=AR_WAJ, arSize=62, arAt=o('E', 36.3), tr='Ku hadapkan wajahku kepada Allah yang mencipta langit dan bumi', trAt=o('E', 39.7)),
     dict(type='book', a=end('E'), b=end('G'), pill='TIP KHUSYUK DARI ULAMA', title='ADA DALAM BUKU NI', cover=f'{AS}/cover_t.png', cx=270, cy=330, cw=540),
     dict(type='book', a=end('G'), b=end('F'), pill='SIAP MAKSUD SETIAP BACAAN', pages=[dict(src=f'{AS}/page2.png', x=60, y=300, w=470, r=-6, at=end('G') + .05), dict(src=f'{AS}/page3.png', x=550, y=330, w=470, r=5, at=end('G') + .35)],
          tags=[dict(h='BACAAN RUMI', x=90, y=1080, at=end('G') + 1.0, r=-4), dict(h='+ MAKSUD', x=640, y=1080, at=end('G') + 1.3, bg='#fff', r=4)]),
     dict(type='cta', a=end('F'), b=dur, cover=f'{AS}/cover_t.png')]
    return segs, off, dur, sc
def V2():
    segs = [('H', 65.85, 69.3), ('I', 1.3, 2.95), ('A', 3.25, 7.95), ('B', 11.95, 16.4), ('D', 28.55, 35.3), ('J', 45.4, 53.0), ('K', 59.2, 64.5), ('F', 54.45, 57.8)]
    off, dur = mk(segs, 3.0); o = lambda k, s: round(off[k][0] + s - off[k][1], 2); end = lambda k: o(k, dict((x[0], x[2]) for x in segs)[k])
    sc = [
     dict(type='title', a=0, b=end('H'), man='shock', pill='SEMUA PERNAH KENA', lines=[dict(top=230, size=120, h='TAKBIR JE...', at=0), dict(top=365, size=120, h='<span class=mkr>TERINGAT HELMET!</span>', fx='slam', at=o('H', 67.5))],
          icons=[dict(k='helmet', x=890, y=720, at=o('H', 67.6)), dict(k='q', x=190, y=720, at=o('H', 68.3))]),
     dict(type='title', a=end('H'), b=end('A'), man='distract', pill='MASALAH RAMAI ORANG', lines=[dict(top=230, size=110, h='MACAM MANA NAK', at=o('I', 1.4)), dict(top=360, size=140, h='<span class=mk>KHUSYUK?</span>', fx='slam', at=o('I', 2.1))],
          icons=[dict(k='car', x=190, y=700, at=o('A', 5.3)), dict(k='tree', x=890, y=700, at=o('A', 6.3)), dict(k='fuel', x=190, y=1010, at=o('A', 7.4)), dict(k='helmet', x=890, y=1010, at=o('A', 7.7))]),
     dict(type='title', a=end('A'), b=end('B'), man='heart', pill='JAWAPAN USTAZ', lines=[dict(top=230, size=120, h='KHUSYUK TU', at=o('B', 13.9)), dict(top=365, size=120, h='<span class=mkg>ALLAH YANG BAGI</span>', fx='slam', at=o('B', 14.9))],
          bubble=dict(x=330, y=500, h='Minta dengan Allah', at=o('B', 15.7))),
     dict(type='title', a=end('B'), b=end('D'), man='none', pill='CARANYA', lines=[dict(top=230, size=120, h='FAHAMKAN', at=end('B')+.15), dict(top=365, size=120, h='<span class=mk>APA YANG DIBACA</span>', fx='slam', at=o('D', 32.5))],
          chips=[dict(h='BACA', x=40, y=640, w=280, at=o('D', 33.4)), dict(h='FAHAM', x=400, y=640, w=280, at=o('D', 33.8)), dict(h='RASA', x=760, y=640, w=280, at=o('D', 34.2), bg='#12a383', col='#fff'),
                 dict(h='LATIH SELALU!', x=240, y=880, w=600, at=o('D', 34.7), bg='#FFD22E'), dict(h='LEPAS BERDOA ✓', x=240, y=1010, w=600, at=o('D', 28.9), bg='#12a383', col='#fff')],
          arrows=[dict(x=325, y=650, at=o('D', 33.7)), dict(x=685, y=650, at=o('D', 34.1))]),
     dict(type='split', a=end('D'), b=end('J'), pill='CONTOH: MASA RUKUK', ar=AR_SUB, arSize=70, arAt=o('J', 46.2), tr='Maha Suci Tuhanku Yang Maha Agung dan dengan pujian-Nya', trAt=o('J', 48.5)),
     dict(type='stairs', a=end('J'), b=end('K'), pill='KHUSYUK ADA PERINGKAT', lines=[dict(top=230, size=100, h='TAK PERLU <span class=mk>SEMPURNA</span> DULU', at=end('J') + .2)], pinAt=o('K', 62.4)),
     dict(type='book', a=end('K'), b=end('F'), pill='DIMANA TAHAP ANDA?', pages=[dict(src=f'{AS}/page1.png', x=60, y=300, w=470, r=-6, at=end('K') + .05), dict(src=f'{AS}/page3.png', x=550, y=330, w=470, r=5, at=end('K') + .35)],
          tags=[dict(h='BUKU KHUSYUK', x=90, y=1080, at=end('K') + 1.0, r=-4), dict(h='+ BACAAN RUMI', x=600, y=1080, at=end('K') + 1.3, bg='#fff', r=4)]),
     dict(type='cta', a=end('F'), b=dur, cover=f'{AS}/cover_t.png')]
    return segs, off, dur, sc
def chunks(segs, off, sc):
    out = []
    for k, a, b in segs:
        ws = [w for w in W if a <= w['start'] < b - .05]; t0 = off[k][0]; ch = []
        ws = [dict(t=FIX.get(w['text'], w['text']), s=round(w['start'] - a + t0, 2), e=round(w['end'] - a + t0, 2)) for w in ws]
        ws = [w for w in ws if w['t']]
        for i, w in enumerate(ws):
            ch.append(w); last = i == len(ws) - 1
            if len(ch) >= 3 or last or w['t'].rstrip('"”')[-1] in '.?,!':
                e = min(ws[i + 1]['s'] if not last else b - a + t0, ch[-1]['e'] + .5)
                for x in ch: x['t'] = x['t'].replace('"', '')
                out.append(dict(s=ch[0]['s'], e=round(e, 2), w=[dict(t=x['t'].rstrip(',.'), s=x['s']) for x in ch])); ch = []
    return out
def run(*a): subprocess.run(a, check=True)
def build(v, prev=None):
    segs, off, dur, sc = {'v1': V1, 'v2': V2}[v]()
    B = f'{H}/build/{v}'; os.makedirs(B, exist_ok=True)
    cfg = dict(scenes=sc, chunks=chunks(segs, off, sc), dur=round(dur, 2))
    s = open(f'{H}/engine.html').read().replace('/*FONTS*/', open(f'{ROOT}/projects/ustaz-anim6/fonts.css.txt').read())
    s = s.replace('../../node_modules', f'file://{ROOT}/node_modules').replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False))
    open(f'{B}/story.html', 'w').write(s)
    R = f'{ROOT}/projects/ustaz-anim6/render.js'
    if prev: run('node', R, f'{B}/story.html', 'preview', B, prev); return
    run('node', R, f'{B}/story.html', f'{B}/story.mp4')
    parts = []
    for i, (k, a, b) in enumerate(segs):
        o = f'{B}/a{i}.wav'; parts.append(o); ln = b - a
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(ln), '-i', SRC, '-af', f'aresample=44100,afade=t=in:d=0.03,afade=t=out:st={ln - .06}:d=0.06', '-ac', '2', o)
    open(f'{B}/al.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/al.txt', '-af', f'apad,atrim=0:{dur},loudnorm=I=-14:TP=-1.5', '-ar', '44100', f'{B}/audio.wav')
    mix(v, B, dur)
def mix(v, B, dur):
    # lagu latar (ElevenLabs Music, sekali jana untuk kedua-dua video): perlahan bawah suara, naik masa CTA
    fc = (f"[1:a]aresample=44100,volume='if(gte(t,{dur - 3.2:.2f}),0.55,0.16)':eval=frame,afade=t=in:d=0.8,afade=t=out:st={dur - 1.2:.2f}:d=1.2,atrim=0:{dur}[m];"
          f"[0:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/audio.wav', '-stream_loop', '1', '-i', f'{H}/build/music.mp3', '-filter_complex', fc, '-map', '[a]', '-ar', '44100', f'{B}/mix.wav')
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/story.mp4', '-i', f'{B}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{H}/khusyuk-{v}.mp4')
    print(f'OK {v} {dur:.1f}s', flush=True)
if __name__ == '__main__':
    for v in (['v1', 'v2'] if sys.argv[1] == 'all' else [sys.argv[1]]):
        if len(sys.argv) > 2 and sys.argv[2] == 'mix':
            d = {'v1': V1, 'v2': V2}[v]()[2]; mix(v, f'{H}/build/{v}', d); print('OK mix', v)
        else: build(v, sys.argv[3] if len(sys.argv) > 3 else None)
