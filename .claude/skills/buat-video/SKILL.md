---
name: buat-video
description: Buat video jualan / explainer 9:16 (TikTok/Reels) dalam Bahasa Melayu ikut SOP tim (5 jenis video, 10 struktur seperti Story Loop/PAS/Mitos vs Fakta, 6 gaya rujukan), lengkap dengan voiceover ElevenLabs dan motion graphic HTML+GSAP dirender ke MP4. Guna bila pengguna taip /buat-video, minta buat video buku/produk, video TikTok/Reels harian, skrip video, atau nak baiki video yang views/hook/retention rendah.
---

# /buat-video — Agent Video BM

Pengguna bercakap Bahasa Melayu santai. Balas dalam BM, ringkas.

## 0. Baca SOP dulu
Baca `references/sop-struktur.md` setiap kali skill ni dipanggil — ia ada 5 jenis video, 10 struktur, 6 gaya rujukan (Video A–F), contoh Story Loop penuh, KPI dan diagnosis. Skrip WAJIB ikut satu struktur dari situ.

Isi sebenar buku (PDF sampel, rumi, maksud, rujukan) ada dalam Google Drive — lihat `references/perpustakaan-buku.md` sebelum tanya pengguna.

## 1. Kumpul brief — tanya sekali, dalam satu mesej bernombor
Pengguna tak perlu terangkan apa-apa; kau yang tanya. Beri pilihan bernombor supaya dia boleh jawab ringkas (cth. "1B, 2: Story Loop, 3A"). Langkau soalan yang dia dah jawab. Cadangkan pilihan terbaik (★) ikut buku/topik.

1. **Buku / produk + harga** (dan gambar cover / muka surat penting — attach dalam chat). Kalau ada fakta khusus (muka surat, dalil, isi), minta sekali.
2. **Jenis video**: Awareness · Sharing · Engagement · Soft sell · Hard sell
3. **Struktur** (padankan dengan jenis): senaraikan 2–4 struktur yang sesuai dengan jenis dipilih + satu baris maksud. Default: Story Loop.
4. **Gaya visual**: `islamik-hijau-emas` (ada templat) · motion graphic gelap neon (gaya Video A) · kad listicle kartun (gaya B/D) · gaya baru (sebut warna). Gaya watak 3D/kartun (C/E/F) hanya jika pengguna beri gambar watak.
5. **Durasi & suara**: ikut struktur (lihat SOP); suara default Brian (lelaki tenang).

Kalau pengguna kata "ikut kau" / "pilih sendiri", pilih sendiri dan terus buat — nyatakan pilihan dalam satu baris.
Kalau pengguna beri nombor TikTok video lama (hook 3s, retention, watch time, views), guna jadual diagnosis dalam SOP: beritahu status (Berjaya/Perlu baiki/Gagal), punca, dan baiki bahagian struktur yang lemah dalam video seterusnya.

Hanya guna fakta yang pengguna beri — jangan reka harga, testimoni, stok, angka jualan atau dalil. Ayat Quran/hadis/hukum: ingatkan pengguna minta ustaz semak sebelum post.

## 2. Setup
```bash
npm ci   # di root repo (gsap + fonts). Playwright & ffmpeg sudah ada dalam container.
```
Cipta `projects/<nama-projek>/`, salin `templates/<gaya>/index.html` dan `render.js` ke situ, letak gambar dalam `assets/`.
Potong / buang latar gambar dengan Python PIL (contoh rujukan: `projects/khusyuk-sempurna/assets`).
Untuk gaya baru: tulis `index.html` baru berdasarkan struktur templat (timeline GSAP `paused`, `window.__seek`, `window.__dur`), kemudian simpan sebagai templat baru dalam `templates/` jika pengguna suka.

## 3. Skrip + suara
Rancang dulu jadual babak ikut struktur (Masa | Bahagian | Skrip suara | Teks skrin), seperti contoh Story Loop dalam SOP. Hook kuat dalam 3 saat pertama; visual tukar setiap 1–3 saat; teks skrin besar 2–4 patah perkataan; buku masuk pada % yang sesuai dengan gaya; CTA "Tekan beg kuning".
Tunjuk jadual babak kepada pengguna dalam satu mesej ringkas sebelum jana suara (dia boleh kata "ok" atau ubah).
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
Jalankan render panjang dengan `run_in_background`. Hantar `final.mp4` kepada pengguna dengan SendUserFile, beserta caption TikTok cadangan, dan satu baris untuk sheet Report Harian: Buku · Jenis video · Struktur · Hook (ayat pembuka) · CTA.

## 5. Simpan
Commit projek baru / templat baru (fail video & audio di-gitignore) dan push, supaya sesi akan datang boleh guna semula.
