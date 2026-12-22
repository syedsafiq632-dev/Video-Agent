# 5 video Khusyuk versi Singapura — motion graphic HyperFrames.
# Usage: python3 sg.py <n>   (perlukan v<n>/vo.mp3 dan v<n>/stt.json dari ElevenLabs Scribe)
import html, json, re, sys, os
n = sys.argv[1]
BG = {"warm": "radial-gradient(circle at 50% 40%,#FFE7C2,#F2B880 60%,#C9774A)",
      "red": "radial-gradient(circle at 50% 40%,#7A1C1C,#3A0A0A 70%,#160303)",
      "dark": "radial-gradient(circle at 50% 40%,#2B2B2B,#0D0D0D)",
      "green": "radial-gradient(circle at 50% 40%,#1F6B4E,#0B3A2A 70%,#062419)",
      "sg": "radial-gradient(circle at 50% 35%,#E8353B,#9E1B22 65%,#5A0C11)"}
# (latar, tag, tajuk besar, ikon[(emoji,x,y,saiz)], jenis khas)
V = {
"1": dict(text="Warga Singapura... takbir je, fikiran dah melayang? Kerja, anak, telefon. Ramai rasa solat dah jadi rutin, tapi hati tak hadir. Buku Membina Khusyuk Yang Sempurna bantu kita faham bacaan, hadirkan hati, dan tingkatkan fokus dalam solat. Kini dihantar terus ke Singapura. Satu buku, tiga puluh dolar sahaja. Layari panduanumat dot com sekarang.",
  S=[("sg", "🇸🇬 WARGA SINGAPURA", "TAKBIR JE...<br>FIKIRAN MELAYANG?", [("🧠", 540, 1000, 300)], None),
     ("red", "GANGGUAN", "KERJA. ANAK.<br>TELEFON.", [("💼", 260, 1000, 200), ("👶", 540, 1000, 200), ("📱", 820, 1000, 200)], None),
     ("dark", "RUTIN", "HATI<br>TAK HADIR", [("😶", 540, 1000, 320)], None),
     ("green", "BUKU KHUSYUK", "", [], "cover"),
     ("sg", "🇸🇬 PENGHANTARAN", "TERUS KE<br>SINGAPURA", [("📦", 400, 1020, 260), ("✈️", 720, 900, 200)], None),
     ("green", "HARGA", "", [], "p1"),
     ("green", "DAPATKAN SEKARANG", "", [], "cta")]),
"2": dict(text="Ramai ingat, nak khusyuk kena paksa diri untuk fokus. Sebenarnya, khusyuk bermula bila hati benar-benar faham siapa yang kita hadap, dan kenapa kita berdiri di hadapan-Nya. Inilah yang dikupas dalam buku Membina Khusyuk Yang Sempurna. Bukan sekadar teknik, tapi kembara hati. Warga Singapura, kini boleh dapatkan terus. Bermula tiga puluh dolar. Layari panduanumat dot com.",
  S=[("dark", "MITOS", "PAKSA DIRI<br>UNTUK FOKUS?", [("❌", 540, 1020, 300)], None),
     ("warm", "FAKTA", "BERMULA<br>DENGAN HATI", [("💗", 540, 960, 300)], None),
     ("green", "BUKU KHUSYUK", "", [], "cover"),
     ("warm", "KEMBARA HATI", "BUKAN SEKADAR<br>TEKNIK", [("🧭", 540, 1000, 280)], None),
     ("sg", "🇸🇬 WARGA SINGAPURA", "DAPATKAN<br>TERUS", [("📦", 540, 1000, 280)], None),
     ("green", "HARGA", "", [], "p1"),
     ("green", "DAPATKAN SEKARANG", "", [], "cta")]),
"3": dict(text="Dah bertahun-tahun solat, tapi masih susah nak khusyuk? Buku ni bukan untuk yang baru belajar solat sahaja. Ia untuk kita yang dah lama solat, tapi nak lebih menghayati setiap bacaan. Tak perlu baca dari awal sampai habis. Pilih bahagian yang kita nak baiki. Buku Membina Khusyuk Yang Sempurna, kini dihantar terus ke Singapura. Layari panduanumat dot com.",
  S=[("dark", "JUJUR", "BERTAHUN SOLAT,<br>SUSAH KHUSYUK?", [("⏳", 540, 1000, 300)], None),
     ("warm", "BUKAN UNTUK", "BUKAN UNTUK<br>PEMULA SAHAJA", [("🙋", 540, 1000, 280)], None),
     ("warm", "UNTUK KITA", "HAYATI SETIAP<br>BACAAN", [("📖", 540, 1000, 280)], None),
     ("green", "MUDAH", "TAK PERLU<br>BACA SEMUA", [("✅", 540, 1000, 260)], None),
     ("green", "PILIH BAB", "PILIH BAHAGIAN<br>NAK BAIKI", [("👉", 360, 1000, 220), ("📑", 700, 1000, 240)], None),
     ("sg", "🇸🇬 PENGHANTARAN", "", [], "cover"),
     ("green", "DAPATKAN SEKARANG", "", [], "cta")]),
"4": dict(text="Nak hadiahkan sesuatu yang bermakna untuk keluarga? Buku Membina Khusyuk Yang Sempurna kini ada tiga pakej untuk warga Singapura. Pakej satu, satu buku, tiga puluh dolar. Pakej dua, dua buku, percuma buku doa, empat puluh sembilan dolar sembilan puluh sen. Pakej tiga, empat buku dan buku doa, enam puluh sembilan dolar sembilan puluh sen. Isi buku sama, pilih ikut keperluan. Layari panduanumat dot com.",
  S=[("warm", "HADIAH", "HADIAH YANG<br>BERMAKNA", [("🎁", 540, 1000, 320)], None),
     ("sg", "🇸🇬 3 PAKEJ", "", [], "cover"),
     ("green", "PAKEJ 1", "", [], "k1"),
     ("green", "PAKEJ 2 · BESTSELLER", "", [], "k2"),
     ("green", "PAKEJ 3 · PREMIUM", "", [], "k3"),
     ("warm", "PILIH IKUT KEPERLUAN", "ISI BUKU<br>SAMA", [("👤", 300, 1000, 200), ("👫", 540, 1000, 200), ("👨‍👩‍👧‍👦", 800, 1000, 200)], None),
     ("green", "DAPATKAN SEKARANG", "", [], "cta")]),
"5": dict(text="Cuba jawab dengan jujur. Solat tadi, ingat tak surah apa yang kita baca? Rakaat berapa tadi? Hati ada, atau fikiran melayang? Kalau susah nak jawab, kita tak keseorangan. Buku Membina Khusyuk Yang Sempurna bantu kita faham bacaan dan hadirkan hati dalam solat. Kini dihantar terus ke Singapura, boleh bayar bila barang sampai. Layari panduanumat dot com.",
  S=[("dark", "UJI DIRI", "JAWAB<br>JUJUR", [("🤔", 540, 1000, 300)], None),
     ("red", "SOALAN 1", "SURAH APA<br>TADI?", [("📖", 540, 1000, 280)], None),
     ("red", "SOALAN 2", "RAKAAT<br>BERAPA?", [("3️⃣", 400, 1000, 200), ("4️⃣", 680, 1000, 200)], None),
     ("red", "SOALAN 3", "HATI ADA?", [("💭", 540, 1000, 300)], None),
     ("warm", "TAK KESEORANGAN", "KITA TAK<br>KESEORANGAN", [("🤝", 540, 1000, 300)], None),
     ("green", "BUKU KHUSYUK", "", [], "cover"),
     ("sg", "🇸🇬 SINGAPURA", "BAYAR BILA<br>SAMPAI", [("📦", 400, 1000, 240), ("💵", 700, 1000, 220)], None),
     ("green", "DAPATKAN SEKARANG", "", [], "cta")]),
}[n]
GOLD = {"khusyuk", "singapura", "hati", "fokus", "solat", "dolar", "pakej", "percuma", "panduanumat.com", "bacaan", "rutin", "jujur", "hadiah", "hadirkan", "melayang"}
os.chdir(f"v{n}")
stt = [w for w in json.load(open("stt.json"))["words"] if w.get("type") == "word"]
DUR = round(stt[-1]["end"] + 1.2, 2)
sents = re.split(r"(?<=[.?!])\s+(?=[A-Z])", V["text"])
assert len(sents) == len(V["S"]), (len(sents), len(V["S"]))
toks = V["text"].split(); N, M = len(toks), len(stt)
t_of = lambda i: stt[min(M - 1, round(i * M / N))]["start"]   # masa perkataan skrip ke-i (jajaran nisbah)
starts, k = [], 0
for s in sents:
    starts.append(0 if k == 0 else round(t_of(k) - 0.1, 2)); k += len(s.split())
