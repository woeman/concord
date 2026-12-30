// Pure fixture checks. This isn't browser or rendered evidence.
import assert from 'node:assert/strict';
import {prepare,state,matched,pose,place,approach,pulse,advance,cue,roamerPose,meleePose,resetMelee,release} from './motion.mjs';
const v=(x,y,z)=>({x,y,z,set(x,y,z){this.x=x;this.y=y;this.z=z;return this;},copy(a){return this.set(a.x,a.y,a.z);}});
const fig=(cid,side,x,z,range=1,y=.1)=>({cid,side,size:1,g:{visible:true,position:v(x,0,z),rotation:{y:.37}},body:{position:v(0,y,0),rotation:{y:0}},
  unit:Object.freeze({alive:true,hidden:false,range,stun:0,c:x,r:z,hp:600}),lunge:0,lungeT:0});
const asDist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y,a.z-b.z);
let maxStep=0,maxContact=0;
for(const species of ['peri','mushussu','damrat','tyredog','timnasnake']){
  const r=fig(species,'A',1,1,1,species==='peri'?1.9:.1),m=fig('kusarikku','B',0,0);
  const battle=Object.freeze({over:false}),board={battle,figs:new Map([['r',r],['m',m]])};
  const initial=pose(r),logical=JSON.stringify([r.unit,m.unit,battle]);
  let s=prepare(board,()=>true);assert.equal(s.roamer,r);assert.equal(s.melee,m);assert.equal(matched(r),true);
  assert.equal(matched(m),false);assert.equal(asDist(s.position,initial),0);
  let last=pose(r),contact=[];
  for(let i=0;i<180;i++){
    s=prepare(board,()=>true);advance(s,1/60);
    // Native render writes local body positions every frame. Simulate the
    // old logical parent path including an orbiter's quick return.
    r.g.position.z=species==='mushussu'?(i%40<20?3:0):1;
    r.body.position.set(0,.1,0);m.body.position.set(0,.1,0);
    if(i===60){m.lunge=m.lungeT=1;m.lungeK=.5;cue(board,m,r);}
    if(i>=62&&i<=100)m.lunge=Math.max(0,m.lunge-1/60);
    roamerPose(board,r,1/60);resetMelee(board,m);meleePose(board,m,1/60);
    const p=pose(r);maxStep=Math.max(maxStep,asDist(last,p));assert.ok(asDist(last,p)<.11);
    if(i===84){contact.push(asDist(p,pose(m)));maxContact=Math.max(maxContact,...contact);}
    assert.ok([p.x,p.y,p.z].every(Number.isFinite));last=p;
  }
  assert.equal(JSON.stringify([r.unit,m.unit,battle]),logical);
  // End, reset and reduced-motion/multi-unit cases do not leave flags.
  board.battle=null;prepare(board,()=>true);assert.equal(state(board),undefined);assert.equal(r.concordDuel,undefined);
  board.battle=battle;board.still=true;assert.equal(prepare(board,()=>true),undefined);
  board.still=false;board.figs.set('ally',fig('anzu','A',1,1));assert.equal(prepare(board,()=>true),undefined);
  board.figs.delete('ally');m.unit=Object.freeze({...m.unit,range:3});assert.equal(prepare(board,()=>true),undefined);
}
const a={x:1,y:2,z:3},b={x:2,y:2,z:3};assert.deepEqual(approach(a,b,.25),{x:1.25,y:2,z:3});
assert.equal(pulse(.4,.4,1),1);assert.equal(pulse(0,.4,1),0);assert.equal(pulse(1,.4,1),0);
assert.ok(maxContact<1.6,'melee is not visibly reaching target');
console.log('Close pursuit fixture PASS: bounded max frame step',maxStep.toFixed(3),'contact gap',maxContact.toFixed(3),'unchanged frozen simulation objects');
