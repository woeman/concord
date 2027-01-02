// What the ten peoples (lands.js) change in Agora's own match rules: the gold Phoenicia and the King's Highway bring in after a fight with a rival,
// and the health everyone starts with at Marib. link/autofill-rules.mjs puts it over Agora's rules.
import {traitCounts, tierOf} from '../../../Agora/bestiary/js/sim.js';
import {TRAITS, byId} from '../../../Agora/bestiary/js/data.js';
import {pairsLit} from './battle.js';
import {ORIGINS} from './origins.js';
import {on, lands} from './lands.js';

// Marib, and after it Dhiban, Palmyra and Megiddo (ownCourts in play/door.js), was Agora's short game: 32 health and rivals without items. Now it has the 60 of the other six, and its rivals find item parts as theirs do.
export const MARIB = {hp: 60, drops: .9};
// The first match should be the kindest. With three whole peoples in the shop everybody's team is stronger, so you begin it with a little more gold.
export const FIRST_GOLD = 4;
const marib = () => globalThis.CONCORD?.marib === true;
const worth = u => byId[u.cid].cost * 3 ** (u.star - 1);
export function trade(p) {
  if (p.hp <= 0 || p.boss) return 0;
  const n = traitCounts(p.bot ? p.roster.slice().sort((a, b) => worth(b) - worth(a)).slice(0, p.lvl) : p.board);
  return (lands.includes('phoenicia') ? ORIGINS.phoenicia.v[tierOf('phoenicia', n.phoenicia || 0)] : 0) + (pairsLit(n).find(x => x.id === 'highway')?.v || 0);
}
export function withPeoples(A) {
  if (!on) return A;
  return {...A,
    newGame(setup) {
      const G = A.newGame(setup); if (marib() && setup.shallows && !G.boss) { const more = MARIB.hp - G.startHp; G.startHp += more; for (const p of G.players) p.hp += more; G.foes = {drops: MARIB.drops, nemeses: 0}; }
      if (setup.saga && (setup.sagaMap || 1) === 1 && !G.boss) A.you(G).gold += FIRST_GOLD;
      return G;
    },
    finishFight(G) {
      const rival = G.fight && G.fight.kind !== 'pve' && G.fight.kind !== 'boss' && G.fight.opp != null, fought = rival ? G.players.filter(p => p.hp > 0).map(p => [p, trade(p)]) : [];
      const res = A.finishFight(G); if (!res || G.over) return res;
      for (const [p, gold] of fought) if (gold && p.hp > 0) { p.gold += gold; if (p === A.you(G)) { res.traded = gold; (G.lastIncome ||= []).push(['Trade', gold]); } } // counted with the floor that fought, paid with the round's income
      return res;
    },
  };
}
