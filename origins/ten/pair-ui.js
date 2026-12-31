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
// Keep the full description in the Traits book; the team ribbon has three short,
 // factual lines, with a separate active/available badge so an unlit bonus is not
 // mistaken for an effect that is already being applied.
const pct=v=>Math.round(v*100)+'%';
const shortEffect = ({id,v,txt}) => ({
  epic: '+'+pct(v)+' damage',
  stone: '+'+v+' armour',
  return: '+'+pct(v)+' attack speed',
  incense: pct(v)+' starting power',
  highway: '+'+v+' gold per rival fight'
}[id] || txt(v));
export function pairCards(G, traitData, teamOnly = false) {
  if(teamOnly) return pairInfo(G,traitData,true).map(({pair,sides,lit})=>
    `<p class="ten-pair ten-pair-compact"${lit?' data-lit':''} title="${esc(pair.txt(pair.v))}" aria-label="${esc(pair.name)}, ${lit?'Active':'Available, inactive'}; ${sides.map(x=>esc(x.T.name)+' '+x.n+'/'+NEED).join(', ')}; ${esc(pair.txt(pair.v))}"><b>${esc(pair.name.replace(/^The /,''))}</b><span class="pair-progress">${sides.map(x=>`${esc(x.T.name)} ${x.n}/${NEED}`).join(' · ')}</span><span class="pair-effect">${esc(shortEffect(pair))} <small>${lit?'Active':'Available'}</small></span></p>`).join('');

  return pairInfo(G, traitData, teamOnly).map(({pair, sides, lit}) =>
    `<p class="ten-pair"${lit ? ' data-lit' : ''}><b>${esc(pair.name)} · ${lit ? 'Active' : 'Available'}</b> ${sides.map(x => `${esc(x.T.name)} ${x.n}/${NEED}`).join(' + ')}<br>${esc(pair.txt(pair.v))}</p>`).join('');
}
