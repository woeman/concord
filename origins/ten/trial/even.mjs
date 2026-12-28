// How strong is each champion next to the others of its cost? Two teams alike but for one place: the champion here, another of its cost there.
// PART=0..3 of 4 (they run side by side). Prints id, wins in a hundred.
import {byId} from '../../../../Agora/bestiary/js/data.js';
import {createBattle, rng} from '../../../../Agora/bestiary/js/sim.js';
import {placeArmy, flip} from '../../../../Agora/bestiary/js/lobby.js';
import {list} from './hook.mjs';
const N = +process.env.N || 400, PART = +process.env.PART || 0, R = rng((+process.env.SEED || 31) + PART), pick = a => a[Math.floor(R() * a.length)];
list.forEach((x, i) => {
  if (i % 4 !== PART) return; const peers = list.filter(y => y.cost === x.cost && y.id !== x.id); let w = 0;
  for (let n = 0; n < N; n++) {
    const y = pick(peers), star = n % 3 ? 2 : 1, rest = []; while (rest.length < 4) { const z = pick(list); if (z.id !== x.id && z.id !== y.id && !rest.some(q => q.cid === z.id)) rest.push({cid: z.id, star}); }
    const mine = n % 2, a = [{cid: mine ? x.id : y.id, star}, ...rest], b = [{cid: mine ? y.id : x.id, star}, ...rest];
    const B = createBattle(flip(placeArmy(a)), placeArmy(b), 77 * n + i, {formation: true}); while (!B.over) B.step(.05);
    w += B.winner === 'draw' ? .5 : (B.winner === 'A') === !!mine ? 1 : 0;
  }
  console.log(x.id, (100 * w / N).toFixed(1));
});
