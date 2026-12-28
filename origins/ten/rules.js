// Agora's own match rules with Phoenicia's trade and the King's Highway added: gold after a fight with a rival. It stands in for Agora's rules.js.
import * as own from '../../../Agora/bestiary/modes/js/agora/rules.js?own';
import {traitCounts, tierOf} from '../../../Agora/bestiary/js/sim.js';
import {pairsLit} from './battle.js';
import {TRAITS} from '../../../Agora/bestiary/js/data.js';
import {ORIGINS, PAIRS} from './origins.js';
export * from '../../../Agora/bestiary/modes/js/agora/rules.js?own';
// The first match should be the kindest. With the ten origins it was won less often than today's, so you begin it with a little more gold.
export const FIRST_GOLD = 4;
export function newGame(setup) {
  const G = own.newGame(setup); if (setup.saga && (setup.sagaMap || 1) === 1 && !G.boss) own.you(G).gold += FIRST_GOLD;
  return G;
}
export function trade(G) {
  for (const p of G.players) {
    if (p.hp <= 0 || p.boss || !TRAITS.phoenicia) continue;
    const field = p.bot ? p.roster.slice().sort((a, b) => worth(b) - worth(a)).slice(0, p.lvl) : p.board;
    const n = traitCounts(field), road = pairsLit(n).find(x => x.id === 'highway');
    const gold = ORIGINS.phoenicia.v[tierOf('phoenicia', n.phoenicia || 0)] + (road ? road.v : 0);
    if (gold) { p.gold += gold; p.traded = (p.traded || 0) + gold; }
  }
}
const worth = u => own.sellValue({on: {}}, u);
export function finishFight(G) {
  const rival = G.fight?.kind !== 'pve' && G.fight?.kind !== 'boss' && G.fight?.opp != null, before = own.you(G).traded || 0;
  if (G.fight && rival) trade(G); // before the round turns, while the floor is still the one that fought
  const res = own.finishFight(G); if (res && rival) res.traded = (own.you(G).traded || 0) - before;
  return res;
}
