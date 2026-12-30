// The Hint Council's advice, checked without a screen, through Vassalia's own rules.   node tests/council.mjs [games, 1000]
// Every move must be legal and really happen; every sentence must be whole; a trade must be named when one is needed; what the
// philosopher says you can afford must be true; and obeying one officer all game must do worse than Vassalia's own hint.
import fs from 'node:fs'; import { createRequire } from 'node:module';
const V = new URL('../../Anatolia/', import.meta.url).pathname, N = +process.argv[2] || 1000;
let src = fs.readFileSync(V + 'tests/easy-balance.js', 'utf8').replace("path.join(__dirname, '..', 'js')", JSON.stringify(V + 'js')).replace("fid: MAPS[map].houses[0].id", "fid: MAPS[map].houses.find(h => h.name === 'Sumerians of Ur').id").replace('require.main === module', 'false');
const mind = fs.readFileSync(new URL('../council/mind.js', import.meta.url), 'utf8');
const mine = `const theName = (i, lower) => S.f[i].name; ${mind}; const COUNCIL = window.COUNCIL;
  const seen = globalThis.SEEN = { turns: 0, two: 0, three: 0, even: 0, danger: 0, bad: [], n: 0, said: new Set() }, bad = (w, x) => { if (seen.bad.length < 12) seen.bad.push(w + ': ' + x); };
  const did = (fi, m) => m.k === 'claim' ? tryAfford(fi, claimCost(fi)) && doClaim(fi, m.p) : m.k === 'market' ? tryAfford(fi, marketCost(fi)) && doMarket(fi, m.p) : m.k === 'army' ? tryAfford(fi, recruitCost(fi)) && doRecruit(fi, m.p) : !!doAttack(fi, m.from, m.p);
  const cost = (fi, m) => ({ claim: claimCost, market: marketCost, army: recruitCost }[m.k]?.(fi) || {});
  function look(fi, first) {
    const s = COUNCIL.sit(fi); seen.n++; if (first) { seen.turns++; if (s.real.length > 1) seen.two++; if (s.real.length > 2) seen.three++; } if (s.even) seen.even++; if (s.danger) seen.danger++;
    for (const r of s.real) for (const t of [COUNCIL.does(r.m), COUNCIL.plain(fi, r.m), COUNCIL.clear(fi, r.m)]) { if (/undefined|NaN|null|  |\\.\\./.test(t)) bad('words', t); seen.said.add(t.replace(/\\d+/g, '#')); }
    for (const r of s.real) if (!has(fi, cost(fi, r.m)) && !/First trade/.test(COUNCIL.plain(fi, r.m))) bad('trade not named', COUNCIL.does(r.m));
    for (const g of ['', 'alfarabi', 'alghazali', 'ibnsina']) { const t = COUNCIL.weigh(fi, s, g); if (/undefined|NaN|null|  /.test(t) || s.real.length && !t) bad('philosopher', t); const l = s.real.map(r => r.m), sum = l.reduce((a, m) => { for (const r of RES) a[r] += cost(fi, m)[r] || 0; return a; }, { F: 0, M: 0, G: 0 }); if (/afford (both|all three)/.test(t) !== (l.length > 1 && !!HINT.plan(fi, sum))) bad('afford', t); if (first && globalThis.SHOW-- > 0) console.log('  ' + s.real.map(r => r.seats.join('+') + ': ' + COUNCIL.does(r.m) + '. ' + COUNCIL.plain(fi, r.m) + ' | ' + COUNCIL.clear(fi, r.m)).join('\\n  ') + '\\n  ' + (g || 'scribe') + ': ' + t + '\\n'); }
    return s;
  }
  const obey = seat => fi => { let n = 0; for (; n < 30; n++) { const m = look(fi, !n).says.find(x => x.seat === seat).m; if (!m) break; if (!did(fi, m)) { bad('could not be played', COUNCIL.does(m)); break; } } return n; };
  const POL = { treasurer: obey('treasurer'), marshal: obey('marshal'), chancellor: obey('chancellor'), mix(fi) { let n = 0; for (; n < 30; n++) { const l = look(fi, !n).real; if (!l.length) break; if (!did(fi, pick(l).m)) { bad('could not be played', ''); break; } } return n; },`;
src = src.replace('const POL = {', () => mine.replace(/[\\`$]/g, '\\$&')); const f = '/tmp/council-test.cjs'; fs.writeFileSync(f, src); globalThis.SHOW = +process.env.SHOW || 0;
const run = createRequire(import.meta.url)(f), won = {}; let fail = 0; const ok = (w, y, m = '') => { if (!y) fail++; console.log(y ? 'ok  ' : 'BAD ', w, m); };
for (const p of ['hint', 'treasurer', 'marshal', 'chancellor', 'mix']) { let w = 0; for (let i = 0; i < N; i++) if (run('irq', 1000 + i * 7919, p, { head: 0 }).place === 1) w++; won[p] = Math.round(100 * w / N); }
console.log('won, of', N, JSON.stringify(won)); const s = globalThis.SEEN;
console.log(`sittings ${s.n}; at the start of a turn two or more moves ${Math.round(100 * s.two / s.turns)}%, three ${Math.round(100 * s.three / s.turns)}%; even ${s.even}; danger ${s.danger}; ways of saying it ${s.said.size}`);
ok('every move is legal, every sentence whole, every trade named', !s.bad.length, s.bad.join(' | '));
for (const p of ['treasurer', 'marshal', 'chancellor']) ok(`obeying the ${p} alone is worse than the hint`, won[p] < won.hint - 5, `${won[p]} against ${won.hint}`);
ok('there is usually something to discuss', s.two / s.turns > .7); process.exit(fail ? 1 : 0);
