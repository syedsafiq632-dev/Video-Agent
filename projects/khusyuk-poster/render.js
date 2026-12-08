// Usage: node render.js [nama]  -> out/<nama>.png (1080x1350)
const { chromium } = require('playwright');
const path = require('path');
const P = require('./posters.json');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const c of P.filter(c => !process.argv[2] || c.name.startsWith(process.argv[2]))) {
    await p.goto('file://' + path.join(__dirname, 'poster.html') + '#' + encodeURIComponent(JSON.stringify(c)), { waitUntil: 'domcontentloaded' });
    await p.reload({ waitUntil: 'domcontentloaded' });
    await p.evaluate(() => document.fonts.ready);
    await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))));
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, 'out', c.name + '.png') });
  }
  await b.close();
})();
