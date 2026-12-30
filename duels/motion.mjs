import {profileFor} from './profiles.mjs';
// A presentation-only trial for TWO surviving opponents, never a change to the
// board's squares, targeting, event stream, attack clock or combat RNG.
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
// Exactly one configured roaming champion against a normal grounded
// melee unit. A warded orbiter's guarding sorties, full aerial fights, ranged
// exchanges, boss fights and multi-unit fights retain their native renderer.
export function prepare(board,grounded){
  let s=state(board);
  if(!board.battle || board.still || !board.figs){release(board);return;}
  if(s&&s.battle!==board.battle){release(board);s=null;}
  const pair=[...board.figs.values()].filter(alive);
  const r=pair.find(f=>profileFor(f)), m=pair.find(f=>f!==r), profile=r&&profileFor(r);
  const valid=!board.battle.over&&pair.length===2&&r&&m&&r.side!==m.side&&
    !profileFor(m)&&m.cid!=='manticore'&&grounded(m)&&m.unit.range<=2 &&
    (!profile.near||Math.hypot(r.g.position.x-m.g.position.x,r.g.position.z-m.g.position.z)<=profile.near);
  if(valid && (!s || s.roamer!==r || s.melee!==m)){
    release(board);
    const p=pose(r), c=m.g.position;
    s={battle:board.battle,roamer:r,melee:m,clock:0,frame:0,ticked:-1,
      profile,phase:0,baseTheta:Math.atan2(p.z-c.z,p.x-c.x),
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
  const r=s.roamer,m=s.melee,p=s.profile,air=p.air,c=m.g.position;
  if(!s.closing){
    if(!(r.unit.stun>0||r.pushed>0||r.pulled>0)){
      if(p.arc){s.phase+=p.omega*dt*(r.side==='A'?1:-1);s.theta=s.baseTheta+p.arc*Math.sin(s.phase);}
      else s.theta+=p.omega*dt*(r.side==='A'?1:-1);
    }
    const hit=r.air?.strike, engaged=hit&&!hit.ranged ? pulse(hit.t||0,Math.max(.15,hit.delay||.4),Math.max(.55,(hit.hold||hit.delay||.4)+.65)) :
      r.lunge>0&&r.lungeT>0 ? pulse(r.lungeT-r.lunge,.4*r.lungeT,r.lungeT):0;
    const radius=Math.max(p.minRadius,(size(r)+size(m))*p.radiusScale)*(1-.28*engaged);
    const next={x:Math.max(-3.4,Math.min(3.4,c.x+Math.cos(s.theta)*radius)),
      y:air?Math.max(.48,.50*size(r))+.14*Math.sin(s.theta*2):.10+(p.bob||0)*Math.sin(s.phase*4),
      z:Math.max(-3.9,Math.min(3.9,c.z+Math.sin(s.theta)*radius))};
    // Bank from the current pose rather than resetting when a strike arrives.
    s.position=approach(s.position,recoil(r,next,c),dt*p.speed);
    const tangent=Math.atan2(-Math.sin(s.theta)*(r.side==='A'?1:-1),Math.cos(s.theta)*(r.side==='A'?1:-1));
    const facing=Math.atan2(c.x-s.position.x,c.z-s.position.z);
    const motionLean=p.arc ? .20*Math.sin(s.phase+Math.PI/2)*(1-engaged) : 0;
    const want=air ? tangent+wrap(facing-tangent)*engaged : facing+motionLean;
    s.heading+=wrap(want-s.heading)*(1-Math.exp(-dt*p.faceRate));
  }
  return s;
}
export function cue(board,actor,target){
  const s=state(board);
  // Keep specialised, signature attacks on their own authored path. The
  // renderer has already chosen the ordinary attack clip and contact time.
  if(!s||s.closing||actor!==s.melee||target!==s.roamer||!(actor.lungeT>0 && actor.lunge>0)||actor.lungeK<=0)return;
  const hit=Math.max(.10,.4*actor.lungeT);
  const total=Math.max(hit+.16,actor.lungeT);
  s.strike={at:s.clock,hit,total};
}
export function roamerPose(board,f,dt){
  const s=state(board);
  if(!s||f!==s.roamer||f.dead)return;
  advance(s,dt);
  // Death/winner/reset uses the native renderer, but ease through the actual
  // previous pose when the engagement ends instead of snapping to the tile.
  if(s.closing)s.position=approach(s.position,pose(f),Math.max(0,dt)*3.5);
  // Authored leaps/teleports retain their own path; rejoin smoothly afterwards.
  if(s.profile.near&&(f.leap||f.sortie||f.pushed>0||f.pulled>0)){s.position=pose(f);s.lastVisual={...s.position};return;}
  if(s.profile.near){const last=s.lastVisual||s.position;f.footSpeed=Math.hypot(s.position.x-last.x,s.position.z-last.z)/Math.max(.001,dt);s.lastVisual={...s.position};}
  place(f,s.position);
  if(!s.closing)f.body.rotation.y=wrap(s.heading-f.g.rotation.y);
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
  const factor=pulse(t,hit,total);
  const p=pose(f),q=s.position;
  const dx=q.x-p.x,dz=q.z-p.z,len=Math.max(.001,Math.hypot(dx,dz));
  const reach=Math.max(.36,Math.min(1.05,.42*(size(f)+size(s.roamer))));
  const shift=Math.max(0,len-reach)*factor;
  // The native swing is left intact. Add only a bounded, weighted follow-up
  // towards the actual projected roamer, so feet return to the logical stance.
  const k=Math.min(1.6,shift)/len;
  let aim={x:p.x+dx*k,y:p.y,z:p.z+dz*k};
  // Timna is elongated: the native swing can pass its silhouette centre.
  // Use the stable logical approach direction, not the overreaching body
  // vector. At impact leave room for the serpent's visible head/coil.
  if(s.profile.contactSpacing){
    const gx=q.x-f.g.position.x,gz=q.z-f.g.position.z,n=Math.max(.001,Math.hypot(gx,gz));
    const gap=Math.max(.78,Math.min(1.2,s.profile.contactSpacing*(size(f)+size(s.roamer))));
    const contact={x:q.x-gx/n*gap,y:p.y,z:q.z-gz/n*gap};
    aim=approach(p,contact,Math.min(1.6,Math.hypot(contact.x-p.x,contact.z-p.z))*factor);
  }
  s.meleePosition=approach(s.meleePosition,aim,Math.max(0,dt)*7);
  place(f,s.meleePosition);
  const face=Math.atan2(q.x-s.meleePosition.x,q.z-s.meleePosition.z);
  f.body.rotation.y+=wrap(face-f.g.rotation.y-f.body.rotation.y)*factor;
  if(t>=total&&Math.hypot(p.x-s.meleePosition.x,p.z-s.meleePosition.z,p.y-s.meleePosition.y)<.045)s.strike=null;
}
export function resetMelee(board,f){const s=state(board);if(s&&f===s.melee&&!s.strike)s.meleePosition=pose(f);}

export function contactSample(board){const s=state(board);if(!s)return null;const r=pose(s.roamer),m=pose(s.melee);return {roamer:s.roamer.cid,melee:s.melee.cid,phase:s.phase,clock:s.clock,hit:s.strike,roamerPosition:r,meleePosition:m,gap:Math.hypot(r.x-m.x,r.y-m.y,r.z-m.z),logical:[s.roamer,s.melee].map(f=>({cid:f.cid,c:f.unit.c,r:f.unit.r}))};}
