// Presentation-only incoming contact envelope. No stun, forced movement,
// target selection, acceleration, health, damage or hit-time changes.
const clamp=x=>Math.max(0,Math.min(1,x));
const sm=x=>{x=clamp(x);return x*x*(3-2*x)};
const mix=(a,b,k)=>a+(b-a)*k;
export function planWingPin(s,actorPose,targetPose,landed){
  if(!(s.profile?.wingPin||s.profile?.air)||landed!==true)return null;
  let dx=targetPose.x-actorPose.x,dz=targetPose.z-actorPose.z;let len=Math.hypot(dx,dz);if(len<.01){dx=Math.cos(s.theta||0);dz=Math.sin(s.theta||0);len=1;}
  const size=(s.roamer.size||1)+(s.melee.size||1),radius=Math.max(.46,Math.min(1.04,size*.39));
  // Contact follows the actual visible opponent and the attacker's currently
  // planted body, never the remote pedestal. Freeze an approach corridor
  // for this hit to avoid chasing the last frame's correction.
  return {x:actorPose.x+dx/len*radius,y:s.profile.pinFloor??.13,z:actorPose.z+dz/len*radius};
}
export function pinWeight(s){
  const k=s?.strike;
  if(!k?.pin||!k.landed)return 0;
  const t=s.clock-k.at,hit=k.hit,start=Math.max(0,hit-.26),hold=.11,release=.31;
  return sm((t-start)/Math.max(.04,hit-start))*(1-sm((t-hit-hold)/release));
}
export function pullTowardContact(next,s,weight){
  if(!weight||!s.strike?.pin)return next;
  const p=s.strike.pin;return {x:mix(next.x,p.x,weight),y:mix(next.y,p.y,weight),z:mix(next.z,p.z,weight)};
}
export const pinEnd=s=>s?.strike?.pin?s.strike.hit+.42:0;
