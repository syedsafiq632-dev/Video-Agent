# Templat kuning-merah (gaya poster jualan)
Struktur projek: `projects/<p>/{engine.css,engine.js,render.js,assets/}` + satu folder setiap video `vN/{index.html,vo.txt}`.
`contoh/index.html` = contoh video (salin ke `vN/`). Helper dalam engine.js: `show`, `POP`, `UP`, `SLAM`, `LEFT`, `RIGHT`, `strike`, `pulse`, `finish(D)`.
Render: `node render.js vN preview <dir>` (snapshot ikut `window.__snaps`), `node render.js vN`, `tools/finish.sh projects/<p>/vN`.
