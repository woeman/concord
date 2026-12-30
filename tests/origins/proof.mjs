// Each match that opens the ten peoples: what its shop holds, its bonuses and pairs, its rivals, its gold, and a match picked up again.
//   for m in marib saga2; do MODE=$m node --import ./tests/origins/hook.mjs tests/origins/proof.mjs; done     (AGAIN is set by the test itself)
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import fs from 'node:fs';
import {mode, marib, map} from './hook.mjs';
const J = '../../../Agora/bestiary/', D = await import(J + 'js/data.js'), R = await import(J + 'modes/js/agora/rules.js'), S = await import(J + 'modes/js/saga-progress.js'), {matchOptions} = await import(J + 'modes/js/shallows-setup.js');
const {RIGGED} = await import(J + 'js/roster.js'), {HUNTERS} = await import(J + 'modes/js/agora/layers.js'), {effect, crest, traitPreview} = await import(J + 'modes/js/agora/traits.js').catch(() => ({}));
const L = await import('../../origins/ten/lands.js'), {finished} = await import('../../origins/finished.js'), B = await import('../../origins/ten/battle.js'), {trade} = await import('../../origins/ten/match.js'), {ORIGINS} = await import('../../origins/ten/origins.js'), {emblem} = await import('../../origins/ten/synergies.js');
const setup = (seed, more = {}) => marib ? {...matchOptions(location.search), seed} : {layers: S.encounter(map).layers, region: 'mideast', quick: true, saga: true, sundering: map === 1, sagaMap: map > 1 ? map : undefined, seed, ...more};
const count = G => R.shopList(G).reduce((o, d) => (o[d.realm] = (o[d.realm] || 0) + 1, o), {});

