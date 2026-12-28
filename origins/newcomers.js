// Runs before anything that reads Agora's rules, because they count who is playable once, as they load. It adds the finished new
// champions (finished.js) and changes nobody of Agora's.
import {CREATURES,REALMS,byId} from '../../Agora/bestiary/js/data.js';
import {MOVES} from '../../Agora/bestiary/js/formation.js';
import {RIGGED} from '../../Agora/bestiary/js/roster.js';
import {HUNTERS} from '../../Agora/bestiary/modes/js/agora/layers.js';
import {arriving,leftBehind} from '../../Agora/bestiary/modes/js/saga-progress.js';
import {finished,home} from './finished.js';

// A match picked up again keeps the shop it began with: a champion who arrived since then waits for the next match.
function saved(){try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(!k.startsWith(`concord.${globalThis.CONCORD.session}.save.agora-court`))continue;const g=JSON.parse(globalThis.Storage.prototype.getItem.call(localStorage,k)||'null')?.game;if(g?.pool)return g}}catch{/* nothing kept */}return null}
const q=new URLSearchParams(globalThis.location?.search||''),mode=q.get('mode')||'',game=mode==='resume'?saved():null;
// If Agora has a champion of that name, Agora's own stands.
export const added=finished.filter(c=>!byId[c.id]&&(!game||c.id in game.pool));
for(const c of added){const d={id:c.id,...c.data,realm:home(c.data.realm,REALMS)};CREATURES.push(d);byId[c.id]=d;RIGGED.add(c.id);if(c.move)MOVES[c.id]=c.move} // move: 'ground' keeps a winged one that is rooted to something off the wing

// The shop stays the size Agora made it. With all the new champions in it at once a third copy is hardly ever found, and nobody would
// see a champion at three stars. So each match in the Middle East draws its own twenty: as many of each cost as Agora has, at least
// five from each land and never more than eight. The newest are always among them, and so are the champion who travels with you and
// those you left on the way. (1,200 matches: origins/NOTES.md)
const SIZE=[0,4,5,4,4,3],NEWEST=3,LANDS=['mesopotamia','persia','arabia'];
export function draw(list,must,random){
  const mix=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
  // The rivals who come hunting for your champion need somebody to come as, or the match cannot begin: two of each kind of hunter are
  // seated first, besides the champion who travels. (Left to luck, one match in a dozen had nobody once all 42 new champions were in.)
  const hunters=Object.values(HUNTERS.mideast||{}).map(l=>l.filter(id=>!must.has(id)&&list.some(d=>d.id===id)));
  let best=null,least=Infinity;
  for(let k=0;k<400&&least;k++){
    const seated=new Set([...must,...hunters.flatMap(l=>mix(l).slice(0,2))]);
    const out=[];for(const c of [1,2,3,4,5]){const all=list.filter(d=>d.cost===c),in_=all.filter(d=>seated.has(d.id));out.push(...in_,...mix(all.filter(d=>!seated.has(d.id))).slice(0,Math.max(0,SIZE[c]-in_.length)))}
    const n=LANDS.map(r=>out.filter(d=>d.realm===r).length);
    const wrong=n.reduce((a,x)=>a+Math.max(0,5-x)+Math.max(0,x-8),0)+Math.max(0,out.length-SIZE.reduce((a,b)=>a+b));
    if(wrong<least){least=wrong;best=out}
  }
  return best;
}
const n=/^saga([2-6]?)$/.exec(mode),folk=()=>CREATURES.filter(c=>RIGGED.has(c.id)&&!c.dragon&&REALMS[c.realm]?.region==='mideast');
let keep=null;
if(game){if(LANDS.some(r=>folk().some(c=>c.realm===r&&c.id in game.pool)))keep=new Set(Object.keys(game.pool))}
else if(added.length&&(n||mode==='quick')){
  const must=new Set(added.slice(-NEWEST).map(c=>c.id)),m=n?+(n[1]||1):0;if(m)try{for(const t of [arriving(m),...leftBehind(m)])if(t?.cid)must.add(t.cid)}catch{/* nobody travels */}
  let s=+q.get('seed')||Math.floor(Math.random()*2147483646)+1;const random=()=>(s=s*48271%2147483647)/2147483647;
  keep=new Set(draw(folk(),must,random).map(c=>c.id));
}
if(keep)for(const c of folk())if(!keep.has(c.id))RIGGED.delete(c.id);
