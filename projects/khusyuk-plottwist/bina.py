# Khusyuk Plot Twist — motion graphic biasa (HyperFrames). Jalankan: python3 bina.py
import html
W = """Perempuan 0 yang .615 lama .871 sujudnya... 1.393 hati 2.798 dia 3.146 yang 3.344 paling 3.518 tenang 3.855 dalam 4.284 rumah 4.586 tu. 4.969
Anak 5.793 menangis, 6.084 dia 6.711 tak 6.85 marah. 7.001 Dia 8.069 peluk 8.255 dulu. 8.522 Suami 9.462 pun 9.81 cakap, 9.961 "Aku 10.461 nak 10.82 tenang 10.937 macam 11.25 kau." 11.668
Tapi 12.701 kalau 13.096 kau... 13.41 takbir 13.967 je, 14.524 fikiran 15.081 dah 15.72 sampai 15.859 dapur. 16.184 Rukuk, 17.229 teringat 17.728 kain 18.123 tak 18.344 angkat. 18.46
Salam, 19.272 terus 19.853 lupa 20.108 rakaat 20.422 berapa. 20.758 Patutlah 21.908 lepas 22.442 solat, 22.755 hati 23.185 masih 23.429 serabut. 23.684
Bukan 24.868 sebab 25.17 kau 25.449 sibuk. 25.577 Ada 26.273 sebab 26.517 lain 26.947 yang 27.214 ramai 27.341 tak 27.597 sedar. 27.748 Benda 28.618 ni 29.013 semua 29.268 dikupas 29.524 dalam 30 buku 30.244 Khusyuk. 30.569
Ringkas, 31.73 praktikal, 32.751 siap 33.994 solusi 34.853 dan 35.515 doa 35.712 untuk 36.35 setiap 36.722 masalah. 37.186 Malam 38.638 tu, 39.102 bukan 39.439 suami 39.799 je 40.193 yang 40.321 intai. 40.518
Anak 41.331 dia 41.668 datang 41.807 sendiri, 42.155 bentang 43.131 sejadah 43.572 sebelah. 43.99 Semua 45.186 ni 45.592 ada 45.894 dalam 46.172 buku 46.439 Khusyuk. 46.718 Tekan 47.693 beg 48.146 kuning. 48.309""".split()
words = [(W[i], float(W[i + 1])) for i in range(0, len(W), 2)]
GOLD = {"sujudnya", "tenang", "peluk", "dapur", "kain", "rakaat", "serabut", "sibuk", "sedar", "khusyuk", "solusi", "doa",
        "sendiri", "sejadah", "tekan", "beg", "kuning", "takbir", "marah"}
DUR = 50.0
caps, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    if len(cur) == 3 or w[0][-1] in ".,?!\"" or i == len(words) - 1:
        caps.append(cur); cur = []
# babak: mula, latar, tag, tajuk besar, ikon (emoji) + kedudukan
S = [
 (0, "warm", "LAMA SUJUDNYA", "", [("🧕", 540, 900, 380), ("🤲", 540, 1240, 200), ("🕌", 840, 520, 160), ("✨", 230, 520, 140)]),
 (2.8, "warm", "TENANG", "PALING<br>TENANG", [("💗", 540, 820, 240), ("🏠", 540, 1140, 220)]),
 (5.79, "warm", "SABAR", "DIA PELUK<br>DULU", [("😭", 330, 800, 230), ("🤗", 720, 800, 260)]),
 (9.46, "warm", "BAHASA SENYAP", "AKU NAK TENANG<br>MACAM KAU", [("👨", 330, 980, 230), ("💬", 600, 700, 200), ("🧕", 760, 980, 230)]),
 (12.70, "red", "TAPI KALAU KAU...", "TAKBIR JE...", [("🧠", 540, 840, 260), ("🍳", 260, 560, 170), ("🥘", 820, 560, 170)]),
 (17.23, "red", "LALAI", "RAKAAT<br>BERAPA TADI?", [("👕", 300, 1000, 200), ("3️⃣", 600, 1000, 170), ("❓", 820, 1000, 200)]),
 (21.9, "red", "KOSONG", "MASIH<br>SERABUT", [("😔", 540, 1000, 320), ("🌀", 540, 720, 160)]),
 (24.87, "dark", "BUKAN SEBAB SIBUK", "BUKAN SEBAB<br>SIBUK.", [("❌", 540, 1000, 300)]),
 (28.62, "gold", "BUKU KHUSYUK", "", []),
 (31.73, "gold", "ISI BUKU", "", [("✅", 230, 700, 120), ("✅", 230, 900, 120), ("✅", 230, 1100, 120)]),
 (38.64, "warm", "DIA DATANG SENDIRI", "DIA DATANG<br>SENDIRI", [("🧕", 380, 980, 260), ("👦", 720, 1040, 200), ("🌙", 860, 700, 150)]),
 (45.19, "gold", "TEKAN BEG KUNING", "", []),
]
BG = {"warm": "radial-gradient(circle at 50% 40%,#FFE7C2,#F2B880 60%,#C9774A)", "red": "radial-gradient(circle at 50% 40%,#7A1C1C,#3A0A0A 70%,#160303)",
      "dark": "radial-gradient(circle at 50% 40%,#2B2B2B,#0D0D0D)", "gold": "radial-gradient(circle at 50% 40%,#1F6B4E,#0B3A2A 70%,#062419)"}