if (process.env.AGAIN) { // a match picked up again, in a page of its own
  const save = JSON.parse(process.env.AGAIN), G = R.restore(save.snap); assert.deepEqual(R.shopList(G).map(d => d.id).sort(), save.shop); assert.deepEqual(L.lands, save.lands); assert.deepEqual(G.pool, save.pool);
  let n = 0; while (!G.over && n++ < 200) { R.autoTurn(G); if (G.pending.length) continue; if (R.startFight(G)) R.finishFight(G); } assert.ok(G.over); process.exit(0);
}
assert.ok(L.on, mode + ' opens no peoples');
const G = R.newGame(setup(5)), n = count(G);
for (const k of L.lands) assert.ok(n[k] >= Math.min(L.quota[k], 7), `${k}: ${n[k]}`);
assert.equal(new Set(R.shopList(G).map(d => d.id)).size, R.shopList(G).length);
assert.deepEqual(Object.keys(n).sort(), [...L.lands].sort(), 'a champion from somewhere else in the shop');
// a hundred more draws from everybody: every people at its number, every cost there
const all = D.CREATURES.filter(c => !c.dragon && (L.PEOPLE[c.id] || finished.some(f => f.id === c.id))); let worst = 0; const reach = Object.fromEntries(L.lands.map(k => [k, 9]));
for (let i = 1; i <= 100; i++) { let s = i * 7919; const out = L.shop(all, new Set(), () => (s = s * 48271 % 2147483647) / 2147483647), c = [0, 0, 0, 0, 0, 0]; for (const d of out) c[d.cost]++; assert.ok(c.slice(1).every(x => x >= 3), 'costs ' + c); worst = Math.max(worst, ...c.map((x, j) => Math.abs(x - [0, 4, 5, 4, 4, 3][j]))); assert.ok(out.length >= 19 && out.length <= 20, out.length); for (const k of L.lands) { const m = out.filter(d => d.realm === k).length; assert.equal(m, L.quota[k]); reach[k] = Math.min(reach[k], Math.max(0, ...D.TRAITS[k].th.filter(t => t <= m))); } }
// everyone who could travel here is let in, with somebody to hunt them
for (const as of ['far', 'tank', 'near']) assert.ok(HUNTERS.mideast[as].filter(id => RIGGED.has(id)).length >= 2, 'nobody hunts ' + as);
{ const far = all.find(d => !L.lands.includes(d.realm)); const out = L.shop(all, new Set([far.id]), Math.random); assert.ok(out.some(d => d.id === far.id) && out.length <= 21); }
// words and marks
for (const k of L.lands) { assert.ok(D.TRAITS[k].name && L.MARKS[k] && emblem(k).includes(L.MARKS[k])); assert.equal(D.TRAITS[k].txt.length, D.TRAITS[k].th.length); for (const t of D.TRAITS[k].txt) assert.doesNotMatch(t, /undefined|NaN/); }
for (const c of R.shopList(G)) assert.ok(ORIGINS[c.realm], c.id + ' has no people');
for (const e of R.eggList(G)) assert.ok(e.id === 'zahhak' || L.lands.includes(e.realm), e.id);
// rivals take one people each
const homes = G.players.slice(1).map(p => p.realm); if (mode !== 'saga') assert.equal(new Set(homes).size, 3); assert.ok(homes.every(k => L.lands.includes(k)));
if (marib) assert.ok(G.startHp === 60 && G.players.every(p => p.hp === 60));
// pairs: two and two light them, two and one don't, and the fight feels it
const of = k => R.shopList(G).filter(d => d.realm === k).map(d => d.id), team = ids => ids.map((cid, i) => ({cid, star: 1, c: i % 7, r: i < 7 ? 4 : 5, items: []}));
for (const p of L.pairs) { const [a, b] = p.of.map(of), full = [...a.slice(0, 2), ...b.slice(0, 2)]; assert.ok(B.pairsLit(B.traitCounts(team(full))).some(x => x.id === p.id)); assert.ok(!B.pairsLit(B.traitCounts(team(full.slice(0, 3)))).some(x => x.id === p.id)); }
// gold: Phoenicia by its step and the road by its toll, paid after a rival fight and not after a wild one
const P = {hp: 9, bot: false, lvl: 9}; if (L.lands.includes('phoenicia')) assert.deepEqual([1, 2, 4, 6].map(i => trade({...P, board: team(of('phoenicia').slice(0, i))})), [0, 1, 2, 4]);
if (L.pairs.some(p => p.id === 'highway')) assert.equal(trade({...P, board: team([...of('moab').slice(0, 2), ...of('palmyra').slice(0, 2)])}), 1);
let ended = 0, paid = 0; for (let seed = 1; seed <= 8; seed++) {
  const g = R.newGame(setup(seed)); let k = 0;
  while (!g.over && k++ < 200) { R.autoTurn(g); if (g.pending.length) continue; const F = R.startFight(g); if (F) { const r = R.finishFight(g); if (r?.traded) { paid++; assert.notEqual(r.kind, 'pve'); } }
    let snap; if (seed === 1 && g.round >= 6 && !g.saved && (snap = R.snapshot(g))) { g.saved = 1; const e = {...process.env, SAVED: '/tmp/saved-' + mode + process.pid + '.json', LANDS: localStorage.getItem('concord.trial.origins.v2'), AGAIN: JSON.stringify({snap, pool: g.pool, lands: L.lands, shop: R.shopList(g).map(d => d.id).sort()})};
      fs.writeFileSync(e.SAVED, JSON.stringify({'concord.trial.save.agora-court-v1': JSON.stringify({game: {pool: g.pool}})})); const x = spawnSync(process.execPath, ['--import', './tests/origins/hook.mjs', 'tests/origins/proof.mjs'], {env: e, encoding: 'utf8'}); fs.unlinkSync(e.SAVED); assert.equal(x.status, 0, x.stderr); } }
  assert.ok(g.over); assert.ok(seed > 1 || g.saved, 'never saved'); ended++;
}
console.log(`PASS ${mode}: ${Object.entries(n).map(([k, x]) => `${ORIGINS[k].name} ${x} (reaches ${reach[k]})`).join(', ')}; costs within ${worst} of Agora's; ${ended} matches ended, trade paid ${paid} times, a saved one picked up again`);
