// Writes shell/ahead.json: what each game asks for between Begin and being ready, so shell/ahead.js can fetch it early.
//   node tools/serve.mjs &   then   node tools/ahead.mjs            ONLY=vassalia:irq does one
// The painted courts' pictures are left out: a wide window and a tall one take different ones.
// Run it against the games' built sites (ANATOLIA and AGORA in serve.mjs), because their files sit elsewhere in the repos.
import { createRequire } from 'node:module'; import fs from 'node:fs'; const { chromium } = createRequire(import.meta.url)('playwright');
const B = process.env.BASE || 'http://127.0.0.1:8100/', F = new URL('../shell/ahead.json', import.meta.url), old = fs.existsSync(F) ? JSON.parse(fs.readFileSync(F)) : {};
// Concord's own new champions are left out too: each match draws its own twenty, so any one of them may not be there
const DRAWN = new RegExp(`concord/origins/(art|models|ranks)/(${[...fs.readFileSync(new URL('../origins/finished.js', import.meta.url), 'utf8').matchAll(/champions\/(\w+)\.js/g)].map(m => m[1]).join('|')})[.-]`);
const PLACES = [['irq', 'sundering'], ['tig', 'shrine'], ['sau', 'treasury'], ['irn', 'court'], ['bab', 'ishtar'], ['ahw', 'confluence']];
// Agora's later encounters are locked until a player opens them there, so only its first is listed, beside its quick game: what the two share, every match needs
const runs = [['agora', 'saga', 'mode', 1], ['agora', 'quick', 'mode', 1], ...PLACES.flatMap(([map, battle], i) => [['vassalia', map, 'map', i + 1], ['yew', battle, 'battle', i + 1]])].filter(r => !process.env.ONLY || process.env.ONLY.split(',').includes(r[0] + ':' + r[1]));
const raw = {}, b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
async function one([g, v, k, n]) {
  const c = await b.newContext({ viewport: { width: 700, height: 520 } }), p = await c.newPage(), got = new Map(); // what is drawn makes no difference to what is fetched, so nothing is drawn
  await c.addInitScript(() => { for (const K of [WebGLRenderingContext, WebGL2RenderingContext]) for (const f of ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced', 'blitFramebuffer', 'generateMipmap', 'clear']) if (K.prototype[f]) K.prototype[f] = () => {}; });
  p.on('response', r => { const u = new URL(r.url()); if (u.protocol !== 'blob:' && u.origin + '/' === B && r.status() === 200) got.set(u.pathname.slice(1), +r.headers()['content-length'] || 0); });
  await p.goto(B + 'concord/README.md'); await p.evaluate(([n, g, map]) => localStorage.setItem('concord.aheadtest1', JSON.stringify({ id: 'aheadtest1', n, games: [g], map, made: 1 })), [n, g, v]); got.clear();
  await p.goto(`${B}concord/play/?game=${g}&s=aheadtest1&${k}=${v}`); await p.waitForFunction(() => window.CONCORD?.dressed, null, { timeout: 100000, polling: 300 }).catch(() => console.log('  not ready in time:', g, v));
  raw[`${g}:${v}`] = [...got].filter(([f, z]) => z > 1500 && !/\.(mp3|ogg|m4a|wav)$/.test(f) && !/^concord\/play\//.test(f) && !/\/film\/.*\.webp$|ur-deep/.test(f) && !DRAWN.test(f)).map(([f]) => f); console.log(g, v, raw[`${g}:${v}`].length, 'files,', ([...got.values()].reduce((a, z) => a + z, 0) / 1e6).toFixed(1), 'MB in all, ready after', await p.evaluate(() => window.CONCORD?.took), 'ms'); await c.close();
}
const line = [...runs]; await Promise.all([0, 1, 2, 3].map(async () => { while (line.length) await one(line.shift()); })); await b.close();
// what every place needs is listed once, under the game's own name
const out = { ...old }; for (const [k, l] of Object.entries(raw)) out[k] = l;
for (const g of ['vassalia', 'agora', 'yew']) { const ks = Object.keys(raw).filter(k => k.startsWith(g + ':')); if (ks.length < (g === 'agora' ? 2 : 6)) continue; const all = raw[ks[0]].filter(f => ks.every(k => raw[k].includes(f))); out[g] = all; for (const k of ks) out[k] = raw[k].filter(f => !all.includes(f)); }
fs.writeFileSync(F, JSON.stringify(out));
