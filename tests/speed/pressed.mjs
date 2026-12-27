// Checks how link/calm.js eases off on a machine that can't keep up, with a made-up clock and a made-up machine, so it takes a second and gives the
// same answer everywhere. node tests/speed/pressed.mjs
import fs from 'node:fs'; import vm from 'node:vm';
const code = fs.readFileSync(new URL('../../link/calm.js', import.meta.url), 'utf8'); let ok = true; const say = (t, y, r) => { ok &&= y; console.log(y ? 'ok  ' : 'BAD ', t, JSON.stringify(r)); };
// cost(dots, seconds) is how long one picture takes this machine, in ms. Its screen shows 60 a second.
function machine(cost, screen = 1000 / 60) {
  let now = 0, dots = 1.75, q = [], id = 0, draws = 0, spent = 0; const said = [], R = { getPixelRatio: () => dots, setPixelRatio: r => { dots = r; }, setAnimationLoop() {} }, scene = {}, on = {};
  const w = { CONCORD: { session: 's', game: 'vassalia', session_: () => ({ games: ['vassalia', 'agora'] }), others: () => ['agora'], on: f => { w.heard = f; }, ring: m => said.push(m) }, devicePixelRatio: 2, requestAnimationFrame: f => (q.push(f), ++id), cancelAnimationFrame() {}, __v3: () => ({ renderer: R, scene, q: { dpr: 1.75 } }) };
  const doc = { hasFocus: () => true, hidden: false, querySelector: () => null }, V3 = { on: true, resize() {}, step: () => { draws++; spent += cost(dots, now / 1000); } };
  vm.runInNewContext(code, { window: w, document: doc, performance: { now: () => now }, V3, addEventListener: (t, f) => (on[t] ||= []).push(f), Math, Object, Set, Map });
  const run = s => { const end = now + s * 1000, d = draws, t = now; while (now < end) { spent = 0; const f = q; q = []; for (const x of f) x(now); now += Math.max(1, Math.ceil(spent / screen - .001)) * screen; } return { dots, rate: Math.round((draws - d) * 1000 / (now - t)), ...w.CONCORD.pressed }; };
  return { run, said, touch: () => on.pointermove.forEach(f => f()), hear: m => w.heard({ from: 'agora', what: m }), play(s) { let r; for (let i = 0; i < s; i += 2) { this.touch(); r = run(2); } return r; } };
}
{ const m = machine(() => 8), r = m.play(60); say('a machine with room: full rate, every dot', r.rate > 55 && r.dots === 1.75 && !r.step, r); const i = m.run(30), j = m.run(4); say('nobody touching it: half the pictures', j.rate <= 31 && j.dots === 1.75, j); const k = m.play(4); say('touched again: full rate at once', k.rate > 55, k); }
{ const m = machine(d => 8 * d * d); const r = m.play(60); say('slow because of the dots: fewer, and full rate', r.dots < 1.75 && r.rate > 50, r); const l = m.play(240); say('and it settles', l.dots < 1.75 && l.rate > 45, l); }
{ const m = machine(() => 8, 1000 / 30); m.play(40); const r = m.play(40); say('held to 30 by a battery saver: every dot comes back', r.dots === 1.75 && !r.choking, r); }
{ const m = machine((d, s) => s < 40 ? 160 : 8), r = m.play(20); say('choking: fewest dots, the others told', r.choking && r.dots < 1 && m.said.at(-1).press === 3, r); const f = m.play(90); say('free again: everything back', !f.choking && f.dots === 1.75 && f.rate > 55, f); }
{ const m = machine((d, s) => s > 20 && s < 20.4 ? 700 : 8), r = m.play(40); say('one hitch changes nothing', r.dots === 1.75 && !r.choking && !r.step, r); }
{ const m = machine(() => 8); m.play(10); m.hear({ here: true }); const r = m.run(6); say('the other game is in use: about 30', r.away && r.rate > 24 && r.rate < 34, r); m.hear({ press: 3 }); const h = m.run(6); say('and nearly still when that one is choking', h.rate <= 5, h); }
process.exit(ok ? 0 : 1);
