// node render.js preview <dir> "t1,t2"  |  node render.js  -> build/story.mp4 (tanpa audio)
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const path = require('path'); const fs = require('fs');
(async () => {
  const preview = process.argv[2] === 'preview';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, process.env.STORY||'story.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  if (preview) {
    for (const t of process.argv[4].split(',').map(Number)) { await p.evaluate(t => window.__seek(t), t); await p.screenshot({ path: `${process.argv[3]}/st_${t}.png` }); }
  } else {
    fs.mkdirSync(path.join(__dirname, 'build'), { recursive: true });
    const fps = 30, dur = await p.evaluate(() => window.__dur);
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', path.join(__dirname, process.env.OUT||'build/story.mp4')], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = 0; i < Math.round(fps * dur); i++) { await p.evaluate(t => window.__seek(t), i / fps); const buf = await p.screenshot({ type: 'jpeg', quality: 92 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
