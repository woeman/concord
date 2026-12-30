// Private Ur proof: keep the established three-land draft quotas while counting two Iraqi cultural origins.
// Only the door enables this, for a fresh Ur match (or a session originally created with this flag).
import {ORIGINS, STEPS} from './origins.js';
export const iraqEnabled = globalThis.CONCORD?.iraqOrigins === true;
export const IRAQ = ['sumer','babylon'];
// Existing Agora figures, assigned according to Concord's helpers/CHAMPIONS.md. Do not guess at other names.
export const IRAQ_BASE = {kusarikku:'sumer',humbaba:'sumer',anzu:'sumer',girtablilu:'babylon',mushussu:'babylon',lamassu:'babylon',pazuzu:'babylon',tiamat:'babylon'};
export const broadRealm = d => IRAQ.includes(d.realm) ? 'mesopotamia' : d.realm;
export const originWords = (k,i) => `${ORIGINS[k].txt(ORIGINS[k].v[i+1], i+1)}. Field two distinct Sumerians and two Babylonians for the Epic of Gilgamesh (+12% damage for both peoples).`;
export function registerIraq(REALMS,TRAITS,CREATURES){
  if(!iraqEnabled)return;
  for(const k of IRAQ){ const o=ORIGINS[k]; const t={region:'mideast',name:o.name,col:o.col,about:o.bonus,th:[...STEPS],txt:STEPS.map((_,i)=>`${o.bonus}: ${originWords(k,i)}`)}; REALMS[k]=t; TRAITS[k]=t; }
  for(const d of CREATURES) if(d.realm==='mesopotamia'&&IRAQ_BASE[d.id])d.realm=IRAQ_BASE[d.id];
  // Tiamat is the sea in Babylon's own poem of creation. Agora asks for six of Mesopotamia before she comes, which nobody can field here.
  const sea=CREATURES.find(d=>d.id==='tiamat'); if(sea?.quest?.need?.mesopotamia)sea.quest={...sea.quest,txt:'Win a rival fight with Babylon at 4',need:{babylon:4}};
}
export const pairStatus = n => ({sumer:n.sumer||0,babylon:n.babylon||0,active:(n.sumer||0)>=2&&(n.babylon||0)>=2});
