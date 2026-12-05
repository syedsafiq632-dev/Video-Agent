// Bina audio dari window.__sfx: bunyi chat + pad lembut. Usage: node mix.js v1
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path');
(async () => {
  const dir = path.join(__dirname, process.argv[2]);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(dir, 'index.html'), { waitUntil: 'domcontentloaded' });
  const [D, sfx] = await p.evaluate(() => [window.__dur, window.__sfx]);
  await b.close();
  const S = path.join(__dirname, 'sfx');
  const args = ['-v', 'error', '-y',
    '-f', 'lavfi', '-i', `sine=f=220:d=${D}`, '-f', 'lavfi', '-i', `sine=f=329.6:d=${D}`, '-f', 'lavfi', '-i', `sine=f=440:d=${D}`];
  let f = '[0][1][2]amix=3:normalize=0,tremolo=f=0.25:d=0.5,lowpass=f=900,volume=0.028,afade=t=in:d=1.5,afade=t=out:st=' + (D - 1.5) + ':d=1.5[pad];';
  let labels = '[pad]';
  sfx.forEach((s, i) => {
    args.push('-i', path.join(S, s.s + '.wav'));
    f += `[${i + 3}]adelay=${Math.round(s.t * 1000)}:all=1[s${i}];`; labels += `[s${i}]`;
  });
  f += `${labels}amix=inputs=${sfx.length + 1}:normalize=0,volume=4.5,alimiter=limit=0.9,apad=whole_dur=${D},atrim=0:${D}[out]`;
  execFileSync('ffmpeg', [...args, '-filter_complex', f, '-map', '[out]', '-ar', '44100', path.join(dir, 'vo', 'vo.wav')], { stdio: 'inherit' });
  console.log('OK audio', D, sfx.length);
})();
