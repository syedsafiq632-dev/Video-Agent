// Usage: node render.js preview  -> snapshots
//        node render.js           -> full mp4
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const preview = process.argv[2] === 'preview';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'index.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  if (preview) {
    for (const t of (process.argv[4] || "3,7.5,13.8,17.8,21.5,26,31.5,36.5,41.5,45.8,50,54.5,59").split(",").map(Number)) {
      await p.evaluate(t => window.__seek(t), t);
      await p.screenshot({ path: `${process.argv[3]}/snap_${t}.png` });
    }
  } else {
    const fps = 30, dur = await p.evaluate(() => window.__dur);
    const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart',
      path.join(__dirname, 'video.mp4')], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = 0; i < fps * dur; i++) {
      await p.evaluate(t => window.__seek(t), i / fps);
      const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
