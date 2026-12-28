// The rivals the two games share in match 1 (link/cast.js), in the two real pages: both games seat the same ones, what happens to
// one in one game reaches the same one in the other with its limits, a reload changes nothing, and with no cast, or with either
// game alone, everyone keeps their own rivals.
//   node tools/serve.mjs &   then   node tests/link/rivals.mjs [folder for pictures]
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
const B = process.env.BASE || 'http://127.0.0.1:8100', out = process.argv[2] || '/tmp/rivals'; fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ['--mute-audio'] }), errs = []; let bad = 0;
const is = (what, ok, got = '') => { if (!ok) bad++; console.log(ok ? 'ok  ' : 'BAD ', what, ok ? '' : JSON.stringify(got)); };
const J = f => p => p.evaluate(f);
async function pair(id, set, games = ['vassalia', 'agora']) {
  const ctx = await b.newContext({ viewport: { width: 720, height: 800 } }), s = await ctx.newPage(); await s.goto(B + '/concord/README.md');
  await s.evaluate(([id, set, games]) => { localStorage.setItem('anatolia81.view', 'flat'); localStorage.setItem('concord.' + id, JSON.stringify({ id, n: 1, games, map: 'irq', house: 'Sumerians of Ur', head: 0, mode: 'saga', made: 1, ...set })); }, [id, set, games]); await s.close();
  const open = async g => { const p = await ctx.newPage(); p.on('pageerror', e => errs.push(g + ': ' + e.message)); await p.goto(`${B}/concord/play/?game=${g}&s=${id}${g === 'vassalia' ? '&map=irq' : '&mode=saga&tut=0'}`); await p.waitForFunction(g => g === 'vassalia' ? typeof S !== 'undefined' && S?.easy && S.hi >= 0 : window.CONCORD?.match?.() && CONCORD.standing('agora'), g, { timeout: 90000 }); await p.waitForTimeout(1200); return p; };
  return { ctx, open };
}
const land = J(() => S.f.map(f => f.fid)), table = J(() => CONCORD.match().players.slice(1).map(p => ({ id: p.power, name: p.name, realm: p.realm, kind: p.kind, lines: p.lines.length, hp: p.hp })));

