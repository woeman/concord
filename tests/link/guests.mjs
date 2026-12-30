// The philosopher who sits in both games, the crown's free look, and the people who flee. Each is started by the game itself
// and looked for in the other one.   node tools/serve.mjs &   then   node tests/link/guests.mjs [out folder]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const out = process.argv[2] || '/tmp', base = process.env.BASE || 'http://127.0.0.1:8100', b = await chromium.launch({ args: ['--mute-audio'] }), errs = []; let bad = 0;
const check = (what, ok, more = '') => { if (!ok) bad++; console.log(ok ? 'ok  ' : 'BAD ', what, more); };
async function pair(name) {
  const ctx = await b.newContext({ viewport: { width: 1500, height: 900 } }), id = 'guest' + name + Date.now().toString(36), V = await ctx.newPage(), A = await ctx.newPage();
  for (const p of [V, A]) p.on('pageerror', e => errs.push(name + ': ' + e.message));
  await V.goto(base + '/concord/README.md'); await V.evaluate(id => { localStorage.setItem('anatolia81.view', 'flat'); localStorage.setItem('concord.' + id, JSON.stringify({ id, n: 1, games: ['vassalia', 'agora'], map: 'irq', house: 'Sumerians of Ur', head: 0, mode: 'saga' })); }, id);
  await Promise.all([V.goto(`${base}/concord/play/?game=vassalia&map=irq&s=${id}`), A.goto(`${base}/concord/play/?game=agora&mode=saga&s=${id}&seed=11&tut=0&flat=1&story=0`)]);
  await V.waitForFunction(() => typeof S !== 'undefined' && S?.easy && myTurn(), null, { timeout: 60000 }); await A.waitForFunction(() => window.CONCORD?.match?.() && CONCORD.held, null, { timeout: 60000 }); await A.waitForTimeout(1500);
  return { V, A };
}
const turn = V => V.evaluate(async () => { document.querySelector('#concordAsk button')?.click(); const r = S.round; endTurnNow(); for (let n = 0; n < 400 && !(S.round > r && myTurn()) && !CONCORD.waits; n++) await new Promise(r => setTimeout(r, 50)); });
const rounds = (A, n, want) => A.evaluate(async ([n, want]) => { const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match(); G.players[0].hp = 60; for (let k = 0; k < n && !G.over; k++) { while (G.pending.length) { const p = G.pending[0], o = p.options?.[0]; R.answer(G, p.kind === 'counsel' && p.options.includes(want) ? want : o?.id ?? o?.cid ?? o ?? 0); if (G.pending[0] === p) G.pending.shift(); } R.autoTurn(G); R.startFight(G); if (G.fight) R.finishFight(G); } await new Promise(r => setTimeout(r, 200)); return { label: R.label(G), free: G.players[0].freeRolls, counsel: G.players[0].counsel, bench: G.players[0].bench.length }; }, [n, want]);

