// Runs before anything that reads Agora's rules, because they count who is playable once, as they load. It adds the finished new
// champions (finished.js) and changes nobody of Agora's.
import {CREATURES,REALMS,byId} from '../../Agora/bestiary/js/data.js';
import {RIGGED} from '../../Agora/bestiary/js/roster.js';
import {finished,home} from './finished.js';

// A match picked up again keeps the shop it began with: a champion who arrived since then waits for the next match.
function saved(){try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(!k.startsWith(`concord.${globalThis.CONCORD.session}.save.agora-court`))continue;const g=JSON.parse(globalThis.Storage.prototype.getItem.call(localStorage,k)||'null')?.game;if(g?.pool)return g}}catch{/* nothing kept */}return null}
const game=new URLSearchParams(globalThis.location?.search||'').get('mode')==='resume'?saved():null;
// If Agora has a champion of that name, Agora's own stands.
export const added=finished.filter(c=>!byId[c.id]&&(!game||c.id in game.pool));
for(const c of added){const d={id:c.id,...c.data,realm:home(c.data.realm,REALMS)};CREATURES.push(d);byId[c.id]=d;RIGGED.add(c.id)}
