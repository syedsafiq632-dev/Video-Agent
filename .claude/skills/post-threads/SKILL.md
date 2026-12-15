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

## Autopost berjadual
Bila pengguna minta autopost (cth. "post setiap hari pukul 8 malam"):
1. Sediakan senarai post dalam `social/threads-queue.md` (satu bahagian setiap post: teks, status `belum`/`dah post`). Pengguna setuju senarai dulu.
2. Cipta scheduled task (`create_trigger`, `create_new_session_on_fire: true`, zon masa `Asia/Kuala_Lumpur`) dengan prompt: "Ambil post pertama berstatus `belum` dalam social/threads-queue.md, post dengan tools/threads-post.sh, tanda `dah post` + link, commit & push."
3. Beritahu pengguna jadual dan cara hentikan.
