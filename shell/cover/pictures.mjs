// Takes the twelve pictures behind the loading screen from the storm itself: each place with the three lamps dark, and lit.
//   node tools/serve.mjs &   then   node shell/cover/pictures.mjs 1 /tmp/out     (place, folder)     then webp at quality 80
// Prints where the lamps float, as parts of the picture's width and height. cover.js keeps them in LAMPS.
import { createRequire } from 'node:module'; import fs from 'node:fs'; const { chromium } = createRequire(import.meta.url)('playwright');
const n = +process.argv[2] || 1, out = process.argv[3] || '/tmp', b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: 1920, height: 1200 } }); p.on('pageerror', e => console.log(n, e.message));
await p.goto(`${process.env.BASE || 'http://127.0.0.1:8100'}/concord/lab/flood.html?n=${n}&still`); await p.waitForFunction(() => window.F);
const r = await p.evaluate(async () => {
  const c = document.querySelector('canvas'), all = v => ({ vassalia: v, agora: v, yew: v }), got = {}; F.fit({ x: 0, y: 0, w: innerWidth, h: innerHeight * .74 }); F.size();
  F.light(all(0)); for (const t of [6, 9, 12]) await F.still(t); got.dark = c.toDataURL('image/png'); // the lamps fade over a second or two of the scene's own clock
  F.light(all(1)); for (const t of [15, 18, 12]) await F.still(t); got.lit = c.toDataURL('image/png');
  got.at = Object.keys(all(1)).map(g => F.spot(g)).map(([x, y]) => [+(x / innerWidth).toFixed(3), +(y / innerHeight).toFixed(3)]); return got;
});
for (const k of ['dark', 'lit']) fs.writeFileSync(`${out}/${n}-${k}.png`, Buffer.from(r[k].split(',')[1], 'base64')); console.log(`${n}: ${JSON.stringify(r.at)}`); await b.close();
