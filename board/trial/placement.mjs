// How much does where you stand matter? Real armies from real matches meet again and again, one side standing somewhere new each time.
// SIZE=9x8 node --import ./hook.mjs placement.mjs [fights]  → how far the chance to win moves with the standing alone
import { byId } from '../../../Agora/bestiary/js/data.js';
import { createBattle, COLS, ROWS, HALF, rng } from '../../../Agora/bestiary/js/sim.js';
import { placeArmy, flip } from '../../../Agora/bestiary/js/lobby.js';
import * as R from '../../../Agora/bestiary/modes/js/agora/rules.js';
import { encounter } from '../../../Agora/bestiary/modes/js/saga-progress.js';
const PAIRS = +process.argv[2] || 40, STANDS = 24, SEEDS = 16, pick = rng(77), armies = [];
for (let g = 0; armies.length < PAIRS * 2; g++) {
  const G = R.newGame({ layers: encounter(1).layers, region: 'mideast', quick: true, saga: true, sundering: true, seed: 9000 + g * 13 });
  for (let i = 0; i < 40 && !G.over && G.round < 16; i++) { R.autoTurn(G); if (R.startFight(G)) R.finishFight(G); }
  for (const p of G.players.filter(p => p.bot && p.hp > 0 && p.roster.length > 6)) armies.push(R.armyOf(G, p).map(u => ({ cid: u.cid, star: u.star })));
}
const wins = (a, b) => { let w = 0; for (let s = 0; s < SEEDS; s++) { const B = createBattle(a, b, 500 + s, { formation: true }); while (!B.over) B.step(.05); w += B.winner === 'A' ? 1 : B.winner === 'B' ? 0 : .5; } return w / SEEDS; };
// anywhere in the half its reach suits: strikers in the front two rows, the rest in the others
const somewhere = list => { const used = new Set(); return list.map(u => { for (;;) { const near = byId[u.cid].range < 3, r = near ? HALF + Math.floor(pick() * 2) : HALF + 2 + Math.floor(pick() * (HALF - 2)), c = Math.floor(pick() * COLS), k = c + ',' + r; if (!used.has(k)) { used.add(k); return { ...u, c, r }; } } }); };
let spread = 0, best = 0, plain = 0, n = 0;
for (let i = 0; i < PAIRS; i++) {
  const a = armies[2 * i], b = placeArmy(armies[2 * i + 1]), p = wins(flip(placeArmy(a)), b), w = Array.from({ length: STANDS }, () => wins(somewhere(a), b)), m = w.reduce((x, y) => x + y) / STANDS;
  if (m < .1 || m > .9) continue; // too one-sided for standing to change it
  const v = w.reduce((s, x) => s + (x - m) ** 2, 0) / (STANDS - 1), luck = w.reduce((s, x) => s + x * (1 - x), 0) / STANDS / (SEEDS - 1); // luck: what so few fights would spread by chance alone
  spread += Math.sqrt(Math.max(0, v - luck)); best += w.sort((x, y) => y - x).slice(0, 4).reduce((x, y) => x + y) / 4 - m; plain += p - m; n++;
}
console.log(JSON.stringify({ size: process.env.SIZE || '7x8', pairs: n, spread: +(100 * spread / n).toFixed(1), best: +(100 * best / n).toFixed(1), plain: +(100 * plain / n).toFixed(1) }));
