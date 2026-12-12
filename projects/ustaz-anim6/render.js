// node render.js <story.html> <out.mp4>  |  node render.js <story.html> preview <dir> "t1,t2"
const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async () => {
  const [html, mode, dir, ts] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('PAGEERR', e.message)); await p.goto('file://' + html); await p.waitForFunction(() => window.__dur !== undefined, null, { timeout: 60000 }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  if (mode === 'preview') {
    for (const t of ts.split(',').map(Number)) { await p.evaluate(t => window.__seek(t), t); await p.screenshot({ path: `${dir}/st_${t}.png` }); }
  } else {
    const fps = 30, dur = await p.evaluate(() => window.__dur);
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', mode], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = 0; i < Math.round(fps * dur); i++) { await p.evaluate(t => window.__seek(t), i / fps); const buf = await p.screenshot({ type: 'jpeg', quality: 92 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
