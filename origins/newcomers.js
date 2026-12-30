// Runs before anything that reads Agora's rules, because they count who is playable once, as they load. It adds the finished new
// champions (finished.js) and changes nobody of Agora's.
import {CREATURES,REALMS,byId} from '../../Agora/bestiary/js/data.js';
import {MOVES} from '../../Agora/bestiary/js/formation.js';
import {RIGGED} from '../../Agora/bestiary/js/roster.js';
import {HUNTERS} from '../../Agora/bestiary/modes/js/agora/layers.js';
import {arriving,leftBehind} from '../../Agora/bestiary/modes/js/saga-progress.js';
import {finished,home} from './finished.js';
import {iraqEnabled, broadRealm} from './ten/iraq.js';

// A match picked up again keeps the shop it began with: a champion who arrived since then waits for the next match.
function saved(){try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(!k.startsWith(`concord.${globalThis.CONCORD.session}.save.agora-court`))continue;const g=JSON.parse(globalThis.Storage.prototype.getItem.call(localStorage,k)||'null')?.game;if(g?.pool)return g}}catch{/* nothing kept */}return null}
const q=new URLSearchParams(globalThis.location?.search||''),mode=q.get('mode')||'',game=mode==='resume'?saved():null;
// If Agora has a champion of that name, Agora's own stands.
export const added=finished.filter(c=>!byId[c.id]&&(!game||c.id in game.pool));
for(const c of added){const d={id:c.id,...c.data,realm:home(c.data.realm,REALMS)};CREATURES.push(d);byId[c.id]=d;RIGGED.add(c.id);if(c.move)MOVES[c.id]=c.move} // move: 'ground' keeps a winged one that is rooted to something off the wing

// The shop stays the size Agora made it. With all the new champions in it at once a third copy is hardly ever found, and nobody would
// see a champion at three stars. So each match in the Middle East draws its own twenty: as many of each cost as Agora has, at least
// four from each land and never more than eight, or twelve where most of the newcomers are lodging (finished.js). The newest (the first three in finished.js) are always among them, and so are the champion who travels with you and
// those you left on the way. (1,200 matches: origins/NOTES.md)
const SIZE=[0,4,5,4,4,3],NEWEST=3,LANDS=['mesopotamia','persia','arabia'],LEAST=[5,4,4],MOST=[12,8,8];
// Ur counts Sumer and Babylon apart (ten/iraq.js), and each has steps at two, four and six. So its shop always holds six of one, drawn by
// lot, and at least four of the other. That fills the room the newest champions would have had: they turn up here only by the draw.
const DEEP=['sumer','babylon'],FIELD=[6,4];
export function draw(list,must,random){
  const mix=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
  let best=null,least=Infinity;
  const deep=iraqEnabled?[random(),random(),random()][2]<.5?DEEP:[...DEEP].reverse():[]; // at Ur: whose people come in strength this time (the third number, since the first is always small when the seed is)
  for(let k=0;k<(deep.length?4000:400)&&least;k++){
    // The rivals who come hunting for your champion need somebody to come as, or the match can't start: two of each kind of hunter first.
    const hold=new Set(must);for(const l of Object.values(HUNTERS.mideast||{})){const here=mix(list.filter(d=>l.includes(d.id)));let n=here.filter(d=>hold.has(d.id)).length;for(const d of here)if(n<2&&!hold.has(d.id)){hold.add(d.id);n++}}
    for(const [i,k] of deep.entries()){const here=mix(list.filter(d=>d.realm===k));let n=here.filter(d=>hold.has(d.id)).length;for(const d of here)if(n<FIELD[i]&&!hold.has(d.id)){hold.add(d.id);n++}}
    let over=0;const out=[];for(const c of [1,2,3,4,5]){const all=list.filter(d=>d.cost===c),in_=all.filter(d=>hold.has(d.id));over+=Math.max(0,in_.length-SIZE[c]);out.push(...in_,...mix(all.filter(d=>!hold.has(d.id))).slice(0,Math.max(0,SIZE[c]-in_.length)))}
    const n=LANDS.map(r=>out.filter(d=>broadRealm(d)===r).length);
    const wrong=over+n.reduce((a,x,i)=>a+Math.max(0,LEAST[i]-x)+Math.max(0,x-MOST[i]),0);
    if(wrong<least){least=wrong;best=out}
  }
  return best;
}
const yemen=mode==='shallows'&&q.get('yemen')==='1'&&globalThis.CONCORD?.session; // Concord's new Marib encounter, not Saga 7
const n=/^saga([2-6]?)$/.exec(mode),folk=()=>CREATURES.filter(c=>RIGGED.has(c.id)&&!c.dragon&&REALMS[c.realm]?.region==='mideast');
let keep=null;
if(game){if(LANDS.some(r=>folk().some(c=>broadRealm(c)===r&&c.id in game.pool)))keep=new Set(Object.keys(game.pool))}
else if(added.length&&(n||mode==='quick'||yemen)){
  const must=new Set(added.slice(0,iraqEnabled?0:NEWEST).map(c=>c.id)),m=n?+(n[1]||1):0;if(yemen)for(const id of ['damrat','incense','phoenix'])must.add(id);if(m)try{for(const t of [arriving(m),...leftBehind(m)])if(t?.cid)must.add(t.cid)}catch{/* nobody travels */}
  let s=+q.get('seed')||Math.floor(Math.random()*2147483646)+1;const random=()=>(s=s*48271%2147483647)/2147483647;
  keep=new Set(draw(folk(),must,random).map(c=>c.id));
}
if(keep)for(const c of folk())if(!keep.has(c.id))RIGGED.delete(c.id);
