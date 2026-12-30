// Close-contact correction for the validated White Div club socket. This
// runs only after the native mixer has posed the actual models, before
// painting. It cannot alter a simulation action, effect clock or board tile.
// Other attackers keep the original generic torso-follow and must get their
// own measured socket before this adapter is enabled for them.
import {state,pose,place,approach} from './motion.mjs';
import {sampledPair,sampledBullFront} from './contact-geometry.mjs';
const zero=()=>({x:0,y:0,z:0}),clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),smooth=x=>{x=clamp(x,0,1);return x*x*(3-2*x)};
const add=(a,b)=>({x:a.x+b.x,y:a.y+b.y,z:a.z+b.z});
export function contactLock(board){
 const s=state(board);if(!s||s.closing||!s.profile.rangedAnchor||s.melee.cid!=='whitediv'||s.roamer.dead||s.melee.dead)return;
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
    const k=flat?Math.min(.96,flat*.82)/flat:0,j=flat?Math.min(.24,flat*.18)/flat:0;
    lock.wantA={x:d.x*k,y:0,z:d.z*k};lock.wantR={x:-d.x*j,y:-clamp(d.y*(r.cid==='phoenix'?.90:.74),-.10,r.cid==='phoenix'?.39:.26),z:-d.z*j};
   }else{lock.wantA=zero();lock.wantR=zero()}
  }
 }else{lock.wantA=zero();lock.wantR=zero()}
 const scaled=v=>({x:v.x*weight,y:v.y*weight,z:v.z*weight});
 lock.actor=approach(lock.actor,scaled(lock.wantA),dt*6.4);
 lock.target=approach(lock.target,scaled(lock.wantR),dt*3.4);
 const pa=pose(a),pr=pose(r);
 place(a,add(pa,lock.actor));
 const next=add(pr,lock.target);next.y=Math.max(r.cid==='phoenix'?.08:.15,next.y);place(r,next);
 // Grounded fighter uses torso pitch, not root lift. Avoid rolling the
 // deliberate club clip itself; the artist's animation remains intact.
 if(weight>0)a.body.rotation.x+=r.cid==='phoenix'?clamp(lock.wantR.y*.55,-.20,.16)*weight:clamp(-lock.wantR.y*.28,-.10,.10)*weight;
 if(r.air){r.air.point?.set(next.x,next.y,next.z);r.air.last?.copy(r.body.position)}
 if(Math.abs(phase-at)<dt&&weight>.25){
  const measured=sampledPair(a,r,role,72);s.socketTrace=measured?{phase,contactAt:at,role,clip,...measured}:null;
 }else s.socketTrace=null;
}
// Native bull contact: measured leading head/hand geometry only after BOTH
// figures' mixers are posed, independent of the iteration order of the board.
export function bullContactLock(board){
 const s=state(board);if(!s||s.closing||!s.profile.rangedAnchor||s.melee.cid!=='kusarikku'||s.roamer.dead||s.melee.dead)return;
 const a=s.melee,r=s.roamer,g=a.bullStrike,dt=clamp(board.lastDt||1/60,0,.05);
 const lock=s.bullLock??={actor:zero(),target:zero(),wantA:zero(),wantR:zero(),clock:0,at:-1};lock.clock+=dt;
 const phase=g?.action?.getClip().name!=='cast'&&g?.target===r?g.action.time/g.action.getClip().duration:null;
 const weight=phase==null?0:smooth((phase-.18)/.415)*(1-smooth((phase-.65)/.30));
 if(weight>.002){
  if(lock.clock-lock.at>.049||Math.abs(phase-.595)<.02){
   lock.at=lock.clock;const hit=sampledBullFront(a,r,72);
   if(hit){const d={x:hit.targetPoint.x-hit.actorPoint.x,y:hit.targetPoint.y-hit.actorPoint.y,z:hit.targetPoint.z-hit.actorPoint.z},flat=Math.hypot(d.x,d.z),k=flat?Math.min(.82,flat*.8)/flat:0,j=flat?Math.min(.22,flat*.20)/flat:0;
    lock.wantA={x:d.x*k,y:0,z:d.z*k};lock.wantR={x:-d.x*j,y:-clamp(d.y*.84,-.18,.34),z:-d.z*j};
   }else{lock.wantA=zero();lock.wantR=zero();}
  }
 }else{lock.wantA=zero();lock.wantR=zero();}
 const scaled=v=>({x:v.x*weight,y:v.y*weight,z:v.z*weight});lock.actor=approach(lock.actor,scaled(lock.wantA),dt*6.3);lock.target=approach(lock.target,scaled(lock.wantR),dt*3.8);
 place(a,add(pose(a),lock.actor));const p=add(pose(r),lock.target);p.y=Math.max(.09,p.y);place(r,p);
 if(weight>0)a.body.rotation.x+=clamp(lock.wantR.y*.45,-.20,.16)*weight;
 if(Math.abs((phase??-1)-.595)<.024){const measured=sampledBullFront(a,r,96);s.bullContact=measured?{phase,contactAt:.595,clip:g.action.getClip().name,...measured}:null}else s.bullContact=null;
}
