import '../origins/newcomers.mjs';
import '../origins/fair.mjs';
import {Board} from '../../Agora/bestiary/js/board.js';
import {createBattle} from '../../Agora/bestiary/js/sim.js';
import {byId} from '../../Agora/bestiary/js/data.js';
import * as THREE from 'three';
const q=new URLSearchParams(location.search), species=['mushussu','peri','phoenix','eagle','bee'].includes(q.get('species'))?q.get('species'):'peri', after=q.get('after')==='1',opponent=q.get('opponent')==='whitediv'?'whitediv':'kusarikku',star=species==='eagle'?([1,2,3].includes(+q.get('rank'))?+q.get('rank'):2):1;
const stage=document.querySelector('#stage'),status=document.querySelector('#status'),start=document.querySelector('#start');
document.querySelector('#label').textContent=(after?'Candidate':'Baseline')+' · '+byId[species].name+' · rank '+star+' vs '+byId[opponent].name;
const A=[{cid:species,star,c:3,r:5}],B=[{cid:opponent,star:1,c:3,r:2}];
const seed=87, battle=createBattle(A,B,seed,{formation:true});
const list = () => battle.units.map(u=>({key:'b'+u.uid,cid:u.cid,star:u.star,side:u.side,zone:'board',c:u.c,r:u.r,unit:u}));
const board=new Board(document.querySelector('#gl3'),document.querySelector('#overlay'),{base:new URL('../../Agora/bestiary/',location.href).href,deferArena:true});
board.setArena('combat');board.nocturne(true);board.setArenaPhase('combat');board.drift=0;board.noFinishers=true;
const resize=()=>{const box=stage.getBoundingClientRect();board.resize(box.width,box.height);board.home.multiplyScalar(.76);board.C.position.copy(board.home);board.look.set(0,.45,0);board.C.lookAt(board.look);};resize();window.addEventListener('resize',resize);
const point=f=>f.body.getWorldPosition(new THREE.Vector3());
board.sync(list(),battle);
const proof=window.__duel={species,after,seed,star,opponent,contacts:[],gates:[],ready:false,done:false,trace:[],samples:[],models:{}};
board.duelTrace=sample=>{proof.contacts.push(sample)};
const waitModel=()=>{proof.models=Object.fromEntries([species,opponent].map(id=>[id,board.hasModel(id)]));
  if(Object.values(proof.models).every(x=>x==='ok')){proof.ready=true;start.disabled=false;status.textContent='Real models loaded · start the duel';}
  else if(Object.values(proof.models).includes('none')){status.textContent='Model load failed; this is not visual proof.';}
  else setTimeout(waitModel,200);};
waitModel();
let running=false;
if(q.get('fixed')==='1'){
 const originalFrame=board.frame.bind(board),originalPaint=board.paintFrame.bind(board);
 const captureJaw=()=>{const actor=[...board.figs.values()].find(f=>f.cid===opponent),g=actor?.gateStrike;if(!g?.target||g.big)return;const n={attack:['gateJaw0'],attack2:['gateJaw1'],attack3:['gateJaw0','gateJaw1'],attack4:['gateJaw1']}[g.action.getClip().name]||[];const nodes=n.map(x=>actor.gateTips?.[x]).filter(Boolean);if(!nodes.length)return;const tip=new THREE.Vector3();for(const node of nodes)tip.add(node.getWorldPosition(new THREE.Vector3()));tip.multiplyScalar(1/nodes.length);const root=point(g.target),aim=root.clone().add(new THREE.Vector3(0,.42*(g.target.size||1),0));proof.gates.push({t:battle.t,phase:g.action.time-g.at,clip:g.action.getClip().name,tip:{x:tip.x,y:tip.y,z:tip.z},target:{x:aim.x,y:aim.y,z:aim.z},gap:tip.distanceTo(aim)})};
 window.__step=(n,paint=false)=>{
 for(let i=0;i<n&&!battle.over;i++){
  battle.step(.05);const events=battle.events.splice(0);proof.trace.push({t:+battle.t.toFixed(3),events:JSON.parse(JSON.stringify(events)),units:battle.units.map(u=>({cid:u.cid,c:u.c,r:u.r,hp:u.hp,mana:u.mana,alive:u.alive}))});
  if(battle.units.some(u=>!board.figs.has('b'+u.uid)))board.sync(list(),battle);board.events(events);
  originalFrame();captureJaw();originalFrame();captureJaw();originalFrame();captureJaw();
  proof.samples.push({t:+battle.t.toFixed(3),figs:[...board.figs.values()].filter(f=>f.unit).map(f=>{const p=point(f),g=f.g.position;return{cid:f.cid,x:p.x,y:p.y,z:p.z,homeX:g.x,homeZ:g.z,air:!!f.air,drop:f.air?.drop||0,knock:f.knock||0,lunge:f.lunge||0,lungeT:f.lungeT||0,dead:f.dead}})});
 }
 if(paint)originalPaint();status.textContent=battle.units.map(u=>byId[u.cid].name+': '+Math.round(u.hp)+'/'+u.maxhp).join(' · ')+' · '+battle.t.toFixed(2)+'s';
 if(battle.over){proof.done=true;proof.winner=battle.winner}
 return {t:battle.t,done:proof.done,strike:proof.trace.find(s=>s.events.some(e=>e.t==='atk'&&e.a===2&&!e.ranged))?.t};
 };
 start.onclick=()=>{if(running||!proof.ready)return;running=true;start.disabled=true;
 board.frame=()=>{};board.paintFrame=()=>{};board.clock.getDelta=()=>{board.clock.elapsedTime+=.05/3;return .05/3;};
 proof.clips=Object.fromEntries([...board.figs.values()].filter(f=>f.unit).map(f=>[f.cid,Object.keys(f.acts||{})]));};
}else start.onclick=()=>{if(running||!proof.ready)return;running=true;start.disabled=true;
  let last=performance.now(),acc=0,next=0;
  const frame=now=>{
    const dt=Math.min(.10,(now-last)/1000);last=now;acc+=dt;
    while(acc>=.05&&!battle.over){
      battle.step(.05);acc-=.05;
      const events=battle.events.splice(0);proof.trace.push({t:+battle.t.toFixed(3),events:JSON.parse(JSON.stringify(events)),
        units:battle.units.map(u=>({cid:u.cid,c:u.c,r:u.r,hp:u.hp,mana:u.mana,alive:u.alive}))});
      if(battle.units.some(u=>!board.figs.has('b'+u.uid)))board.sync(list(),battle);
      board.events(events);
    }
    if(now>=next){next=now+33;
      proof.samples.push({t:+battle.t.toFixed(3),figs:[...board.figs.values()].filter(f=>f.unit).map(f=>{
        const p=point(f),g=f.g.position;return{cid:f.cid,x:p.x,y:p.y,z:p.z,homeX:g.x,homeZ:g.z,air:!!f.air,drop:f.air?.drop||0,knock:f.knock||0,lunge:f.lunge||0,lungeT:f.lungeT||0,dead:f.dead};})});}
    const health=battle.units.map(u=>byId[u.cid].name+': '+Math.round(u.hp)+'/'+u.maxhp).join(' · ');
    status.textContent=health+' · '+battle.t.toFixed(1)+'s';
    if(battle.over){proof.done=true;proof.winner=battle.winner;status.textContent+=' · '+battle.winner+' wins';return;}
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
};
