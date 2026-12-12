# Jana SOP jenis video (HTML -> PDF). Usage: python3 build_sop.py
import os, subprocess, html
H = os.path.dirname(os.path.abspath(__file__))
E = html.escape
SOPS = [
 dict(k='A', name='Motion Graphic + Suara AI', tag='Paling mudah · Tiada klip luar',
  bila='Bila tiada klip ceramah. Semua visual dibuat sendiri (teks, ikon, kad ✓/✗, cover buku) dan dibaca oleh suara AI.',
  contoh='Menangis Ketika Solat (draf 2) · 40 saat',
  frames=['Hook', 'Pain', 'Point', 'Solution', '1 daripada 84', 'Offer'],
  struct=[('HOOK', '0–4s', 'Soalan cepu emas: "Tengah solat, tiba-tiba menangis… batal tak?"', 'Teks besar + ikon'),
          ('PAIN', '4–10s', 'Ramai tak tahu… solat mungkin tak sah', 'Teks amaran'),
          ('POINT', '10–21s', 'Fakta hukum (mazhab Syafie)', 'Kad ✓ TAK BATAL / ✗ BOLEH BATAL'),
          ('SOLUTION', '21–31s', '3 tip + "ini baru 1 daripada 84 perkara"', 'Senarai tip, cover buku'),
          ('OFFER', '31–40s', 'Harga, COD, ebook percuma, "tekan beg kuning"', 'Harga coret + butang')],
  bahan=['Topik / angle (dari landing page)', 'Fakta hukum yang tepat (no. perkara dalam buku)', 'Gambar cover buku', 'Harga & tawaran semasa'],
  arahan='/buat-video → "Buat video motion graphic angle [topik], struktur Hook–Pain–Point–Solution–Offer, guna suara AI."'),
 dict(k='B', name='Klip Ceramah + Suara AI Terangkan Buku', tag='Ustaz di depan · AI di belakang',
  bila='Bila ada klip ceramah yang menjawab soalan dengan jelas. Ustaz bina kepercayaan, suara AI terangkan buku.',
  contoh='Baca Fatihah Dalam Hati · 58 saat  |  Fatihah Tak Betul v1 · 51 saat',
  frames=['Hook ceramah', 'Isi ceramah', 'Tajuk buku', 'Isi kandungan', 'Perkara berkaitan', 'Isi buku', 'Offer'],
  struct=[('HOOK', '0–3s', 'Soalan dari ceramah ("Boleh tak baca Fatihah dalam hati?")', 'Ustaz + caption hook kekal di atas'),
          ('ISI USTAZ', '3–33s', '3–5 potongan paling tajam (hadis, hukum, ayat "tak sah")', 'Ustaz + subtitle'),
          ('RAW BUKU', '33–51s', 'Suara AI: tajuk buku → isi kandungan → perkara no. X → isi buku', 'Klip raw buku + label kuning'),
          ('OFFER', '51–58s', 'Suara AI: harga, COD, tekan beg kuning', 'Cover + kad harga')],
  bahan=['Fail video ceramah (bukan link YouTube)', 'Raw buku: cover, isi kandungan, muka surat berkaitan, 1 muka surat isi', 'No. perkara yang berkaitan topik', 'Harga & tawaran'],
  arahan='/buat-video → upload ceramah + raw buku → "Ambil point tajam pasal [topik], hook [ayat hook], masuk raw buku, suara AI terangkan buku."'),
 dict(k='C', name='Suara Ceramah 100% + Raw Buku', tag='Tiada suara AI',
  bila='Bila nak rasa lebih asli/organik. Suara ustaz jalan terus; separuh kedua visual bertukar ke raw buku.',
  contoh='Fatihah Dalam Hati (suara ustaz) · 53 saat  |  Fatihah Tak Betul v2 · 48 saat',
  frames=['Hook ceramah', 'Hadis', 'Tajuk buku', 'Isi kandungan', 'Perkara no. 20', 'Isi buku', 'Offer'],
  struct=[('HOOK', '0–3s', 'Soalan dari ceramah', 'Ustaz + caption hook'),
          ('ISI USTAZ', '3–25s', 'Hadis + penjelasan hukum', 'Ustaz + subtitle'),
          ('RAW BUKU', '25–47s', 'Suara ustaz diteruskan (ayat yang sepadan dengan muka surat)', 'Tajuk → isi kandungan → perkara → isi buku'),
          ('OFFER', '47–53s', 'Ayat penutup ustaz (cth. "menuntut ilmu wajib", "baik berguru")', 'Cover + kad harga')],
  bahan=['Fail video ceramah', 'Raw buku (4 klip)', 'Pilih ayat penutup ustaz yang sesuai untuk offer'],
  arahan='/buat-video → "Guna 100% suara ustaz, tiada suara AI, raw buku di belakang macam style Fatihah suara ustaz."'),
 dict(k='D', name='Animasi Cerita + Suara Ustaz', tag='Paling profesional · Story line baru',
  bila='Bila klip ceramah bagus isinya tapi visual asal tak kemas. Kita buat animasi sendiri ikut suara ustaz.',
  contoh='Menangis Ketika Solat (versi animasi) · 40 saat',
  frames=['Hook soalan', 'Jawapan', '✓ Tak batal', '✗ Batal', 'Tajuk buku', 'Isi kandungan', 'Perkara no. 17', 'Perkara no. 18', 'Offer'],
  struct=[('HOOK', '0–4s', 'Soalan jemaah (suara ustaz)', 'Animasi: watak solat + "BATAL KE?"'),
          ('JAWAPAN', '4–9s', '"Tengok jenis menangis…"', 'Pill JAWAPAN USTAZ + rumusan'),
          ('CONTOH ✓', '9–21s', 'Ustaz tunjuk bacaan yang tak batal', 'Kad hijau + ayat Arab ikut bacaan'),
          ('CONTOH ✗', '21–25s', 'Ustaz tunjuk bacaan yang batal', 'Kad merah + cop BATAL!'),
          ('RAW BUKU', '25–35s', 'Ayat ustaz (dari ceramah lain jika perlu)', 'Tajuk → isi kandungan → no. 17 → no. 18'),
          ('OFFER', '35–40s', '"Jadi baik berguru. Betul tak?"', 'Cover + kad harga')],
  bahan=['Fail video ceramah (suara sahaja digunakan)', 'Raw buku', 'Rujukan gaya (pilihan) — jangan tiru watak/grafik orang lain'],
  arahan='/buat-video → "Guna suara je dari video ni, buat animasi story line baru yang kemas, raw buku di belakang."'),
 dict(k='E', name='Video Ustaz 100% + Raw Buku di Tengah', tag='Selang-seli ustaz & buku',
  bila='Bila footage ustaz jelas dan ada demonstrasi (cth. contoh bacaan). Buku diselit di celah-celah supaya tak bosan.',
  contoh='Menangis Ketika Solat (versi video) · 37 saat',
  frames=['Hook ustaz', 'Tajuk buku', '✓ Tak batal', 'Isi kandungan', '✗ Batal', 'Perkara no. 17', 'Perkara no. 18', 'Offer'],
  struct=[('HOOK', '0–5s', 'Soalan (suara ustaz)', 'Ustaz + caption hook'),
          ('SELANG-SELI', '5–25s', 'Ustaz terus bercakap', 'Ustaz ↔ raw buku bergilir; tag ✓/✗ atas ustaz'),
          ('RAW BUKU', '25–33s', 'Ayat ustaz', 'Perkara no. 17 → no. 18'),
          ('OFFER', '33–37s', 'Ayat penutup ustaz', 'Cover + kad harga')],
  bahan=['Fail video ceramah (menegak lebih baik)', 'Raw buku', 'Kenal pasti bahagian demonstrasi — kekalkan ustaz di skrin waktu itu'],
  arahan='/buat-video → "Guna video ustaz 100% + raw buku kat tengah-tengah."'),
]
css = '''@font-face{font-family:Anton;src:url(../../node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2)}
@font-face{font-family:Poppins;font-weight:400;src:url(../../node_modules/@fontsource/poppins/files/poppins-latin-400-normal.woff2)}
@font-face{font-family:Poppins;font-weight:600;src:url(../../node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff2)}
@font-face{font-family:Poppins;font-weight:800;src:url(../../node_modules/@fontsource/poppins/files/poppins-latin-800-normal.woff2)}
@page{size:A4;margin:12mm 12mm 14mm}
*{box-sizing:border-box}body{font-family:Poppins;font-size:9.6pt;color:#1a1a1a;margin:0;line-height:1.42}
h1,h2{font-family:Anton;font-weight:400;letter-spacing:.5px;margin:0}
.page{page-break-after:always}.page:last-child{page-break-after:auto}
.cover{height:265mm;display:flex;flex-direction:column;justify-content:center;padding:0 10mm;background:#FFC21A;border-radius:6mm}
.cover h1{font-size:46pt;line-height:1.05}.cover .sub{font-size:13pt;font-weight:600;margin-top:6mm}
.k{display:inline-flex;align-items:center;justify-content:center;width:13mm;height:13mm;border-radius:3mm;background:#151515;color:#FFC21A;font-family:Anton;font-size:22pt;margin-right:4mm}
.hd{display:flex;align-items:center;border-bottom:3px solid #FFC21A;padding-bottom:3mm;margin-bottom:3mm}
.hd h2{font-size:22pt}.hd .t{font-size:9pt;font-weight:600;background:#151515;color:#FFC21A;padding:1mm 3mm;border-radius:10mm;margin-left:auto}
.row{display:flex;gap:4mm}.box{flex:1;background:#FFF6DA;border-radius:3mm;padding:2.5mm 3.5mm}
.lbl{font-weight:800;font-size:8.5pt;letter-spacing:.6px;color:#8a6200;text-transform:uppercase;margin-bottom:.8mm}
.strip{display:flex;gap:2mm;margin:3.5mm 0}.strip figure{margin:0;flex:1;text-align:center}
.strip img{width:100%;border-radius:2mm;border:1px solid #ddd;display:block}.strip figcaption{font-size:7.2pt;font-weight:600;margin-top:1mm;line-height:1.2}
.strip figure span{display:inline-block;background:#151515;color:#FFC21A;border-radius:50%;width:4.2mm;height:4.2mm;font-size:6.5pt;line-height:4.2mm;margin-right:1mm}
table{width:100%;border-collapse:collapse;font-size:8.8pt}th{background:#151515;color:#fff;text-align:left;padding:1.6mm 2.4mm;font-weight:600}
td{padding:1.6mm 2.4mm;border-bottom:1px solid #eee;vertical-align:top}td:first-child{font-weight:800;white-space:nowrap}td:nth-child(2){white-space:nowrap;color:#666}
ul{margin:0;padding-left:4.5mm}li{margin:.4mm 0}.cmd{font-family:monospace;font-size:8.6pt;background:#151515;color:#FFE38A;border-radius:2mm;padding:2.5mm 3.5mm;margin-top:3mm}
.flow{display:flex;flex-wrap:wrap;gap:1.5mm;align-items:center;margin:2mm 0 0}.flow b{background:#FFC21A;border-radius:2mm;padding:.8mm 2.4mm;font-size:8.4pt}
.flow i{font-style:normal;color:#999}'''
out = [f'<!DOCTYPE html><html lang=ms><meta charset=utf-8><style>{css}</style><body>']
out.append('''<div class="page"><div class="cover"><div style="font-weight:800;letter-spacing:2px">SOP VIDEO JUALAN · TIKTOK / REELS 9:16</div>
<h1 style="margin-top:4mm">5 JENIS VIDEO<br>BUKU "BUAT NI BATAL<br>SOLAT ANDA"</h1>
<div class="sub">Panduan jenis video, struktur dan bahan yang perlu disediakan — berdasarkan video yang telah dihasilkan.</div>
<div style="margin-top:10mm;font-size:10.5pt;line-height:1.9">''' + ''.join(f'<div><span class="k" style="width:9mm;height:9mm;font-size:15pt;margin-right:3mm">{s["k"]}</span><b>{E(s["name"])}</b> — {E(s["tag"])}</div>' for s in SOPS) +
'''</div><div style="margin-top:12mm;font-size:9pt">VERSI 1.0 · DISEMBER 2026</div></div></div>''')
# ringkasan / pilih jenis
out.append('''<div class="page"><div class="hd"><h2>CARA PILIH JENIS VIDEO</h2></div>
<table><tr><th>Jenis</th><th>Suara</th><th>Visual</th><th>Bahan wajib</th><th>Sesuai bila</th></tr>
<tr><td>A</td><td>AI</td><td>Motion graphic</td><td>Cover, fakta, harga</td><td>Tiada klip ceramah; nak cepat</td></tr>
<tr><td>B</td><td>Ustaz + AI</td><td>Ceramah → raw buku</td><td>Klip ceramah, raw buku</td><td>Nak terangkan buku dengan jelas</td></tr>
<tr><td>C</td><td>Ustaz 100%</td><td>Ceramah → raw buku</td><td>Klip ceramah, raw buku</td><td>Nak rasa organik, tanpa AI</td></tr>
<tr><td>D</td><td>Ustaz 100%</td><td>Animasi baru → raw buku</td><td>Audio ceramah, raw buku</td><td>Isi bagus tapi visual asal tak kemas</td></tr>
<tr><td>E</td><td>Ustaz 100%</td><td>Ustaz ↔ raw buku selang-seli</td><td>Footage ustaz jelas, raw buku</td><td>Ada demonstrasi ustaz</td></tr></table>
<div class="row" style="margin-top:5mm"><div class="box"><div class="lbl">Struktur asas semua video</div>
<div class="flow"><b>HOOK</b><i>→</i><b>PAIN / SOALAN</b><i>→</i><b>POINT (hukum)</b><i>→</i><b>SOLUTION (buku)</b><i>→</i><b>OFFER</b></div>
<div style="margin-top:2mm">Urutan raw buku: <b>topik batal → tajuk buku → isi kandungan → isi buku (perkara no. X)</b></div></div></div>
<div class="row" style="margin-top:4mm"><div class="box"><div class="lbl">Peraturan wajib</div><ul>
<li><b>9:16</b>, 35–60 saat, subtitle penuh dari awal hingga akhir.</li>
<li><b>Hook kekal di atas</b> sepanjang bahagian ceramah (cth. "SALAH BACA FATIHAH — SOLAT TAK SAH?").</li>
<li><b>Tiada trademark repost</b>: potong logo channel, bar caption page lain, cop 4K, QR ketika crop.</li>
<li><b>Jangan padam watermark pemilik asal</b> (cth. "© Ustaz Azhar Idrus Official"); letak baris <i>Kredit ceramah: …</i></li>
<li>Elak ayat kasar dalam ceramah (potong keluar). Jangan reka harga, testimoni atau stok.</li>
<li>Offer standard: <s>RM49.90</s> <b>RM29.90</b> · COD · Ebook 10 Doa percuma · "Tekan beg kuning".</li></ul></div>
<div class="box"><div class="lbl">Bahan raw buku (rakam dengan phone)</div><ul>
<li>Menegak (9:16), cahaya terang, 5–15 saat setiap klip.</li>
<li>Satu klip satu muka surat: <b>cover</b>, <b>isi kandungan</b>, <b>muka surat perkara berkaitan</b>, <b>1–2 muka surat isi</b>.</li>
<li>Gerak perlahan, tunjuk dengan jari pada isi penting.</li>
<li>Namakan / beritahu no. perkara setiap klip.</li></ul>
<div class="lbl" style="margin-top:3mm">Klip ceramah</div><ul>
<li>Hantar <b>fail video</b> (bukan link YouTube).</li><li>Pilih klip yang ada soalan jelas + jawapan "tak sah / batal".</li></ul></div></div></div>''')
for s in SOPS:
    imgs = sorted(f for f in os.listdir(f'{H}/img') if f.startswith(s['k'] + '_'))
    strip = ''.join(f'<figure><img src="img/{s["k"]}_{i}.jpg"><figcaption><span>{i + 1}</span>{E(c)}</figcaption></figure>' for i, c in enumerate(s['frames']))
    rows = ''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a, b, c, d in s['struct'])
    out.append(f'''<div class="page"><div class="hd"><span class="k">{s["k"]}</span><h2>{E(s["name"].upper())}</h2><span class="t">{E(s["tag"])}</span></div>
<div class="row"><div class="box"><div class="lbl">Bila guna</div>{E(s["bila"])}</div><div class="box" style="flex:.7"><div class="lbl">Contoh video</div>{E(s["contoh"])}</div></div>
<div class="strip">{strip}</div>
<div class="lbl">Struktur</div><table><tr><th>Bahagian</th><th>Masa</th><th>Audio</th><th>Visual</th></tr>{rows}</table>
<div class="row" style="margin-top:4mm"><div class="box"><div class="lbl">Bahan perlu disediakan</div><ul>{"".join(f"<li>{E(x)}</li>" for x in s["bahan"])}</ul></div>
<div class="box"><div class="lbl">Langkah</div><ol style="margin:0;padding-left:4.5mm"><li>Sediakan bahan & hantar dalam chat.</li><li>Agent cadang potongan / skrip → semak.</li><li>Agent hantar draf → komen.</li><li>Final + caption TikTok → upload.</li></ol></div></div>
<div class="cmd">Contoh arahan: {E(s["arahan"])}</div></div>''')
out.append('</body></html>')
open(f'{H}/sop.html', 'w').write(''.join(out))
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{H}/sop.html');await p.evaluate(()=>document.fonts.ready.then(()=>0));await p.waitForTimeout(300);
await p.pdf({{path:'{H}/SOP-Jenis-Video.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
open(f'{H}/pdf.js', 'w').write(js); subprocess.run(['node', f'{H}/pdf.js'], check=True)
print('OK')
