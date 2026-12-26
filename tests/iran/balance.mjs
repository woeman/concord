// Is a map fair?   node tests/iran/balance.mjs [map file] [id] [games = 4000]
// 1. The normal game with every seat a rival of the same skill. Each house is played in turn against the rivals the game
//    would pick for it, in a random order with random councils: how often does it win when it is in?
// 2. The quick game with a player who follows the Hint button, from each of the eight houses.
import { asked, maps, rivals, quick } from './game.mjs';
const A = asked(), N = +process.argv[4] || 4000, M = maps(A.map)[A.id], name = Object.fromEntries(M.houses.map(h => [h.id, h.name]));
const pct = x => (100 * x).toFixed(0).padStart(3) + '%', mean = (a, f) => a.reduce((s, x) => s + f(x), 0) / a.length;
const tally = rs => M.houses.map(h => { const on = rs.filter(r => r.houses.includes(h.id)); return [h.id, on.length, on.filter(r => r.win === h.id).length]; });

const play = rivals(A), all = Array.from({ length: N }, (_, i) => play(A.id, 1000 + i * 7919)), fair = 1 / all[0].houses.length;
console.log(`Normal game, all rivals: ${N} games, ${all[0].houses.length} houses in each, fair share ${pct(fair)}. ${mean(all, r => r.round).toFixed(1)} rounds, won by ${mean(all, r => r.margin).toFixed(1)} points.`);
let worst = 0;
for (const [id, n, w] of tally(all)) { worst = Math.max(worst, w / n / fair); console.log(`  ${name[id].padEnd(22)} ${String(w).padStart(3)} of ${String(n).padStart(3)}  ${pct(w / n)}`); }

const easy = quick(A), K = Math.ceil(N / 8);
console.log(`\nQuick game, player follows the hints: ${K * 8} games, ${easy(A.id, 1).round} rounds.`);
const rows = M.houses.map((h, i) => Array.from({ length: K }, (_, k) => easy(A.id, 5000 + i * 101 + k * 7919, { house: i })));
rows.forEach((rs, i) => console.log(`  as ${M.houses[i].name.padEnd(22)} wins ${pct(mean(rs, r => r.won))}   won or lost by ${mean(rs, r => r.margin).toFixed(1)}`));
const flat = rows.flat();
console.log(`  altogether ${pct(mean(flat, r => r.won))}. Turns with nothing to do ${pct(mean(flat, r => r.idle / r.turns))}. Knocked out ${flat.filter(r => r.wiped).length}. Leader at half-time went on to win ${pct(mean(flat, r => r.half))}.`);
console.log(worst > 1.5 ? '\nNot fair yet: a house wins more than one and a half times its share.' : `\nFair: the strongest house wins ${worst.toFixed(2)} times its share.`);
process.exit(worst > 1.5 ? 1 : 0);
