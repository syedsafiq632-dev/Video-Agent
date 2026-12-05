// Usage: node render.js <vN>                 -> <vN>/video.mp4
//        node render.js <vN> preview <dir>   -> snapshot setiap babak (window.__snaps)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const dir = path.join(__dirname, process.argv[2]);
  const preview = process.argv[3] === 'preview';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(dir, 'index.html'), { waitUntil: 'domcontentloaded' });
  await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  if (preview) {
    const snaps = await p.evaluate(() => window.__snaps);
    for (const t of snaps) {
      await p.evaluate(t => window.__seek(t), t);
      await p.screenshot({ path: `${process.argv[4]}/${process.argv[2]}_${t}.jpg`, type: 'jpeg', quality: 70 });
    }
  } else {
    const fps = 30, dur = await p.evaluate(() => window.__dur);
    const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart',
      path.join(dir, 'video.mp4')], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = 0; i < Math.round(fps * dur); i++) {
      await p.evaluate(t => window.__seek(t), i / fps);
      const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
