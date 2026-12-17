// Semakan prototaip Faham: node projects/faham-app/check.cjs [outDir]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const file = 'file://' + path.join(__dirname, 'index.html');
const outDir = process.argv[2] || path.join(__dirname, 'shots');
fs.mkdirSync(outDir, { recursive: true });

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto(file);
  const fail = m => { console.error('GAGAL:', m); process.exitCode = 1; };
  const visible = async id => page.locator('#' + id).isVisible();

  if (!(await visible('onboard'))) fail('skrin pembuka tak kelihatan');
  await page.waitForTimeout(400);
  await page.screenshot({ path: path.join(outDir, '0-onboard.png') });

  await page.click('[data-path-choice="baru"]');
  if (!(await visible('home'))) fail('home tak kelihatan selepas pilih laluan');
  if (!(await page.locator('#home').innerText()).includes('Asas Solat untuk Mualaf')) fail('laluan mualaf tak ubah kandungan');

  // Soalan Hari Ini
  await page.click('[data-opt="b"]');
  await page.waitForTimeout(1200);
  if (!(await page.locator('#qzRes').isVisible())) fail('keputusan soalan tak keluar');
  if ((await page.locator('#scoreNum').innerText()) !== '642') fail('skor tak naik ke 642');
  await page.screenshot({ path: path.join(outDir, '1b-quiz.png'), fullPage: false });
  await page.locator('#qzRes').scrollIntoViewIfNeeded();
  await page.screenshot({ path: path.join(outDir, '1c-quiz-res.png') });

  const screens = ['home', 'ask', 'shop', 'learn', 'analysis', 'recite', 'premium', 'notif'];
  for (const [i, s] of screens.entries()) {
    await page.click(`[data-go="${s}"] >> visible=true >> nth=0`);
    await page.waitForTimeout(400);
    if (!(await visible(s))) fail(`skrin ${s} tak kelihatan`);
    const sw = await page.evaluate(() => document.documentElement.scrollWidth);
    if (sw > 390) fail(`skrol mendatar di ${s} (${sw})`);
    await page.screenshot({ path: path.join(outDir, `${i + 1}-${s}.png`) });
  }

  await page.click('[data-go="recite"] >> visible=true >> nth=0');
  await page.click('#recBtn');
  await page.waitForSelector('text=Teguran Ustaz', { timeout: 8000 }).catch(() => fail('tiada Teguran Ustaz'));
  await page.screenshot({ path: path.join(outDir, '8-recite-result.png') });

  // Ruang Anak
  await page.click('[data-go="home"] >> visible=true >> nth=0');
  await page.click('[data-go="kids"] >> visible=true >> nth=0');
  await page.click('[data-kid="1"]');
  if (!(await page.locator('#kName').innerText()).includes('Umar')) fail('tukar anak tak berfungsi');
  await page.locator('.kseg >> nth=1').locator('summary').click();
  await page.waitForTimeout(300);
  if (!(await page.locator('text=Adab tidur').isVisible())) fail('segmen Adab tak terbuka');
  await page.screenshot({ path: path.join(outDir, '10-kids-umar.png') });

  // Sesi Keluarga: mesti nampak tanpa skrol, dan boleh dibuka
  await page.click('[data-go="home"] >> visible=true >> nth=0');
  await page.evaluate(() => document.querySelector('#home').closest('.scroll, .screens, body') && window.scrollTo(0, 0));
  await page.locator('#home').evaluate(el => { let n = el; while (n) { n.scrollTop = 0; n = n.parentElement; } });
  const hb = await page.locator('#fhero').boundingBox();
  if (!hb || hb.y + hb.height > 844) fail('Sesi Keluarga tak nampak di skrin pertama');
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(outDir, '11-home-family.png') });
  await page.click('#fhero');
  await page.waitForTimeout(400);
  if (!(await visible('sesi'))) fail('skrin sesi tak terbuka');
  await page.click('[data-kq="1"]');
  if (!(await page.locator('#kqRes').innerText()).includes('Betul')) fail('soalan anak tak berfungsi');
  await page.screenshot({ path: path.join(outDir, '12-sesi.png') });

  // Belajar: tab Keluarga dahulu, kemudian Saya
  await page.click('[data-go="learn"] >> visible=true >> nth=0');
  await page.waitForTimeout(500);
  if (!(await page.locator('text=Didik anak cara Islam').isVisible())) fail('tab Keluarga tak tunjuk');
  await page.screenshot({ path: path.join(outDir, '13-learn-fam.png'), fullPage: true });
  await page.click('[data-lt="ind"]');
  if (!(await page.locator('text=Asas · Fardu Ain').isVisible())) fail('tab Saya tak tunjuk tahap');
  if (await page.locator('text=Didik anak cara Islam').isVisible()) fail('tab Keluarga masih nampak');
  await page.screenshot({ path: path.join(outDir, '14-learn-ind.png'), fullPage: true });

  // laluan dalami
  await page.goto(file);
  await page.click('[data-path-choice="dalami"]');
  if ((await page.locator('#home').innerText()).includes('Asas Solat untuk Mualaf')) fail('laluan dalami masih tunjuk isi mualaf');

  // desktop: bingkai telefon
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.screenshot({ path: path.join(outDir, '9-desktop.png') });

  if (errors.length) fail('ralat JS: ' + errors.join('; '));
  await browser.close();
  if (!process.exitCode) console.log('LULUS');
})();
