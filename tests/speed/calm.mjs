// Checks link/calm.js: the game you are in draws at full rate, the others rest, and coming back wakes them with their sharpness kept.
//   node tools/serve.mjs, then node tests/speed/calm.mjs. The drawing itself is left out, so any machine keeps up.
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 1440, height: 800 } }), bad = [];
p.on('pageerror', e => bad.push(e.message));
await p.addInitScript(() => { for (const K of [WebGLRenderingContext, WebGL2RenderingContext]) for (const f of ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced', 'blitFramebuffer', 'generateMipmap', 'clear']) if (K.prototype[f]) K.prototype[f] = function () { window.DREW = performance.now(); (window.AT ||= new Set()).add(document.timeline.currentTime); }; });
const id = 'calmtest01'; await p.goto((process.env.AT || 'http://127.0.0.1:8100') + '/concord/lab/index.html');
await p.evaluate(id => { localStorage.setItem('concord.opened', '1'); localStorage.setItem('concord.view', '"beside"'); localStorage.setItem('concord.' + id, JSON.stringify({ id, n: 1, games: ['vassalia', 'agora', 'yew'], map: 'irq', house: 'Sumerians of Ur', head: 0, battle: 'sundering', mode: 'sundering', made: Date.now() })); }, id);
await p.goto((process.env.AT || 'http://127.0.0.1:8100') + '/concord/#' + id);
const frame = g => p.frames().find(f => f.parentFrame()?.parentFrame() === null && f.url().includes({ vassalia: '/Anatolia/', agora: '/Agora/', yew: 'yew-short' }[g]));
const all = ['vassalia', 'agora', 'yew'];
for (let i = 0; i < 60; i++) { await p.waitForTimeout(1000); if ((await Promise.all(all.map(g => frame(g)?.evaluate(() => (window.AT?.size || 0) > 20).catch(() => false)))).every(Boolean)) break; }
const rates = async () => { const n = () => Promise.all(all.map(g => frame(g)?.evaluate(() => window.AT?.size || 0))); const a = await n(), t = Date.now(); await p.waitForTimeout(3000); const c = await n(), s = (Date.now() - t) / 1000; return Object.fromEntries(all.map((g, i) => [g, Math.round((c[i] - a[i]) / s)])); };
const sharp = () => Promise.all(all.map(g => frame(g).evaluate(() => { const c = [...document.querySelectorAll('canvas')].map(c => c.width * c.height); return Math.max(...c); })));
let ok = true; const say = (t, r, f) => { const y = f(r); ok &&= y; console.log(y ? 'ok  ' : 'BAD ', t, JSON.stringify(r)); };
await p.mouse.move(2, 2); await p.waitForTimeout(3000); const was = await sharp();
for (const g of [...all, 'agora', 'vassalia']) {
  await frame(g).evaluate(() => { window.focus(); dispatchEvent(new Event('pointermove')); }); await p.waitForTimeout(3200);
  say(`in ${g}`, await rates(), r => all.every(x => x === g ? r[x] > 30 : r[x] > 1 && r[x] < 34));
}
say('sharpness kept', [was, await sharp()], ([a, c]) => a.every((v, i) => c[i] >= v)); say('page errors', bad, x => !x.length);
await b.close(); process.exit(ok ? 0 : 1);
