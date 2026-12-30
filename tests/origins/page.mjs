// The ten peoples in the real page: node tools/serve.mjs &   then   node tests/origins/page.mjs marib [folder for pictures] [3d]
// Without 3d: the flat board, quick, everything but the traits list, which only stands beside the 3D board. With it: the list and its card, in the court.
// Opens the match through play/door.js, looks at the shop, lights a pair, reads the traits list and a card, fights, reloads, and checks that a match begun before the peoples came keeps its old rules.
import {createRequire} from 'node:module'; const {chromium} = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
const B = process.env.BASE || 'http://127.0.0.1:8100', mode = process.argv[2], out = process.argv[3] || '/tmp/peoples'; fs.mkdirSync(out, {recursive: true});
const solid = process.argv[4] === '3d', n = mode === 'marib' ? 7 : +(mode.slice(4) || 1), map = [, 'irq', 'tig', 'sau', 'irn', 'bab', 'ahw', 'yem'][n];
const b = await chromium.launch({args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}), errs = []; let bad = 0;
const is = (what, ok, got = '') => { if (!ok) bad++; console.log(ok ? 'ok  ' : 'BAD ', what, ok ? '' : JSON.stringify(got)); };
const ctx = await b.newContext({viewport: {width: 1440, height: 900}}), s = await ctx.newPage(), id = 'peoples' + mode; await s.goto(B + '/concord/README.md');
const session = id => s.evaluate(([id, n, map, mode]) => { localStorage.setItem('concord.' + id, JSON.stringify({id, n, map, mode, games: ['vassalia', 'agora'], made: 1})); localStorage.setItem('agora-saga', JSON.stringify({won: [1, 2, 3, 4, 5, 6], told: [1, 2, 3, 4, 5, 6], from: Object.fromEntries([1, 2, 3, 4, 5].map(k => [k, {cid: ['anzu', 'illuyanka', 'djinn', 'simurgh', 'ugallu'][k - 1], star: 2, scars: 1, by: 'ibnsina'}]))})); }, [id, n, map, mode]);
const open = async id => { const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && !/404|ERR_|favicon/.test(m.text()) && errs.push(m.text().slice(0, 200))); await p.goto(`${B}/concord/play/?game=agora&s=${id}&mode=${mode}&tut=0&seed=11${solid ? '' : '&flat=1'}`); await p.waitForFunction(() => window.CONCORD?.match?.()?.players && document.querySelector('#shop .card'), null, {timeout: 120000}); await p.waitForTimeout(1500); return p; };
const state = p => p.evaluate(async () => { const at = f => import(new URL(f, document.baseURI)), D = await at('../js/data.js'), R = await at('js/agora/rules.js'), G = CONCORD.match(), n = {}; for (const d of R.shopList(G)) (n[D.REALMS[d.realm].name] ||= []).push(d.id); return {n, ids: R.shopList(G).map(d => d.id).sort().join(), hp: G.startHp, rivals: G.players.slice(1).map(p => p.realm), lands: CONCORD.open || null, round: G.round}; });
await session(id); const p = await open(id), was = await state(p);
console.log('    ', Object.entries(was.n).map(([k, v]) => k + ' ' + v.length).join(', '), '· rivals', was.rivals.join(', '), '· health', was.hp);
is('the peoples are open', was.lands?.length > 2, was); await p.screenshot({path: `${out}/${mode}-start.png`});
// answer whatever the match opens with by its own buttons, then stand two and two of a pair on the floor and roll, so the page draws them
await p.evaluate(() => document.querySelector('#tale.on .begin')?.click()); await p.waitForTimeout(900);
for (let i = 0; i < 8 && await p.evaluate(() => CONCORD.match().pending.length); i++) { if (i === 0) await p.screenshot({path: `${out}/${mode}-ask.png`}); await p.evaluate(() => { const all = [...document.querySelectorAll('#modal.show button')].filter(b => b.getClientRects().length && !b.disabled); (all.find(b => /^\s*Invite/i.test(b.textContent)) || all.find(b => b.closest('.choices')) || all.find(b => /pri/.test(b.className)) || all[0])?.click(); }); await p.waitForTimeout(900); }
is('the opening choices are answered', !(await p.evaluate(() => CONCORD.match().pending.length)));
const team = await p.evaluate(async () => {
  const at = f => import(new URL(f, document.baseURI)), R = await at('js/agora/rules.js'), T = await import(new URL('origins/ten/lands.js', CONCORD.base)), G = CONCORD.match(), me = G.players[0];
  const pair = T.pairs[0], ids = pair ? pair.of.flatMap(k => R.shopList(G).filter(d => d.realm === k).slice(0, 3).map(d => d.id)) : []; me.lvl = 7; me.gold = 60; me.board.splice(0, 99, ...ids.map((cid, i) => ({uid: 900 + i, cid, star: 1, items: [], c: i, r: i % 2 ? 6 : 4}))); me.bench.splice(0); return {pair: pair?.name, ids};
});
await p.evaluate(() => document.querySelector('[data-a="roll"]').click()); await p.waitForTimeout(solid ? 9000 : 1500);
const seen = await p.evaluate(() => ({pair: document.querySelector('.ten-pair[data-lit]')?.textContent || '', rows: [...document.querySelectorAll('#traits .bond:not(.would) b')].map(x => x.textContent), broken: document.querySelectorAll('path[d="undefined"]').length, card: [...document.querySelectorAll('#shop .card')].map(x => x.getAttribute('aria-label')), fit: (() => { const t = document.getElementById('traits').getBoundingClientRect(); return t.bottom <= innerHeight; })()}));
if (team.pair) is('the pair is lit in the list: ' + seen.pair, seen.pair.startsWith(team.pair), seen); is('no broken marks', !seen.broken, seen); is('the list stays on the page', seen.fit); is('the shop names the peoples', seen.card.some(t => Object.keys(was.n).some(k => t?.includes(k))), seen.card);
if (solid) {
  const card = await p.evaluate(async name => { const row = [...document.querySelectorAll('#traits .bond')].find(x => x.textContent.includes(name)); row.dispatchEvent(new PointerEvent('pointerover', {bubbles: true, pointerType: 'mouse'})); await new Promise(r => setTimeout(r, 1500)); return document.getElementById('traitCard')?.innerText || ''; }, Object.keys(was.n)[0]);
  is('a card says what a people does', card.length > 40 && !/undefined|NaN|Mesopotamian/.test(card), card); await p.screenshot({path: `${out}/${mode}-lit.png`, timeout: 90000});
  is('no errors on the page', !errs.length, [...new Set(errs)].slice(0, 6)); await b.close(); console.log(bad ? bad + ' BAD' : 'PASS ' + mode + ' in the court'); process.exit(bad ? 1 : 0);
}
await p.evaluate(() => document.querySelector('#shopbar [data-a="fight"]')?.click()); await p.waitForTimeout(4000); await p.screenshot({path: `${out}/${mode}-fight.png`});
await p.waitForFunction(r => CONCORD.match().round > r, was.round, {timeout: 100000}).then(() => is('a fight plays to its end', true), () => is('a fight plays to its end', false)); await p.waitForTimeout(1500);
const kept = await p.evaluate(id => Object.keys(localStorage).filter(k => k.startsWith('concord.' + id)), id); await p.close();
const again = await open(id), now = await state(again); is('picked up again with the same shop and peoples', now.ids === was.ids && now.lands?.join() === was.lands.join() && now.round > was.round, {was: was.round, now: now.round, kept}); await again.close();
// a match begun before: the same save without the note of its peoples
await session(id + 'old'); await s.evaluate(([a, o]) => { for (const k of Object.keys(localStorage)) if (k.startsWith(`concord.${a}.save.`)) localStorage.setItem(k.replace(a, o), localStorage.getItem(k)); }, [id, id + 'old']);
const old = await open(id + 'old'), before = await state(old); is('a match begun before keeps its three broad homelands', !before.lands && Object.keys(before.n).every(k => ['Mesopotamia', 'Persia', 'Arabia', 'Sumer', 'Babylon'].includes(k)), before);
is('no errors on the page', !errs.length, [...new Set(errs)].slice(0, 6)); await b.close(); console.log(bad ? bad + ' BAD' : 'PASS ' + mode); process.exit(bad ? 1 : 0);
