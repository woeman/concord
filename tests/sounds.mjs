// A real fight in Agora's court with its sound on: every kind of blow is heard, nothing breaks, and what each sound costs the page.
//   node tools/serve.mjs &  then  node tests/sounds.mjs [mode]        FIELD=1 tries the battles on Vassalia's map instead
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const base = process.env.BASE || 'http://127.0.0.1:8100', mode = process.argv[2] || 'sundering', errs = []; let bad = 0; const ok = (is, w, m = '') => { if (!is) bad++; console.log(is ? 'ok  ' : 'BAD ', w, m); };
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 640, height: 420 } }); p.setDefaultTimeout(100000);
p.on('pageerror', e => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(1, 4).join(' '))); p.on('console', m => m.type() === 'error' && errs.push(m.text().slice(0, 200))); const s = 'snd' + Date.now().toString(36), field = !!process.env.FIELD;
await p.goto(base + '/concord/README.md'); await p.evaluate(([s, m]) => localStorage.setItem('concord.' + s, JSON.stringify({ id: s, games: ['vassalia', 'agora'], map: 'irq', mode: m, n: 1, house: 'Sumerians of Ur', head: 0 })), [s, mode]);
if (field) {
  await p.goto(`${base}/concord/play/?game=vassalia&map=irq&s=${s}`); await p.waitForFunction(() => typeof S !== 'undefined' && S?.easy); await p.mouse.click(2, 200); await p.waitForTimeout(8000);
  const r = await p.evaluate(async () => { let n = 0; const st = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (...a) { if (this.buffer?.duration > 15) n++; return st.apply(this, a); }; const got = {}; for (const k of ['battle', 'battle', 'conquer', 'lose', 'revolt', 'last', 'click']) { const was = n; SFX.play(k); got[k] = n - was; await new Promise(f => setTimeout(f, 400)); } CFG.sound = false; const was = n; SFX.play('battle'); got.off = n - was; return got; });
  ok(['battle', 'conquer', 'lose', 'revolt', 'last'].every(k => r[k] === 1), 'each battle sound is ours', JSON.stringify(r)); ok(!r.click && !r.off, 'a click is still its own, and off is off');
} else {
  await p.goto(`${base}/concord/play/?game=agora&mode=${mode}&s=${s}&seed=11&tut=0&story=0`); await p.waitForFunction(() => window.CONCORD?.match?.()); await p.mouse.click(2, 200);
  const r = await p.evaluate(async () => {
    const V = await import('/concord/sounds/index.js'), L = Object.entries(V.BLOWS).flatMap(([k, v]) => v.map(([at]) => [at, k])), heard = {}, st = AudioBufferSourceNode.prototype.start; let drawn = 0, notes = 0, cost = 0, worst = 0, n = 0;
    AudioBufferSourceNode.prototype.start = function (t, at, ...a) { if (this.buffer?.duration > 60) { const k = L.reduce((x, y) => y[0] <= at + .001 && y[0] > x[0] ? y : x, [-1, ''])[1]; heard[k] = (heard[k] || 0) + 1; } else if (this.buffer?.duration > 4) drawn++; return st.call(this, ...[t, at, ...a].filter(x => x !== undefined)); };
    const dc = AudioNode.prototype.disconnect, go = OscillatorNode.prototype.start; OscillatorNode.prototype.start = function (...a) { this.gone ||= 'off'; return go.apply(this, a); }; OscillatorNode.prototype.disconnect = function (...a) { if (!this.gone) notes++; return dc.apply(this, a); }; // silenced before it began
    const F = await import(new URL('js/agora/fight3d.js', document.baseURI)), { createBattle } = await import(new URL('../js/sim.js', document.baseURI)), side = (l, r) => l.map(([cid, star], i) => ({ cid, star, c: i + 1, r: r + (i % 2), items: [] }));
    const B = createBattle(side([['kingsgate', 2], ['humbaba', 2], ['ifrit', 3]], 4), side([['illuyanka', 2], ['tomblion', 2], ['gallu', 3]], 1), 7, { formation: true });
    const bd = await F.board3d(), on = bd.onContact, wrap = f => function (...a) { const t = performance.now(); const x = f.apply(this, a), d = performance.now() - t; cost += d; worst = Math.max(worst, d); n++; return x; }; bd.onContact = wrap(on); bd.onCast = wrap(bd.onCast);
    bd.R.setSize(64, 42, false); // the sound is what is tried here: with no graphics card a large picture would take all the time
    const t0 = performance.now(); await new Promise(done => { F.play3d(B, { region: 'mideast', you: 'You', foe: 'Them' }, done); setTimeout(done, 55000); });
    return { heard, drawn, notes, over: B.over, took: Math.round((performance.now() - t0) / 1000), n, each: +(cost / Math.max(1, n)).toFixed(3), worst: +worst.toFixed(2) };
  });
  console.log(JSON.stringify(r)); const h = r.heard; ok(h.meet === 1, 'the two sides meet once'); ok(['blade', 'maul', 'bite'].some(k => h[k]) && ['rock', 'flesh', 'scale', 'bronze', 'clay', 'spirit'].some(k => h[k]), 'blows land on something'); ok(h.big || h.crit, 'great blows shake'); ok(Object.keys(h).some(k => k.endsWith('_')), 'spells burst'); ok(h.fall || h.crash, 'the fallen fall'); ok(Object.keys(h).some(k => k.endsWith('_cry')) && Object.keys(h).some(k => k.endsWith('_die')), 'and they roar'); ok(r.drawn < 6, "Agora's own drawn sounds are not heard, but for the first moments", r.drawn); ok(r.notes > 0, 'nor its pure notes', r.notes); ok(r.each < 1, 'a sound costs the page under a millisecond', r.each);
}
ok(!errs.length, 'no page errors', [...new Set(errs)].join(' | ').slice(0, 500)); await b.close(); process.exit(bad ? 1 : 0);
