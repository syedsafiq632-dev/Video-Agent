---
name: post-threads
description: Post (atau jadualkan auto-post) ke Threads — post teks/penulisan BM. Guna bila pengguna taip /post-threads, minta post ke Threads, atau nak autopost berjadual.
---

# /post-threads — Post ke Threads

Balas dalam BM santai, ringkas.

## Cara post
Pengguna mahu **post teks sahaja** (penulisan) — jangan cadang gambar/video kecuali dia minta.
```bash
tools/threads-post.sh "teks"     # maks 500 aksara
```
(Skrip juga sokong `image <url>` / `video <url>` jika suatu hari diperlukan.)
- Token Threads disuntik oleh proxy untuk `graph.threads.net` — jangan minta token dalam chat. Jika 401/403 atau "no rule allows host", guna `request_credential` (host `graph.threads.net`, bearer).
- Gaya penulisan Threads: ayat pertama hook kuat, perenggan pendek, nada santai BM, CTA di hujung, maks 1–2 hashtag (atau tiada). Hanya fakta yang pengguna beri. Jangan reka testimoni/stok.
- SENTIASA tunjuk caption akhir dan minta pengguna setuju sebelum post (post adalah awam).

## Autopost berjadual (sudah aktif)
Scheduled task "Autopost Threads" berjalan 1 kali sehari pada 8:43 malam (scheduled task "Autopost Threads"; "pagi" & "tengah hari" dimatikan — data: post malam median views & engagement paling tinggi) (Asia/Kuala_Lumpur) dalam sesi ini. Setiap kali:
1. `git pull`, ambil post pertama `status: belum` dalam `social/threads-queue.md`. Tiada → berhenti senyap (tiada notifikasi).
2. Jalankan `tools/threads-autopost.py` (ambil, post, tanda status — cetak TIADA / OK / GAGAL).
3. Berjaya → tukar kepada `status: dah post`, tambah `- link:` dan `- masa:`, commit & push, kemudian `PushNotification`: "✅ Threads dah post: <ayat pertama> <link>".
4. Gagal kerana token (401/403, OAuthException, code 190) → JANGAN ubah status; `PushNotification`: "⚠️ Token Threads tamat — jana semula (langkah 4) & beritahu Claude". Ralat lain → notifikasi ringkas dengan sebab.
Token tamat ~60 hari (dijana 15/12/2026). Peringatan dijadualkan 2/2/2027. Ganti token: `request_credential` host `graph.threads.net`, kemudian semak `GET /v1.0/me?fields=username`.

## Analisis prestasi
`GET /v1.0/me/threads?fields=id,text,timestamp,media_type` kemudian `GET /v1.0/<id>/insights?metric=views,likes,replies,reposts,quotes,shares`. Akaun: `/me/threads_insights?metric=views,followers_count`.

## Apa yang menjadi (data 15–19/12/2026)
- A/B ("X atau Y? Pilih satu") = purata 3 reply/post — terbaik. Soalan relate ("Siapa pernah…") = 2 reply.
- Hormozi & info umum = 0 reply → pengguna minta BUANG. Jangan tulis lagi.
- Setiap post baru: pendek (1–4 baris), tamat dengan pilihan/soalan yang boleh dijawab 1 perkataan, `- tag:` satu tag topik (Kewangan / Kerjaya / Hubungan).
- Push notifikasi selepas post mesti ingatkan pengguna balas komen dalam 30–60 minit pertama.

## Arah baru (23/12/2026) — pengguna arahkan
- Gaya A/B & soalan kosong DIHENTIKAN (dapat reply tapi 0 share → tak sampai audience baru).
- Tulis post EDUKASI pelbagai topik (keselamatan digital, kesihatan, komunikasi, kerjaya, keibubapaan, kereta, belajar — kewangan sekadar sebahagian) yang buat orang "sedar" & nak share: angka konkrit yang mengejutkan (kira betul², nyatakan andaian), checklist, mitos vs fakta, amaran scam.
- JANGAN sebut nama orang / tokoh, JANGAN sentuh isu viral pasal orang.
- Ukur kejayaan ikut SHARE & REPOST, bukan reply sahaja.
- Setiap post: hook → fakta/angka → KENAPA (penerangan) → APA NAK BUAT (tips). Jangan tamat tergantung.
- Niche (26/12): fokus 2 topik sahaja — SCAM/keselamatan duit & HUTANG/pinjaman dengan angka.
- Hook (29/12): buka dengan SITUASI ("Mak kau dapat call : ...", "Ada orang tawar RM500 ...") — menang. Buka dengan ARAHAN ("Jangan ...", "Semak ...") — lemah. Siri hutang ditutup.
- 29/12: pengguna tak mahu topik scam lagi. Tukar topik lain (bukan scam, bukan motivasi).
- 29/12: siri Tahun Baru (6 post, 30/12–1/1): penat 2026, azam gagal, kecikkan azam, jangan banding, sambung rutin, jangan terlepas 2 hari. Pengguna sendiri minta tema azam/konsisten.
