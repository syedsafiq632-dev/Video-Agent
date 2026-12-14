# Upgrade video testimoni Arif (buku Khusyuk): hook baru, kad doa, b-roll, karaoke, lagu, CTA beg kuning
# Usage: python3 build.py [preview "t1,t2"]
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..')
UP = '/root/.claude/uploads/e0ba40c1-2c4a-5e16-9af9-e71d799c13ce'
SRC = f'{UP}/1a8ab5a7-arif_1_.mp4'
pick = lambda p: [f'{UP}/{f}' for f in os.listdir(UP) if f.startswith(p)][0]
KB, DO, SJ, NG = pick('a0831f39'), pick('c88af776'), pick('10f3235d'), pick('6b83e82d')
MUSIC = f'{ROOT}/projects/ustaz-v4/build/music.mp3'
AS = f'file://{ROOT}/projects/khusyuk-sempurna/assets'
W = [w for w in json.load(open(f'{H}/stt.json'))['words'] if w['type'] == 'word']
SEG = dict(K=(27.25, 33.6), Dz=(0.0, 27.25), M=(33.6, 36.1), I=(36.1, 41.5), C=(41.5, 46.9))
ORDER = ['K', 'Dz', 'M', 'I', 'C']; PAD = 2.6
off = {}; t = 0
for k in ORDER: off[k] = t; t += SEG[k][1] - SEG[k][0]
DUR = round(t + PAD, 2)
o = lambda k, s: round(off[k] + s - SEG[k][0], 2); end = lambda k: round(off[k] + SEG[k][1] - SEG[k][0], 2)
L = [(0.0, 4.75, 'رَبِّ اغْفِرْ لِي', 'RABBIGHFIRLI'), (4.75, 8.1, 'وَارْحَمْنِي', 'WARHAMNI'), (8.1, 11.75, 'وَاجْبُرْنِي', 'WAJBURNI'), (11.75, 15.0, 'وَارْفَعْنِي', "WARFA'NI"),
     (15.0, 18.3, 'وَارْزُقْنِي', 'WARZUQNI'), (18.3, 21.4, 'وَاهْدِنِي', 'WAHDINI'), (21.4, 24.3, 'وَعَافِنِي', "WA'AFINI"), (24.3, 27.25, 'وَاعْفُ عَنِّي', "WA'FU 'ANNI")]
BR = [None, (DO, 0.5), None, (KB, 1.0), None, (NG, 3.0), None, (DO, 26.0)]
OS = [2.0, None, 9.0, None, 16.0, None, 22.0, None]
vis = [(0, 2.6, 'broll', SJ, 24.6), (2.6, end('K'), 'orig', SRC, 1.0)]
for i, (a, b, *_) in enumerate(L):
    A, Bb = o('Dz', a), o('Dz', b)
    vis.append((A, Bb, 'broll', *BR[i]) if BR[i] else (A, Bb, 'orig', SRC, OS[i]))
vis += [(end('Dz'), end('M'), 'orig', SRC, 28.0), (end('M'), end('I'), 'orig', SRC, 36.0), (end('I'), end('C'), 'orig', SRC, 41.5), (end('C'), DUR, 'solid', None, 0)]
sc = [dict(type='text', a=0, b=end('K'), pill='KISAH SEBENAR', pAt=0, pfx='none', lines=[dict(top=290, size=150, h='UMUR 40 TAHUN', fx='none', at=0), dict(top=450, size=130, h='<span class=mk>BARU BOLEH BACA</span>', fx='slam', at=o('K', 29.1))],
           chips=[dict(top=640, h='DOA DUDUK ANTARA DUA SUJUD', fs=56, at=o('K', 29.9), bg='#fff'), dict(top=780, h='RUMI + TERJEMAHAN', at=o('K', 31.5), bg='#12a383', col='#fff')]),
      dict(type='doa', a=end('K'), b=end('Dz'), items=[dict(a=o('Dz', a), b=o('Dz', b), ar=ar, r=r) for a, b, ar, r in L]),
      dict(type='text', a=end('Dz'), b=end('M'), pill='ALHAMDULILLAH', lines=[dict(top=290, size=130, h='BARU FAHAM', at=end('Dz') + .1), dict(top=440, size=120, h='<span class=mkg>MAKNA YANG DIBACA</span>', fx='slam', at=o('M', 34.7))]),
      dict(type='text', a=end('M'), b=end('I'), pill='ISI BUKU NI', lines=[],
           chips=[dict(top=240, h='✓ FOKUS KHUSYUK DALAM SOLAT', fs=56, at=o('I', 37.1), bg='#fff'), dict(top=380, h='✓ PUNCA SOLAT TAK KHUSYUK', fs=56, at=o('I', 39.8), bg='#ff3b3b', col='#fff')]),
      dict(type='text', a=end('I'), b=end('C'), pill='HARGA?', lines=[dict(top=290, size=140, h='INGAT MAHAL?', at=o('C', 41.8)), dict(top=450, size=130, h='<span class=mk>CHECK SENDIRI!</span>', fx='slam', at=o('C', 44.2))],
           chips=[dict(top=650, h='TEKAN BEG KUNING', at=o('C', 45.1))]),
      dict(type='cta2', a=end('C'), b=DUR, cover=f'{AS}/cover_t.png')]
