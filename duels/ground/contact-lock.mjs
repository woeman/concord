// Close-contact correction for the White Div club/offhand socket, ground variants. This
// runs only after the native mixer has posed the actual models, before
// painting. It cannot alter a simulation action, effect clock or board tile.
// Other attackers keep the original generic torso-follow and must get their
// own measured socket before this adapter is enabled for them.
import {state,pose,place,approach} from './motion.mjs';
import {sampledPair} from './contact-geometry.mjs';
import {timnaReach} from './timna-reach.mjs';
const zero=()=>({x:0,y:0,z:0}),clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),smooth=x=>{x=clamp(x,0,1);return x*x*(3-2*x)};
const add=(a,b)=>({x:a.x+b.x,y:a.y+b.y,z:a.z+b.z});
export function contactLock(board){
 const s=state(board);if(!s||s.closing||!s.profile.socketGround||s.melee.cid!=='whitediv'||s.roamer.dead||s.melee.dead)return;
 const a=s.melee,r=s.roamer,dt=clamp(board.lastDt||1/60,0,.05);
 const lock=s.lock??={actor:zero(),target:zero(),wantA:zero(),wantR:zero(),at:-1,clock:0};
 lock.clock+=dt;
 const phase=a.lungeT-a.lunge,at=.4*a.lungeT;
 // Authored attack4 is an offhand swipe: actual GLB has a static club track.
 // All other ordinary attacks use the club. Trace and align the real region.
 const clip=a.active?.getClip()?.name,role=clip==='attack4'?'left':'club';
 if(role!==lock.role){lock.role=role;lock.at=-1;}
 const weight=a.lunge>0&&at>0?smooth((phase-at+.30)/.30)*(1-smooth((phase-at-.045)/.31)):0;
 if(weight>.002){
  // Actual club and torso surface, not root guesses. Re-evaluate with new
  // native body poses at 20 Hz, with an immediate new sample near contact.
  if(lock.clock-lock.at>.049||Math.abs(phase-at)<dt){
   const hit=sampledPair(a,r,role,72);
   lock.at=lock.clock;
   if(hit){
    const d={x:hit.targetPoint.x-hit.actorPoint.x,y:hit.targetPoint.y-hit.actorPoint.y,z:hit.targetPoint.z-hit.actorPoint.z},flat=Math.hypot(d.x,d.z);
    const k=flat?Math.min(.88,flat*.87)/flat:0,j=flat?Math.min(.14,flat*.13)/flat:0;
    lock.wantA={x:d.x*k,y:0,z:d.z*k};lock.wantR={x:-d.x*j,y:0,z:-d.z*j};
   }else{lock.wantA=zero();lock.wantR=zero()}
  }
 }else{lock.wantA=zero();lock.wantR=zero()}
 const scaled=v=>({x:v.x*weight,y:v.y*weight,z:v.z*weight});
 lock.actor=approach(lock.actor,scaled(lock.wantA),dt*6.4);
 lock.target=approach(lock.target,scaled(lock.wantR),dt*3.4);
 const pa=pose(a),pr=pose(r);
 place(a,add(pa,lock.actor));
 const next=add(pr,lock.target);next.y=pr.y;place(r,next);
 // Grounded fighter uses torso pitch, not root lift. Avoid rolling the
 // deliberate club clip itself; the artist's animation remains intact.
 // Neither body is lifted; authored grounded gait remains intact.
 if(r.air){r.air.point?.set(next.x,next.y,next.z);r.air.last?.copy(r.body.position)}
 s.upperContact=timnaReach(board,a,r,role,a.lunge>0?phase:at+10,at);
 if(Math.abs(phase-at)<dt&&weight>.25){
  const measured=sampledPair(a,r,role,72);s.socketTrace=measured?{phase,contactAt:at,role,clip,...measured,upperContact:s.upperContact}:null;
 }else s.socketTrace=null;
}
