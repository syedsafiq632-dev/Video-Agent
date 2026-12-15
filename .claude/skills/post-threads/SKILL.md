---
name: post-threads
description: Post (atau jadualkan auto-post) ke Threads — teks, gambar atau video jualan BM. Guna bila pengguna taip /post-threads, minta post ke Threads, atau nak autopost berjadual.
---

# /post-threads — Post ke Threads

Balas dalam BM santai, ringkas.

## Cara post
```bash
tools/threads-post.sh "teks"                    # teks sahaja (maks 500 aksara)
tools/threads-post.sh "teks" image <url_awam>   # gambar JPEG/PNG
tools/threads-post.sh "teks" video <url_awam>   # video MP4 (cth. final.mp4 dari /buat-video)
```
- Token Threads disuntik oleh proxy untuk `graph.threads.net` — jangan minta token dalam chat. Jika 401/403 atau "no rule allows host", guna `request_credential` (host `graph.threads.net`, bearer).
- Gambar/video mesti ada URL awam. Jika pengguna tiada, tanya di mana nak host (cth. Google Drive awam / laman sendiri), atau post teks sahaja.
- Tulis caption: hook ayat pertama, manfaat, harga (hanya fakta pengguna), CTA, 2–3 hashtag. Jangan reka testimoni/stok.
- SENTIASA tunjuk caption akhir dan minta pengguna setuju sebelum post (post adalah awam).

## Autopost berjadual
Bila pengguna minta autopost (cth. "post setiap hari pukul 8 malam"):
1. Sediakan senarai post dalam `social/threads-queue.md` (satu bahagian setiap post: teks, jenis, URL, status `belum`/`dah post`). Pengguna setuju senarai dulu.
2. Cipta scheduled task (`create_trigger`, `create_new_session_on_fire: true`, zon masa `Asia/Kuala_Lumpur`) dengan prompt: "Ambil post pertama berstatus `belum` dalam social/threads-queue.md, post dengan tools/threads-post.sh, tanda `dah post` + link, commit & push."
3. Beritahu pengguna jadual dan cara hentikan.
