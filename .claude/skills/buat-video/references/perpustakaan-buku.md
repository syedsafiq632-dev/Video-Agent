# Perpustakaan buku (Google Drive) — sumber isi sebenar buku

Folder induk (dikongsi pengguna, pemilik akaun AGR): `1YcdP3kSEZQ0ZnImIRhkLoqLbTCdGbWSQ`
https://drive.google.com/drive/folders/1YcdP3kSEZQ0ZnImIRhkLoqLbTCdGbWSQ

Setiap buku = satu subfolder, biasanya berisi PDF sampel (kandungan + beberapa muka surat), bukan buku penuh.
Cara guna:
1. Senarai isi folder: `mcp__Google_Drive__search_files` dengan `parentId = '<id folder>'` (query `ancestors`/`or` tak berfungsi di folder ni).
2. Muat turun PDF ke laptop pengguna (laptop ada internet penuh):
   `curl -sSL -o buku.pdf "https://drive.google.com/uc?export=download&id=<fileId>"` → simpan dalam `~/Desktop/Claude Video/reference/buku/`.
3. Baca PDF dengan tool Read (`_host` laptop). Render muka surat ke PNG dengan `swift` + PDFKit (lihat projek `buku-24jam-doa`).
4. Guna HANYA teks yang ada dalam PDF (rumi, maksud, rujukan hadis). Jangan reka doa/dalil. Ingatkan pengguna minta ustaz semak.

| Buku | Folder ID |
|---|---|
| 24 jam mengingati ALLAH | `1etguLfECCgKQyB8_dgCpgR-dy3Kelaix` (PDF: `1bT72m7jNqZuy_aFYXq9l1AnAMNUaRt-u`) |
| 10 DOA KAYA BERJAYA | `1sg8ysk0q69MrFTBvgx6hsML4MAgQXPkP` |
| 10 DOA KEBAHAGIAAN & KEBERKATAN DALAM KEHIDUPAN | `1a9ZzDMxbXl9HDNEt7sABU59giWqnOBgn` |
| kumpulan 25 doa & doa SELEPAS SOLAT | `1I7Phup9UuxsckB97Tw_0zhWoDaZjh_Uy` |
| kenapa susah khusyuk dalam solat | `193sG05BIvBa5sb9zfYQ7pvrd2iUkRH4B` |
| buat ni, batal solat anda | `1cwSeXEzuZSQapioTRP5zTCMVUdgUmkN-` |
| sempurnakan solat vol.1 | `1PN4jKORcrFpn_cA9_N0uyiPxX-BNcSLr` |
| sempurnakan solat vol.1 ENGLISH | `1YwmWujy43t6cJCX0tU70cEWw4-Ab_OmY` |
| sempurnakan solat vol.2 | `1bRCakO0oa0OodCT6CbLypqHLmftbpQmF` |
| sempurnakan haji | `1aOgRTKWalU7vt7R-NVtWU5yOgJxGvBp2` |
| panduan lengkap tahajjud | `1tKSoIJ6lbGwSoQGAB6QURoQ9WNKvFQ5T` |
| Solat sunat | `1ZNZuRcDtUjh74LS3qgO7lEyGQFjhbvOl` |
| 30 hari bersama ramadhan | `1iIbaP0fThIiP2Q8kuzouG49txyIanJ1H` |
| menjadi khadijah sebelum bertemu Muhammad (SAW) | `1SFko1OY6I3Qm6W487QuNEirB6bdzuZh3` |
| tuhan faham aku sibuk | `1PM3tTekMWHQ0OUt2MDC3j320aHJeMAmk` |
| Jom Membaca | `12YY_w1Po1njKNnT2MWZcDAGM_gd2X25T` |
| tarbiah book 1 final | `1WiZ5jwz4ejYjoBixdUZNM3GqtEeef6uK` |
| tarbiah book 2 final | `1e36NcZhqsRKJCFTYD7uYADePGthdNN16` |
| tarbiah book 3 final | `1WtzrkNqTlAAW6WcThxTO8DudVljCfryU` |
| tarbiah book 4 bijak jawi | `1wa5UQbewmkKSixXYPO1ax1l6zUAGLekD` |

Fail produk tambahan di laptop: `~/Desktop/Buku/*.docx` (USP, FAB, harga — cth. `24_Jam_Mengingati_Allah.docx`).

## 24 Jam Mengingati Allah — isi yang disahkan (PDF sampel)
Disusun Ustaz Fakhri Ajmal & Zarul Hafiz. 79 doa. Setiap doa: Arab, rumi, maksud, rujukan, kotak "Jom Baca & Hafal" 1–10.
Bahagian: Rutin Pagi (m/s 1) · Rutin Seorang Pekerja (17) · Rutin Penuntut Ilmu (36) · Rutin Malam (48) · Bonus Doa Khusus Bagi Wanita (58: diri sendiri 59, tekanan & emosi 64, rumah tangga 68).
Tajuk menarik (dari kandungan): doa keluar rumah 11, menaiki kenderaan 14, dimurahkan rezeki 21, dipermudahkan urusan 22, elak hutang & dosa 31, ketika takut atau risau 31, kebahagiaan keluarga 33, ketika marah 42, Doa Nabi Adam 45, Doa Nabi Yunus 46, ibu bapa 49–51, sebelum tidur 56, hati gelisah 64, ketika berasa tekanan 66, melembutkan hati suami 69.
Teks penuh dalam sampel:
- Doa bangun tidur (m/s 2): *Alhamdu lillaahilladzii ahyaanaa ba'da maa amaatanaa wa ilaihin nusyuur* — "Segala puji bagi Allah yang telah menghidupkan kami setelah mematikan kami (tidur), dan kepada-Nya kami akan kembali." HR Al-Bukhari (6312)
- Doa masuk tandas (m/s 3): *Allahumma innii a'uudzu bika minal-khubuthi wal-khabaaith* — "Ya Allah, aku berlindung dengan-Mu daripada (godaan) syaitan jantan dan betina." HR Al-Bukhari (142)
- Doa keluar tandas (m/s 3): *Ghufraanak* — "Aku memohon keampunan-Mu." HR Abu Daud (30)
- Doa keluar tandas 2 (m/s 4): *Alhamdulillaahilladzi azhaba 'annil adzaa wa'aafaanii* — "Segala puji bagi Allah yang menghilangkan penyakit dari tubuhku, dan memberikan aku ke'aafiyatan." (tiada rujukan dicetak)
Harga: julat RM13.89–RM29.90 (docx); poster Super Sale 23/12/2026 RM11.90 (asal RM25) — sahkan dengan pengguna sebelum guna.
