// Yew with another game, or all three, through the door. Yew's waves are worked out by its own rules at speed.
//   node tests/link/wall.mjs [agincourt|crecy|ishtar] [yew,agora | yew,vassalia | all]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const battle = process.argv[2] || 'agincourt', games = process.argv[3] === 'all' ? ['vassalia', 'agora', 'yew'] : (process.argv[3] || 'yew,agora').split(','), B = process.env.BASE || 'http://127.0.0.1:8100', id = 'wall' + Date.now().toString(36);
const b = await chromium.launch({ args: ['--mute-audio'] }), ctx = await b.newContext({ viewport: { width: 640, height: 480 } }), errs = [], P = {};
await ctx.addInitScript(() => { try { localStorage.setItem('anatolia81.view', 'flat'); } catch { /* about:blank */ } });
const first = await ctx.newPage(); await first.goto(B + '/concord/README.md');
await first.evaluate(([id, games]) => localStorage.setItem('concord.' + id, JSON.stringify({ id, n: 1, games, map: 'irq', house: 'Sumerians of Ur', head: 0, mode: 'sundering' })), [id, games]);
const url = { vassalia: `map=irq`, agora: `mode=sundering&tut=0&flat=1&story=0&seed=7`, yew: `battle=${battle}` };
for (const g of games) { const p = P[g] = await ctx.newPage(); p.on('pageerror', e => errs.push(g + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(g + ': ' + m.text().slice(0, 160)); }); }
await Promise.all(games.map(g => P[g].goto(`${B}/concord/play/?game=${g}&s=${id}&${url[g]}`)));
await P.yew.waitForFunction(() => window.Yew?.b, null, { timeout: 60000 }); if (P.agora) await P.agora.waitForFunction(() => CONCORD?.match?.(), null, { timeout: 60000 }); if (P.vassalia) await P.vassalia.waitForFunction(() => typeof S !== 'undefined' && S?.easy, null, { timeout: 60000 });
await P.yew.waitForTimeout(1500);
const wave = () => P.yew.evaluate(async () => {
  const b = Yew.b, R = Yew.S, wait = ms => new Promise(r => setTimeout(r, ms)); if (b.phase === 'over') return true;
  document.querySelector('#card:not([hidden]) #card-go')?.click(); document.querySelector('.skip')?.click();
  if (b.phase === 'deploy') { R.historicalDeployment(b); b.phase = 'between'; }
  R.startWave(b); await wait(400); for (let i = 0; b.phase === 'battle' && i < 20000; i++) { R.step(b, 1 / 20); if (i % 400 === 0) await wait(0); } await wait(400);
  return { phase: b.phase, wave: b.wave + 1, t: Math.round(b.t), gold: Math.round(b.gold), result: b.result, got: b.concord?.seen.all };
});
const court = () => P.agora?.evaluate(async () => { const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match(); for (let k = 0; k < 4 && !G.over; k++) { R.autoTurn(G); while (G.pending.length) { const p = G.pending[0], o = p.options?.[0]; R.answer(G, o?.id ?? o?.cid ?? o ?? 0); if (G.pending[0] === p) G.pending.shift(); } R.startFight(G); if (G.fight) R.finishFight(G); if (!G.over && R.you(G).hp <= 0) R.playOn(G); } return { round: R.label(G), got: G.concord?.seen.all, over: G.over && G.over.place }; });
const land = () => P.vassalia?.evaluate(async () => { const wait = ms => new Promise(r => setTimeout(r, ms)); for (let n = 0; n < 300 && !S.over && !myTurn(); n++) await wait(50); if (S.over) return 'over'; await wait(20); document.querySelector('#concordAsk button')?.click(); const me = S.hi; for (let n = 0; n < 12; n++) { const h = HINT.pick(me), p = h.p; if (h.end || p < 0 || S.pv[p].o !== -1 || !tryAfford(me, claimCost(me))) break; doClaim(me, p); } renderAll(); endTurnNow(); return { round: S.round, got: S.concord.seen.all }; });
for (let i = 0; i < 8; i++) { const [y, a, v] = [await wave(), await court(), await land()]; console.log(JSON.stringify({ y, a, v })); if (y === true || y.phase === 'over') break; }
await P.yew.waitForTimeout(600); console.log('yew', await P.yew.evaluate(id => localStorage.getItem(`concord.${id}.st.yew`), id)); if (P.agora) { await court(); console.log('court', JSON.stringify(await court())); } if (P.vassalia) { console.log('land', JSON.stringify(await land())); }
console.log('errors', errs.length, [...new Set(errs)].slice(0, 6)); await b.close();
