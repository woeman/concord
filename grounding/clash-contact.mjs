// In formation mode native fly() grounds Lamassu (a hopper) after Nocturne
// creates an aerial-clash cue. The target's real surviving pass therefore
// often aims into empty air. This bounded render-only contact adjustment
// follows the actual target pass, never a fabricated flight or game state.
import {landedPairs,activeFigure} from './events.mjs';
const states=new WeakMap(),seen=new WeakSet(),targets=new Set(['huma','peri']);
const rank=f=>f.star||f.unit?.star||1;
const clamp=(n,min,max)=>Math.max(min,Math.min(max,n));
const smooth=x=>{x=clamp(x,0,1);return x*x*(3-2*x);};
const world=f=>{const r=f.g.position,p=f.body.position,y=f.g.rotation.y,c=Math.cos(y),s=Math.sin(y);return{x:r.x+p.x*c+p.z*s,y:r.y+p.y,z:r.z-p.x*s+p.z*c};};
const shift=(f,x,y,z)=>{const c=Math.cos(f.g.rotation.y),s=Math.sin(f.g.rotation.y),p=f.body.position;p.x+=x*c-z*s;p.y+=y;p.z+=x*s+z*c;};
const good=(a,b)=>activeFigure(a)&&activeFigure(b)&&a.side!==b.side&&rank(a)===1&&rank(b)===1&&a.mixer&&b.mixer&&
 !a.concordDuel&&!b.concordDuel&&!a.sortie&&!b.sortie&&!a.leap&&!b.leap&&!(a.unit.stun>0||b.unit.stun>0)&&!(a.pushed>0||b.pushed>0||a.pulled>0||b.pulled>0);
export function clashBefore(board,list){
 if(!board.battle?.formation||board.still||board.finishers?.on||[...board.figs.values()].filter(activeFigure).length<3)return [];
 return landedPairs(list,id=>board.byUid(id),(a,b,e)=>e.clash===true&&a.cid==='lamassu'&&targets.has(b.cid)&&good(a,b));
}
export function clashAfter(board,pairs){
 for(const {a,b} of pairs){
  const active=states.get(board);
  if(active?.battle===board.battle&&active.b.air?.strike===active.cue&&active.cue.t<active.cue.delay+.26)continue;
  const cue=b.air?.strike;
  // An existing pass can receive a return stroke. Use the current native
  // phase without resetting it; if too late to ease in, leave native.
  if(!cue?.meet||cue.target!==a||cue.ranged||cue.special||seen.has(cue)||cue.t>cue.delay-.12)continue;
  seen.add(cue);states.set(board,{battle:board.battle,a,b,cue,begin:cue.t});
  board.clashContactTrace?.({actor:a.cid,target:b.cid,rank:rank(a),delay:cue.delay,hold:cue.hold,begin:cue.t,meet:[cue.meet.x,cue.meet.y,cue.meet.z]});
 }
}
export function clashPaint(board,draw){
 const s=states.get(board);
 if(!s)return draw();
 const {a,b,cue,begin}=s;
 if(board.battle!==s.battle||board.still||board.finishers?.on||!good(a,b)||
    a.air||b.air?.strike!==cue||a.active===a.acts?.cast||cue.t>cue.delay+.3){states.delete(board);return draw();}
 const pulse=smooth((cue.t-begin)/Math.max(.12,cue.delay-begin))*(1-smooth((cue.t-cue.delay-.02)/.28));
 const ar=world(a),br=world(b),dx=br.x-ar.x,dz=br.z-ar.z,n=Math.hypot(dx,dz);
 if(n<.05||pulse<.001||n>2.4)return draw();
 const ux=dx/n,uz=dz/n,clearance=clamp(.50*a.size+.28*b.size,.68,1.05);
 const desired=clamp(n-clearance,0,.68)*pulse;
 const tx=-ux*desired,tz=-uz*desired;
 // Only lower a real flight pass to a generous body-root clearance, not
 // through the court. Cap the visual descent and keep the original arc.
 const dy=-clamp(br.y-.66,0,.53)*pulse;
 for(const q of board.figs.values()){
  if(q===a||q===b||!activeFigure(q)||q.air)continue;
  const p=world(q);
  if(Math.hypot(br.x+tx-p.x,br.z+tz-p.z)<.34*(q.size+b.size))return draw();
 }
 const step=Math.min(.15,.28*Math.max(0,n-clearance))*pulse;
 const saved=[a,b].map(f=>[f,f.body.position.x,f.body.position.y,f.body.position.z,f.body.rotation.x]);
 shift(b,tx,dy,tz);shift(a,ux*step,0,uz*step);a.body.rotation.x+=.035*pulse;
 board.clashPoseTrace?.({actor:a.cid,target:b.cid,phase:cue.t,delay:cue.delay,pulse,advance:step,flyerShift:Math.hypot(tx,tz),descent:-dy,
   actorRoot:Object.values(world(a)),targetRoot:Object.values(world(b)),nativeActor:Object.values(ar),nativeTarget:Object.values(br)});
 try{return draw();}finally{for(const [f,x,y,z,pitch] of saved){f.body.position.set(x,y,z);f.body.rotation.x=pitch;}}
}
