import assert from 'node:assert/strict';
import {prepare,pose,roamerPose,resetMelee,meleePose,cue,contactSample} from './motion.mjs';
import {profileFor} from './profiles.mjs';
const v=(x,y,z)=>({x,y,z,set(x,y,z){this.x=x;this.y=y;this.z=z;return this;},copy(a){return this.set(a.x,a.y,a.z)}});
const fig=(cid,side,x,z,range,star)=>({cid,side,star,size:1,g:{visible:true,position:v(x,0,z),rotation:{y:.37}},body:{position:v(0,.1,0),rotation:{y:0,z:0}},unit:Object.freeze({alive:true,hidden:false,range,stun:0,c:x,r:z,hp:600}),lunge:0,lungeT:0});
for(const [id,star] of [['peri',1],['mushussu',1],['phoenix',1],['eagle',2],['bee',1]]){
 const r=fig(id,'A',3,3,3,star), m=fig('kusarikku','B',0,0,1,1), battle=Object.freeze({over:false});const b={battle,figs:new Map([['r',r],['m',m]])};
 let prev=pose(r),peak=0,contact=999,yMin=Infinity;
 const frozen=JSON.stringify([r.unit,m.unit,battle]);
 for(let i=0;i<240;i++){
  prepare(b,()=>true);r.body.position.set(0,.1,0);r.body.rotation.z=0;m.body.position.set(0,.1,0);
  if(i>60)m.g.position.x=2.5,m.g.position.z=2.5;
  if(i===100){m.lunge=m.lungeT=1;m.lungeK=.5;cue(b,m,r)}
  if(i>100)m.lunge=Math.max(0,m.lunge-1/60);
  roamerPose(b,r,1/60);resetMelee(b,m);meleePose(b,m,1/60);
  const q=pose(r),k=contactSample(b);peak=Math.max(peak,Math.hypot(q.x-prev.x,q.y-prev.y,q.z-prev.z));prev=q;
  if(i>70&&i<101)yMin=Math.min(yMin,q.y);
  if(k.contactAt!==null&&Math.abs(k.phase-k.contactAt)<.025)contact=Math.min(contact,k.planarGap);
 }
 assert.equal(frozen,JSON.stringify([r.unit,m.unit,battle]));assert.ok(Number.isFinite(peak)&&peak<.16);assert.ok(contact<1.7);
 console.log(id,star,'peak',peak.toFixed(4),'planar contact gap',contact.toFixed(4),'min hover',yMin.toFixed(4));
}
assert.equal(profileFor({cid:'eagle',star:1}),null);assert.equal(profileFor({cid:'eagle',star:3}),null);
console.log('Profile fixture PASSED; all state/HP unchanged. Rank 1 broken wing and rank 3 standing eagle untouched.');
