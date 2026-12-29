// One whole match at Concord's own table, by the screens a player sees: the map, the brief, both games, the question, the
// ending. The land follows its own Hint; the court buys by Agora's own simple player and presses the real Fight button.
//   node tools/serve.mjs &  then  node tests/link/table.mjs 2 /tmp/out      (place, folder for pictures)
// YEW=1 seats Yew as well: its waves are worked out by its own rules at speed, one for every two turns of the land.
// With all three games on a machine with no graphics card, Agora's flood film alone can take over a minute: that is slow, not stuck.
// Place 1 is open to everyone. Places 2 to 6 need the storage of a profile that has opened them in CONCORD_STATE.
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const n = +process.argv[2] || 1, out = process.argv[3] || '/tmp/table', B = process.env.BASE || 'http://127.0.0.1:8100', t0 = Date.now(), errs = [], pace = +process.env.PACE || 2.2;
fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ['--mute-audio'] }), p = await (await b.newContext({ viewport: { width: 1440, height: 860 }, storageState: process.env.CONCORD_STATE || undefined })).newPage();
const log = (...a) => console.log(((Date.now() - t0) / 1000).toFixed(0).padStart(4) + 's', ...a), shot = k => p.screenshot({ path: `${out}/${n}-${k}.png`, timeout: 60000 }).catch(() => log('no picture of', k));
p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text().slice(0, 200)); });
await p.goto(B + '/concord/README.md');
const three = !!process.env.YEW;
await p.evaluate(([n, three]) => { localStorage.setItem('concord.first', '"none"'); localStorage.setItem('concord.pick', JSON.stringify({ games: ['vassalia', 'agora', ...three ? ['yew'] : []], n })); localStorage.setItem('concord.view', '"beside"'); localStorage.setItem('anatolia81.view', 'flat'); }, [n, three]);
await p.goto(B + '/concord/'); await p.click('#set'); await p.waitForTimeout(2500); await shot('brief'); await p.click('#scene [data-begin]');
const frame = re => p.frames().find(f => re.test(f.url())); let V, A, Y;
for (let i = 0; i < 150 && !(V && A && (Y || !three)); i++) { await p.waitForTimeout(1000); V = frame(/Anatolia/); A = frame(/Agora/); Y = frame(/yew/); }
await V.waitForFunction(() => typeof S !== 'undefined' && S?.easy && S.hi >= 0, null, { timeout: 90000 }); await p.waitForTimeout(4000); await shot('start');
const land = () => V.evaluate(() => {
  if (S.over) return 'over'; if (!myTurn()) return 'wait'; if (document.querySelector('#concordAsk button')) return 'ask'; const me = S.hi, r = S.round;
  for (let n = 0; n < 30 && !S.over; n++) {
    const h = HINT.pick(me); if (h.end || h.p < 0) break; const q = h.p, v = S.pv[q], kind = v.o === -1 ? 'claim' : v.o !== me ? 'attack' : /market/.test(h.t) ? 'market' : 'army', cost = { claim: claimCost(me), market: marketCost(me), army: recruitCost(me) }[kind];
    if (cost && !has(me, cost) && !tryAfford(me, cost)) break;
    if (kind === 'claim') doClaim(me, q); else if (kind === 'market') doMarket(me, q); else if (kind === 'army') doRecruit(me, q); else { const a = P[q].adj.filter(k => S.pv[k].o === me).sort((x, y) => ready(y) - ready(x))[0]; doAttack(me, a, q); }
  }
  renderAll(); return document.querySelector('#concordAsk button') ? 'ask' : (endTurnNow(), 'turn ' + r);
});
const court = () => A.evaluate(async () => {
  const see = e => e && e.getClientRects().length && !e.disabled, click = s => { const e = [...document.querySelectorAll(s)].find(see); e?.click(); return !!e; };
  if (window.__g?.over) return 'over'; if (click('#tale.on .begin')) return 'story';
  const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match?.(); if (!G) return 'wait'; window.__g = G; if (G.over) return 'over';
  if (document.querySelector('#arena3d.on')) { document.querySelector('#b3skip, [data-skip]')?.click(); return 'fight'; } // Skip shows only after a tap if (G.fight) return 'fight';
  if (G.pending.length) { // a god, a law, a thinker: press the first choice on offer, as shown
    const box = document.querySelector('#modal.show') || document.body, e = [...box.querySelectorAll('button, [role=button], [data-id], [tabindex], .pick, .choice')].filter(see).find(x => box === document.body ? /^Invite/i.test(x.textContent.trim()) : x.textContent.trim().length > 12 && !/^See the board/.test(x.textContent.trim()) && getComputedStyle(x).cursor === 'pointer');
    if (e) { const vote = [...box.querySelectorAll('button')].find(x => /^Cast your vote/i.test(x.textContent.trim())); e.click(); if (vote) { (vote.isConnected ? vote : [...document.querySelectorAll('#modal button')].find(x => /^Cast your vote/i.test(x.textContent.trim())))?.click(); return 'voted'; } return 'chose ' + e.textContent.trim().replace(/\s+/g, ' ').slice(0, 28); } return 'choosing';
  }
  click('#modal.show [data-done], #modal.show .btn');
  R.autoTurn(G); dispatchEvent(new Event('resize')); return click('[data-a="fight"]') ? 'round ' + G.round : 'no button';
});
const wall = () => Y.evaluate(async () => {
  const b = window.Yew?.b, R = window.Yew?.S; if (!b || !R) return 'wait'; if (b.phase === 'over') return 'over'; const wait = ms => new Promise(r => setTimeout(r, ms));
  document.querySelector('#card:not([hidden]) #card-go')?.click(); document.querySelector('.skip')?.click(); if (b.phase === 'deploy') { R.historicalDeployment(b); b.phase = 'between'; }
  if (b.phase === 'between') R.startWave(b); await wait(300); for (let i = 0; b.phase === 'battle' && i < 20000; i++) { R.step(b, 1 / 20); if (i % 400 === 0) await wait(0); } await wait(300); return b.phase === 'over' ? 'over' : 'wave ' + (b.wave + 1);
});
let y = three ? '' : 'over', v = '', a = '', turns = 0, waves = 0, rounds = 0, stuck = 0, asked = false, last = Date.now();
while (Date.now() - t0 < (+process.env.LIMIT || 540000) && !(v === 'over' && a === 'over' && y === 'over')) {
  if (a !== 'over') { const k = await court().catch(e => 'error ' + e.message.slice(0, 120)); if (k !== a && k !== 'fight') { log('court', k); last = Date.now(); } a = k; if (/^round/.test(k)) { rounds++; if (rounds === 6) await shot('middle'); } }
  if (v !== 'over' && (a === 'over' || turns * pace <= rounds)) {
    v = await land().catch(e => 'error ' + e.message.slice(0, 120));
    if (v === 'ask') { await p.waitForTimeout(700); await shot('question'); asked = true; await V.locator('#concordAsk button').nth(+process.env.SAID || 0).click(); await p.waitForTimeout(600); }
    if (/^turn|over|error/.test(v)) { log('land', v, await p.evaluate(() => [...document.querySelectorAll('.ribbon')].map(r => r.innerText).join(' | ').replace(/\s+/g, ' '))); last = Date.now(); if (/^turn/.test(v)) turns++; }
  }
  if (y !== 'over' && (turns >= 2 * waves + 1 || v === 'over')) { y = await wall().catch(e => 'error ' + e.message.slice(0, 120)); log('wall', y); last = Date.now(); if (y !== 'wait') waves++; if (waves === 1) await shot('wall'); }
  if (Date.now() - last > 150000) { log('stuck', v, a); await shot('stuck'); stuck = 1; break; }
  await p.waitForTimeout(300);
}
await p.waitForSelector('#ending:not([hidden])', { timeout: 120000 }).then(() => p.waitForTimeout(2500)).catch(() => log('no ending came')); await shot('ending');
log('ending:', (await p.evaluate(() => document.getElementById('ending').innerText)).replace(/\s+/g, ' ')); log('question asked:', asked, ' stuck:', !!stuck, ' errors:', errs.length, [...new Set(errs)].slice(0, 6));
log('Agora’s own record:', await p.evaluate(() => localStorage.getItem('agora-saga')?.slice(0, 300))); await b.close(); process.exit(errs.length || stuck ? 1 : 0);
