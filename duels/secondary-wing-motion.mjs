// Presentation-only rank-specific wing motion for four overlooked bodies.
// Never touch unit, formation MOVES, attack scheduler or parent/pedestal.
// Preserve native special/strike clip silhouette and earlier matched duels.
import {Vector3,Quaternion} from 'three';
const state=new WeakMap(),offsets=new WeakMap(),TAU=2*Math.PI;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=x=>{x=clamp(x);return x*x*(3-2*x)};
const z=new Vector3(0,0,1),x=new Vector3(1,0,0),y=new Vector3(0,1,0),q=new Quaternion();
const ids=new Set(['bee','phoenix']);
export const secondaryWinged=f=>ids.has(f?.cid);
const phoenixOpen={"1":[[-0.0727585,-0.1786265,-0.0564852,0.9795959],[0.0006106,-0.0320816,-0.0243475,0.9991885],[-0.005941,0.0588838,0.0024185,-0.9982442],[0.0501558,0.1760142,0.0488748,0.9818934],[-0.0006106,-0.0320816,-0.0243475,-0.9991885],[0.005941,0.0588838,0.0024185,0.9982442]],"2":[[-0.0330541,-0.0748838,0.0120894,0.9965709],[0.0028873,-0.0855028,-0.047635,0.9951944],[0.0111137,-0.1434013,-0.0226754,0.9893424],[0.0347034,0.0686708,-0.0084876,0.9969995],[0.0028873,0.0855028,0.047635,0.9951944],[0.0111137,0.1434013,0.0226754,0.9893424]]};
for(const r of [1,2])phoenixOpen[r]=phoenixOpen[r].map(v=>new Quaternion(...v)); // exact authored casts
function local(n,axis,angle){if(n)n.quaternion.multiply(q.setFromAxisAngle(axis,angle));}
function build(f){
 const rank=f.star||f.unit?.star||1,body=f.body,id=f.cid;
 if((id==='tomblion'||id==='wanderrocks')&&rank<2)return null;
 const hip=body?.getObjectByName(id==='wanderrocks'?'bird':'hips');
 if(!hip?.isBone)return null;
 let ss=state.get(f);if(ss?.hip===hip)return ss;
 const names=id==='bee'?['L','R'].flatMap(side=>['f','b'].flatMap(pair=>[1,2].map(i=>({side:side==='L'?1:-1,pair,i,name:'wing_'+side+pair+'_'+i})))):id==='wanderrocks'?['L','R'].map(side=>({side:side==='L'?1:-1,i:1,name:'bwing_'+side})):['L','R'].flatMap(side=>[1,2,3].map(i=>({side:side==='L'?1:-1,i,name:'wing_'+side+'_'+i})));
 const wings=names.map(v=>({...v,node:body.getObjectByName(v.name)}));
 if(wings.some(v=>!v.node?.isBone))return null;
 const legs=id==='phoenix'?['L','R'].flatMap(side=>[1,2,3,4].map(i=>({i,node:body.getObjectByName('leg_'+side+'_'+i)}))).filter(v=>v.node?.isBone):[];
 ss={hip,wings,legs,rank,id,age:0,weight:0,gesture:0,last:f.mixer?.time??0,phase:((Number(f.unit?.uid)||1)*.61803399%1)*TAU,posed:false,before:new Vector3(),offset:new Vector3()};
 ss.rest=[hip,...wings.map(v=>v.node),...legs.map(v=>v.node)].map(node=>({node,q:node.quaternion.clone(),p:node.position.clone()}));
 state.set(f,ss);return ss;
}
export function restoreSecondary(f){
 const s=state.get(f);if(!s?.posed)return;
 for(const a of s.rest){a.node.position.copy(a.p);a.node.quaternion.copy(a.q)}s.posed=false;
}
export function animateSecondary(board,f,allowed=true){
 if(!secondaryWinged(f))return;
 offsets.delete(f);
 if(!allowed||board.still||!board.battle||!f.unit?.alive||f.dead||f.unit.hidden||!f.g.visible||!f.mixer||f.air||board.finishers?.on){state.delete(f);return;}
 const s=build(f);if(!s)return;
 // Respect actual animation clock, including hitstop, pause, finishers and playback rate.
 const now=f.mixer.time,dt=clamp(now-s.last,0,.2);s.last=now;s.age+=dt;
 if(s.posed)return; // resizing may paint twice without stepping the native mixer
 const r=s.rank,id=s.id,t=s.age;
 const action=f.active,clip=action?.getClip?.().name||'idle',authored=/^(attack|cast|hit|death|salute|display|taunt)/.test(clip)||f.lunge>0;
 const pinned=board.battle.over||f.unit.stun>0||f.pushed>0||f.pulled>0||f.leap||f.sortie;
 s.weight+=(Number(!pinned)-s.weight)*(1-Math.exp(-dt*(pinned?5.6:2.9)));
 s.gesture+=(Number(!authored)-s.gesture)*(1-Math.exp(-dt*7));
 const a=ease(s.weight),g=s.gesture;
 for(const v of s.rest){v.q.copy(v.node.quaternion);v.p.copy(v.node.position)}s.posed=true;
 s.hip.updateWorldMatrix(true,false);const before=s.hip.getWorldPosition(s.before);
 if(id==='bee'){
   // Four wings, front and rear lagged; quick elastic insect stroke, not a bird flap.
   // Rank-three's existing airborne-looking rest is already high: keep it there.
   const w=a*g,support=a*(.80+.20*g),beat=t*TAU*(r===3?4.1:4.9)+s.phase,hover=[0,.38,.32,.12][r];
   const path=t*TAU/(r===3?3.8:2.3)+s.phase;
   // Support the insect in flight through authored ranged strikes/casts;
   // avoid making rapid native attack clips cancel its entire lift.
   s.hip.position.y+=support*(hover+.035*Math.sin(path*2));
   s.hip.position.x+=w*.095*Math.sin(path);s.hip.position.z+=w*.06*Math.cos(path);
   local(s.hip,z,w*.045*Math.sin(path));
   for(const v of s.wings){const lag=(v.pair==='f'?0:.53)+(v.i-1)*.38,amp=(v.i===1?.57:.22)*(r===3?.69:1);local(v.node,z,v.side*w*amp*Math.sin(beat-lag));local(v.node,y,v.side*w*.08*Math.cos(beat-lag));}
 }else if(id==='phoenix'){
   // Keep egg/nest (root siblings) exactly in place; only the bird rises.
   // Rank one opens from its own broad cast pose; rank two only partly blends
   // its authored wings, rank three already has fire-lit wings spread.
   // Long-winged bird retains support while firing; actual cast remains native.
   const w=a*(.76+.24*g),wingSupport=a*(/^attack/.test(clip)?(.36+.64*g):g),beat=t*TAU/[0,1.13,1.28,1.59][r]+s.phase,path=t*TAU/[0,5.3,6.1,7.4][r]+s.phase;
   const height=[0,.62,.47,.72][r];
   s.hip.position.y+=w*(height+.045*Math.sin(beat-.6));
   s.hip.position.x+=w*[0,.20,.12,.32][r]*Math.sin(path);
   s.hip.position.z+=w*[0,.10,.07,.18][r]*Math.cos(path);
   local(s.hip,z,w*.067*Math.sin(path));local(s.hip,x,w*.10*g);
   for(const [i,v] of s.wings.entries()){
     if(r<=2)v.node.quaternion.slerp(phoenixOpen[r][i],wingSupport*(r===1?.86:.48));
     local(v.node,z,v.side*wingSupport*[0,.35,.22,.13][v.i]*Math.sin(beat-(v.i-1)*.44));
   }
   for(const v of s.legs)local(v.node,x,a*g*[0,.34,-.12,.1,.08][v.i]);
 }else if(id==='tomblion'){
   // Winged lion remains a weighty, grounded brawler, not a floating lion.
   // Wing-powered movement accents only during its real walk; cast already
   // includes a full leap and remains unmodified. Rank three carries a tomb
   // on the chest branch, so never add root/hips displacement.
   const moving=clip==='walk'&&f.pace>0;
   const dur=action?.getClip?.().duration||1,phase=((action?.time||0)/dur)%1;
   const stroke=moving?Math.sin(phase*TAU*2):.22*Math.sin(t*TAU/4.8+s.phase);
   const w=a*g*(moving?1:.45);
   if(r===2&&moving)s.hip.position.y+=w*.10*Math.max(0,Math.sin(phase*TAU*2));
   for(const v of s.wings)local(v.node,z,v.side*w*[0,.32,.18,.10][v.i]*stroke);
 }else{
   // An eagle is only a tiny branch of the Ambrosial Rocks. Flutter/perch
   // hop occasionally; roots, olive, sea and entire guardian stay fixed.
   const phase=((t+s.phase*.6)%5.6)/5.6,burst=ease((phase-.34)/.08)*(1-ease((phase-.63)/.10));
   const w=a*g*burst,beat=t*TAU*3.0;
   s.hip.position.y+=w*[0,0,.12,.15][r];
   local(s.hip,z,w*.05*Math.sin(beat*.36));
   for(const v of s.wings)local(v.node,z,v.side*w*.30*Math.sin(beat));
 }
 s.hip.updateWorldMatrix(true,false);s.hip.getWorldPosition(s.offset).sub(before);
 // Nested branch eagle isn't the actual champion's projectile anchor.
 if(id!=='wanderrocks')offsets.set(f,s.offset);
}
export function followSecondary(f,out){const p=offsets.get(f);if(p&&!f.dead&&f.unit?.alive)out.add(p);return out;}
