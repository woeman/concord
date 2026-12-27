// The meeting points, on Concord's own page with both games framed: each game waits when it is first there, and nothing can
// strand you. Prints one line a check and leaves pictures in the folder given.
//   node tools/serve.mjs &   then   node tests/link/meet.mjs [out folder]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const out = process.argv[2] || '/tmp', base = process.env.BASE || 'http://127.0.0.1:8100', b = await chromium.launch({ args: ['--mute-audio'] }), errs = []; let bad = 0;
const check = (what, ok, more = '') => { if (!ok) bad++; console.log(ok ? 'ok  ' : 'BAD ', what, more); };
async function table(name, size = { width: 1440, height: 900 }) {
  const ctx = await b.newContext({ viewport: size }), id = ('meet' + name + Date.now().toString(36)).toLowerCase(), page = await ctx.newPage();
  page.on('pageerror', e => errs.push(name + ': ' + e.message));
  await page.goto(base + '/concord/README.md');
  await page.evaluate(id => { localStorage.setItem('anatolia81.view', 'flat'); localStorage.setItem('concord.view', '"beside"'); localStorage.setItem('concord.' + id, JSON.stringify({ id, n: 1, flat: true, games: ['vassalia', 'agora'], map: 'irq', house: 'Sumerians of Ur', head: 0, mode: 'sundering', made: Date.now() })); }, id);
  await page.goto(base + '/concord/#' + id);
  const frame = async g => { const el = await page.waitForSelector(`.seat[data-g=${g}] iframe`, { state: 'attached' }), f = await el.contentFrame(); await f.waitForFunction(() => window.CONCORD?.ready, null, { timeout: 60000 }); return f; };
  const V = await frame('vassalia'), A = await frame('agora');
  await V.waitForFunction(() => S?.easy && myTurn(), null, { timeout: 30000 }); await A.waitForFunction(() => CONCORD.match?.() && CONCORD.held, null, { timeout: 30000 });
  await V.waitForTimeout(2000);
  return { ctx, page, id, V, A, frame };
}
const endTurn = V => V.evaluate(async () => { document.querySelector('#concordAsk button')?.click(); const r = S.round; renderAll(); endTurnNow(); for (let n = 0; n < 400 && !(CONCORD.waits || S.round > r && myTurn()); n++) await new Promise(r => setTimeout(r, 50)); return { round: S.round, waits: !!CONCORD.waits, mine: myTurn() }; });
// plays Agora on by its own rules until it is held, over, or at the round named
const court = (A, to) => A.evaluate(async to => { const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match(); for (let n = 0; n < 30 && !G.over && R.label(G) !== to; n++) { R.autoTurn(G); while (G.pending.length) { const p = G.pending[0], o = p.options?.[0]; R.answer(G, o?.id ?? o?.cid ?? o ?? 0); if (G.pending[0] === p) G.pending.shift(); } if (CONCORD.held()) break; R.startFight(G); if (G.fight) R.finishFight(G); } dispatchEvent(new Event('resize')); await new Promise(r => setTimeout(r, 100)); return R.label(G); }, to);
const plate = f => f.evaluate(() => document.querySelector('#concordMeet')?.innerText.replace(/\n+/g, ' | ') || '');