el, js = [], []
def pop(sel, t, extra=""):
    js.append(f'tl.fromTo("{sel}",{{scale:0,opacity:0{extra}}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2.2)"}},{t:.2f});')
for i, (bg, tag, head, icons, kind) in enumerate(V["S"]):
    s = starts[i]; e = starts[i + 1] if i + 1 < len(starts) else DUR; d = e - s; inner = []
    if head:
        inner.append(f'<div class="head" id="h{i}">{head}</div>')
        js.append(f'tl.fromTo("#h{i}",{{y:60,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{s + .05:.2f});')
    for j, (ic, x, y, sz) in enumerate(icons):
        inner.append(f'<div class="ic" id="i{i}_{j}" style="left:{x}px;top:{y}px;font-size:{sz}px">{ic}</div>')
        pop(f"#i{i}_{j}", s + .15 + j * .25, ",rotation:-20")
        js.append(f'tl.to("#i{i}_{j}",{{y:-25,duration:1.1,yoyo:true,repeat:{max(1, int(d / 1.1))},ease:"sine.inOut"}},{s + .6 + j * .25:.2f});')
    if kind == "cover":
        inner.append(f'<img class="cov" id="cv{i}" src="assets/cover.png"><div class="sub" id="sb{i}">Membina Khusyuk Yang Sempurna</div>')
        js.append(f'tl.fromTo("#cv{i}",{{scale:.2,rotation:-15,opacity:0}},{{scale:1,rotation:0,opacity:1,duration:.7,ease:"back.out(1.7)"}},{s + .1:.2f});')
        js.append(f'tl.to("#cv{i}",{{scale:1.05,duration:1.2,yoyo:true,repeat:{max(1, int(d / 1.2))},ease:"sine.inOut"}},{s + .9:.2f});')
        pop(f"#sb{i}", s + .6)
    if kind in ("p1", "k1", "k2", "k3"):
        rows = {"p1": ("1 BUKU", "S$30", "Bermula"), "k1": ("1 Buku Khusyuk", "S$30", "PAKEJ 1"),
                "k2": ("2 Buku + Buku Doa PERCUMA", "S$49.90", "PAKEJ 2"), "k3": ("4 Buku + Buku Doa PERCUMA", "S$69.90", "PAKEJ 3")}[kind]
        inner.append(f'<div class="pk" id="pk{i}">{rows[2]}</div><div class="price" id="pr{i}" style="font-size:{220 if len(rows[1]) <= 4 else 160}px">{rows[1]}</div><div class="what" id="wh{i}">{html.escape(rows[0])}</div><img class="mini" id="mn{i}" src="assets/cover.png">')
        pop(f"#pk{i}", s + .05); pop(f"#pr{i}", s + .35); pop(f"#wh{i}", s + .7); pop(f"#mn{i}", s + .9)
        js.append(f'tl.to("#pr{i}",{{scale:1.08,duration:.35,yoyo:true,repeat:3}},{s + 1.2:.2f});')
    if kind == "cta":
        inner.append(f'<img class="cov2" id="c2{i}" src="assets/cover.png"><div class="url" id="u{i}">panduanumat.com</div><div class="ship" id="sh{i}">🇸🇬 Penghantaran terus ke Singapura</div>')
        js.append(f'tl.fromTo("#c2{i}",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},{s + .05:.2f});')
        pop(f"#u{i}", s + .4); pop(f"#sh{i}", s + .8)
        js.append(f'tl.to("#u{i}",{{scale:1.07,duration:.35,yoyo:true,repeat:{max(1, int(d / .7))}}},{s + 1:.2f});')
    el.append(f'<div class="clip scene" id="s{i}" style="background:{BG[bg]}" data-start="{s}" data-duration="{d:.2f}" data-track-index="0">{"".join(inner)}<div class="tag" id="t{i}">{html.escape(tag)}</div></div>')
    js.append(f'tl.fromTo("#t{i}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(3)"}},{s:.2f});')
    if i: js.append(f'tl.fromTo("#flash",{{opacity:.7}},{{opacity:0,duration:.25,immediateRender:false}},{s:.2f});')
    if bg == "red": js.append(f'tl.fromTo("#s{i}",{{x:-14}},{{x:14,duration:.06,repeat:5,yoyo:true,immediateRender:false}},{s:.2f});')
