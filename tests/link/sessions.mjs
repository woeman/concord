// Plays whole linked sessions fast: the two real games in two windows, through Concord's door, with the fights worked out by
// Agora's own rules instead of shown. Three Agora rounds to each Vassalia turn, as DESIGN.md has it.
//   node tools/serve.mjs &   then   node tests/link/sessions.mjs [how many] [unlinked]
// Each row says who won what, what crossed, and any error. Good and poor players take turns.
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const many = +process.argv[2] || 6, alone = process.argv[3] === 'unlinked', base = process.env.BASE || 'http://127.0.0.1:8100', mode = process.env.MODE || 'sundering';
const place = { id: '', n: +process.env.N || 1, games: ['vassalia', 'agora'], map: process.env.MAP || 'irq', house: process.env.HOUSE || 'Sumerians of Ur', head: 0, mode };
const b = await chromium.launch({ args: ['--mute-audio'] }), sums = {};
async function session(i) {
  const land = i % 2 ? 'builder' : 'hint', court = i % 4 < 2 ? 'good' : 'poor', id = 'test' + i + Date.now().toString(36), errs = [];
  const ctx = await b.newContext({ viewport: { width: 900, height: 700 }, storageState: process.env.CONCORD_STATE || undefined });
  await ctx.addInitScript(() => { try { localStorage.setItem('anatolia81.view', 'flat'); } catch { /* about:blank */ } });
  const V = await ctx.newPage(), A = await ctx.newPage();
  for (const [p, n] of [[V, 'vassalia'], [A, 'agora']]) { p.on('pageerror', e => errs.push(n + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(n + ': ' + m.text().slice(0, 160)); }); }
  await V.goto(base + '/concord/README.md'); await V.evaluate(([k, v]) => localStorage.setItem(k, v), ['concord.' + id, JSON.stringify({ ...place, id, games: alone ? ['vassalia'] : place.games })]);
  if (alone) await A.close();
  await Promise.all([V.goto(`${base}/concord/play/?game=vassalia&map=${place.map}&s=${id}`), alone || A.goto(`${base}/concord/play/?game=agora&mode=${mode}&s=${id}&seed=${100 + i}&tut=0&flat=1&story=0`)]);
  await V.waitForFunction(() => typeof S !== 'undefined' && S?.easy && S.hi >= 0, null, { timeout: 60000 }); if (!alone) await A.waitForFunction(() => window.CONCORD?.match?.(), null, { timeout: 60000 });
  const agora = n => A.evaluate(async ([n, court]) => {
    const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match();
    for (let k = 0; k < n && !G.over; k++) { if (court === 'good') { // buys what it already has, then its strongest realm, and fields its best team
      const me = R.you(G); R.autoTurn(G); const own = c => [...me.board, ...me.bench].filter(u => u.cid === c).length;
      for (let n = 0; n < 4 && me.gold >= 6; n++) { for (let i = 0; i < me.shop.length; i++) if (me.shop[i] && own(me.shop[i])) R.buy(G, i); if (me.gold < 14 || !R.roll(G)) break; }
      R.field(G);
    } else if (G.round < 9) R.autoTurn(G); while (G.pending.length) { const p = G.pending[0], o = p.options?.[0]; if (R.answer(G, o?.id ?? o?.cid ?? o ?? 0) === false || G.pending[0] === p) G.pending.shift(); } R.startFight(G); if (G.fight) R.finishFight(G); if (!G.over && R.you(G).hp <= 0) R.playOn(G); }
    await new Promise(r => setTimeout(r, 30)); return !!G.over;
  }, [n, court]);
  const turn = () => V.evaluate(async ([land, said]) => {
    const wait = ms => new Promise(r => setTimeout(r, ms));
    for (let n = 0; n < 400 && !S.over && !myTurn(); n++) await wait(50);
    if (S.over) return true;
    await wait(20); const me = S.hi, ask = document.querySelectorAll('#concordAsk button'); if (ask.length) ask[said].click();
    for (let n = 0; n < 30; n++) {
      const h = HINT.pick(me); if (h.end || h.p < 0) break;
      const p = h.p, v = S.pv[p], kind = v.o === -1 ? 'claim' : v.o !== me ? 'attack' : /market/.test(h.t) ? 'market' : 'army'; if (land === 'builder' && kind === 'attack') break;
      const cost = { claim: claimCost(me), market: marketCost(me), army: recruitCost(me) }[kind]; if (cost && !has(me, cost) && !tryAfford(me, cost)) break;
      if (kind === 'claim') doClaim(me, p); else if (kind === 'market') doMarket(me, p); else if (kind === 'army') doRecruit(me, p); else doAttack(me, P[p].adj.filter(q => S.pv[q].o === me).sort((x, y) => ready(y) - ready(x))[0], p);
      if (S.over) return true;
    }
    renderAll(); EASY.save(); const r = S.round; endTurnNow(); for (let n = 0; n < 600 && !S.over && S.round === r; n++) await wait(50); return !!S.over;
  }, [land, i % 3]);
  let v = false, a = alone; const t = Date.now();
  while (!(v && a) && Date.now() - t < 150000) { if (!v) v = await turn(); if (!a) a = await agora(v ? 40 : 3); }
  await V.waitForTimeout(700);
  const r = await V.evaluate(() => ({ st: CONCORD.standing('vassalia'), m: S.concord })), g = alone ? null : await A.evaluate(() => ({ st: CONCORD.standing('agora'), m: CONCORD.match().concord }));
  console.log(`${String(i).padStart(3)} ${land}/${court}`.padEnd(18), v && a ? '' : 'STUCK', `land ${r.st?.over?.won ? 'WON ' : 'lost'} ${r.st?.score} by ${r.st?.lead} (${r.st?.renown} from court)`, g ? `court ${g.st?.over?.won ? 'WON ' : 'place ' + g.st?.over?.place}` : '', 'said', r.m?.said, 'to land', JSON.stringify(r.m?.seen?.all), 'to court', JSON.stringify(g?.m?.seen?.all), errs.length ? 'ERRORS ' + [...new Set(errs)].slice(0, 3).join(' | ') : '');
  const s = sums[land + '/' + court] ||= { n: 0, land: 0, court: 0, errs: 0, close: 0, lead: 0 }; s.n++; s.close += Math.abs(r.st?.lead ?? 99) <= 3; s.lead += r.st?.lead || 0; s.land += !!r.st?.over?.won; s.court += !!g?.st?.over?.won; s.errs += errs.length;
  if (process.env.SHOT) await V.screenshot({ path: process.env.SHOT }); await ctx.close();
}
let next = 0; await Promise.all(Array.from({ length: +process.env.AT || 3 }, async () => { while (next < many) { const i = next++; await session(i).catch(e => console.log(i, 'FAILED', e.message.slice(0, 300))); } }));
console.log(JSON.stringify(sums)); await b.close();
