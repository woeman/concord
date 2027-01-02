// Rank-aware visual-only flight for the Ziz. The pool, shell or sea/ships
// are separate root branches of each skinned model: never fly that scenery.
// The formation's ground policy stays unchanged; this is a low local soaring
// circuit over its own position. Native casts, attack timing and targeting
// are untouched. Applied after native animation mixer by winged-flight.mjs.
import {Vector3,Quaternion} from 'three';
const states=new WeakMap(), offsets=new WeakMap(), TAU=Math.PI*2;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
const z=new Vector3(0,0,1),x=new Vector3(1,0,0),q=new Quaternion();
// Rank-one idle is a tightly folded wader. The fully spread pose below is sampled
// from its own authored salute (not invented bind transforms).
const spreadOne=[[-0.0549394,-0.0665599,-0.0383686,0.9955297],[0.0149749,-0.0540944,0.0940074,0.993988],[0.0182118,-0.005161,0.1325975,-0.9909892],[0.0476231,0.0572524,0.0418484,0.9963448],[-0.0149749,-0.0540944,0.0940074,-0.993988],[-0.0182118,-0.005161,0.1325975,0.9909892]].map(a=>new Quaternion(...a));
const rankProfile=[null,{height:.65,radius:.33,period:8.4,beat:1.4},{height:.78,radius:.40,period:9.3,beat:1.2},{height:.52,radius:.24,period:11.4,beat:.94}];
function get(f){
  let s=states.get(f);
  const hips=f.body?.getObjectByName('hips');
  if(s&&s.body===f.body&&s.hips===hips)return s;
  const wing=['L','R'].flatMap(side=>[1,2,3].map(i=>({side:side==='L'?1:-1,i,node:f.body?.getObjectByName('wing_'+side+'_'+i)})));
  const legs=['L','R'].flatMap(side=>[1,2,3,4].map(i=>({i,node:f.body?.getObjectByName('leg_'+side+'_'+i)})));
  if(!hips||wing.some(w=>!w.node?.isBone))return null;
  s={body:f.body,hips,wing,legs,age:0,weight:0,gesture:0,offset:new Vector3(),before:new Vector3(),posed:false,phase:((Number(f.unit?.uid)||1)*.61803399%1)*TAU};
  s.rest=[hips,...wing.map(v=>v.node),...legs.map(v=>v.node)].filter(Boolean).map(node=>({node,q:node.quaternion.clone(),p:node.position.clone()}));
  states.set(f,s);return s;
}
function add(node,axis,angle){if(node)node.quaternion.multiply(q.setFromAxisAngle(axis,angle));}
// The mixer may optimize unchanged tracks and skip writing a bone entirely.
// Restore additive edits before the next native mixer tick, not afterward.
export function restoreZiz(f){
  const s=states.get(f);if(!s?.posed)return;
  for(const v of s.rest){v.node.quaternion.copy(v.q);v.node.position.copy(v.p);}
  s.posed=false;
}
export function soarZiz(board,f,dt){
  if(f?.cid!=='ziz')return;
  const s=get(f);if(!s)return;
  offsets.delete(f);
  if(board.still||!board.battle||!f.unit||f.dead||!f.unit.alive||f.unit.hidden||!f.g.visible||!f.mixer||f.air){s.age=0;s.weight=0;return;}
  for(const v of s.rest){v.q.copy(v.node.quaternion);v.p.copy(v.node.position);}
  s.posed=true;
  dt=clamp(dt,0,.10);
  const star=clamp(f.star||f.unit.star||1,1,3),p=rankProfile[star];
  const clip=f.active?.getClip?.().name||'idle';
  // Let the exact authored strike/cast silhouette read. No sudden touchdown:
  // keep height constant and let the local circuit gently tighten.
  const authored=/^(attack|cast|hit|death)/.test(clip);
  const pin=board.battle.over||f.unit.stun>0||f.pushed>0||f.pulled>0;
  const wTarget=pin?0:1;
  s.weight+= (wTarget-s.weight)*(1-Math.exp(-dt*(pin?2.7:1.5)));
  s.gesture+=((authored?0:1)-s.gesture)*(1-Math.exp(-dt*3.8));
  s.age+=dt;
  const w=smooth(s.weight),t=s.age,orb=t*TAU/p.period+s.phase;
  const weight=.76+.24*s.gesture;
  // Model-local rig axes, not world axes; hip offset is scaled by renderer.
  // Repeated long coasts with two slow strokes rather than hummingbird flutter.
  
  const effort=.52+.36*Math.sin(t*.72+s.phase);
  const rise=w*(p.height+.047*effort*Math.sin(t*TAU/p.beat-.8));
  const dx=w*p.radius*Math.sin(orb)*weight,dz=w*p.radius*.55*Math.cos(orb)*weight;
  s.hips.updateWorldMatrix(true,false);
  const before=s.hips.getWorldPosition(s.before);
  s.hips.position.x+=dx;s.hips.position.y+=rise;s.hips.position.z+=dz;
  // Lean slightly into the circuit. Each feathered chain has mirrored
  // staggered shoulders, wrist and primaries, following the authored blend.
  add(s.hips,z,w*.105*Math.sin(orb));
  add(s.hips,x,w*((star===3?.045:.16)*s.gesture+.055*Math.cos(orb)));
  for(const [j,part] of s.wing.entries()){
    if(star===1)part.node.quaternion.slerp(spreadOne[j],w*s.gesture*.90);
    const delay=(part.i-1)*.48;
    const stroke=Math.sin(t*TAU/p.beat+s.phase-delay);
    const amplitude=[0,.41,.24,.12][part.i];
    add(part.node,z,part.side*w*s.gesture*(amplitude*effort*stroke+.08/part.i));
    add(part.node,x,w*s.gesture*.06*Math.cos(t*TAU/p.beat-delay));
  }
  // Wader legs trail behind the lift. Do not force an anatomically dubious
  // tight fold over an authored strike or the taller rank-three silhouette.
  for(const part of s.legs)add(part.node,x,w*s.gesture*([0,.43,-.12,.14,.08][part.i])*(star===3?.20:1));
  s.hips.updateWorldMatrix(true,false);
  s.hips.getWorldPosition(s.offset).sub(before);
  offsets.set(f,s.offset);
}
export function followZiz(f,out){const d=offsets.get(f);if(d&&f?.cid==='ziz'&&!f.dead&&f.unit?.alive)out.add(d);return out;}
