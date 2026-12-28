// Do the classes slow the real page? The same full boards, nine against nine, fought in Agora's own court as Concord opens it: once with
// Agora's rules (now), once with the eleven classes (new). Only champions that already have figures take part, so both sides
// of the comparison draw the same creatures. The drawing itself is left out, because a cloud machine has no graphics card: what is timed is
// all the page's own work in each frame, and what it would have asked the card to draw is counted.
//   node tools/serve.mjs, then node origins/ten/trial/page.mjs now|new [fights] [seed]        SLOW=4 makes the processor four times slower
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const how = process.argv[2] || 'new', N = +process.argv[3] || 2, seed = +process.argv[4] || 1, AT = process.env.AT || 'http://127.0.0.1:8100', bad = [];
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 1440, height: 820 } });
p.setDefaultTimeout(90000); p.on('pageerror', e => bad.push(e.stack.split('\n').slice(0, 4).join(' ')));
if (how === 'now') await p.route('**/play/door.js*', async r => { const t = await (await r.fetch()).text(); if (!t.includes('deep = true')) throw Error('play/door.js has changed'); r.fulfill({ contentType: 'text/javascript', body: t.replace('deep = true', 'deep = false') }); });
await p.addInitScript(() => {
  window.GPU = { calls: 0, faces: 0 }; const P = WebGL2RenderingContext.prototype;
  for (const [f, n, m] of [['drawElements', 1], ['drawArrays', 2], ['drawElementsInstanced', 1, 4], ['drawArraysInstanced', 2, 3]]) P[f] = function (...a) { GPU.calls++; if (a[0] === 4) GPU.faces += a[n] / 3 * (m ? a[m] : 1); };
  const raf = window.requestAnimationFrame.bind(window); window.FRAMES = null; let at = -1; // everything the page does in one frame, added up
  window.requestAnimationFrame = f => raf(t => { const s = performance.now(); try { f(t); } finally { const d = performance.now() - s, F = window.FRAMES; if (F) { if (t !== at) { F.push(0); at = t; } F[F.length - 1] += d; } } });
});
await p.goto(AT + '/concord/README.md'); await p.evaluate(() => localStorage.setItem('concord.tenspeed', JSON.stringify({ id: 'tenspeed', n: 1, games: ['vassalia', 'agora'], map: 'irq', battle: 'sundering', mode: 'sundering', made: Date.now() })));
await p.goto(`${AT}/concord/play/?game=agora&mode=quick&s=tenspeed&seed=11&tut=0&story=0`); await p.waitForFunction(() => window.CONCORD?.match?.());
if (process.env.SLOW) await (await p.context().newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: +process.env.SLOW });
const out = await p.evaluate(async ([how, N, seed]) => {
  const at = f => import(new URL(f, document.baseURI)), F = await at('js/agora/fight3d.js'), S = await at('../js/sim.js'), L = await at('../js/lobby.js'), D = await at('../js/data.js');
  const list = (await (await fetch(CONCORD.base + 'origins/ten/list.json')).json()).filter(c => D.byId[c.id]), { RIGGED } = await at('../js/roster.js'), { CLASSES, CALLING } = await import(CONCORD.base + 'origins/ten/classes.js'), has = list.filter(c => RIGGED.has(c.id));
  if ((how === 'new') !== (D.TRAITS.brawler.name === 'Warrior')) throw Error('the wrong rules are loaded');
  const R = S.rng(seed), team = () => { const b = has.slice(), a = []; while (a.length < 9) a.push(b.splice(Math.floor(R() * b.length), 1)[0]); return a; };
  const steps = t => Object.keys(CLASSES).reduce((n, k) => { const c = t.filter(x => x.kind === k || CALLING[x.role] === k).length; return n + (c > 1 ? Math.min(4, c - 1) : 0); }, 0);
  const rich = () => { let best; for (let i = 0; i < 400; i++) { const t = team(), n = steps(t); if (!best || n > best[1]) best = [t, n]; } return best; }; // the boards that light the most
  document.querySelector('#tale.on .begin')?.click(); const b3 = await F.board3d(), res = [];
  for (let i = 0; i < N; i++) {
    const [x, nx] = rich(), [y, ny] = rich(), specs = t => t.map(c => ({ cid: c.id, star: 2 })), make = () => S.createBattle(L.flip(L.placeArmy(specs(x))), L.placeArmy(specs(y)), 100 * seed + i, { formation: true });
    b3.sync(make().units.map(u => ({ key: 'b' + u.uid, cid: u.cid, star: u.star, side: u.side, zone: 'board', c: u.c, r: u.r, unit: u }))); // figures first, so that loading is not timed
    const until = performance.now() + 60000; while (performance.now() < until && ![...b3.figs.values()].every(f => b3.models[f.modelKey || f.cid]?.state?.match(/ok|none/))) await new Promise(f => setTimeout(f, 200));
    await new Promise(f => setTimeout(f, 1500));
    const B = make(), step = B.step; let sim = 0, worst = 0, n = 0; B.step = d => { const s = performance.now(), r = step(d), t = performance.now() - s; sim += t; worst = Math.max(worst, t); n++; return r; };
    FRAMES = []; GPU.calls = GPU.faces = 0; const t0 = performance.now();
    await new Promise(done => F.play3d(B, { region: 'mideast', foe: 'Rival', you: 'You' }, done));
    res.push({ steps: [nx, ny], frames: FRAMES, secs: (performance.now() - t0) / 1000, sim, worst, n, fight: B.t, calls: GPU.calls / FRAMES.length, faces: GPU.faces / FRAMES.length }); FRAMES = null;
  }
  return res;
}, [how, N, seed]);
const all = out.flatMap(r => r.frames).sort((x, y) => x - y), q = f => all[Math.floor(all.length * f)].toFixed(2), sum = f => out.reduce((n, r) => n + f(r), 0), mean = f => sum(f) / out.length;
console.log(how.padEnd(4), JSON.stringify({ frames: all.length, aSecond: +(all.length / sum(r => r.secs)).toFixed(0), msMiddle: +q(.5), ms95: +q(.95), ms99: +q(.99), over16: all.filter(x => x > 16.7).length, simMsAStep: +(sum(r => r.sim) / sum(r => r.n)).toFixed(3), simWorst: +Math.max(...out.map(r => r.worst)).toFixed(1), fightSecs: +mean(r => r.fight).toFixed(1), drawCalls: Math.round(mean(r => r.calls)), faces: Math.round(mean(r => r.faces)), stepsLit: out.map(r => r.steps.join('+')).join(' ') }));
if (bad.length) console.log('BAD', [...new Set(bad)].slice(0, 5)); await b.close(); process.exit(bad.length ? 1 : 0);
