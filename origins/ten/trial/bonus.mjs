// How much is a bonus worth? The same team against itself: one side has it, the other does not. 50% means it does nothing.
// node --import ./trial/hook.mjs trial/bonus.mjs [fights a cell]
import {byId, CREATURES, REALMS} from '../../../../Agora/bestiary/js/data.js';
import {runBattle as fightNow, createBattle, rng} from '../../../../Agora/bestiary/js/sim.js';
import {placeArmy, flip} from '../../../../Agora/bestiary/js/lobby.js';
import {ORIGINS, PAIRS} from '../origins.js';
import {RIGGED} from '../../../../Agora/bestiary/js/roster.js';
import {CLASSES, CALLING} from '../classes.js';
const N = +process.argv[2] || 600, R = rng(7), pick = a => a[Math.floor(R() * a.length)];
const OLD = ['0', 'live'].includes(process.env.JOIN), KEYS = OLD ? ['mesopotamia', 'persia', 'arabia'] : Object.keys(ORIGINS); // JOIN=0 measures Agora's own three, for comparison
const all = CREATURES.filter(c => KEYS.includes(c.realm) && !c.dragon && (!OLD || RIGGED.has(c.id)));
for (const c of all) byId[c.id + '-plain'] = {...c, realm: 'nobody'}; // the same creature with no homeland
const some = (a, n) => { a = a.slice(); const o = []; while (o.length < n && a.length) o.push(a.splice(Math.floor(R() * a.length), 1)[0]); return o; };
const cut = ['beast', 'serpent', 'winged', 'guardian', 'trickster', 'deathless'];
function score(make, plain) {
  let w = 0;
  for (let i = 0; i < N; i++) {
    const team = make().map(c => ({cid: c.id, star: R() < .5 ? 2 : 1})), other = team.map(u => ({...u, cid: plain(byId[u.cid]) ? u.cid + '-plain' : u.cid}));
    const mine = i % 2, a = mine ? team : other, b = mine ? other : team, B = createBattle(flip(placeArmy(a)), placeArmy(b), 1000 + i, {formation: true}); for (const u of B.units) u.cid = u.cid.replace('-plain', ''); // Agora knows its fliers by name
    while (!B.over) B.step(.05);
    w += B.winner === 'draw' ? .5 : (B.winner === 'A') === !!mine ? 1 : 0;
  }
  return Math.round(100 * w / N);
}
const size = {2: 5, 4: 7, 6: 8}, res = {};
const ONLY = process.env.ONLY?.split(','); // measure just these
for (const k of KEYS) { if (ONLY && !ONLY.includes(k)) continue;
  const own = all.filter(c => c.realm === k), rest = OLD ? all.filter(c => c.realm !== k).map(c => byId[c.id + '-plain']) : all.filter(c => c.realm !== k);
  res[k] = [2, 4, 6].map(n => score(() => { // the others come one from each origin, so nothing else lights but the kinds and roles both sides share
    const m = some(own, n), seen = new Set(), o = []; for (const c of some(rest, 60)) if ((OLD || !seen.has(c.realm)) && o.length < size[n] - n) { seen.add(c.realm); o.push(c); } return [...m, ...o]; }, d => d.realm === k));
  console.log(k.padEnd(11), ...res[k].map(x => String(x).padStart(4)));
}
for (const p of OLD ? [] : PAIRS) { if (ONLY && !ONLY.includes(p.id)) continue; // the pair alone: both sides keep both origins' own bonuses
  let w = 0; const [x, y] = p.of.map(k => all.filter(c => c.realm === k));
  for (let i = 0; i < N; i++) {
    const team = [...some(x, 2), ...some(y, 2), ...some(all.filter(c => !p.of.includes(c.realm)), 3)].map(c => ({cid: c.id, star: R() < .5 ? 2 : 1})), mine = i % 2;
    const B = createBattle(flip(placeArmy(team)), placeArmy(team), 1000 + i, {formation: true, only: {key: p.id, side: mine ? 'A' : 'B'}});
    while (!B.over) B.step(.05); w += B.winner === 'draw' ? .5 : (B.winner === 'A') === !!mine ? 1 : 0;
  }
  console.log(p.id.padEnd(11), Math.round(100 * w / N));
}
for (const k of process.env.JOIN === '0' ? [] : Object.keys(CLASSES)) { // the class alone: both sides keep everything else
  if (ONLY && !ONLY.includes(k)) continue; const own = all.filter(c => c.kinds[0] === k || CALLING[c.role] === k), rest = all.filter(c => !own.includes(c));
  console.log(k.padEnd(11), ...[2, 3, 4, 5].map(n => {
    let w = 0; for (let i = 0; i < N; i++) {
      const team = [...some(own, n), ...some(rest, [0, 0, 5, 6, 7, 7][n] - n)].map(c => ({cid: c.id, star: R() < .5 ? 2 : 1})), mine = i % 2;
      const B = createBattle(flip(placeArmy(team)), placeArmy(team), 1000 + i, {formation: true, only: {key: k, side: mine ? 'A' : 'B'}});
      while (!B.over) B.step(.05); w += B.winner === 'draw' ? .5 : (B.winner === 'A') === !!mine ? 1 : 0;
    } return String(Math.round(100 * w / N)).padStart(4); }));
}
