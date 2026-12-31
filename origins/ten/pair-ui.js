// Presentation only. Derive both current weight and roster reachability from Agora's own traitData.
import { PAIRS, NEED } from './origins.js';
import { on } from './lands.js';
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
export function pairInfo(G, traitData, teamOnly = false) {
  if (!on || !G?.players?.[0]) return [];
  return PAIRS.map(pair => {
    const sides = pair.of.map(k => traitData(G, k));
    return { pair, sides, lit: sides.every(x => x.n >= NEED), possible: sides.every(x => x.cap >= NEED) };
  }).filter(x => x.lit || x.possible && (!teamOnly || x.sides.some(s => s.n))).sort((a,b) => Number(b.lit)-Number(a.lit));
}
export function pairCards(G, traitData, teamOnly = false) {
  return pairInfo(G, traitData, teamOnly).map(({pair, sides, lit}) =>
    `<p class="ten-pair"${lit ? ' data-lit' : ''}><b>${esc(pair.name)} · ${lit ? 'Active' : 'Available'}</b> ${sides.map(x => `${esc(x.T.name)} ${x.n}/${NEED}`).join(' + ')}<br>${esc(pair.txt(pair.v))}</p>`).join('');
}
