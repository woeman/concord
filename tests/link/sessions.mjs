// Plays whole linked sessions fast: the two real games in two windows, through Concord's door, with the fights worked out by
// Agora's own rules instead of shown. Three or four Agora rounds to each Vassalia turn
// (PACE=1 or PACE=8 drags one far behind the other, to try the meeting points). `met` counts the waits: land, then court.
//   node tools/serve.mjs &   then   node tests/link/sessions.mjs [how many] [unlinked]
// Each row says who won what, what crossed, and any error. Good and poor players take turns.
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const pace = +process.env.PACE || 3, many = +process.argv[2] || 6, alone = process.argv[3] === 'unlinked', base = process.env.BASE || 'http://127.0.0.1:8100', mode = process.env.MODE || 'sundering';
const place = { id: '', n: +process.env.N || 1, games: ['vassalia', 'agora'], map: process.env.MAP || 'irq', house: process.env.HOUSE || 'Sumerians of Ur', head: process.env.HEAD ? +process.env.HEAD : process.env.MAP ? undefined : 0, mode }; // a map's own head start, unless one is given
const b = await chromium.launch({ args: ['--mute-audio'] }), sums = {};
async function session(i) {
  const land = process.env.LAND || (i % 2 ? 'builder' : 'hint'), court = i % 4 < 2 ? 'good' : 'poor', id = 'test' + i + Date.now().toString(36), errs = [];
  const ctx = await b.newContext({ viewport: { width: 900, height: 700 }, storageState: process.env.CONCORD_STATE || undefined });
  await ctx.addInitScript(() => { try { localStorage.setItem('anatolia81.view', 'flat'); } catch { /* about:blank */ } });
  // LEAN=1: no pictures or sound, and quick rivals, for long runs. Missing pictures are then not counted as errors.
  const lean = !!process.env.LEAN; if (lean) await ctx.route(/\.(webp|png|jpe?g|mp3|ogg|m4a|wav|glb|agm|mp4|webm)(\?|$)/, r => r.abort());
  const V = await ctx.newPage(), A = await ctx.newPage();
  for (const [p, n] of [[V, 'vassalia'], [A, 'agora']]) { p.on('pageerror', e => errs.push(n + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !(lean && /Failed to load/.test(m.text()))) errs.push(n + ': ' + m.text().slice(0, 160)); }); }
  await V.goto(base + '/concord/README.md'); await V.evaluate(([k, v]) => localStorage.setItem(k, v), ['concord.' + id, JSON.stringify({ ...place, id, games: alone ? ['vassalia'] : place.games })]);
  if (alone) await A.close();
  await Promise.all([V.goto(`${base}/concord/play/?game=vassalia&map=${place.map}&s=${id}`), alone || A.goto(`${base}/concord/play/?game=agora&mode=${mode}&s=${id}&seed=${100 + i}&tut=0&flat=1&story=0`)]);
  await V.waitForFunction(() => typeof S !== 'undefined' && S?.easy && S.hi >= 0, null, { timeout: 60000 }); if (!alone) await A.waitForFunction(() => window.CONCORD?.match?.(), null, { timeout: 60000 });
  if (lean) await V.evaluate(() => { fast = true; });
  const agora = n => A.evaluate(async ([n, court]) => {
    const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match();
    for (let k = 0; k < n && !G.over; k++) { if (court === 'good') { // buys what it already has, then its strongest realm, and fields its best team
      const me = R.you(G); R.autoTurn(G); const own = c => [...me.board, ...me.bench].filter(u => u.cid === c).length;
      for (let n = 0; n < 4 && me.gold >= 6; n++) { for (let i = 0; i < me.shop.length; i++) if (me.shop[i] && own(me.shop[i])) R.buy(G, i); if (me.gold < 14 || !R.roll(G)) break; }
      R.field(G);
    } else if (G.round < 9) R.autoTurn(G); while (G.pending.length) { const p = G.pending[0], o = p.options?.[0]; if (R.answer(G, o?.id ?? o?.cid ?? o ?? 0) === false || G.pending[0] === p) G.pending.shift(); } if (CONCORD.held?.()) break; R.startFight(G); if (G.fight) R.finishFight(G); if (!G.over && R.you(G).hp <= 0) R.playOn(G); }
    await new Promise(r => setTimeout(r, 30)); return !!G.over;
  }, [n, court]);
  const turn = () => V.evaluate(async ([land, said]) => {
    const wait = ms => new Promise(r => setTimeout(r, ms));
    for (let n = 0; n < 400 && !S.over && !myTurn() && !CONCORD.waits; n++) await wait(50); if (CONCORD.waits) return false;
    if (S.over) return true;
    await wait(20); const me = S.hi, ask = document.querySelectorAll('#concordAsk button'); if (ask.length) ask[said].click();
    // keen: storms whatever it has 60% odds of taking, dearest first, and arms the border that faces the best prize
    const worth = q => (isKey(q) ? 10 : 0) + (S.crown?.p === q ? 8 : 0) + 3;
    if (land === 'keen') for (let n = 0; n < 25 && !S.over; n++) {
      const own = ownList(me), pairs = own.flatMap(p => P[p].adj.filter(q => S.pv[q].o !== me).map(q => [p, q])), free = pairs.filter(([, q]) => S.pv[q].o < 0).sort((a, b) => worth(b[1]) - worth(a[1]))[0];
      const hit = pairs.filter(([p, q]) => S.pv[q].o >= 0 && ready(p) > 0).map(([p, q]) => [p, q, winProb(ready(p), S.pv[q].a, ...bonuses(me, q))]).filter(x => x[2] >= .6).sort((a, b) => worth(b[1]) * b[2] - worth(a[1]) * a[2])[0];
      if (hit) { doAttack(me, hit[0], hit[1]); continue; }
      if (free && has(me, claimCost(me))) { doClaim(me, free[1]); continue; }
      const foe = pairs.filter(([, q]) => S.pv[q].o >= 0).sort((a, b) => worth(b[1]) - 2 * S.pv[b[1]].a - worth(a[1]) + 2 * S.pv[a[1]].a)[0];
      if (S.round >= 4 && foe && has(me, recruitCost(me))) { const h = HINT.pick(me); doRecruit(me, /raise an army/.test(h.t) && h.p >= 0 ? h.p : foe[0]); continue; }
      const m = own.find(p => !S.pv[p].mk && !S.pv[p].m); if (m !== undefined && has(me, marketCost(me)) && doMarket(me, m)) continue;
      break;
    } else for (let n = 0; n < 30; n++) {
      const h = HINT.pick(me); if (h.end || h.p < 0) break;
      const p = h.p, v = S.pv[p], kind = v.o === -1 ? 'claim' : v.o !== me ? 'attack' : /market/.test(h.t) ? 'market' : 'army'; if (land === 'builder' && kind === 'attack') break;
      const cost = { claim: claimCost(me), market: marketCost(me), army: recruitCost(me) }[kind]; if (cost && !has(me, cost) && !tryAfford(me, cost)) break;
      if (kind === 'claim') doClaim(me, p); else if (kind === 'market') doMarket(me, p); else if (kind === 'army') doRecruit(me, p); else doAttack(me, P[p].adj.filter(q => S.pv[q].o === me).sort((x, y) => ready(y) - ready(x))[0], p);
      if (S.over) return true;
    }
    renderAll(); EASY.save(); const r = S.round; endTurnNow(); for (let n = 0; n < 600 && !S.over && S.round === r && !CONCORD.waits; n++) await wait(50); return !!S.over;
  }, [land, i % 3]);
  let v = false, a = alone, waits = 0, holds = 0; const t = Date.now();
  while (!(v && a) && Date.now() - t < 150000) { if (!v) v = await turn(); if (!alone) waits += await V.evaluate(() => !!CONCORD.waits); if (!a) a = await agora(v ? 40 : Math.random() < .5 ? pace : pace + 1); if (!a) holds += await A.evaluate(() => !!CONCORD.held?.()); }
  await V.waitForTimeout(700);
  const r = await V.evaluate(() => ({ st: CONCORD.standing('vassalia'), m: S.concord })), g = alone ? null : await A.evaluate(() => ({ st: CONCORD.standing('agora'), m: CONCORD.match().concord }));
  console.log(`${String(i).padStart(3)} ${land}/${court}`.padEnd(18), v && a ? '' : 'STUCK', `land ${r.st?.over?.won ? 'WON ' : 'lost'} ${r.st?.score} by ${r.st?.lead} (${r.st?.renown} from court)`, g ? `court ${g.st?.over?.won ? 'WON ' : 'place ' + g.st?.over?.place}` : '', 'met', waits, holds, 'guest', r.m?.guest, 'said', r.m?.said, 'to land', JSON.stringify(r.m?.seen?.all), 'to court', JSON.stringify(g?.m?.seen?.all), errs.length ? 'ERRORS ' + [...new Set(errs)].slice(0, 3).join(' | ') : '');
  const s = sums[land + '/' + court] ||= { n: 0, land: 0, court: 0, errs: 0, close: 0, lead: 0 }; s.n++; s.close += Math.abs(r.st?.lead ?? 99) <= 3; s.lead += r.st?.lead || 0; s.land += !!r.st?.over?.won; s.court += !!g?.st?.over?.won; s.errs += errs.length;
  if (process.env.SHOT) await V.screenshot({ path: process.env.SHOT }); await ctx.close();
}
let next = 0; await Promise.all(Array.from({ length: +process.env.AT || 3 }, async () => { while (next < many) { const i = next++; await session(i).catch(e => console.log(i, 'FAILED', e.message.slice(0, 300))); } }));
console.log(JSON.stringify(sums)); await b.close();
