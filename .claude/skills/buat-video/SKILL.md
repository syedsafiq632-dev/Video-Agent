---
name: buat-video
description: Buat video jualan / explainer 9:16 (TikTok/Reels) dalam Bahasa Melayu, lengkap dengan voiceover ElevenLabs, motion graphic HTML+GSAP dirender ke MP4. Guna bila pengguna taip /buat-video atau minta buat video produk.
---

# /buat-video — Agent Video BM

Pengguna bercakap Bahasa Melayu santai. Balas dalam BM, ringkas.

## 1. Kumpul brief (tanya sekali sahaja, berkumpulan, kalau ada yang tiada)
- Produk / topik + harga
- Gambar produk / logo (attach dalam chat; fail muncul sebagai path imej tempatan)
- Gaya: `islamik-hijau-emas` atau `kuning-merah` (ada templat; contoh: `projects/khusyuk-sg`) atau gaya baru (cth. kuning-merah poster, mewah hitam-emas, ceria pastel)
- Platform: default 9:16, 30–35 saat
- Suara: default Brian (lelaki tenang). Hanya guna fakta/dakwaan yang pengguna beri — jangan reka harga, testimoni atau stok.

## 2. Setup
```bash
npm ci   # di root repo (gsap + fonts). Playwright & ffmpeg sudah ada dalam container.
```
Cipta `projects/<nama-projek>/`, salin `templates/<gaya>/index.html` dan `render.js` ke situ, letak gambar dalam `assets/`.
Potong / buang latar gambar dengan Python PIL (contoh rujukan: `projects/khusyuk-sempurna/assets`).
Untuk gaya baru: tulis `index.html` baru berdasarkan struktur templat (timeline GSAP `paused`, `window.__seek`, `window.__dur`), kemudian simpan sebagai templat baru dalam `templates/` jika pengguna suka.

## 3. Skrip + suara
Tulis `projects/<p>/vo.txt` — satu baris setiap babak: `mula_saat|atempo|teks`.
- Maks ~3 patah perkataan sesaat. Tulis nombor dalam perkataan ("dua puluh ringgit sembilan puluh sen").
- `tools/voiceover.sh projects/<p> <durasi>` — cetak durasi setiap baris; laraskan `atempo` (≤1.15) atau masa babak dalam `index.html` jika baris melebihi slot, kemudian jana semula.
- Semak sebutan: hantar `vo/vo.wav` (tukar ke mp3) ke `POST https://api.elevenlabs.io/v1/speech-to-text` (`model_id=scribe_v1`, `language_code=msa`, header `xi-api-key: proxy-injected`) dan bandingkan dengan skrip.

ElevenLabs: key disuntik oleh proxy environment untuk `api.elevenlabs.io` — jangan minta key dalam chat. Pelan percuma TIDAK boleh guna suara library (Rizal `jtEc6V0BMZoMqpAMRJbl`, Shazrina `15Y62ZlO8it2f5wduybx`, Nurin `INmScOFtmeMGA4p0XRr1`) melalui API — guna voice premade (Brian `nPczCjzI2devNBz1zQrb`) dengan `eleven_multilingual_v2`. Jika 401/403, minta pengguna masukkan semula key melalui `request_credential`.

## 4. Render
```bash
node projects/<p>/render.js preview <scratchpad>   # snapshot babak — semak dengan Read sebelum render penuh
node projects/<p>/render.js                         # -> projects/<p>/video.mp4 (~1.5 min untuk 30 s)
tools/finish.sh projects/<p>                        # -> projects/<p>/final.mp4
```
Jalankan render panjang dengan `run_in_background`. Hantar `final.mp4` kepada pengguna dengan SendUserFile, beserta caption TikTok cadangan.

## 5. Simpan
Commit projek baru / templat baru (fail video & audio di-gitignore) dan push, supaya sesi akan datang boleh guna semula.
