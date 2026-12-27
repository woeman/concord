// The first encounter is open to everyone, and only the first. Four players: one who has never opened the Saga, the same one after
// winning, one with an ordinary first match half played from before, and one who has the Saga open.
//   node tools/serve.mjs &  then  node tests/link/first.mjs [folder for pictures]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const B = process.env.BASE || 'http://127.0.0.1:8100', out = process.argv[2], bad = [], ok = (t, v, more = '') => { console.log(v ? 'ok  ' : 'NO  ', t, v ? '' : more); if (!v) bad.push(t); };
const b = await chromium.launch({ args: ['--mute-audio'] });
const player = async (keep = {}) => {
  const p = await (await b.newContext({ viewport: { width: 1440, height: 860 } })).newPage(); p.on('pageerror', e => bad.push('page: ' + e.message)); await p.goto(B + '/concord/README.md');
  await p.evaluate(k => { for (const [a, v] of Object.entries({ 'concord.first': '"none"', 'concord.view': '"beside"', 'anatolia81.view': 'flat', 'concord.pick': '{"games":["vassalia","agora"],"n":1}', ...k })) localStorage.setItem(a, v); }, keep); return p;
};
const court = async p => { for (let i = 0; i < 90; i++) { const A = p.frames().find(f => /Agora/.test(f.url())); if (A && await A.evaluate(() => !!CONCORD.match?.()?.players).catch(() => 0)) return A; await p.waitForTimeout(500); } throw Error('Agora never opened: ' + p.frames().map(f => f.url()).join(' ')); };
const begin = async p => { await p.goto(B + '/concord/'); await p.click('#set'); await p.click('#scene [data-begin]'); return court(p); };
const how = A => A.evaluate(() => { const G = CONCORD.match(); return { saga: !!G.setup.saga, map: G.setup.sagaMap || 1, hp: G.players[0].hp, water: !!G.on.water, round: G.round }; });
const kept = p => p.evaluate(() => ({ open: localStorage.getItem('agora-saga-open') || sessionStorage.getItem('agora-saga-open'), saga: JSON.parse(localStorage.getItem('agora-saga') || '{}') }));
const goes = async (p, url) => { const q = await p.context().newPage(); await q.goto(B + url); await q.waitForTimeout(3000); await q.waitForSelector('#sagaDoor[open]', { timeout: 15000 }).catch(() => {}); /* a slow machine puts the lock up late */ const u = q.url() + (await q.evaluate(() => !!document.querySelector('#sagaDoor[open]')) ? ' locked' : ''); await q.close(); return u; };
// press what a player would until `until` is true of the match
const play = (A, until) => A.evaluate(async until => {
  const R = await import(new URL('js/agora/rules.js', document.baseURI)), see = e => e && e.getClientRects().length && !e.disabled, stop = new Function('G', 'return ' + until), nap = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 0; i < 700; i++, await nap(250)) {
    const G = CONCORD.match(); if (stop(G)) return true; const t = document.querySelector('#tale.on .begin'); if (see(t)) { t.click(); continue; }
    if (document.querySelector('#arena3d.on')) { document.querySelector('#b3skip, [data-skip]')?.click(); continue; }
    if (G.fight) continue;
    if (G.pending.length) { const box = document.querySelector('#modal.show') || document.body, e = [...box.querySelectorAll('button, [role=button], [data-id], [tabindex]')].filter(see).find(x => box === document.body ? /^Invite/i.test(x.textContent.trim()) : x.textContent.trim().length > 12 && !/^See the board/.test(x.textContent.trim()) && getComputedStyle(x).cursor === 'pointer'); e?.click(); continue; }
    [...document.querySelectorAll('#modal.show [data-done]')].find(see)?.click(); R.autoTurn(G); dispatchEvent(new Event('resize')); [...document.querySelectorAll('[data-a="fight"]')].find(see)?.click();
    [...document.querySelectorAll('#concordMeet button')].find(x => /Fight now/.test(x.textContent))?.click();
  }
  return false;
}, until);

