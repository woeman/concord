// Native Kusarikku "Last Door" contact adapter. Preserve the authored
// backstep/hoof plants, charge speed, impact phase (.595), cast and effects.
// Only the presentation target root and a bounded visual contact residual
// are updated in the explicit two-figure trial. No sim state is touched.
import * as native from '../../Agora/bestiary/js/last-door.js?concord-duel-native';
import {Vector3} from 'three';
import {matched,pose,place,approach} from './motion.mjs';
import {sampledBullFront} from './contact-geometry.mjs';
export * from '../../Agora/bestiary/js/last-door.js?concord-duel-native';
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=t=>{t=clamp(t,0,1);return t*t*(3-2*t)},wrap=t=>Math.atan2(Math.sin(t),Math.cos(t));
export function bullFrame(f){
 const strike=f.bullStrike,target=strike?.target,s=target?.concordDuel,action=strike?.action,clip=action?.getClip()?.name;
 if(!target||!matched(target)||!s||s.melee!==f||!s.profile.rangedAnchor||clip==='cast'||f.dead||target.dead){return native.bullFrame(f);}
 // Native solver sees the actual display root rather than the logical cell.
 // No real model parent or unit is moved; restore the target immediately.
 const p=pose(target),proxy={...target,g:{position:new Vector3(p.x,p.y,p.z)}};
 let out;strike.target=proxy;try{out=native.bullFrame(f)}finally{strike.target=target;}
 if(!f.bullStrike)return out;
 const phase=action.time/action.getClip().duration,weight=sm((phase-.20)/.395)*(1-sm((phase-.65)/.30));
 const l=s.bullLock??={actor:{x:0,y:0,z:0},yaw:0,last:s.clock,action},dt=clamp(s.clock-l.last||1/60,0,.05);
 if(l.action!==action){l.actor={x:0,y:0,z:0};l.yaw=0;l.action=action;}
 l.last=s.clock;
 // Turn the authored forward charge gently toward the actual airborne
 // opponent, without replacing the hoof plant animation or its clip timing.
 const root=pose(f),want=clamp(wrap(Math.atan2(p.x-root.x,p.z-root.z)-f.g.rotation.y-f.body.rotation.y),-.46,.46)*weight;
 l.yaw+=clamp(want-l.yaw,-dt*4.4,dt*4.4);f.body.rotation.y+=l.yaw;
 f.g.updateMatrixWorld(true);
 // Track the leading real head/hand surface, not an empty cell. A short
 // horizontal root follow-up, never vertical levitation of the attacker.
 const hit=weight>.002?sampledBullFront(f,target,72):null;
 if(hit){
  const d={x:hit.targetPoint.x-hit.actorPoint.x,y:hit.targetPoint.y-hit.actorPoint.y,z:hit.targetPoint.z-hit.actorPoint.z},flat=Math.hypot(d.x,d.z),k=flat?Math.min(.86,flat)/flat*weight:0;
  l.actor=approach(l.actor,{x:d.x*k,y:0,z:d.z*k},dt*6.0);
  f.body.rotation.x+=clamp(-d.y*.40,-.20,.14)*weight;
 }else l.actor=approach(l.actor,{x:0,y:0,z:0},dt*6.0);
 place(f,{x:root.x+l.actor.x,y:root.y,z:root.z+l.actor.z});
 if(Math.abs(phase-.595)<.025){const measured=sampledBullFront(f,target,96);s.bullContact=measured?{phase,contactAt:.595,clip,...measured}:null}else s.bullContact=null;
 return out;
}