async function guest(id, name) {
  const { V, A } = await pair(id); await V.evaluate(() => { S.concord.alone = 4; }); // the meetings have a test of their own
  if (id === 'alfarabi') await V.evaluate(() => { S.f[1].ch = 'locke'; S.f[1].cp = 'al-farabi'; });
  // the card in Agora says what each would do for the land
  if (!(await A.evaluate(() => document.querySelectorAll('.sage').length))) await A.click('#shopbar [data-a="fight"]').catch(() => {}); await A.waitForTimeout(1200);
  if (id === 'alfarabi') { const said = await A.evaluate(() => [...document.querySelectorAll('.sage .sage-land')].map(e => e.textContent)); check('all three cards say what they do in Vassalia', said.length === 3, said.join(' / ')); await A.screenshot({ path: `${out}/guest-cards.png` }); }
  const a = await rounds(A, 1, id); check(`${name} invited`, a.counsel[0] === id, a.counsel.join());
  await turn(V); await V.waitForTimeout(500); const v = await V.evaluate(() => ({ guest: S.concord.guest, strip: [...document.querySelectorAll('#councilStrip .cguest')].map(e => e.title), log: S.log.slice(0, 6).map(l => l.s), rival: personOf(1, 'ch').name }));
  check(`${name} sits in Vassalia`, v.guest === id && v.strip.length === 1, v.strip[0]); if (id === 'alfarabi') check('and has left the rival who had him', v.rival !== 'Al-Farabi', 'now ' + v.rival);
  if (id === 'alfarabi') check('gold for a market', await V.evaluate(async () => { for (const p of ownList(S.hi).slice(0, 2)) S.pv[p].mk = 1; const n = S.round; const was = S.log.length; endTurnNow(); for (let i = 0; i < 400 && !(S.round > n && myTurn()); i++) await new Promise(r => setTimeout(r, 50)); return S.log.some(l => /Al-Farabi’s city brings in 1 Gold/.test(l.s)); }));
  if (id === 'alghazali') check('your capital defends at +1, a rival’s does not', await V.evaluate(() => { const mine = S.f[S.hi].cap, his = S.f[1].cap, g = S.concord.guest, a = bonuses(1, mine)[1], c = bonuses(S.hi, his)[1]; S.concord.guest = ''; const r = a - bonuses(1, mine)[1] === 1 && c === bonuses(S.hi, his)[1]; S.concord.guest = g; return r; }));
  if (id === 'ibnsina') check('one army comes back after a loss', await V.evaluate(async () => { S.concord.hurt = 1; const n = S.round; endTurnNow(); for (let i = 0; i < 400 && !(S.round > n && myTurn()); i++) await new Promise(r => setTimeout(r, 50)); return S.log.some(l => /Ibn Sina sends 1 army back/.test(l.s)) && !S.concord.hurt; }));
  await V.evaluate(() => { if (sideTab !== 'realm') openTab('realm'); document.querySelector('#treasury .cguest')?.scrollIntoView({ block: 'center' }); }); await V.waitForTimeout(700); check('and is in the House page', await V.evaluate(() => !!document.querySelector('#treasury .cguest'))); await V.screenshot({ path: `${out}/guest-${id}.png` });
}
async function crownAndBoats() {
  const { V, A } = await pair('crown'); const was = await rounds(A, 1); check('no free look without the crown', was.free === 0, JSON.stringify(was));
  await V.evaluate(() => { S.crown = { p: S.f[S.hi].cap, v: 3, to: S.hi, lead: 1, gap: 0, rally: 0, r: S.round }; renderAll(); }); await V.waitForTimeout(500);
  check('Vassalia says what the crown does', await V.evaluate(() => /free look/.test(document.querySelector('#concordSlip')?.textContent || '')));
  const one = await rounds(A, 1), two = await rounds(A, 1); check('a free look at every shop while you hold it', one.free === 1 && two.free === 1, one.free + ' ' + two.free);
  await A.evaluate(() => { const p = CONCORD.match().players[0]; p.bench.length = 0; });
  const lost = await V.evaluate(() => { const me = S.hi, to = S.f[me].cap, from = P[to].adj.find(q => !isCap(q)); S.pv[from].o = 1; S.pv[from].a = 60; S.pv[from].sp = 0; S.crown = null; const r = doAttack(1, from, to); renderAll(); return { won: r?.won, place: P[to].n }; }); await V.waitForTimeout(300);
  const fled = await A.evaluate(async () => { const R = await import(new URL('js/agora/rules.js', document.baseURI)), D = await import(new URL('../js/data.js', document.baseURI)), G = CONCORD.match(), n = G.players[0].bench.length; while (G.pending.length) { const p = G.pending[0], o = p.options?.[0]; R.answer(G, o?.id ?? o?.cid ?? o ?? 0); if (G.pending[0] === p) G.pending.shift(); } R.startFight(G); if (G.fight) R.finishFight(G); await new Promise(r => setTimeout(r, 900)); const u = [...G.players[0].bench, ...G.players[0].board].sort((a, b) => a.uid - b.uid).at(-1); return { all: G.concord.seen.all, who: u && D.byId[u.cid].name, realm: u && D.byId[u.cid].realm, free: G.players[0].freeRolls, slip: document.querySelector('#concordSlip')?.innerText }; });
  check('a province lost sends one of its own to your bench', lost.won && fled.all.boats === 1 && ['sumer', 'babylon'].includes(fled.realm), JSON.stringify({ ...lost, ...fled })); check('the free look goes with the crown', fled.free === 0); await A.screenshot({ path: `${out}/boats.png` });
}
await Promise.all([guest('alfarabi', 'Al-Farabi'), guest('alghazali', 'Al-Ghazali'), guest('ibnsina', 'Ibn Sina'), crownAndBoats()].map(p => p.catch(e => { bad++; console.log('BAD ', e.message.slice(0, 400)); })));
check('no page errors', !errs.length, [...new Set(errs)].slice(0, 4).join(' | ')); console.log(bad ? bad + ' BAD' : 'all good'); await b.close(); process.exit(bad ? 1 : 0);
