// Opens Vassalia and Agora through Concord's door in two windows of one browser, plays both to the end, and prints every
// letter that crossed. Agora fights are skipped at top speed. Vassalia follows its own Hint.
//   node tools/serve.mjs &  then  node tests/link/pair.mjs [mode] [out folder]
// Agora's Saga stays locked here as it does for everyone: give an unlocked browser profile's storage in CONCORD_STATE to test it.
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const mode = process.argv[2] || 'sundering', out = process.argv[3] || '/tmp', base = process.env.BASE || 'http://127.0.0.1:8100';
const seed = process.env.SEED || String(1 + Math.floor(Math.random() * 9999)), skill = process.env.SKILL || 'good';
const b = await chromium.launch({ args: ['--mute-audio'] });
const ctx = await b.newContext({ viewport: { width: 700, height: 760 }, storageState: process.env.CONCORD_STATE || undefined });
const s = 'test' + Date.now().toString(36), errs = [];
const watch = (p, n) => { p.on('pageerror', e => errs.push(n + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(n + ' console: ' + m.text().slice(0, 200)); }); };
const set = await ctx.newPage(); await set.goto(base + '/concord/README.md');
await set.evaluate(([s, mode]) => localStorage.setItem('concord.' + s, JSON.stringify({ id: s, games: ['vassalia', 'agora'], map: 'irq', mode, n: 1, house: 'Sumerians of Ur', head: 0 })), [s, mode]); await set.close();
const V = await ctx.newPage(), A = await ctx.newPage(); watch(V, 'vassalia'); watch(A, 'agora');
const t0 = Date.now();
await Promise.all([V.goto(`${base}/concord/play/?game=vassalia&map=irq&s=${s}`), A.goto(`${base}/concord/play/?game=agora&mode=${mode}&s=${s}&seed=${seed}&tut=0`)]);
await V.waitForFunction(() => typeof S !== 'undefined' && S?.easy, null, { timeout: 60000 }); await A.waitForFunction(() => window.CONCORD?.match?.(), null, { timeout: 60000 }); // games open one after another
const log = (...a) => console.log(((Date.now() - t0) / 1000).toFixed(0).padStart(4) + 's', ...a);
const read = p => p.evaluate(s => ({ v: JSON.parse(localStorage.getItem(`concord.${s}.st.vassalia`)), a: JSON.parse(localStorage.getItem(`concord.${s}.st.agora`)) }), s);

// one Vassalia turn, by the Hint
const vTurn = () => V.evaluate(async skill => {
  const ask = document.querySelector('#concordAsk button'); if (ask) ask.click();
  if (S.over || !myTurn()) return S.over ? 'over' : 'wait';
  const me = S.hi;
  for (let n = 0; n < 30 && !S.over; n++) {
    const h = HINT.pick(me); if (h.end || h.p < 0 || skill === 'poor' && n > 0) break;
    const p = h.p, v = S.pv[p], kind = v.o === -1 ? 'claim' : v.o !== me ? 'attack' : /market/.test(h.t) ? 'market' : 'army';
    const cost = { claim: claimCost(me), market: marketCost(me), army: recruitCost(me) }[kind];
    if (cost && !has(me, cost) && !tryAfford(me, cost)) break;
    if (kind === 'claim') doClaim(me, p); else if (kind === 'market') doMarket(me, p); else if (kind === 'army') doRecruit(me, p);
    else { const a = P[p].adj.filter(q => S.pv[q].o === me).sort((x, y) => ready(y) - ready(x))[0]; doAttack(me, a, p); }
  }
  renderAll(); const r = S.round; endTurnNow(); return 'played round ' + r;
}, skill);
// one Agora step, by its own buttons: rules.js is the same module the page plays with, and the match is found through the link
const aStep = () => A.evaluate(async skill => {
  const click = s => { const e = document.querySelector(s); if (e && e.getClientRects().length && !e.disabled) { e.click(); return true; } return false; };
  if (window.__g?.over) return 'over';
  if (click('#tale.on .begin')) return 'story';
  const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = window.CONCORD.match?.();
  if (!G) return 'wait'; window.__g = G; if (G.over) return 'over';
  if (document.querySelector('#arena3d.on')) { document.querySelector('#b3skip, [data-skip]')?.click(); return 'fight'; }
  if (G.fight) return 'fight';
  if (skill !== 'poor' || G.round < 3) R.autoTurn(G); else while (G.pending.length) R.answer(G, G.pending[0].options?.[0]?.id ?? G.pending[0].options?.[0] ?? 0);
  document.querySelector('[data-done], #modal.show .btn')?.click();
  dispatchEvent(new Event('resize'));
  return click('[data-a="fight"]') ? 'to fight ' + R.label(G) : 'no button';
}, skill);
let seen = '', shots = 0, vDone = false, aDone = false; const until = Date.now() + (+process.env.LIMIT || 240000);
const rounds = {};
while (Date.now() < until && !(vDone && aDone)) {
  const a = aDone ? 'over' : await aStep().catch(e => 'err ' + e.message.slice(0, 150)); if (a !== seen && a !== 'fight') log('A', a); seen = a; aDone = a === 'over';
  const st = await read(V), stage = st.a?.stage || 1;
  // keep step: about two Agora rounds to each Vassalia round
  const n = +(st.a?.round?.split('-')[1] || 0) + (stage - 1) * 5;
  if (!vDone && (aDone || (st.v?.round || 1) * (+process.env.PACE || 2) <= n + 1)) { const v = await vTurn(); if (v !== 'wait') log('V', v, 'score', st.v?.score, 'lead', st.v?.lead, 'lamp', st.v?.sight); vDone = v === 'over'; }
  if (process.env.SHOTS && shots < 6 && (Date.now() - t0) / 20000 > shots) { shots++; await V.screenshot({ path: `${out}/v${shots}.png` }); await A.screenshot({ path: `${out}/a${shots}.png` }); }
  await A.waitForTimeout(350);
}
await V.waitForTimeout(1500);
const all = await V.evaluate(s => ['vassalia', 'agora'].flatMap(g => JSON.parse(localStorage.getItem(`concord.${s}.ev.${g}`) || '[]')).sort((a, b) => a.at - b.at), s);
const count = {}; for (const e of all) count[e.from + ' ' + e.type] = (count[e.from + ' ' + e.type] || 0) + 1;
console.log('letters', JSON.stringify(count)); console.log('landed in vassalia', JSON.stringify(await V.evaluate(() => S.concord)));
console.log('landed in agora', JSON.stringify(await A.evaluate(() => window.CONCORD.match?.()?.concord)));
console.log(JSON.stringify(await read(V))); console.log('errors', errs.length, [...new Set(errs)].slice(0, 8));
await V.screenshot({ path: `${out}/v-end.png` }); await A.screenshot({ path: `${out}/a-end.png` });
console.log('keys', await V.evaluate(() => Object.keys(localStorage).filter(k => !k.startsWith('concord.'))));
await b.close();
