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
Scheduled task "Autopost Threads" berjalan 3 kali sehari (8:43 pagi, 12:43 tengah hari, 8:43 malam) (Asia/Kuala_Lumpur) dalam sesi ini. Setiap kali:
1. `git pull`, ambil post pertama `status: belum` dalam `social/threads-queue.md`. Tiada → berhenti senyap (tiada notifikasi).
2. Jalankan `tools/threads-autopost.py` (ambil, post, tanda status — cetak TIADA / OK / GAGAL).
3. Berjaya → tukar kepada `status: dah post`, tambah `- link:` dan `- masa:`, commit & push, kemudian `PushNotification`: "✅ Threads dah post: <ayat pertama> <link>".
4. Gagal kerana token (401/403, OAuthException, code 190) → JANGAN ubah status; `PushNotification`: "⚠️ Token Threads tamat — jana semula (langkah 4) & beritahu Claude". Ralat lain → notifikasi ringkas dengan sebab.
Token tamat ~60 hari (dijana 15/12/2026). Peringatan dijadualkan 2/2/2027. Ganti token: `request_credential` host `graph.threads.net`, kemudian semak `GET /v1.0/me?fields=username`.

## Analisis prestasi
`GET /v1.0/me/threads?fields=id,text,timestamp,media_type` kemudian `GET /v1.0/<id>/insights?metric=views,likes,replies,reposts,quotes,shares`. Akaun: `/me/threads_insights?metric=views,followers_count`.