def chunks():
    out = []
    for k in ORDER:
        a, b = SEG[k]; t0 = off[k]; ch = []
        ws = [dict(t=w['text'].replace('ii', 'i'), s=round(w['start'] - a + t0, 2), e=round(w['end'] - a + t0, 2)) for w in W if a <= w['start'] < b - .05]
        for i, w in enumerate(ws):
            ch.append(w); last = i == len(ws) - 1
            if len(ch) >= 3 or last or w['t'][-1] in '.?,!':
                e = min(ws[i + 1]['s'] if not last else b - a + t0, ch[-1]['e'] + .5)
                out.append(dict(s=ch[0]['s'], e=round(e, 2), w=[dict(t=x['t'].rstrip(',.'), s=x['s']) for x in ch])); ch = []
    return out
def run(*a): subprocess.run(a, check=True)
def main(prev=None):
    B = f'{H}/build'
    cfg = dict(scenes=sc, chunks=chunks(), dur=DUR)
    s = open(f'{H}/overlay.html').read().replace('/*FONTS*/', open(f'{ROOT}/projects/ustaz-anim6/fonts.css.txt').read())
    open(f'{B}/ov.html', 'w').write(s.replace('../../node_modules', f'file://{ROOT}/node_modules').replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False)))
    parts = []
    for i, (a, b, kind, src, ss) in enumerate(vis):
        d = round(b - a, 3); o_ = f'{B}/bg{i}.mp4'; parts.append(o_)
        if kind == 'solid': run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x0d2b2a:s=1080x1920:r=30:d={d}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', o_); continue
        if kind == 'orig':  # zoom ke dalam, buang kapsyen asal di atas (tag creator di bawah dikekalkan)
            f = f"crop=436:776:70:248,scale=w='trunc(1080*(1+0.06*t/{d})/2)*2':h='trunc(1920*(1+0.06*t/{d})/2)*2':eval=frame:flags=lanczos,crop=1080:1920:(in_w-1080)/2:in_h-1920,unsharp=5:5:0.6,setsar=1"
        else:
            f = f"scale=w='trunc(1080*(1+0.08*t/{d})/2)*2':h='trunc(1920*(1+0.08*t/{d})/2)*2':eval=frame,crop=1080:1920,setsar=1" + (',boxblur=22:2,eq=brightness=-0.12' if kind == 'blur' else ',eq=saturation=1.08')
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', src, '-vf', f + ',fps=30,tpad=stop_mode=clone:stop_duration=3', '-t', str(d), '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', o_)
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
    for i, k in enumerate(ORDER):
        a, b = SEG[k]; o_ = f'{B}/a{i}.wav'; ap.append(o_); ln = b - a
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(ln), '-i', SRC, '-af', f'aresample=44100,afade=t=in:d=0.03,afade=t=out:st={ln - .06}:d=0.06', '-ac', '2', o_)
    open(f'{B}/al.txt', 'w').write(''.join(f"file '{x}'\n" for x in ap))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/al.txt', '-af', f'apad,atrim=0:{DUR}', '-ar', '44100', f'{B}/voice.wav')
    fc = (f"[2:a]aresample=44100,volume='if(gte(t,{DUR - 2.8:.2f}),0.6,0.22)':eval=frame,afade=t=in:d=0.8,afade=t=out:st={DUR - 1.2:.2f}:d=1.2,atrim=0:{DUR}[m];"
          f"[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.06:ratio=2.5:attack=30:release=400[md];[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a];"
          f"[0:v][3:v]overlay=0:0:format=auto,format=yuv420p[v]")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{B}/bg.mp4', '-i', f'{B}/voice.wav', '-stream_loop', '1', '-i', MUSIC, '-i', f'{B}/ov.mov', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', f'{H}/arif-upgrade.mp4')
    print(f'OK {DUR}s', flush=True)
if __name__ == '__main__': main(sys.argv[2] if len(sys.argv) > 2 else None)
