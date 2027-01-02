// What Agora's court costs to draw, from the counts and not the seconds, so a machine with no graphics card gives a fair answer.
//   node tools/serve.mjs, then node tests/speed/court.mjs [match] [our champions, by id and star: kusarikku-3,girtablilu-2]
// Everything is loaded and counted, but the drawing itself is left out, so the court looks empty. HEADS=1 turns on Concord's own champions. HIGH=1 counts the full picture, as a good machine draws it.
// The same buyers, the same seed and both philosophers each time, so two versions can be set side by side (AT=http://127.0.0.1:port).
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const B = process.env.AT || 'http://127.0.0.1:8100', mode = process.argv[2] || 'sundering', want = (process.argv[3] || '').split(',').filter(Boolean).map(x => x.split(/-(?=\d$)/)), sages = (process.env.SAGES || 'ibnsina,alfarabi').split(','), bad = [];
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 1440, height: 820 } }); p.setDefaultTimeout(60000); p.on('pageerror', e => bad.push(e.message));
await p.addInitScript(heads => {
  if (heads) localStorage.setItem('concord.headwaters', '1');
  const P = WebGL2RenderingContext.prototype, all = window.GPU = new Map(), of = gl => all.get(gl) || (all.set(gl, { tex: new Map(), buf: new Map(), calls: 0, faces: 0 }), all.get(gl)), hook = (f, g) => { const was = P[f]; P[f] = function (...a) { g(this, a); return was.apply(this, a); }; };
  const bind = { 3553: 32873, 34067: 34068, 32879: 32874, 35866: 35869 }, wide = f => ({ 34842: 8, 34836: 16, 33321: 1, 33323: 2, 35898: 4, 36012: 4 }[f] || 4), put = (gl, t, n) => { const x = gl.getParameter(bind[t]); if (x) of(gl).tex.set(x, n); };
  hook('texStorage2D', (gl, [t, n, f, w, h]) => put(gl, t, w * h * wide(f) * (n > 1 ? 4 / 3 : 1) * (t === 34067 ? 6 : 1)));
  hook('texImage2D', (gl, a) => { if (a[1]) return; const t = a[0] >= 34069 && a[0] <= 34074 ? 34067 : a[0], s = a.length > 6 ? [a[3], a[4]] : [a[5]?.width || 0, a[5]?.height || 0]; put(gl, t, s[0] * s[1] * wide(a[2]) * 4 / 3 * (t === 34067 ? 6 : 1)); });
  hook('deleteTexture', (gl, [t]) => of(gl).tex.delete(t));
  hook('bufferData', (gl, [t, d]) => { const x = gl.getParameter({ 34962: 34964, 34963: 34965 }[t] || 35368); if (x) of(gl).buf.set(x, typeof d === 'number' ? d : d?.byteLength || 0); }); hook('deleteBuffer', (gl, [x]) => of(gl).buf.delete(x));
  for (const [f, n, m] of [['drawElements', 1], ['drawArrays', 2], ['drawElementsInstanced', 1, 4], ['drawArraysInstanced', 2, 3]]) P[f] = function (...a) { const s = of(this); s.calls++; if (a[0] === 4) s.faces += a[n] / 3 * (m ? a[m] : 1); };
}, !!process.env.HEADS);
await p.goto(B + '/concord/README.md'); await p.evaluate(h => h && localStorage.setItem('agora-quality', 'high'), !!process.env.HIGH); await p.evaluate(m => localStorage.setItem('concord.courtcost', JSON.stringify({ id: 'courtcost', n: { marib: 7, dhiban: 8, palmyra: 9, megiddo: 10 }[m] || 1, games: ['vassalia', 'agora'], map: { marib: 'yem', dhiban: 'jor', palmyra: 'syr', megiddo: 'isr' }[m] || 'irq', battle: m, mode: m, made: Date.now() })), mode);
await p.goto(`${B}/concord/play/?game=agora&mode=${mode}&s=courtcost&seed=11&tut=0&story=0`); await p.waitForFunction(() => window.CONCORD?.match?.());
await p.evaluate(async ([want, [mine, his]]) => {
  const R = await import(new URL('js/agora/rules.js', document.baseURI)), F = await import(new URL('js/agora/fight3d.js', document.baseURI)), G = CONCORD.match(); window.F = F;
  const settle = () => { while (G.pending.length) { const q = G.pending[0], o = q.options?.[0]; R.answer(G, q.kind === 'counsel' ? mine : o?.id ?? o?.cid ?? o ?? 0); if (G.pending[0] === q) G.pending.shift(); } };
  settle(); const me = G.players[0]; me.gold = 90; me.level = 7; R.autoTurn(G); settle();
  if (want.length) { const u = me.board || me.units || []; window.UNITS = u.map(x => x && Object.keys(x)); u.filter(Boolean).forEach((x, i) => { const w = want[i % want.length]; x.cid = w[0]; x.star = +w[1] || 1; }); }
  me.counsel = [mine]; me.observer = mine; document.querySelector('#tale.on .begin')?.click(); dispatchEvent(new Event('resize')); const b = window.B3 = await F.board3d(); b.seat(mine); b.seatRival(his);
}, [want, sages]);
await p.waitForFunction(([a, b]) => B3.observerId === a && B3.rival?.observerId === b, sages, { timeout: 8000 }).catch(() => {}); await p.waitForFunction(() => B3.figs.size && [...B3.figs.values()].every(f => !(f.modelKey || f.cid) || B3.models[f.modelKey || f.cid]?.state?.match(/ok|none/))).catch(() => bad.push('a champion never came')); await p.waitForTimeout(3500);
const r = await p.evaluate(async () => {
  const gl = B3.R.getContext(), s = GPU.get(gl), mb = m => Math.round([...m.values()].reduce((a, x) => a + x, 0) / 1048576), pics = 8; s.calls = s.faces = 0; let n = 0; const paint = B3.R.render; await new Promise(ok => { const go = () => ++n > pics ? ok() : requestAnimationFrame(go); requestAnimationFrame(go); });
  const out = { champions: [...B3.figs.values()].map(f => f.modelKey || f.cid).join(' '), calls: Math.round(s.calls / pics), faces: Math.round(s.faces / pics), pictureMB: mb(s.tex), shapeMB: mb(s.buf), textures: s.tex.size, level: [...B3.figs.values()].map(f => f.detail?.level ?? '-').join(''), hall: B3.arenaTheme || !!B3.arena, each: {} };
  for (const [k, m] of Object.entries(B3.models)) if (m.state === 'ok') out.each[k.split('/').pop()] = [...m.detail?.levels?.values() || []].reduce((a, l) => (l.forEach((g, i) => a[i] = (a[i] || 0) + Math.round(g.index.count / 3)), a), []).join(' > ');
  return out;
}); if (process.env.FALL) r.fall = await p.evaluate(async () => { // the first Saga's fall to its lower floor: what is drawn, and every wait on the way
  const s = GPU.get(B3.R.getContext()), mb = m => Math.round([...m.values()].reduce((a, x) => a + x, 0) / 1048576), waits = [], t0 = performance.now(); let last = t0, on = true, most = 0, calls = 0, pics = 0, made = 0; s.calls = s.faces = 0;
  const link = WebGL2RenderingContext.prototype.linkProgram; WebGL2RenderingContext.prototype.linkProgram = function (x) { made++; waits.push([Math.round(performance.now() - t0), 'shader']); return link.call(this, x); };
  const go = () => { const n = performance.now(); if (n - last > 90) waits.push([Math.round(last - t0), Math.round(n - last)]); last = n; most = Math.max(most, s.faces); calls = Math.max(calls, s.calls); s.calls = s.faces = 0; pics++; if (on) requestAnimationFrame(go); }; requestAnimationFrame(go);
  await F.crossSundering(['fall'], 'shrine'); const end = performance.now(); await new Promise(f => setTimeout(f, 1500)); on = false; s.calls = s.faces = 0; let n = 0; await new Promise(ok => { const g = () => ++n > 8 ? ok() : requestAnimationFrame(g); requestAnimationFrame(g); });
  return { took: Math.round(end - t0), pics, mostFaces: Math.round(most), mostCalls: calls, shaders: made, below: { calls: Math.round(s.calls / 8), faces: Math.round(s.faces / 8), pictureMB: mb(s.tex) }, level: B3.arena.level, waits: waits.slice(0, 40).map(w => w.join(':')).join(' ') };
}); const { each, ...sum } = r; console.log(B, mode, JSON.stringify(sum), '\n  faces by distance:', JSON.stringify(each)); if (bad.length) console.log('BAD', [...new Set(bad)].slice(0, 4)); await b.close(); process.exit(bad.length ? 1 : 0);
