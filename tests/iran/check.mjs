// Is a map sound?   node tests/iran/check.mjs [map file] [id]
import { asked, maps } from './game.mjs';
const A = asked(), M = maps(A.map)[A.id], bad = [];
const no = (ok, words) => { if (!ok) bad.push(words); };
no(M && M.id === A.id, 'MAPS.' + A.id + ' is missing');
const { W, H, p: P } = M, b = Buffer.from(M.g, 'base64'), G = [];
for (let i = 0; i < b.length; i += 2) for (let k = 0; k < b[i + 1]; k++) G.push(b[i]);
no(G.length === W * H, `the grid has ${G.length} cells, not ${W * H}`);
const size = P.map(() => 0), next = P.map(() => new Set());
G.forEach((v, i) => {
  if (!v || v === 255) return;
  if (v > P.length) return bad.push('the grid names province ' + v);
  size[v - 1]++;
  for (const j of [(i + 1) % W ? i + 1 : -1, i + W]) { const u = G[j]; if (u && u !== 255 && u !== v) { next[v - 1].add(u - 1); next[u - 1].add(v - 1); } }
});
const sea = new Set(M.sea.flatMap(([a, c]) => [a + ',' + c, c + ',' + a]));
P.forEach((p, i) => {
  no(size[i] >= 12, `${p.n} has only ${size[i]} cells`);
  no(G[p.ly * W + p.lx] === i + 1, `${p.n}'s town stands outside it`);
  no(M.reg[p.r], `${p.n} is in no region`); no('FMG'.includes(p.res), `${p.n} pays nothing`);
  for (const q of p.adj) { no(P[q].adj.includes(i), `${p.n} borders ${P[q].n}, but not the other way`); no(next[i].has(q) || sea.has(i + ',' + q), `${p.n} and ${P[q].n} don't touch`); }
  for (const q of next[i]) no(p.adj.includes(q), `${p.n} touches ${P[q].n}, but adj leaves it out`);
});
no(new Set(P.map(p => p.n)).size === P.length, 'two provinces share a name');
const seen = new Set([0]); for (const i of seen) P[i].adj.forEach(q => seen.add(q));
no(seen.size === P.length, 'some provinces can’t be reached');
for (const r in M.reg) no(P.some(p => p.r === r), `region ${r} is empty`);
no(M.keys.length === 3 && M.keys.every(k => P[k]), 'the key provinces are wrong');
no(M.houses.length === 8, 'there are not eight houses'); no(new Set(M.houses.map(h => h.cap)).size === 8, 'two houses share a capital');
M.houses.forEach((h, i) => { no(h.id === A.id + i, `${h.name}'s id is ${h.id}`); no(P.some(p => p.n === h.cap), `${h.name} has no capital`); });
const ids = { gens: 'alex belisarius alp mehmed pincer momentum castle plunder', treas: 'smith keynes tax ricardo interest malthus catchup granary hayek friedman', phil: 'hobbes codifier locke machiavelli confucius virtue khaldun concord mill rousseau' };
for (const k in ids) no(M[k].map(x => x[0]).sort().join() === ids[k].split(' ').sort().join(), `${k} does not hold each ability once`);
for (const k of ['dis', 'har', 'tra']) no(M.ev[k][1].every(i => P[i]), `event ${k} names a province that isn't there`);
console.log(bad.length ? bad.join('\n') : `${M.name}: ${P.length} provinces, ${Object.keys(M.reg).length} regions, ${M.houses.length} houses. All sound. Smallest: ${P[size.indexOf(Math.min(...size))].n}, ${Math.min(...size)} cells.`);
process.exit(bad.length ? 1 : 0);
