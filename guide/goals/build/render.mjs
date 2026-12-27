// Makes the films of the goals and of the philosophers. Needs the local server (tools/serve.mjs), ffmpeg, and the lands from
// lands.mjs and maps.py.   node render.mjs <folder with the lands> take-1 outlast ... [--still 2.5]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const [lands, ...rest] = process.argv.slice(2), i = rest.indexOf('--still'), stills = i < 0 ? null : rest.splice(i).slice(1).map(Number), FPS = 24, out = process.env.OUT || new URL('../', import.meta.url).pathname, B = process.env.BASE || 'http://127.0.0.1:8100';
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const what of rest) {
  const [scene, n = ''] = what.split('-'), p = await b.newPage({ viewport: { width: 1080, height: 1080 } }), t0 = Date.now(); p.on('pageerror', e => { console.log(what, e.message); process.exit(1); }); p.on('console', m => { if (/error|warn/.test(m.type()) && !/GL Driver/.test(m.text())) console.log(what, m.text().slice(0, 1500)); });
  await p.route('**/land/*', r => r.fulfill({ body: fs.readFileSync(path.join(lands, path.basename(new URL(r.request().url()).pathname))), contentType: /json/.test(r.request().url()) ? 'application/json' : 'image/png' }));
  await p.goto(`${B}/concord/guide/goals/build/carve.html?scene=${scene}&n=${n}`); await p.waitForFunction(() => window.ready, null, { timeout: 40000 });
  const shot = (t, q) => p.evaluate(([t, q]) => { frame(t); return document.getElementById('c').toDataURL('image/jpeg', q).split(',')[1]; }, [t, q]).then(s => Buffer.from(s, 'base64'));
  if (stills) { for (const t of stills) fs.writeFileSync(`${out}/${what}@${t}.jpg`, await shot(t, .9)); console.log(what, 'stills', ((Date.now() - t0) / 1000).toFixed(1) + 's'); await p.close(); continue; }
  const N = Math.round(await p.evaluate(() => seconds) * FPS), ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', FPS, '-i', '-', '-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', process.env.CRF || '36', '-row-mt', '1', '-cpu-used', '3', '-g', '48', '-pix_fmt', 'yuv420p', '-an', `${out}/${what}.webm`], { stdio: ['pipe', 'inherit', 'inherit'] }), done = new Promise(r => ff.on('close', r));
  let last; for (let k = 0; k < N; k++) { last = await shot(k / FPS, .95); if (!ff.stdin.write(last)) await new Promise(r => ff.stdin.once('drain', r)); } ff.stdin.end(); await done;
  await new Promise(r => { const f = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libwebp', '-quality', '80', `${out}/${what}.webp`], { stdio: ['pipe', 'inherit', 'inherit'] }); f.on('close', r); f.stdin.end(last); });
  console.log(what, N, 'frames', ((Date.now() - t0) / 1000).toFixed(0) + 's', (fs.statSync(`${out}/${what}.webm`).size / 1024).toFixed(0) + ' KB'); await p.close();
}
await b.close();
