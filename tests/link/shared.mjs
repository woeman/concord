// What makes a whole match read as one: the shared flood, the waterline, the way in at the counsel panel, the last turn that waits
// for you, slips that wait for the question, and the last page.
//   node tools/serve.mjs &  then  node tests/link/shared.mjs [folder for pictures]     (PART=1, 2 or 3 for one part)
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import { telling } from '../../shell/telling.js';
const B = process.env.BASE || 'http://127.0.0.1:8100', out = process.argv[2], bad = [], ok = (t, v, more = '') => { console.log(v ? 'ok  ' : 'NO  ', t, v ? '' : more); if (!v) bad.push(t); };

{ // the last page's account, from letters alone
  const say = (letters, stand = {}, games = ['vassalia', 'agora']) => telling({ letters: g => letters[g] || [], standing: g => stand[g] || null, TIDES: { irq: { 2: ['Basra'], 3: ['Dhi Qar', 'Maysan'] } } }, games);
  const v = [{ type: 'stormed', place: 'Babil' }, { type: 'fell', place: 'Babil' }], a = [{ type: 'guest', name: 'Ibn Sina' }, { type: 'tide', stage: 2 }, { type: 'tide', stage: 3 }];
  const all = say({ vassalia: v, agora: a }, { vassalia: { map: 'irq' } }); ok('it tells what was lost, who came, and what the water took', all.length === 3 && /Babil was yours for a while/.test(all[0]) && /Babil came to the court/.test(all[1]) && /Basra, Dhi Qar and Maysan, and gave them back/.test(all[2]), all.join(' | '));
  const fin = (o, ag) => say({ vassalia: [{ type: 'turn' }], agora: [{ type: 'round' }] }, { vassalia: { over: { won: true }, score: 20, renown: 2, all: [[20, 1], [18, 0]], ...o }, agora: ag })[0] || '';
  ok('it says when the court won the land', fin({}) === 'The land alone finished level, on 18. The court won it for you.' && fin({ score: 22, all: [[22, 1], [22, 0]] }) === 'On the land alone you were 2 points behind. The court drew you level, and you held more ground.', fin({}) + ' | ' + fin({ score: 22, all: [[22, 1], [22, 0]] }));
  ok('and when a crown did, for you or against you', fin({ renown: 0, crown: true, crownAt: 'Zanjan', crownWorth: 3 }) === 'The crown at Zanjan decided it.' && /^The Qedar held the crown at Zanjan/.test(fin({ over: { won: false }, score: 16, renown: 0, crownOf: 'the Qedar', crownAt: 'Zanjan', crownWorth: 3 })));
  ok('and how close the court was', fin({ renown: 0, score: 30 }, { over: { won: true, place: 1 }, hp: 7, low: 7 }) === 'You won at court with 7 health left.' && fin({ renown: 0, score: 30 }, { over: { won: false, place: 2 }, foe: { name: 'Hana', hp: 5 } }) === 'Hana won the last fight at court with only 5 health left.');
  const six = (you, over = { won: true }) => say({}, { vassalia: { over, score: 30, all: [[30, 1], [20, 0]], you: { known: true, place: 2, lost: ['Maysan', 'Basra'], back: [], ...you } } }).join(' ');
  ok('the last match is told beside the first', six({ back: ['Basra', 'Maysan'] }) === 'The first time you let Maysan and Basra go. This time you took both back.' && /took Basra back/.test(six({ back: ['Basra'] })) && /go again/.test(six({})) && /most land/.test(six({ place: 1 }, { won: false })) && !six({ known: false, back: ['Basra'] }) && !six({ lost: [] }), [six({ back: ['Basra', 'Maysan'] }), six({}), six({ lost: [] })].join(' | '));
  ok('it says nothing when nothing happened', !say({}).length); ok('no court, no boats', !say({ vassalia: v }, {}, ['vassalia']).join().includes('court'));
}
const b = await chromium.launch({ args: ['--mute-audio'] }), p = await (await b.newContext({ viewport: { width: 1440, height: 860 } })).newPage(); p.on('pageerror', e => bad.push('page: ' + e.message));
const frame = re => p.frames().find(f => re.test(f.url())), nap = ms => p.waitForTimeout(ms);
async function table(n, games) { // straight to a place at the table
  await p.goto(B + '/concord/README.md');
  const id = await p.evaluate(async ([n, games]) => { const { PLACES } = await import('/concord/shell/places.js'), q = PLACES[n - 1], id = 'shared' + n + Date.now().toString(36); localStorage.clear();
    for (const [k, v] of Object.entries({ 'concord.first': '"none"', 'concord.view': '"beside"', 'anatolia81.view': 'flat', ['concord.' + id]: JSON.stringify({ id, n, games, flat: true, map: q.map, house: q.house, head: q.head, battle: q.battle, mode: n === 1 ? 'saga' : q.mode, made: Date.now() }), 'concord.last': JSON.stringify(id) })) localStorage.setItem(k, v); return id; }, [n, games]);
  await p.goto(B + '/concord/#' + id); const find = { vassalia: /game=vassalia|Anatolia/, agora: /Agora/, yew: /yew/i }, got = {};
  for (const g of games) for (let i = 0; i < 120 && !got[g]; i++) { const f = frame(find[g]); if (f && await f.evaluate(() => !!window.CONCORD?.flood).catch(() => 0)) got[g] = f; else await nap(500); } return got;
}
const PART = process.env.PART, part = n => !PART || PART === String(n), land = V => V.waitForFunction(() => typeof S !== 'undefined' && S?.easy && S.hi >= 0, null, { timeout: 60000 });
const water = f => f.evaluate(() => { const c = document.getElementById('concordFlood'); if (!c) return false; const r = c.getBoundingClientRect(); return getComputedStyle(c).pointerEvents === 'none' && Math.abs(r.bottom - innerHeight) < 2 && r.height < innerHeight * .5 && r.width === innerWidth; });
if (part(1)) {
  const { vassalia: V, agora: A } = await table(1, ['vassalia', 'agora']); await land(V);
  await p.waitForSelector('#tideline:not([hidden])', { timeout: 30000 }).catch(() => {}); ok('the waterline is there, and level at the start', /^0 of 3.*level/.test(await p.getAttribute('#tideline', 'aria-label') || '') && await p.isVisible('#tideline'));
  await V.evaluate(() => CONCORD.flood(2)); await nap(1300); ok('one flood is in both windows at once', await water(V) && await water(A)); if (out) await p.screenshot({ path: out + '/shared-flood.png' });
  await nap(4500); ok('and has gone again', !await water(V) && !await water(A));
  // the counsel panel over the board
  await A.waitForFunction(() => window.CONCORD?.match?.()?.players, null, { timeout: 60000 });
  for (let i = 0; i < 80 && !await A.evaluate(() => CONCORD.match().pending[0]?.kind === 'counsel' && !!document.querySelector('.sage')); i++) { await A.evaluate(() => { const t = document.querySelector('#tale.on .begin'); if (t?.getClientRects().length) t.click(); }); await nap(400); }
  await A.evaluate(() => [...document.querySelectorAll('#modal button, #box button')].find(b => /board first/i.test(b.textContent))?.click()); await nap(900);
  const small = await A.evaluate(() => { const i = document.querySelector('#council [data-invite]'), l = document.querySelector('#council .sage-land'); return { there: !!i?.getClientRects().length, land: l?.textContent || '' }; });
  ok('the small panel offers Invite, with what it does in Vassalia', small.there && /In Vassalia: \S/.test(small.land), JSON.stringify(small)); if (out) await p.screenshot({ path: out + '/shared-invite.png' });
  await A.locator('#council [data-invite]').click({ timeout: 5000 }).catch(() => {}); await nap(900); const sat = await A.evaluate(() => ({ n: CONCORD.match().players[0].counsel.length, look: document.documentElement.dataset.look || '' })); ok('Invite invites, and the look is untouched', sat.n === 1 && !!sat.look, JSON.stringify(sat));
}
if (part(2)) {
  const { vassalia: V, agora: A } = await table(1, ['vassalia', 'agora']); await land(V); await A.waitForFunction(() => window.CONCORD?.match?.()?.players, null, { timeout: 60000 });
  // slips wait for the question
  const slip = await V.evaluate(async () => { const q = document.body.appendChild(Object.assign(document.createElement('div'), { id: 'concordAsk' })); CONCORD.slip?.('A slip'); await new Promise(r => setTimeout(r, 900)); const e = document.getElementById('concordSlip'), up = !!e && +getComputedStyle(e).opacity > .1; q.remove(); return { can: !!CONCORD.slip, up }; });
  ok('a slip stays away from the question', slip.can && !slip.up, JSON.stringify(slip));
  // and for a page of Agora's own that wants an answer
  const page = await A.evaluate(async () => { const m = document.getElementById('modal'), was = m.className; m.classList.add('show'); CONCORD.slip('A slip'); await new Promise(r => setTimeout(r, 900)); const e = document.getElementById('concordSlip'), up = +getComputedStyle(e).opacity > .1, busy = CONCORD.busy(); m.className = was; return { busy, up }; });
  ok('and from a page of Agora’s own', page.busy && !page.up, JSON.stringify(page));
  // two rivals in one round: each is named for what they took
  const told = await V.evaluate(async () => { const e = document.getElementById('race'), me = S.hi, own = S.pv.map((v, p) => p).filter(p => S.pv[p].o === me).slice(0, 2), was = own.map(p => S.pv[p].o), r = S.f.map((f, i) => i).filter(i => i !== me); own.forEach((p, i) => { S.pv[p].o = r[i]; }); S.concord.last = own; e.className = 'bad'; e.innerHTML = '<p><b>One took both.</b></p>'; await new Promise(r => setTimeout(r, 60)); const t = e.textContent; own.forEach((p, i) => { S.pv[p].o = was[i]; }); return [t, ...own.map(p => P[p].n), S.f[r[0]].name, S.f[r[1]].name]; });
  ok('each rival is named for what it took', told.slice(1).every(n => told[0].includes(n)) && /^[A-Z].* took .*, and .* took /.test(told[0]), told.join(' | '));
  // the land waits at the last tide, the court ends, and the turn does not begin behind its last page
  await V.evaluate(() => { document.getElementById('concordAsk')?.remove(); S.round = CONCORD.meet.turnFor(4, S.maxRounds) - 1; endTurnNow(); }); const held = () => V.evaluate(() => ({ waits: !!CONCORD.waits, plate: document.querySelector('#concordMeet')?.innerText || '', mine: S.round }));
  let h; for (let i = 0; i < 90; i++) { h = await held(); if (h.waits) break; await nap(500); } ok('the land waits at a tide', h.waits, JSON.stringify(h));
  await A.locator('body').click({ position: { x: 300, y: 30 } }); await A.evaluate(() => { CONCORD.match().over = { won: false, place: 3 }; }); for (let i = 0; i < 20; i++) { h = await held(); if (/risen/i.test(h.plate)) break; await nap(300); }
  ok('when the court ends, the turn waits for you', h.waits && /risen/i.test(h.plate) && /Begin/i.test(h.plate) && !/Go to/i.test(h.plate), JSON.stringify(h)); await nap(3000); const boats = await p.evaluate(() => ['.land', '.court'].map(q => parseFloat(document.querySelector('#tideline ' + q).style.left)));
  ok('the boats stand where the games are', boats[0] === 75 && boats[1] === 100, JSON.stringify(boats)); if (out) await p.screenshot({ path: out + '/shared-last-turn.png' });
  await V.locator('#concordMeet button:visible').first().click({ timeout: 5000 }).catch(() => {}); await nap(900); ok('and begins when you press', !(await held()).waits, JSON.stringify(await held()));
}
if (part(3)) { // at the wall: the water stays out of a wave, and washes over between them
  const { yew: Y, vassalia: V } = await table(1, ['vassalia', 'yew']); await land(V); await Y.waitForFunction(() => window.Yew?.b?.phase, null, { timeout: 60000 });
  await V.evaluate(() => CONCORD.flood(2)); await nap(1300); const calm = await Y.evaluate(() => Yew.b.phase); ok('between waves the flood reaches the wall', calm === 'battle' || await water(Y), calm); if (out) await p.screenshot({ path: out + '/shared-wall.png' }); await nap(4500);
  await Y.evaluate(() => { const b = Yew.b; window.__p = b.phase; b.phase = 'battle'; CONCORD.flood(3); window.__wet = !!document.getElementById('concordFlood'); b.phase = window.__p; }); ok('and never in the middle of one', !await Y.evaluate(() => window.__wet));
  ok('with no court there is no waterline', !await p.isVisible('#tideline'));
}
console.log(bad.length ? 'PROBLEMS\n' + bad.join('\n') : 'All well.'); await b.close(); process.exit(bad.length ? 1 : 0);
