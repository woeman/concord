// What is each word worth? The same two teams fight the same fight with and without it. A word is the size of its swing.
//   node ten/letters/trial/words.mjs [fights] [stage]
import * as R from '../rules.js';
import { WORDS } from '../letters.js';
const N = +process.argv[2] || 300, ST = +process.argv[3] || 3, end = B => { let n = 0; while (!B.over && n++ < 2000) B.step(.05); return B.winner === 'A' ? 1 : B.winner === 'B' ? 0 : .5; };
const flip = a => a.map(s => ({ ...s, c: 6 - s.c, r: 7 - s.r })), sum = { nothing: 0 }; for (const w in WORDS) sum[w] = 0; let n = 0;
for (let g = 0; n < N; g++) {
  const G = R.newGame({ layers: [], region: 'mideast', quick: true, seed: 900 + g * 17 }); delete G.sea; R.you(G).hp = 999;
  for (let i = 0; i < 40 && !G.over && R.stageOf(G) <= ST; i++) {
    if (R.stageOf(G) === ST && R.rivals(G).length > 1) { const [p, q] = R.rivals(G), a = flip(R.armyOf(G, p)), b = R.armyOf(G, q);
      if (a.length && b.length && n < N) { n++; for (const w in sum) { const B = R.makeBattle(G, p, a, q, b, G.seed + i * 131); if (w !== 'nothing') R.voice(B, 'A', w); sum[w] += end(B); } } }
    R.autoTurn(G); if (R.startFight(G)) R.finishFight(G);
  }
}
console.log(`stage ${ST}, ${n} fights:`, Object.entries(sum).map(([w, s]) => `${w} ${Math.round(100 * s / n)}%`).join('  '));
