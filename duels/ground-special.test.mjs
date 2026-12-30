import assert from 'node:assert/strict';
import {groundSpecialProfile,specialPose,cueSpecial,anatomyGap} from './ground-special.mjs';
import {approach} from './motion.mjs';
const f=(cid,x,z)=>({cid,size:1,side:'A',unit:Object.freeze({stun:0,hp:100,range:1}),g:{position:{x,y:0,z},rotation:{y:0}},body:{position:{x:0,y:0,z:0}},lunge:.42,lungeT:.42,lungeK:.2});
const pose=f=>({...f.g.position});
for(const cid of ['ziz','fountaincat','ibex']){
  const a=f(cid,0,0),b=f('kusarikku',0,1.5),profile=groundSpecialProfile(a),s={roamer:a,melee:b,profile,position:pose(a),heading:0,clock:0};
  const data=JSON.stringify(a),before=JSON.stringify(b);
  cueSpecial(s,a,b,{});
  let last=s.position,peak=0,lift=0,reach=9;
  for(let i=0;i<90;i++){
    s.clock+=1/60;specialPose(s,1/60,{approach,pose});
    peak=Math.max(peak,Math.hypot(s.position.x-last.x,s.position.y-last.y,s.position.z-last.z));
    lift=Math.max(lift,s.position.y);reach=Math.min(reach,Math.hypot(s.position.x-b.g.position.x,s.position.z-b.g.position.z));last=s.position;
    assert.ok(Math.abs(s.position.x)<.16,'no orbit');
  }
  assert.equal(JSON.stringify(a),data);assert.equal(JSON.stringify(b),before);
  assert.ok(peak<=profile.speed/60+.0001, 'bounded step');
  if(cid==='ziz'){assert.equal(lift,0);assert.equal(reach,1.5);}
  else if(cid==='fountaincat'){assert.ok(lift>.04);assert.ok(reach<1.25);}
  else{assert.equal(lift,0);assert.ok(reach<1.2);}
  assert.ok(Math.abs(s.position.z)<.12,'recover');
  console.log(cid,{peak,lift,reach});
}

// Anatomy proxy is bounded and uses actual projected leg locations when supplied.
const giant=f('ziz',0,0),striker=f('whitediv',0,1);
giant.g.position.clone=()=>({x:0,y:0,z:0});
giant.body.getObjectByName=n=>n==='leg_L_1'?{getWorldPosition(v){v.x=.1;v.y=.2;v.z=.55;return v;}}:null;
const state={roamer:giant,melee:striker,profile:groundSpecialProfile(giant)};
assert.ok(anatomyGap(state,{x:0,y:0,z:1},{x:0,y:0,z:0})>=.93-1e-6);
assert.ok(anatomyGap(state,{x:0,y:0,z:-1},{x:0,y:0,z:0})>=.82);
console.log('anatomy estimate bounded, bone-projected');