el, js = [], []
for i, (s, bg, tag, head, icons) in enumerate(S):
    e = S[i + 1][0] if i + 1 < len(S) else DUR
    d = e - s
    inner = []
    if head: inner.append(f'<div class="head" id="h{i}">{head}</div>')
    for j, (ic, x, y, sz) in enumerate(icons):
        inner.append(f'<div class="ic" id="i{i}_{j}" style="left:{x}px;top:{y}px;font-size:{sz}px">{ic}</div>')
        js.append(f'tl.fromTo("#i{i}_{j}",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:.45,ease:"back.out(2.5)"}},{s + .1 + j * .25:.2f});')
        js.append(f'tl.to("#i{i}_{j}",{{y:-25,duration:1.2,yoyo:true,repeat:{max(1, int(d / 1.2))},ease:"sine.inOut"}},{s + .6 + j * .25:.2f});')
    if i == 8:  # buku masuk
        inner.append('<img id="cov" src="assets/cover.png">')
        js.append(f'tl.fromTo("#cov",{{scale:.2,rotation:-15,opacity:0}},{{scale:1,rotation:0,opacity:1,duration:.7,ease:"back.out(1.7)"}},{s + .1});')
        js.append(f'tl.to("#cov",{{scale:1.06,duration:1.2,yoyo:true,repeat:1,ease:"sine.inOut"}},{s + .9});')
    if i == 9:  # isi buku (fakta yang ada sahaja)
        for j, t in enumerate(["RINGKAS", "PRAKTIKAL", "SOLUSI + DOA"]):
            inner.append(f'<div class="pt" id="p{j}" style="top:{640 + j * 200}px">{t}</div>')
            js.append(f'tl.fromTo("#p{j}",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.4,ease:"power3.out"}},{[31.73, 32.75, 34.85][j]});')
            js.append(f'tl.fromTo("#i9_{j}",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(3)",immediateRender:false}},{[31.73, 32.75, 34.85][j]});')
    if i == 11:  # CTA
        inner.append('<img id="cov2" src="assets/cover.png"><div id="bag">🛍️ TEKAN BEG KUNING</div>')
        js.append(f'tl.fromTo("#cov2",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},{s + .1});')
        js.append(f'tl.fromTo("#bag",{{scale:0}},{{scale:1,duration:.5,ease:"back.out(2.5)"}},{s + 2.4});')
        js.append(f'tl.to("#bag",{{scale:1.08,duration:.35,yoyo:true,repeat:5}},{s + 3});')
    el.append(f'<div class="clip scene" id="s{i}" style="background:{BG[bg]}" data-start="{s}" data-duration="{d:.2f}" data-track-index="0">{"".join(inner)}<div class="tag" id="t{i}">{html.escape(tag)}</div></div>')
    if head: js.append(f'tl.fromTo("#h{i}",{{y:60,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{s + .05});')
    js.append(f'tl.fromTo("#t{i}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(3)"}},{s});')
    if i: js.append(f'tl.fromTo("#flash",{{opacity:.7}},{{opacity:0,duration:.25,immediateRender:false}},{s});')
    if bg == "red": js.append(f'tl.fromTo("#s{i}",{{x:-14}},{{x:14,duration:.06,repeat:5,yoyo:true,immediateRender:false}},{s});')
for k, c in enumerate(caps):
    s = c[0][1]; e = caps[k + 1][0][1] if k + 1 < len(caps) else DUR
    txt = " ".join(f'<b>{html.escape(w[0])}</b>' if w[0].strip('.,?!"').lower() in GOLD else html.escape(w[0]) for w in c)
    el.append(f'<div id="c{k}" class="clip cap" data-start="{s:.2f}" data-duration="{e - s:.2f}" data-track-index="3">{txt}</div>')
    js.append(f'tl.fromTo("#c{k}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.16,ease:"power3.out"}},{s:.2f});')
page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Avenir Next","Helvetica Neue",Arial,sans-serif}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.ic{{position:absolute;transform-origin:50% 50%;margin-left:-0.5em;margin-top:-0.5em;line-height:1;filter:drop-shadow(0 18px 24px rgba(0,0,0,.35))}}
.head{{position:absolute;top:300px;left:0;right:0;text-align:center;font-weight:900;font-size:110px;line-height:1.02;color:#fff;-webkit-text-stroke:5px #3a1a0a;paint-order:stroke fill;text-shadow:0 10px 0 rgba(0,0,0,.35)}}
.tag{{position:absolute;top:150px;left:0;right:0;margin:auto;width:max-content;background:rgba(0,0,0,.72);color:#fff;font-weight:900;font-size:42px;letter-spacing:3px;padding:14px 30px;border-radius:12px;border:3px solid #F5C542}}
.tag:before{{content:"• ";color:#F5C542}}
#cov{{position:absolute;left:50%;top:48%;width:600px;margin-left:-300px;margin-top:-440px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))}}
#cov2{{position:absolute;left:50%;top:300px;width:520px;margin-left:-260px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))}}
#bag{{position:absolute;top:1130px;left:0;right:0;margin:auto;width:max-content;font-weight:900;font-size:68px;color:#0B3A2A;background:linear-gradient(180deg,#FFE27A,#F5B700);padding:18px 44px;border-radius:24px;border:6px solid #fff}}
.pt{{position:absolute;left:330px;font-weight:900;font-size:90px;color:#FFD43B;-webkit-text-stroke:3px #062419;paint-order:stroke fill}}
.cap{{position:absolute;bottom:300px;left:60px;right:60px;z-index:7;text-align:center;color:#fff;font-weight:900;font-size:74px;line-height:1.12;-webkit-text-stroke:4px #000;paint-order:stroke fill;text-shadow:0 6px 0 #000}}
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
print(len(S), "babak,", len(caps), "kapsyen")
