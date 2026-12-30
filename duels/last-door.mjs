// Native Kusarikku Last Door — two-figure authored charge adaptation.
// Preserve native clip speed, foot plants, .595 contact clock, cast, events.
import * as native from '../../Agora/bestiary/js/last-door.js?concord-duel-native';
import {Vector3} from 'three';
import {matched,pose} from './motion.mjs';
export * from '../../Agora/bestiary/js/last-door.js?concord-duel-native';
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),smooth=t=>{t=clamp(t,0,1);return t*t*(3-2*t)},wrap=t=>Math.atan2(Math.sin(t),Math.cos(t));
export function bullFrame(f){
 const strike=f.bullStrike,target=strike?.target,s=target?.concordDuel,action=strike?.action,clip=action?.getClip()?.name;
 if(!target||!matched(target)||!s||s.melee!==f||!s.profile.rangedAnchor||clip==='cast'||f.dead||target.dead){return native.bullFrame(f);}
 const p=pose(target),proxy={...target,g:{position:new Vector3(p.x,p.y,p.z)}};let out;strike.target=proxy;try{out=native.bullFrame(f)}finally{strike.target=target;}
 if(!f.bullStrike)return out;
 const phase=action.time/action.getClip().duration,weight=smooth((phase-.17)/.425)*(1-smooth((phase-.65)/.30));
 // Use stable pre-charge stance, not an overshooting animated root, as
 // the yaw reference so the authored hoof plants remain coherent.
 const root=f.g.position,want=clamp(wrap(Math.atan2(p.x-root.x,p.z-root.z)-f.g.rotation.y-f.body.rotation.y),-.46,.46)*weight;
 const l=s.bullYaw??={yaw:0,last:s.clock};const dt=clamp(s.clock-l.last||1/60,0,.05);l.last=s.clock;l.yaw+=clamp(want-l.yaw,-dt*4.4,dt*4.4);f.body.rotation.y+=l.yaw;
 return out;
}
