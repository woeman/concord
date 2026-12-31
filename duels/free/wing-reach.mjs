// Presentation-only winged contact refinement for the measured rank-one White
// Div and rank-one Huma or Peri club/offhand contact. Real sampled surface points drive
// a small upper-arm/forearm correction after the native mixer; feet and
// logical roots never lift, no event or animation timing changes.
import {Quaternion,Vector3} from 'three';
import {sampledPair} from './contact-geometry.mjs';
const restorations=new WeakMap(),I=new Quaternion(), EPS=.0001;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),sm=x=>{x=clamp(x,0,1);return x*x*(3-2*x)};
const v=p=>new Vector3(p.x,p.y,p.z);
// Each ordinary pair below has real native baseline and V6 sampled contact
// evidence. Do not apply a White Div correction to unmeasured rank/socket
// combinations or any other attacker.
const measuredOrdinary=new Set(['huma:1:1','peri:1:1','phoenix:3:3','bee:2:1','bee:3:2','eagle:2:2','scorpionbird:3:3','ashmedai:2:2','seahorse:2:2','seahorse:3:3']);
export function restoreWingReach(board){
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
export function wingReach(board,actor,target,role,phase,at){
  const aRank=actor.star||actor.unit?.star||1,tRank=target.star||target.unit?.star||1;
  const ordinary=measuredOrdinary.has(`${target.cid}:${tRank}:${aRank}`);
  // Measured Roc rank one versus White Div rank two during the genuine
  // authored dive. The bird's native pose is never modified here.
  const authored=target.cid==='roc'&&tRank===1&&aRank===2&&target.air?.strike?.special===true;
  if(actor.cid!=='whitediv'||(!ordinary&&!authored))return null;
  const window=sm((phase-at+.20)/.20)*(1-sm((phase-at-.018)/.15));
  if(window<.004)return null;
  const before=sampledPair(actor,target,role,72);
  if(!before||!Number.isFinite(before.gap))return null;
  const y=before.targetPoint.y-before.actorPoint.y;
  const severity=sm((before.gap-.095)/.30)*window;
  if(severity<.004)return {before:before.gap,after:before.gap,bent:false};
  const side=role==='left'?'L':'R',bones=[actor.body.getObjectByName('arm_'+side+'_01'),actor.body.getObjectByName('arm_'+side+'_02')].filter(Boolean);
  if(bones.length!==2)return null;
  const original=bones.map(b=>[b,b.quaternion.clone()]);
  restorations.set(board,original);
  let hit=before;
  for(let k=0;k<bones.length;k++){
    aim(bones[k],hit,k===0?.48:.43,severity);
    hit=sampledPair(actor,target,role,72)||hit;
  }
  // No extra root offset: preserve the measured smooth winged approach.
  // Only the rank-one White Div contact arm and forearm are adjusted.
  // This avoids introducing a new foot displacement to improve one glance.
  if(hit.gap>before.gap){for(const [bone,q] of original)bone.quaternion.copy(q);restorations.delete(board);return {before:before.gap,after:before.gap,bent:false};}
  return {before:before.gap,after:hit.gap,bent:true,severity,vertical:y,role};
}
