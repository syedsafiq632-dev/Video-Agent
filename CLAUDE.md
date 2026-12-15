# video-agent

Agent video jualan BM untuk TikTok/Reels. Pengguna tak teknikal dan bercakap Bahasa Melayu santai — balas dalam BM, ringkas, tanpa jargon.

- Arahan utama: `/buat-video` (lihat `.claude/skills/buat-video/SKILL.md`).
- Post ke Threads / autopost: `/post-threads` (`tools/threads-post.sh`, barisan `social/threads-queue.md`).
- `templates/` — gaya video boleh guna semula (HTML + GSAP, dirender oleh Playwright + ffmpeg).
- `projects/` — satu folder setiap video (aset, `vo.txt`, `index.html`). Video/audio tidak di-commit.
- `tools/voiceover.sh`, `tools/finish.sh` — suara ElevenLabs dan gabung akhir.
