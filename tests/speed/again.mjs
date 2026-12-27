// Is a match's memory given back when you leave it? Opens match 1 at the table, waits, leaves, and does it again. Counts the real memory of
// every browser process; with software drawing the graphics memory is in there too. Linux only.
//   node tools/serve.mjs, then node tests/speed/again.mjs [rounds]
import { createRequire } from 'node:module'; import fs from 'node:fs'; import { execSync } from 'node:child_process'; const { chromium } = createRequire(import.meta.url)('playwright');
const B = process.env.AT || 'http://127.0.0.1:8100', rounds = +process.argv[2] || 3, games = (process.env.GAMES || 'vassalia,agora').split(',');
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 1440, height: 860 } }), bad = [], cdp = await b.newBrowserCDPSession(); p.on('pageerror', e => bad.push(e.message));
await p.addInitScript(() => { for (const K of [WebGLRenderingContext, WebGL2RenderingContext]) for (const f of ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced', 'blitFramebuffer']) if (K.prototype[f]) K.prototype[f] = () => {}; });
const now = async () => { const { processInfo } = await cdp.send('SystemInfo.getProcessInfo'), out = {}; for (const { type, id } of processInfo) { const m = /VmRSS:\s+(\d+)/.exec(fs.readFileSync(`/proc/${id}/status`, 'utf8')); out[type] = (out[type] || 0) + Math.round(m[1] / 1024); } return { page: out.renderer, graphics: out.GPU, all: Object.values(out).reduce((a, x) => a + x, 0) }; };
await p.goto(B + '/concord/README.md'); await p.evaluate(g => { localStorage.setItem('concord.first', '"none"'); localStorage.setItem('concord.view', '"beside"'); localStorage.setItem('concord.pick', JSON.stringify({ games: g, n: 1 })); localStorage.setItem('anatolia81.view', '3d'); localStorage.setItem('anatolia81.settings', '{"quality":"high"}'); }, games);
await p.goto(B + '/concord/'); await p.waitForTimeout(4000); const left = [await now()]; console.log('first page', JSON.stringify(left[0]));
const page = await p.context().newCDPSession(p); await page.send('Performance.enable');
for (let k = 1; k <= rounds; k++) {
  await p.click('#set'); await p.waitForTimeout(1500); await p.click('#scene [data-begin]'); await p.waitForFunction(n => [...document.querySelectorAll('#frames iframe')].filter(f => f.contentDocument?.querySelector('canvas')).length >= n, games.length, { timeout: 90000 }); await p.waitForTimeout(8000);
  console.log(`match ${k}   `, JSON.stringify(await now()));
  await p.evaluate(() => document.getElementById('home').click()); await p.waitForTimeout(1500); await page.send('HeapProfiler.collectGarbage'); await p.waitForTimeout(2500); left.push(await now()); console.log(`left ${k}    `, JSON.stringify(left.at(-1)));
}
// what is still really held: the browser keeps freed memory and old downloads for a while, and hands them back when the machine asks for memory
const heap = Object.fromEntries((await page.send('Performance.getMetrics')).metrics.map(x => [x.name, x.value])); await page.send('Memory.simulatePressureNotification', { level: 'critical' }).catch(() => {}); await p.waitForTimeout(5000); left.push(await now()); console.log('when the machine asks for memory', JSON.stringify(left.at(-1)), `script memory ${Math.round(heap.JSHeapUsedSize / 1048576)} MB, windows ${heap.Frames}`);
const grew = left.at(-1).all - left[1].all; console.log(grew < 150 * (rounds - 1) ? 'ok ' : 'BAD', `kept after leaving, last against first: ${grew} MB`); if (bad.length) console.log('BAD page errors', [...new Set(bad)]);
await b.close(); process.exit(grew < 150 * (rounds - 1) && !bad.length ? 0 : 1);
