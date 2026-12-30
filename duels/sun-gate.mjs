// Native gate jaw timing is authoritative. Only the display-space target
// supplied to its native contact solver changes in an approved duel.
import * as native from '../../Agora/bestiary/js/sun-gate.js?concord-duel-native';
import {Vector3,MathUtils} from 'three';
import {matched,pose} from './motion.mjs';
export * from '../../Agora/bestiary/js/sun-gate.js?concord-duel-native';
const mean=(nodes)=>{const p=new Vector3();for(const n of nodes)p.add(n.getWorldPosition(new Vector3()));return p.divideScalar(nodes.length||1)};
const clamp=MathUtils.clamp, smooth=x=>MathUtils.smoothstep(x,0,1);
const tips={attack:['gateJaw0'],attack2:['gateJaw1'],attack3:['gateJaw0','gateJaw1'],attack4:['gateJaw1']};
export function gateFrame(f){
 const g=f.gateStrike, target=g?.target, s=target?.concordDuel;
 if(!g||!target||!matched(target)||s?.melee!==f||g.big||f.dead||target.dead){return native.gateFrame(f);}
 // A proxy for the presentation solver only; actual model parent and target
 // unit are never moved. Native sampling of the target's skinned vertices,
 // swing timing, render gate and damage events remain authoritative.
 const p=pose(target), point=new Vector3(p.x,p.y,p.z), world=target.g;
 const proxy={...target,g:{position:point,updateMatrixWorld:(...args)=>world.updateMatrixWorld(...args)}};
 let out;g.target=proxy;
 try {out=native.gateFrame(f);} finally {g.target=target;}
 const t=g.action.time-g.at,w=smooth((t+.204)/.204)*(1-smooth((t-.055)/.38));
 const names=tips[g.action.getClip().name]||[],nodes=names.map(n=>f.gateTips?.[n]).filter(Boolean);
 if(nodes.length && w>.001){
  f.g.updateMatrixWorld(true);target.g.updateMatrixWorld(true);
  const tip=mean(nodes), aim=new Vector3(p.x,p.y+.42*(target.size||1),p.z);
  // Small, weighted residual correction only after native jaw motion. This
  // follows the actual body, not a logical tile. Keep grounded feet grounded
  // (no root lift): vertical correction is limited to restrained torso pitch.
  const d=aim.clone().sub(tip),flat=Math.hypot(d.x,d.z),limit=.78*w,k=flat>0?Math.min(limit,flat)/flat*w:0;
  const yaw=f.g.rotation.y,c=Math.cos(yaw),sn=Math.sin(yaw);
  f.body.position.x+=(d.x*c-d.z*sn)*k;f.body.position.z+=(d.x*sn+d.z*c)*k;
  f.body.rotation.x+=clamp(-d.y*.33,-.16,.16)*w;
  f.g.updateMatrixWorld(true);
  const corrected=mean(nodes);
  s.gateContact={kind:'native-jaw',time:g.action.time,contactAt:g.at,phase:t,tip:{x:corrected.x,y:corrected.y,z:corrected.z},targetPoint:{x:aim.x,y:aim.y,z:aim.z},gap:corrected.distanceTo(aim)};
 }else if(s)s.gateContact=null;
 return out;
}