const only = process.env.PART?.split('');
if (!only || only.includes('1')) for (const [k, cast] of [['one', { land: ['irq1', 'irq7'], table: 'irq6' }], ['two', { land: ['irq0', 'irq4'], table: 'irq5' }]]) {
  const { ctx, open } = await pair('rivals' + k + '00', { cast }), A = await open('agora'), V = await open('vassalia');
  const l = await land(V), t = await table(A);
  is(`${k}: the land has you and the pair`, l[0] === 'irq2' && l.length === 3 && cast.land.every(x => l.includes(x)), l);
  is(`${k}: the table has the same pair and one more`, t.map(x => x.id).join() === [...cast.land, cast.table].join() && t.every(x => !x.lines), t);
  if (k === 'two') { await ctx.close(); continue; }
  await A.evaluate(() => { document.querySelector('#tale.on .begin')?.click(); }); await A.waitForTimeout(800); await A.screenshot({ path: out + '/table.png' });
  // the letters, as Agora would send them, then your next turn on the land
  const turn = (letters, before = '') => V.evaluate(async ([letters, before]) => {
    const key = `concord.${CONCORD.session}.ev.agora`, all = JSON.parse(localStorage.getItem(key) || '[]'); for (const l of letters) all.push({ n: (all.at(-1)?.n || 0) + 1, from: 'agora', at: Date.now(), ...l }); localStorage.setItem(key, JSON.stringify(all));
    const i = S.f.findIndex(f => f.fid === 'irq1'), j = S.f.findIndex(f => f.fid === 'irq7'); if (before) (0, eval)(before);
    window.__said = []; const slip = CONCORD.slip; CONCORD.slip = (...a) => { __said.push(a.slice(0, 2).join(' | ')); };
    const look = () => ({ r: { ...S.f[i].res }, o: { ...S.f[j].res }, me: { ...S.f[S.hi].res }, cap: S.pv[S.f[i].cap].a }), was = look(); S.turn = S.hi; const roll = produce; produce = () => ({ F: 0, M: 0, G: 0 }); try { beginTurn(); } finally { produce = roll; CONCORD.slip = slip; } return { was, now: look(), said: __said };
  }, [letters, before]);
  const sum = r => r.F + r.M + r.G, rich = "S.f.forEach(f=>{f.res={F:5,M:2,G:2}});S.pv[S.f.find(f=>f.fid==='irq1').cap].a=4;";
  let x = await turn([{ type: 'won', foe: 'Uruk', id: 'irq6', land: 0 }, { type: 'won', foe: 'the Assyrians', id: 'irq1', land: 1 }], rich);
  is('two wins: the rival with land loses 1 of its most, once', sum(x.was.r) - sum(x.now.r) === 1 && x.now.r.F === 4 && sum(x.was.o) === sum(x.now.o) && x.said.some(s => /You beat the Assyrians \| 1 \w+, Nineveh loses 1 Food/.test(s)), x);
  x = await turn([{ type: 'won', foe: 'Uruk', id: 'irq6', land: 0 }], rich);
  is('a win over the rival with no land takes nothing from the others', sum(x.was.r) === sum(x.now.r) && sum(x.was.o) === sum(x.now.o) && x.said.some(s => /^You beat Uruk \| 1 \w+$/.test(s)), x);
  x = await turn([{ type: 'lost', foe: 'the Babans', id: 'irq7', land: 1 }, { type: 'lost', foe: 'the Babans', id: 'irq7', land: 1 }], rich);
  is('two losses: the one who beat you gains 1', sum(x.now.o) - sum(x.was.o) === 1 && sum(x.now.r) === sum(x.was.r), x);
  x = await turn([{ type: 'fallen', name: 'the Assyrians', id: 'irq1', land: 1 }], rich);
  is('knocked out: its capital loses 1 army', x.was.cap - x.now.cap === 1 && x.said.some(s => /^The Assyrians left the court \| Nineveh loses 1 army, Their next attack/.test(s)), x);
  const holds = await V.evaluate(() => { const i = S.f.findIndex(f => f.fid === 'irq1'), j = S.f.findIndex(f => f.fid === 'irq7'); const mine = [...new Set(S.pv.map((v, p) => v.o === S.hi ? p : -1).filter(p => p >= 0))]; const q = P[mine[0]].adj.find(q => S.pv[q].o !== S.hi && !isCap(q)); S.round = S.maxRounds; EASY_RULES.setup(); const was = S.pv[q].o;
    const go = f => { S.pv[q].o = f; S.f[f].bc = {}; EASY_RULES.turnBegun(f); const n = S.f[f].bc.atk; S.pv[q].o = was; return n; }; const r = [go(j), go(i), go(i)]; S.round = 2; return r; });
  is('only that rival holds back, and only once', holds.join() === '5,6,5', holds);
  // the land to the table
  const wound = n => A.evaluate(n => { const key = `concord.${CONCORD.session}.ev.vassalia`, all = JSON.parse(localStorage.getItem(key) || '[]'); for (let i = 0; i < n; i++) all.push({ n: (all.at(-1)?.n || 0) + 1, from: 'vassalia', type: 'stormed', place: 'Kirkuk', region: 'North', id: 'irq1', foe: 'the Assyrians' }); localStorage.setItem(key, JSON.stringify(all)); const G = CONCORD.match(), said = [], slip = CONCORD.slip; CONCORD.slip = (...a) => said.push(a.slice(0, 2).join(' | ')); const was = G.players.map(p => p.hp); G.round = G.round; CONCORD.slip = slip; return { was, now: G.players.map(p => p.hp), said }; }, n);
  await A.evaluate(() => { CONCORD.match().players[1].hp = 12; }); x = await wound(1);
  is('a province taken: that rival loses 5, in one slip with the veterans', x.was[1] - x.now[1] === 5 && x.was[2] === x.now[2] && x.said.length === 1 && /^Veterans of Kirkuk \| 2 experience, The Assyrians down 5 health$/.test(x.said[0]), x);
  await A.evaluate(() => { CONCORD.match().players[1].hp = 4; }); x = await wound(2);
  is('never below 1, twice a match', x.now[1] === 1, x);
  await A.evaluate(() => { CONCORD.match().players[1].hp = 30; }); x = await wound(1); is('the third province takes nothing', x.now[1] === 30, x);
  // the sheet, and a reload
  await A.evaluate(async () => { [...document.querySelectorAll('#box button')].find(e => /^Invite/.test(e.textContent.trim()))?.click(); await new Promise(r => setTimeout(r, 600)); }); await A.waitForTimeout(900); await A.screenshot({ path: out + '/seats.png' });
  await A.evaluate(() => document.querySelector('#lobby .pl[data-pid="1"]').click()).catch(e => is('a seat opens', false, e.message.slice(0, 80))).catch(e => is('a seat opens', false, e.message.slice(0, 80))); await A.waitForTimeout(500); const sheet = await A.evaluate(() => document.getElementById('box').innerText.slice(0, 500)); is('the sheet says who holds land', /Sennacherib/.test(sheet) && /from Nineveh/.test(sheet) && /thousands of years/.test(sheet), sheet); await A.screenshot({ path: out + '/sheet.png' });
  await V.screenshot({ path: out + '/land.png' }); await A.close(); const again = await open('agora'); is('picked up again, the same cast', (await table(again)).map(x => x.id).join() === 'irq1,irq7,irq6', await table(again)); await ctx.close();
}
if (!only || only.includes('2')) {
  let q = await pair('rivalsold0', {}), A = await q.open('agora'); is('a session with no cast keeps Agora’s own rivals', (await table(A)).every(x => !x.id), await table(A)); await q.ctx.close();
  q = await pair('rivalsone0', { cast: { land: ['irq1', 'irq7'], table: 'irq6' } }, ['agora', 'yew']); A = await q.open('agora'); is('without Vassalia Agora keeps its own', (await table(A)).every(x => !x.id)); await q.ctx.close();
  q = await pair('rivalstwo0', { cast: { land: ['irq1', 'irq7'], table: 'irq6' } }, ['vassalia', 'yew']); const V = await q.open('vassalia'), l = await land(V); is('without Agora Vassalia draws its own', l.length === 3 && await V.evaluate(() => !CONCORD.cast())); await q.ctx.close();
}
is('no errors on either page', !errs.length, [...new Set(errs)]); await b.close(); console.log(bad ? `${bad} BAD` : 'all well'); process.exit(bad ? 1 : 0);
