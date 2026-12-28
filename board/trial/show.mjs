// The same two armies on a given board, in the real page: a still of the planning floor, stills of the fight, or a film of it.
// node tools/serve.mjs 8123 &  then  node show.mjs 9x8 buried-treasury out/name [stills | film seconds]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import { readFileSync, mkdirSync } from 'node:fs';
const [, , size, mode, out, how = 'stills', secs = '12'] = process.argv, film = how === 'film', armies = JSON.parse(readFileSync(new URL('./out/armies.json', import.meta.url)));
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await (await b.newContext({ viewport: { width: film ? 1120 : 1440, height: film ? 640 : 860 }, deviceScaleFactor: 1 })).newPage();
p.on('pageerror', e => console.log('PAGE', e.message));
await p.goto(`${process.env.BASE || 'http://127.0.0.1:8123'}/concord/play/?game=agora&mode=${mode}&s=boardtest1&seed=5&board=${encodeURIComponent(size)}`);
await p.waitForFunction(() => window.CONCORD?.match?.()?.players && window.__b3?.arena?.root, null, { timeout: 60000 }); await p.waitForTimeout(1500);
for (let i = 0; i < 4; i++) if (await p.evaluate(() => { const e = [...document.querySelectorAll('button')].find(e => /^Invite/i.test(e.textContent.trim()) && e.getClientRects().length); e?.click(); return !!e; })) await p.waitForTimeout(900);
console.log(size, await p.evaluate(async a => { const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match(), [me, foe, ...rest] = G.players, unit = u => ({ ...u, uid: G.uid++, items: [] });
  G.round = 18; G.pending.length = 0; me.lvl = foe.lvl = a.lvl; me.board = []; me.bench = a.mine.map(unit); foe.roster = a.theirs.map(unit); me.recent = rest.map(q => q.id); me.hp = foe.hp = 60; for (const q of rest) q.hp = 60;
  R.field(G); me.bench = me.bench.slice(0, R.BENCH); dispatchEvent(new Event('resize')); return `${me.board.length} against ${R.armyOf(G, foe).length}, ${R.roundAt(G).kind}`; }, armies));
const see = `e => e.getClientRects().length && !e.disabled`;
if (!film) { await p.evaluate(() => document.querySelector('[data-a="lock"]')?.click()); await p.waitForTimeout(6000); await p.screenshot({ path: out + '-plan.png' }); }
if (film) { await p.clock.install(); await p.clock.pauseAt(Date.now() + 1000); }
await p.evaluate(s => [...document.querySelectorAll('[data-a="fight"]')].filter(eval(s))[0]?.click(), see);
if (!film) await p.waitForFunction(() => document.querySelector('#arena3d.on') && window.__b3.battle && CONCORD.match().fight, null, { timeout: 40000 });
if (!film) for (const t of [.05, 3, 8]) { await p.waitForFunction(t => !CONCORD.match().fight || CONCORD.match().fight.B.t >= t, t, { timeout: 60000 }).catch(() => {}); await p.screenshot({ path: `${out}-${t}.png` }); console.log(size, t); }
// the film steps the page's own clock, so a slow machine still gets every frame
else {
  const { spawn } = await import('node:child_process'), ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '25', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', out + '.mp4']);
  for (let i = 0; i < secs * 25; i++) { await p.clock.runFor(40); ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 92 })); if (i % 50 === 0) console.log(size, i, await p.evaluate(() => CONCORD.match().fight?.B.t)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
await b.close();
