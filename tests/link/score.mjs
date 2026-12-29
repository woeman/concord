// One music for every window: opens the three games through Concord's door and checks that exactly one copy of Vassalia's music sounds,
// that it changes hands without starting again, and that off and the loudness are shared.
// STRICT=1 only asks if a second piece may start long after a click, under the strictest rule a browser has.
//   YEW=<yew gh-pages> node tools/serve.mjs &  then  node tests/link/score.mjs
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const base = process.env.BASE || 'http://127.0.0.1:8100', b = await chromium.launch({ args: ['--mute-audio', `--autoplay-policy=${process.env.STRICT ? 'user-gesture' : 'document-user-activation'}-required`] });
const ctx = await b.newContext({ viewport: { width: 700, height: 600 } }), s = 'score' + Date.now().toString(36), errs = []; let bad = 0;
const ok = (is, what, more = '') => { if (!is) bad++; console.log(is ? 'ok  ' : 'BAD ', what, more); };
await ctx.addInitScript(() => { window.__el = new Set(); const p = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (!window.__clicked) return Promise.reject(new DOMException('no click yet', 'NotAllowedError')); window.__el.add(this); return p.call(this); }; }); // as Chrome and Safari refuse it before a click; this test browser would not
const asked = []; ctx.on('request', r => { if (/music\/[\w-]+\.mp3/.test(r.url())) asked.push(new URL(r.url()).pathname); });
const set = await ctx.newPage(); await set.goto(base + '/concord/README.md');
await set.evaluate(s => localStorage.setItem('concord.' + s, JSON.stringify({ id: s, games: ['vassalia', 'agora', 'yew'], map: 'irq', battle: 'sundering', mode: 'sundering', n: 1, house: 'Sumerians of Ur', head: 0 })), s); await set.close();
const names = ['vassalia', 'agora', 'yew'], q = { vassalia: 'map=irq', agora: 'mode=sundering&tut=0&flat=1', yew: 'battle=sundering' }, P = {};
for (const g of names) {
  const p = P[g] = await ctx.newPage(); p.on('pageerror', e => errs.push(g + ': ' + e.message));
  await p.goto(`${base}/concord/play/?game=${g}&s=${s}&${q[g]}`); await p.waitForFunction(() => window.CONCORD?.score && document.readyState === 'complete', null, { timeout: 90000 }); await p.waitForTimeout(3000);
}
const now = async () => { const o = {}; for (const g of names) if (P[g]) o[g] = await P[g].evaluate(() => ({ ...window.CONCORD.score.state(), sounding: [...window.__el].filter(e => !e.paused && e.volume > 0 && (e.duration > 20 || !e.duration)).map(e => e.src.split('/').pop()) })); return o; };
const wait = ms => new Promise(r => setTimeout(r, ms)), holders = o => Object.keys(o).filter(g => o[g].holds), sounding = o => Object.values(o).flatMap(x => x.sounding);
let o = await now(); ok(sounding(o).length === 0, 'silent until somebody clicks', JSON.stringify(Object.values(o).map(x => [x.holds, x.refused, x.sounding])));
for (const g of names) { await P[g].evaluate(() => { window.__clicked = true; }); await P[g].mouse.click(2, 300); }
await wait(4500); o = await now(); const h = holders(o)[0], song = o[h]?.voices.at(-1);
ok(holders(o).length === 1 && sounding(o).length === 1, 'one window plays', h + ' ' + sounding(o)); ok(/^irq-/.test(song?.id), "and it is Vassalia's music for Iraq", song?.id);
if (process.env.STRICT) {
  // Playwright's evaluate counts as a click for five seconds, so the piece is brought to its end by the page itself, well after the last one
  await P[h].evaluate(() => { const el = [...window.__el].find(e => e.concordScore && e.duration > 20 && !e.paused); window.__was = el.src; setTimeout(() => { el.currentTime = el.duration - 2; }, 9000); setTimeout(() => { const s = CONCORD.score.state(); window.__say = { refused: s.refused, last: s.voices.at(-1), was: window.__was }; }, 22000); });
  await wait(23500); const say = await P[h].evaluate(() => window.__say);
  ok(!say.refused && say.last && !say.last.paused && say.last.t > .5 && !say.was.includes(say.last.id), 'the next piece starts with no new click', JSON.stringify(say)); await b.close(); process.exit(bad ? 1 : 0);
}
await P.yew?.evaluate(() => { CONCORD.score.duck(1); CONCORD.score.duck = () => { }; }); // in this browser every page thinks it has the focus, and Yew's captain is talking
await P.agora.evaluate(() => dispatchEvent(new Event('focus'))); await wait(300); // the murmur of the games you are not in must not touch it
await P[h].evaluate(() => dispatchEvent(new Event('blur'))); await wait(3000); const vols = []; for (let i = 0; i < 12; i++) { await wait(400); o = await now(); vols.push(o[h].voices.at(-1).vol); }
ok(Math.min(...vols) > .35 * .537 * .95 && Math.max(...vols) - Math.min(...vols) < .002, 'it stays at its loudness, without swelling, when you go to another game', vols.join(' ')); // a window at the back is only given a tick a second
const was = o[h].voices.at(-1); await P[h].close(); delete P[h]; names.splice(names.indexOf(h), 1);
await wait(2500); o = await now(); const h2 = holders(o)[0], v2 = o[h2]?.voices.at(-1);
ok(holders(o).length === 1 && sounding(o).length === 1, 'close that window and another takes over', h2); ok(v2?.id === was.id && v2.t >= was.t - 1.5 && v2.t < was.t + 6, 'with the same piece, where it was', `${was.id} ${was.t} then ${v2?.id} ${v2?.t}`);
await P.agora.evaluate(() => window.agoraMusicToggle()); await wait(500); o = await now(); ok(sounding(o).length === 0 && names.every(g => !o[g].on), 'off in Agora is off everywhere');
await P.agora.evaluate(() => window.agoraMusicToggle()); await wait(4000); o = await now(); ok(sounding(o).length === 1, 'and on again');
await P.agora.evaluate(() => window.CONCORD.score.set({ vol: .1 })); await wait(500); o = await now(); ok(names.every(g => o[g].vol === .1), 'the loudness is shared');
ok(asked.every(u => u.startsWith('/Anatolia/play/audio/music/')), "no other game's music was even fetched", [...new Set(asked)].join(' '));
ok(!errs.length, 'no page errors', [...new Set(errs)].join(' | ').slice(0, 600)); await b.close(); process.exit(bad ? 1 : 0);
