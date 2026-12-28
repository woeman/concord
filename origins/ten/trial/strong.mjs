// How strong is each champion that is live, next to the others of its cost? As even.mjs, over Agora's own and the new ones. PART=0..3.
// JOIN=live node --import ./trial/hook.mjs trial/strong.mjs
import {CREATURES, REALMS} from '../../../../Agora/bestiary/js/data.js';
import {RIGGED} from '../../../../Agora/bestiary/js/roster.js';
import {createBattle, rng} from '../../../../Agora/bestiary/js/sim.js';
import {placeArmy, flip} from '../../../../Agora/bestiary/js/lobby.js';
const {added} = await import('../../newcomers.js'); if (process.env.FAIR !== '0') await import('../../fair.mjs'); const fresh = new Set(added.map(c => c.id));
const list = CREATURES.filter(c => RIGGED.has(c.id) && !c.dragon && REALMS[c.realm].region === 'mideast'), N = +process.env.N || 500, PART = +process.env.PART || 0, R = rng((+process.env.SEED || 31) + PART), pick = a => a[Math.floor(R() * a.length)];
list.forEach((x, i) => {
  if (i % 4 !== PART) return; const peers = list.filter(y => y.cost === x.cost && y.id !== x.id && !fresh.has(y.id)); let w = 0;
  for (let n = 0; n < N; n++) {
    const y = pick(peers), star = n % 3 ? 2 : 1, rest = []; while (rest.length < 4) { const z = pick(list); if (z.id !== x.id && z.id !== y.id && !rest.some(q => q.cid === z.id)) rest.push({cid: z.id, star}); }
    const mine = n % 2, a = [{cid: mine ? x.id : y.id, star}, ...rest], b = [{cid: mine ? y.id : x.id, star}, ...rest];
    const B = createBattle(flip(placeArmy(a)), placeArmy(b), 77 * n + i, {formation: true}); while (!B.over) B.step(.05);
    w += B.winner === 'draw' ? .5 : (B.winner === 'A') === !!mine ? 1 : 0;
  }
  console.log(fresh.has(x.id) ? 'new' : 'old', x.cost, x.id, x.kinds[0], x.role, (100 * w / N).toFixed(0));
});
