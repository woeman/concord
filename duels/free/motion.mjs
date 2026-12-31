// A presentation-only trial for TWO surviving opponents, never a change to the
// board's squares, targeting, event stream, attack clock or combat RNG.
import {profileFor} from './profiles.mjs';
import {planWingPin,pinWeight,pullTowardContact,pinEnd} from '../wing-pin.mjs';
const states = new WeakMap();
const clamp = x => Math.max(0, Math.min(1,x));
const smooth = x => { x=clamp(x); return x*x*(3-2*x); };
const wrap = x => Math.atan2(Math.sin(x),Math.cos(x));
const size = f => f.size || 1;
export const pose = f => {
  const g=f.g.position,b=f.body.position,y=f.g.rotation.y,c=Math.cos(y),s=Math.sin(y);
  return {x:g.x+b.x*c+b.z*s,y:g.y+b.y,z:g.z-b.x*s+b.z*c};
};
export function place(f,p){
  const g=f.g.position,y=f.g.rotation.y,c=Math.cos(y),s=Math.sin(y), dx=p.x-g.x,dz=p.z-g.z;
  f.body.position.set(dx*c-dz*s,p.y-g.y,dx*s+dz*c);
}
export function approach(p,q,max){
  const dx=q.x-p.x,dy=q.y-p.y,dz=q.z-p.z,d=Math.hypot(dx,dy,dz);
  const k=d>0?Math.min(1,max/d):1;
  return {x:p.x+dx*k,y:p.y+dy*k,z:p.z+dz*k};
}
export function pulse(t,hit,total){
  if(t<=0||t>=total)return 0;
  return t<hit?smooth(t/hit):1-smooth((t-hit)/(total-hit));
}
const alive = f => f?.unit?.alive && !f.dead && !f.unit.hidden && !f.unit.big && f.g.visible!==false;
function detach(s){
  for(const f of [s.roamer,s.melee])if(f.concordDuel===s)delete f.concordDuel;
}
export function state(board){return states.get(board);}
export function release(board){
  const s=state(board);if(s){detach(s);states.delete(board);}
}
// Exactly one of the two player-reported champions against a normal grounded
// melee unit. A warded orbiter's guarding sorties, full aerial fights, ranged
// exchanges, boss fights and multi-unit fights retain their native renderer.
export function prepare(board,grounded){
  let s=state(board);
  if(!board.battle || board.still || !board.figs){release(board);return;}
  if(s&&s.battle!==board.battle){release(board);s=null;}
  const pair=[...board.figs.values()].filter(alive);
  const r=pair.find(f=>profileFor(f)), m=pair.find(f=>f!==r), profile=profileFor(r);
  const valid=!board.battle.over&&pair.length===2&&r&&m&&r.side!==m.side&&
    !profileFor(m)&&m.cid!=='manticore'&&grounded(m)&&m.unit.range<=2;
  if(valid && (!s || s.roamer!==r || s.melee!==m)){
    release(board);
    const p=pose(r), c=m.g.position;
    s={battle:board.battle,roamer:r,melee:m,profile,clock:0,frame:0,ticked:-1,
      theta:Math.atan2(p.z-c.z,p.x-c.x),position:p,heading:r.g.rotation.y,
      meleePosition:pose(m),strike:null,closing:false};
    states.set(board,s);r.concordDuel=m.concordDuel=s;
  }else if(s){s.closing=!valid;}
  if(s)s.frame++;
  return s;
}
export function matched(f){return f?.concordDuel && f.concordDuel.roamer===f && !f.concordDuel.closing;}
export function rosterTarget(s,f){return s && !s.closing && [s.roamer,s.melee].includes(f);}
function recoil(f,p,c){
  const t=f.knock>0&&f.knockT>0?1-clamp(f.knock/f.knockT):1;
  const k=t<.25?smooth(t/.25):1-smooth((t-.25)/.75);
  const l=Math.max(.001,Math.hypot(p.x-c.x,p.z-c.z)), amount=.13*size(f)*k;
  return {x:p.x+(p.x-c.x)/l*amount,y:p.y+.035*k,z:p.z+(p.z-c.z)/l*amount};
}
// One deterministic render-clock step, not a simulation step. The centre is
// a logical melee figure, but the visible opponent travels around it.
export function advance(s,dt){
  if(!s||s.ticked===s.frame)return s;
  s.ticked=s.frame;dt=Math.max(0,Math.min(.2,dt||0));s.clock+=dt;
  s.preFramePosition={...s.position};
  const r=s.roamer,m=s.melee,p=s.profile,air=p.air, c=m.g.position;
  if(!s.closing){
    const incoming=p.rangedAnchor&&s.strike ? pulse(s.clock-s.strike.at,s.strike.hit,s.strike.total):0;
    const cue=r.air?.strike;
    const nativePath=!!(cue&&(cue.special||(!cue.ranged&&p.nativeDive)));
    // A genuine special retains its native choreography; an ordinary melee
    // flier can still be intercepted by an incoming landed blow.
    const pin=nativePath?0:pinWeight(s);s.pinNow=pin;
    if(!(r.unit.stun>0||r.pushed>0||r.pulled>0))s.theta+=p.omega*dt*(r.side==='A'?1:-1)*(1-.48*incoming)*(1-.86*pin);
    const hit=r.air?.strike, engaged=hit&&!hit.ranged ? pulse(hit.t||0,Math.max(.15,hit.delay||.4),Math.max(.55,(hit.hold||hit.delay||.4)+.65)) :
      r.lunge>0&&r.lungeT>0 ? pulse(r.lungeT-r.lunge,.4*r.lungeT,r.lungeT):0;
    const distance=Math.hypot(r.g.position.x-c.x,r.g.position.z-c.z), hold=p.rangedAnchor&&distance>p.engageRadius;
    const centre=hold?r.g.position:c;
    const radius=hold?Math.min(.38,p.minRadius*.34):Math.max(p.minRadius,(size(r)+size(m))*p.radiusScale)*(1-.28*engaged);
    // A compact smooth dart (not teleportation) for the bee; larger birds
    // bank through longer arcs. Preserve original ranged separation until
    // the actual melee approaches within the profile's engagement envelope.
    const run=radius*(1+p.dart*Math.sin(s.theta*3.4))*(1-.24*incoming);
    let next={x:Math.max(-3.4,Math.min(3.4,centre.x+Math.cos(s.theta)*run)),
      y:air?Math.max(p.height,p.heightScale*size(r))+p.hover*Math.sin(s.theta*2)-(p.wingPin?0:r.cid==='phoenix'?.29:.20)*incoming:p.height,
      z:Math.max(-3.9,Math.min(3.9,centre.z+Math.sin(s.theta)*run))};
    // A melee bird's ordinary talon pass closes on the actual opponent,
    // rather than following an arena-wide native circuit during a duel.
    // Native wings/talons still animate; its genuine special is not replaced.
    if(p.ownMelee&&hit&&!hit.ranged&&!hit.special&&engaged>0){
      const at=pose(m),dx=s.position.x-at.x,dz=s.position.z-at.z,len=Math.max(.01,Math.hypot(dx,dz));
      const reach=Math.max(.56,Math.min(1.12,(size(r)+size(m))*.44));
      const close={x:at.x+dx/len*reach,y:Math.max(p.pinFloor+.06,.28),z:at.z+dz/len*reach};
      const w=engaged*.90;next={x:next.x+(close.x-next.x)*w,y:next.y+(close.y-next.y)*w,z:next.z+(close.z-next.z)*w};
    }
    // Bank from the current pose rather than resetting when a strike arrives.
    next=pullTowardContact(next,s,pin);
    s.position=approach(s.position,recoil(r,next,c),dt*(pin>0?Math.max(p.speed,6.1):p.speed));
    const tangent=Math.atan2(-Math.sin(s.theta)*(r.side==='A'?1:-1),Math.cos(s.theta)*(r.side==='A'?1:-1));
    const facing=Math.atan2(c.x-s.position.x,c.z-s.position.z);
    const aim=hit?.ranged?pulse(hit.t||0,Math.max(.15,hit.delay||.4),Math.max(.55,(hit.hold||hit.delay||.4)+.50)):0;
    const want=air ? tangent+wrap(facing-tangent)*Math.max(engaged,aim,pin) : facing;
    s.heading+=wrap(want-s.heading)*(1-Math.exp(-dt*p.faceRate));
  }
  return s;
}
export function cue(board,actor,target,event={}){
  const s=state(board);
  // Keep specialised, signature attacks on their own authored path. The
  // renderer has already chosen the ordinary attack clip and contact time.
  if(!s||s.closing||actor!==s.melee||target!==s.roamer)return;
  const landed=event.visualLanded===true;
  const authored=actor.gateTips||actor.bullStrike||actor.ossuaryStrike||actor.performance?.damavand||actor.hollow||(actor.cid==='lamassu'&&actor.combat);
  if(authored||!(actor.lungeT>0&&actor.lunge>0)||actor.lungeK<=0){
    // The native gate attack supplies its own real contact delay while it
    // reaches from the animated stone/arm. Never add a generic actor lunge.
    // On a hit ground the target in its live lane; on a dodge it stays aloft.
    if(s.profile.wingPin&&actor.gateTips&&landed&&s.nativeContact&&Number.isFinite(s.nativeContact.delay)){
      const hit=Math.max(.08,s.nativeContact.delay),total=hit+.42;
      s.strike={at:s.clock,hit,total,landed:true,actorMotion:false,pin:{...s.position,y:s.profile.pinFloor??.13}};
    }return;
  }
  const hit=Math.max(.10,.4*actor.lungeT);
  const total=Math.max(hit+.16,actor.lungeT);
  s.strike={at:s.clock,hit,total,landed,actorMotion:true,pin:s.profile.wingPin?planWingPin(s,pose(actor),s.position,landed):null};
}
export function roamerPose(board,f,dt){
  const s=state(board);
  if(!s||f!==s.roamer||f.dead)return;
  const nativePose=pose(f),cue=f.air?.strike,authored=!s.closing&&!!(cue&&(cue.special||(!cue.ranged&&s.profile.nativeDive)));
  advance(s,dt);
  if(authored){
    // Native dive/cast remains authoritative. Blend into it from the
    // actual previous visible root; maintain native pose at contact.
    if(s.authoredCue!==cue){s.authoredCue=cue;s.nativeSpecial=!!cue.special;s.authoredFrom={...(s.preFramePosition||s.position)};}
    const span=Math.max(.04,Math.min(.18,(cue.delay||.4)*.42)),k=smooth((cue.t||0)/span),from=s.authoredFrom;
    s.position={x:from.x+(nativePose.x-from.x)*k,y:from.y+(nativePose.y-from.y)*k,z:from.z+(nativePose.z-from.z)*k};
    s.heading=f.g.rotation.y+f.body.rotation.y;const c=s.melee.g.position;
    s.theta=Math.atan2(s.position.z-c.z,s.position.x-c.x);s.pinNow=0;
  }else if(s.authoredCue){s.authoredCue=null;s.authoredFrom=null;s.nativeSpecial=false;}
  // Death/winner/reset uses the native renderer, but ease through the actual
  // previous pose when the engagement ends instead of snapping to the tile.
  if(s.closing)s.position=approach(s.position,pose(f),Math.max(0,dt)*3.5);
  place(f,s.position);
  if(!s.closing&&!authored){f.body.rotation.y=wrap(s.heading-f.g.rotation.y);if(s.profile.bank)f.body.rotation.z+=s.profile.bank*(f.side==='A'?-1:1)*(1-.42*Math.cos(s.theta*2));}
  if(f.air){
    f.air.point?.set(s.position.x,s.position.y,s.position.z);
    f.air.last?.copy(f.body.position);
  }
}
export function meleePose(board,f,dt){
  const s=state(board);
  if(!s||f!==s.melee||f.dead)return;
  advance(s,dt);
  if(!s.strike)return;
  const {hit,total,at}=s.strike,t=s.clock-at;
  if(s.strike.actorMotion===false){if(t>=Math.max(total,pinEnd(s)))s.strike=null;return;}
  const factor=pulse(t,hit,total);
  const p=pose(f),q=s.position;
  const dx=q.x-p.x,dz=q.z-p.z,len=Math.max(.001,Math.hypot(dx,dz));
  const follow=s.profile.rangedAnchor?.32:.42;
  const reach=Math.max(.32,Math.min(s.profile.rangedAnchor?.88:1.05,follow*(size(f)+size(s.roamer))));
  const shift=Math.max(0,len-reach)*factor;
  // The native swing is left intact. Add only a bounded, weighted follow-up
  // towards the actual projected roamer, so feet return to the logical stance.
  const k=Math.min(1.6,shift)/len;
  const aim={x:p.x+dx*k,y:p.y,z:p.z+dz*k};
  s.meleePosition=approach(s.meleePosition,aim,Math.max(0,dt)*7);
  place(f,s.meleePosition);
  const face=Math.atan2(q.x-s.meleePosition.x,q.z-s.meleePosition.z);
  f.body.rotation.y+=wrap(face-f.g.rotation.y-f.body.rotation.y)*factor;
  if(t>=Math.max(total,pinEnd(s))&&Math.hypot(p.x-s.meleePosition.x,p.z-s.meleePosition.z,p.y-s.meleePosition.y)<.045)s.strike=null;
}
export function resetMelee(board,f){const s=state(board);if(s&&f===s.melee&&!s.strike)s.meleePosition=pose(f);}

// Optional diagnostic: inspect presentation roots, logical positions and the
// existing melee contact clock. No simulation objects are altered or retained.
export function contactSample(board){
 const s=state(board);if(!s||s.closing)return null;
 const actor=s.melee,target=s.roamer,a=pose(actor),b=pose(target);
 const phase=s.strike?Math.max(0,s.clock-s.strike.at):null;
 return {clock:s.clock,actor:actor.cid,target:target.cid,star:target.star||1,actorRoot:a,targetRoot:b,
   actorLogical:{x:actor.g.position.x,y:actor.g.position.y,z:actor.g.position.z},
   targetLogical:{x:target.g.position.x,y:target.g.position.y,z:target.g.position.z},
   planarGap:Math.hypot(a.x-b.x,a.z-b.z),gap:Math.hypot(a.x-b.x,a.y-b.y,a.z-b.z),
   phase,contactAt:s.strike?.hit??null,landed:s.strike?.landed??null,actorMotion:s.strike?.actorMotion??null,pinWeight:s.pinNow||0,pinAnchor:s.strike?.pin||null,nativeAuthored:!!s.authoredCue,nativeSpecial:!!s.nativeSpecial,active:phase!=null&&phase<(s.strike?.total||0),socket:s.socketTrace||null};
}