const jobs = {
  async land() { // Vassalia first
    const { page, V, A, frame } = await table('land');
    await endTurn(V); const t = await endTurn(V);
    check('Vassalia waits before turn 3', t.waits && t.round === 3 && !t.mine, JSON.stringify(t)); check('it says why', /1-1/.test(await plate(V)), await plate(V));
    await page.waitForTimeout(1500); await page.screenshot({ path: `${out}/meet-land.png` });
    await V.click('#concordMeet .go'); await page.waitForTimeout(300); check('Go to Agora brings it forward', await page.evaluate(() => document.activeElement?.closest('.seat')?.dataset.g === 'agora'));
    await court(A, '1-2'); await V.waitForTimeout(900); check('the line follows Agora', /1-2/.test(await plate(V)), await plate(V));
    await court(A, '2-1'); await V.waitForFunction(() => myTurn() && S.round === 3, null, { timeout: 8000 }); await V.waitForTimeout(500);
    check('the tide lets it go, and the flood lands', !(await plate(V)) && await V.evaluate(() => !!S.concord.wet && !CONCORD.waits)); check('Agora is not held', !(await A.evaluate(() => CONCORD.held())));
    await V.waitForTimeout(700); await page.screenshot({ path: `${out}/meet-flood.png` });
    // waved away
    await endTurn(V); const w = await endTurn(V); check('it waits again before turn 5', w.waits && w.round === 5); await V.click('#concordMeet .skip'); await V.waitForFunction(() => myTurn(), null, { timeout: 5000 }); check('Don’t wait goes on at once', await V.evaluate(() => S.round === 5 && !document.querySelector('#concordMeet')));
    // left and come back to, in the middle of a wait
    await endTurn(V); const x = await endTurn(V); check('it waits before turn 7', x.waits && x.round === 7); await page.reload(); const V2 = await frame('vassalia'); await V2.waitForFunction(() => S?.easy && myTurn(), null, { timeout: 30000 });
    check('come back in the middle of a wait: the last turn is there', await V2.evaluate(() => S.round) === 6); await frame('agora'); await V2.waitForTimeout(1800); const y = await endTurn(V2); check('and it waits again', y.waits && y.round === 7, JSON.stringify(y));
    await page.evaluate(() => document.querySelector('.seat[data-g=agora] iframe').remove()); await V2.waitForFunction(() => myTurn(), null, { timeout: 8000 }); check('Agora shut: the wait ends by itself', true);
  },
  async court() { // Agora first
    const { page, V, A } = await table('court');
    const at = await court(A, '9-9'); check('Agora gets to 2-1 and is held', at === '2-1' && await A.evaluate(() => !!CONCORD.held()), at);
    await A.waitForTimeout(400); await A.evaluate(() => { document.querySelector('[data-done], #modal.show .btn')?.click(); }); await A.waitForTimeout(500);
    const fight = '#shopbar [data-a="fight"]'; await A.click(fight, { timeout: 8000 }); await A.waitForTimeout(600);
    check('Fight shows the wait and starts nothing', /turn 1/.test(await plate(A)) && !(await A.evaluate(() => !!CONCORD.match().fight)), await plate(A)); await page.waitForTimeout(1500); await page.screenshot({ path: `${out}/meet-court.png` });
    const roll = await A.evaluate(() => { const g = CONCORD.match().players[0], was = g.shop.join(); g.gold += 2; dispatchEvent(new Event('resize')); document.querySelector('#shopbar [data-a=lock]').click(); document.querySelector('#shopbar [data-a=lock]').click(); document.querySelector('#shopbar [data-a=roll]').click(); return was !== g.shop.join(); }); check('the shop still works while it waits', roll);
    await endTurn(V); await A.waitForTimeout(900); check('the line follows Vassalia', /turn 2/.test(await plate(A)), await plate(A));
    const t = await endTurn(V); check('Vassalia goes straight on to turn 3', !t.waits && t.round === 3 && t.mine, JSON.stringify(t)); await A.waitForTimeout(1200);
    check('Agora is let go, and no fight starts by itself', !(await plate(A)) && !(await A.evaluate(() => CONCORD.held() || CONCORD.match().fight))); await page.screenshot({ path: `${out}/meet-go.png` });
    await A.click(fight); await A.waitForTimeout(500); check('Fight fights', await A.evaluate(() => !!CONCORD.match().fight || CONCORD.match().round > 3));
  },
  async alone() { // the ways out for Agora
    const { page, A } = await table('alone'); await court(A, '9-9'); await A.evaluate(() => { document.querySelector('[data-done], #modal.show .btn')?.click(); }); await A.waitForTimeout(500);
    const fight = '#shopbar [data-a="fight"]'; await A.click(fight, { timeout: 8000 }); await A.waitForTimeout(300); await A.click('#concordMeet .skip'); await A.waitForTimeout(600); check('Fight now fights', await A.evaluate(() => !!CONCORD.match().fight) && !(await plate(A)));
    const two = await table('shut'); await court(two.A, '9-9'); await two.A.evaluate(() => { document.querySelector('[data-done], #modal.show .btn')?.click(); }); await two.A.waitForTimeout(500); await two.A.click(fight, { timeout: 8000 }); await two.A.waitForTimeout(300); check('held with Vassalia open', !!(await plate(two.A)));
    await two.page.evaluate(() => document.querySelector('.seat[data-g=vassalia] iframe').remove()); await two.A.waitForTimeout(2600); check('Vassalia shut: Agora is free', !(await plate(two.A)) && !(await two.A.evaluate(() => CONCORD.held())));
  },
};
await Promise.all(Object.entries(jobs).filter(([k]) => !process.env.ONLY || process.env.ONLY === k).map(([k, f]) => f().catch(e => { bad++; console.log('BAD ', k, e.message.slice(0, 400)); })));
check('no page errors', !errs.length, [...new Set(errs)].slice(0, 4).join(' | ')); console.log(bad ? bad + ' BAD' : 'all good'); await b.close(); process.exit(bad ? 1 : 0);
