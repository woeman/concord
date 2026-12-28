// Quick checks: node --import ./trial/hook.mjs trial/check.mjs
import assert from 'node:assert';
import {byId, REALMS, TRAITS} from '../../../../Agora/bestiary/js/data.js';
import {createBattle, runBattle} from '../../../../Agora/bestiary/js/sim.js';
import * as R from '../../../../Agora/bestiary/modes/js/agora/rules.js';
import {ORIGINS, PAIRS, OPEN, KEY} from '../origins.js';
import {list} from './hook.mjs';
const of = k => list.filter(c => (KEY[c.realm] || c.realm) === k);
assert.equal(list.length, 64); assert.equal(Object.keys(ORIGINS).length, 10); assert.equal(PAIRS.length, 5);
for (const k in ORIGINS) {
  assert(of(k).length >= 6, k); for (let c = 1; c < 6; c++) assert(of(k).some(x => x.cost === c), k + ' has no ' + c); assert.equal(of(k).filter(x => x.cost === 5).length, 1);
  assert.equal(PAIRS.filter(p => p.of.includes(k)).length, 1); for (const t of TRAITS[k].txt) assert(t && !/NaN|undefined/.test(t), t);
  assert(Object.values(OPEN).filter(o => o.includes(k)).length >= 3, k + ' should be open in three matches');
}
for (const [n, o] of Object.entries(OPEN)) assert(PAIRS.some(p => p.of.every(k => o.slice(0, 2).includes(k))), 'match ' + n + ' opens no pair');
const team = (ids, r) => ids.map((cid, i) => ({cid, star: 2, c: i % 7, r}));
const six = k => of(k).slice(0, 6).map(c => c.id);
for (const k in ORIGINS) for (const j in ORIGINS) { const a = runBattle(team(six(k), 4), team(six(j), 3), 5), b = runBattle(team(six(k), 4), team(six(j), 3), 5); assert.equal(a.t, b.t); assert.equal(a.winner, b.winner); for (const u of a.units) assert(Number.isFinite(u.hp) && u.hp <= u.maxhp + 1, u.cid); } // the same seed, the same fight
const B = createBattle(team(six('israel'), 4), team(six('sheba'), 3), 1); assert(B.units.filter(u => u.side === 'A').every(u => u.shield > 0)); assert(B.units.filter(u => u.side === 'B').every(u => !u.shield));
const G = R.newGame({layers: ['divine'], region: 'mideast', quick: true, saga: true, sagaMap: 2, seed: 3}); assert(R.shopList(G).every(c => REALMS[c.realm].region === 'mideast'));
console.log('all good');
