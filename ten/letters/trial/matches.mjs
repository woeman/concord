// How often a sensible player wins, by how they use the ships. The player is the one in origins/trial/play.mjs, cut down.
//   node ten/letters/trial/matches.mjs [matches] [one of: plain silent never near middle far mixed]
import { byId, TRAITS, traitsOf } from '../../../../Agora/bestiary/js/data.js';
import { traitCounts, tierOf } from '../../../../Agora/bestiary/js/sim.js';
import { placeArmy, flip } from '../../../../Agora/bestiary/js/lobby.js';
import * as R from '../rules.js';
import { WORDS, PORTS } from '../letters.js';
const N = +process.argv[2] || 200, only = process.argv[3], COPIES = [0, 1, 3, 9, 27], worth = u => byId[u.cid].cost * COPIES[u.star];
function team(units, lvl) {
  const out = [], left = units.slice(); let used = 0;
  for (;;) {
    const n = traitCounts(out), have = new Set(out.map(u => u.cid)); let best = null, top = -1;
    for (const u of left) { const d = byId[u.cid]; if (used + (d.dragon ? 2 : 1) > lvl || d.dragon && out.some(x => byId[x.cid].dragon)) continue;
      const v = worth(u) + 4 * (have.has(u.cid) ? 0 : traitsOf(d).reduce((s, k) => s + tierOf(k, (n[k] || 0) + 1) - tierOf(k, n[k] || 0), 0)); if (v > top) { top = v; best = u; } }
    if (!best) return out; out.push(best); left.splice(left.indexOf(best), 1); used += byId[best.cid].dragon ? 2 : 1;
  }
}
function turn(G) {
  const me = R.you(G); let guard = 0; while (G.pending.length && guard++ < 10) R.answer(G, G.pending[0].kind === 'carousel' ? 0 : G.pending[0].options[0]);
  const st = R.stageOf(G), own = () => [...me.board, ...me.bench], low = me.hp < 25, goal = [0, 3, 5, 6, 7, 8, 9, 9][Math.min(st + 1, 7)], floor = low ? 0 : st <= 2 ? 10 : st === 3 ? 30 : 20;
  const want = cid => { const d = byId[cid], n = own().filter(u => u.cid === cid && u.star < 3).length, tc = traitCounts(team(own(), me.lvl)); return n || d.cost >= 4 || own().length < me.lvl + 1 || traitsOf(d).some(k => tc[k] && TRAITS[k]?.th.some(t => t === tc[k] + 1)); };
  const shop = () => { for (let i = 0; i < me.shop.length; i++) if (me.shop[i] && want(me.shop[i])) { if (me.bench.length >= R.BENCH) { const k = new Set(team(own(), me.lvl)), w = me.bench.filter(u => !k.has(u)).sort((a, b) => worth(a) - worth(b))[0]; if (w) R.sell(G, w.uid); } R.buy(G, i); } };
  while (me.lvl < goal && me.gold >= 4 + (st >= 3 && !low ? 10 : 0) && R.buyXP(G)); shop();
  for (let i = 0; i < 8 && me.gold - 2 >= floor && (st >= 3 || low); i++) { R.roll(G); shop(); }
  const all = own(), pick = team(all, me.lvl), spots = flip(placeArmy(pick.map(u => ({ cid: u.cid, star: u.star, uid: u.uid })))); for (const u of all) { delete u.c; delete u.r; }
  me.board = pick; me.bench = all.filter(u => !pick.includes(u)).slice(0, R.BENCH); for (const s of spots) Object.assign(pick.find(u => u.uid === s.uid), { c: s.c, r: s.r });
  for (const u of pick.slice().sort((a, b) => worth(b) - worth(a))) for (let i = me.tray.length - 1; i >= 0; i--) R.giveItemTo(G, i, u.uid);
}
const PLANS = { plain: null, silent: null, never: null, near: () => 'kition', middle: () => 'carthage', far: () => 'gadir', mixed: G => { const S = G.sea, wins = id => R.silverOf(S, id) / 4 + Object.keys(WORDS).filter(w => !R.canSpell(S, w) && WORDS[w].spell.every(l => S.letters.includes(l) || S.ports[id].includes(l))).length * 2 + S.ports[id].length; return Object.keys(PORTS).sort((a, b) => wins(b) / PORTS[b].steps - wins(a) / PORTS[a].steps)[0]; } };
for (const [name, plan] of Object.entries(PLANS)) { if (only && only !== name) continue;
  let won = 0, rounds = 0, letters = 0, first = 0, firsts = 0, all = 0, god = 0, trips = 0, quiet = 0, fights = 0, by = [0, 0, 0, 0, 0, 0, 0, 0], seen = by.slice();
  for (let g = 0; g < N; g++) {
    const G = R.newGame({ layers: [], region: 'mideast', quick: true, seed: 1e5 + g * 31 }); let got = 0, st = 0; const S = G.sea; if (name === 'plain') { delete G.sea; }
    for (let i = 0; i < 80 && !G.over; i++) { turn(G); if (plan && !G.sea.ship) R.send(G, plan(G)); if (name === 'silent') G.sea.word = null;
      if (R.stageOf(G) !== st) { st = R.stageOf(G); by[st] += S.letters.length; seen[st]++; }
      const F = R.startFight(G); if (F) { fights++; quiet += !F.words?.mine; god += F.words?.mine === 'melqart'; R.finishFight(G); } if (!got && S.letters.length > 2) { got = 1; first += G.round; firsts++; } }
    won += !!G.over?.won; rounds += G.round; letters += S.letters.length; all += S.letters.length === 12; trips += S.trips;
  }
  console.log(`${name}: wins ${Math.round(100 * won / N)}% of ${N}, ${(rounds / N).toFixed(1)} rounds, ${(trips / N).toFixed(1)} voyages, first new letter by round ${(first / (firsts || 1)).toFixed(1)}, ${(letters / N).toFixed(1)} letters at the end (${by.map((b, i) => seen[i] && (b / seen[i]).toFixed(1)).filter(Boolean).join(' ')} by stage), all twelve in ${Math.round(100 * all / N)}%, nothing to say in ${Math.round(100 * quiet / fights)}% of fights, Melqart ${(god / N).toFixed(1)} a match`);
}