{ // never opened
  const p = await player(); let A = await begin(p), h = await how(A);
  ok('match 1 opens as the first encounter, with the tide and 60 health', h.saga && h.map === 1 && h.water && h.hp === 60, JSON.stringify(h));
  ok('nothing is stored to open the rest', !(await kept(p)).open); if (out) await p.screenshot({ path: out + '/first-start.png' });
  ok('Agora’s own first encounter is still shut', / locked$/.test(await goes(p, '/Agora/bestiary/modes/agora.html?mode=saga')));
  ok('and the Saga’s map', / locked$/.test(await goes(p, '/Agora/bestiary/modes/saga.html')));
  for (const m of ['saga2', 'saga6', 'saga7', 'boss-tiamat']) ok(`${m} is shut, even through Concord’s own door`, / locked$/.test(await goes(p, `/concord/play/?game=agora&mode=${m}&s=lockedtest1`)));
  ok('two rounds are played', await play(A, 'G.round > 2 && !G.fight && !document.querySelector("#arena3d.on")'));
  ok('the way out goes to Agora’s title', await A.evaluate(() => /index\.html$/.test(document.querySelector('.top .back').getAttribute('href')) && !/saga/i.test(document.querySelector('.top .back').textContent)));
  const r = (await how(A)).round; await p.reload(); A = await court(p); h = await how(A); ok('a reload picks the match up where it was', h.saga && h.water && h.round === r, JSON.stringify([h, r]));
  await A.evaluate(() => { const G = CONCORD.match(); for (const q of G.players.slice(1)) { q.hp = 1; q.board = q.board.slice(0, 1); } G.players[0].hp = 60; for (const u of G.players[0].board) u.star = 3; });
  ok('it is won', await play(A, 'G.over?.won') && await A.evaluate(() => CONCORD.match().over?.won)); await p.waitForTimeout(6000);
  for (let i = 0; i < 20 && !await A.evaluate(() => !!document.querySelector('.chron-record')).catch(() => 0); i++) { await A.evaluate(() => [...document.querySelectorAll('#b3skip,[data-skip],#modal.show [data-done]')].find(e => e.getClientRects().length)?.click()); await p.waitForTimeout(1000); }
  const end = await A.evaluate(() => ({ text: document.querySelector('.chron-record')?.textContent || '', out: [...document.querySelectorAll('[data-a=next],[data-a=setup],[data-a=again],.travel')].filter(e => e.getClientRects().length).map(e => e.textContent) }));
  ok('its last page offers no way into the second', end.text && !/is open/.test(end.text) && !end.out.length, JSON.stringify(end)); if (out) await p.screenshot({ path: out + '/first-won.png' });
  const k = await kept(p); ok('the win is kept, and still nothing is opened', k.saga.won?.join() === '1' && !k.open, JSON.stringify(k));
  await p.goto(B + '/concord/'); await p.waitForTimeout(800); await p.click('#marks [data-n="2"]'); ok('match 2 is as it was: opened from inside Agora', await p.locator('#set').isDisabled() && /inside Agora/.test(await p.locator('#why').innerText()), await p.locator('#why').innerText());
  await p.context().close();
}
{ // an ordinary first match from before, half played
  const id = 'oldmatch01', rec = JSON.stringify({ id, n: 1, games: ['vassalia', 'agora'], map: 'irq', house: 'Sumerians of Ur', head: 0, battle: 'sundering', mode: 'sundering', made: Date.now() });
  const p = await player({ ['concord.' + id]: rec, 'concord.last': `"${id}"` }); await p.goto(B + '/concord/#' + id); let A = await court(p); await play(A, 'G.round > 2 && !G.fight && !document.querySelector("#arena3d.on")'); await p.waitForTimeout(1500);
  const was = await how(A); await p.goto(B + '/concord/'); await p.waitForTimeout(800); await p.click('#back'); A = await court(p); const now = await how(A); ok('an ordinary match 1 already begun is still there', !was.saga && !now.saga && now.round === was.round && now.hp === was.hp, JSON.stringify([was, now])); await p.context().close();
}
{ // the Saga is open already
  const saga = { won: [1, 2, 3], told: [1, 2, 3], from: { 1: { cid: 'ghoul', star: 2, scars: 1 }, 3: { cid: 'ghoul', star: 3, scars: 2 } } }, p = await player({ 'agora-saga-open': '1', 'agora-saga': JSON.stringify(saga) }), h = await how(await begin(p));
  const k = await kept(p); ok('a player with the Saga keeps it, and all they won', h.saga && h.hp === 60 && k.open === '1' && JSON.stringify(k.saga) === JSON.stringify(saga), JSON.stringify([h, k]));
  ok('and the Saga’s map still opens for them', /saga\.html/.test(await goes(p, '/Agora/bestiary/modes/saga.html')));
  await p.goto(B + '/concord/'); await p.waitForTimeout(800); await p.click('#marks [data-n="4"]'); ok('and match 4', !await p.locator('#set').isDisabled()); await p.context().close();
}
console.log(bad.length ? 'PROBLEMS\n' + bad.join('\n') : 'All well.'); await b.close(); process.exit(bad.length ? 1 : 0);