# kapsyen: 2-3 perkataan skrip, masa dari Scribe
caps, cur = [], []
for i, w in enumerate(toks):
    cur.append(i)
    if len(cur) == 3 or w[-1] in ".,?!" or i == N - 1: caps.append(cur); cur = []
def show(ws):
    t = " ".join(toks[i] for i in ws).replace("panduanumat dot com", "panduanumat.com").replace("panduanumat dot", "panduanumat.com")
    t = " ".join(x for x in t.split() if x not in ("com", "com."))
    return " ".join(f"<b>{html.escape(x)}</b>" if x.strip(".,?!").lower() in GOLD else html.escape(x) for x in t.split())
caps = [c for c in caps if [i for i in c if toks[i] not in ("dot", "com.", "com")]]
for k2, c in enumerate(caps):
    s = t_of(c[0]); e = t_of(caps[k2 + 1][0]) if k2 + 1 < len(caps) else DUR
    el.append(f'<div id="c{k2}" class="clip cap" data-start="{s:.2f}" data-duration="{max(.2, e - s):.2f}" data-track-index="3">{show(c)}</div>')
    js.append(f'tl.fromTo("#c{k2}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.16,ease:"power3.out"}},{s:.2f});')
page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Avenir Next","Helvetica Neue",Arial,sans-serif}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.ic{{position:absolute;margin-left:-0.5em;margin-top:-0.5em;line-height:1;filter:drop-shadow(0 18px 24px rgba(0,0,0,.35))}}
.head{{position:absolute;top:320px;left:0;right:0;text-align:center;font-weight:900;font-size:104px;line-height:1.04;color:#fff;-webkit-text-stroke:5px #2a1208;paint-order:stroke fill;text-shadow:0 10px 0 rgba(0,0,0,.35)}}
.tag{{position:absolute;top:150px;left:0;right:0;margin:auto;width:max-content;background:rgba(0,0,0,.72);color:#fff;font-weight:900;font-size:42px;letter-spacing:3px;padding:14px 30px;border-radius:12px;border:3px solid #F5C542}}
.cov{{position:absolute;left:50%;top:300px;width:560px;margin-left:-280px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))}}
.sub{{position:absolute;top:1170px;left:0;right:0;text-align:center;font-weight:900;font-size:58px;color:#FFD43B;-webkit-text-stroke:3px #062419;paint-order:stroke fill}}
.cov2{{position:absolute;left:50%;top:280px;width:480px;margin-left:-240px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))}}
.url{{position:absolute;top:1030px;left:0;right:0;margin:auto;width:max-content;font-weight:900;font-size:72px;color:#0B3A2A;background:linear-gradient(180deg,#FFE27A,#F5B700);padding:18px 44px;border-radius:24px;border:6px solid #fff}}
.ship{{position:absolute;top:1200px;left:0;right:0;text-align:center;font-weight:800;font-size:46px;color:#fff}}
.pk{{position:absolute;top:300px;left:0;right:0;text-align:center;font-weight:900;font-size:80px;color:#fff;letter-spacing:4px}}
.price{{position:absolute;top:420px;left:0;right:0;margin:auto;width:max-content;font-weight:900;font-size:220px;color:#0B3A2A;background:linear-gradient(180deg,#FFE27A,#F5B700);padding:0 50px;border-radius:30px;border:8px solid #fff}}
.what{{position:absolute;top:780px;left:60px;right:60px;text-align:center;font-weight:900;font-size:64px;color:#FFD43B;-webkit-text-stroke:3px #062419;paint-order:stroke fill}}
.mini{{position:absolute;left:50%;top:900px;width:260px;margin-left:-130px;transform:rotate(-6deg);filter:drop-shadow(0 20px 30px rgba(0,0,0,.6))}}
.cap{{position:absolute;bottom:290px;left:60px;right:60px;z-index:7;text-align:center;color:#fff;font-weight:900;font-size:72px;line-height:1.12;-webkit-text-stroke:4px #000;paint-order:stroke fill;text-shadow:0 6px 0 #000}}
.cap b{{color:#FFD43B}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:8}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{chr(10).join(el)}
<div id="flash"></div>
<audio id="vo" src="assets/vo.mp3" data-start="0" data-duration="{DUR}" data-track-index="9"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
open("index.html", "w").write(page)
print(f"v{n}: {len(sents)} babak, {len(caps)} kapsyen, {DUR}s, babak mula {starts}")
