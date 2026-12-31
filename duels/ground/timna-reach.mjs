// Presentation-only grounded contact repair for the measured rank-one White
// Div and rank-one Timna club/offhand contact. Real sampled surface points drive
// a small upper-arm/forearm correction after the native mixer; feet and
// logical roots never lift, no event or animation timing changes.
import {Quaternion,Vector3} from 'three';
import {sampledPair} from './contact-geometry.mjs';
import {pose,place,approach} from './motion.mjs';
const restorations=new WeakMap(),offsets=new WeakMap(),I=new Quaternion(), EPS=.0001;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),sm=x=>{x=clamp(x,0,1);return x*x*(3-2*x)};
const v=p=>new Vector3(p.x,p.y,p.z);
export function restoreUpperContact(board){
  const restore=restorations.get(board);
  if(restore){for(const [bone,q] of restore)bone.quaternion.copy(q);restorations.delete(board);}
}
function aim(bone,sample,maxAngle,weight){
  if(!bone?.parent||!sample)return;
  const joint=bone.getWorldPosition(new Vector3()),a=v(sample.actorPoint).sub(joint),b=v(sample.targetPoint).sub(joint);
  if(a.lengthSq()<EPS||b.lengthSq()<EPS)return;
  const world=new Quaternion().setFromUnitVectors(a.normalize(),b.normalize());
  const angle=2*Math.acos(clamp(Math.abs(world.w),0,1));
  if(angle<EPS)return;
  const turn=I.clone().slerp(world,clamp(maxAngle/angle,0,1)*weight);
  const parent=bone.parent.getWorldQuaternion(new Quaternion());
  bone.quaternion.premultiply(parent.clone().invert().multiply(turn).multiply(parent));
}
// Follow only in the ground plane; limit the new displacement to the
// current old-native pose step + a small bounded velocity increment. Carry
// through the whole easing tail, including after the strike ends.
function plantedFollow(board,actor,target,want){
  const base=pose(actor),dt=clamp(board.lastDt||1/60,0,.05);
  let o=offsets.get(board);
  if(!o||o.actor!==actor||o.target!==target)o={actor,target,offset:{x:0,y:0,z:0},base,visual:base};
  const targetOffset=approach(o.offset,want,dt*2.6);
  const desired={x:base.x+targetOffset.x,y:base.y,z:base.z+targetOffset.z};
  const nativeStep=Math.hypot(base.x-o.base.x,base.z-o.base.z);
  const limited=approach({x:o.visual.x,y:base.y,z:o.visual.z},desired,Math.max(nativeStep,dt*5.4)+dt*.85);
  const d={x:limited.x-base.x,y:0,z:limited.z-base.z},dist=Math.hypot(d.x,d.z),scale=dist>.38?.38/dist:1;
  o.offset={x:d.x*scale,y:0,z:d.z*scale};o.base=base;
  o.visual={x:base.x+o.offset.x,y:base.y,z:base.z+o.offset.z};offsets.set(board,o);
  place(actor,o.visual);return Math.hypot(o.offset.x,o.offset.z);
}
export function timnaReach(board,actor,target,role,phase,at){
  if(target.cid!=='timnasnake'||(target.star||target.unit?.star||1)!==1||actor.cid!=='whitediv'||(actor.star||actor.unit?.star||1)!==1)return null;
  const window=Number.isFinite(phase)&&Number.isFinite(at)?sm((phase-at+.20)/.20)*(1-sm((phase-at-.018)/.15)):0;
  const zero={x:0,y:0,z:0};
  if(window<.004){plantedFollow(board,actor,target,zero);return null;}
  const before=sampledPair(actor,target,role,72);
  if(!before||!Number.isFinite(before.gap)){plantedFollow(board,actor,target,zero);return null;}
  const y=before.targetPoint.y-before.actorPoint.y;
  const severity=sm((Math.abs(y)-.07)/.25)*sm((before.gap-.09)/.24)*window;
  if(severity<.004){const follow=plantedFollow(board,actor,target,zero),hit=sampledPair(actor,target,role,72)||before;return {before:before.gap,after:hit.gap,bent:false,follow};}
  const side=role==='left'?'L':'R',bones=[actor.body.getObjectByName('arm_'+side+'_01'),actor.body.getObjectByName('arm_'+side+'_02')].filter(Boolean);
  if(bones.length!==2){plantedFollow(board,actor,target,zero);return null;}
  const original=bones.map(b=>[b,b.quaternion.clone()]);
  restorations.set(board,original);
  let hit=before;
  for(let k=0;k<bones.length;k++){
    aim(bones[k],hit,k===0?.54:.45,severity);
    hit=sampledPair(actor,target,role,72)||hit;
  }
  if(hit.gap>before.gap){for(const [bone,q] of original)bone.quaternion.copy(q);restorations.delete(board);hit=before;}
  const d=v(hit.targetPoint).sub(v(hit.actorPoint)),planar=Math.hypot(d.x,d.z),k=planar>EPS?Math.min(.34,planar*.92)*severity/planar:0;
  const follow=plantedFollow(board,actor,target,{x:d.x*k,y:0,z:d.z*k});
  hit=sampledPair(actor,target,role,72)||hit;
  return {before:before.gap,after:hit.gap,bent:true,severity,vertical:y,role,follow};
}
