import '../origins/newcomers.mjs';
import {Board} from '../../Agora/bestiary/js/board.js';
import {createBattle} from '../../Agora/bestiary/js/sim.js';
import {byId} from '../../Agora/bestiary/js/data.js';
import * as THREE from 'three';
const q=new URLSearchParams(location.search), species=['ziz','fountaincat','ibex'].includes(q.get('species'))?q.get('species'):'fountaincat', after=q.get('after')==='1';
const opponent=q.get('opponent')==='kusarikku'?'kusarikku':'whitediv';
const stage=document.querySelector('#stage'),status=document.querySelector('#status'),start=document.querySelector('#start');
document.querySelector('#label').textContent=(after?'Candidate':'Baseline')+' · '+byId[species].name+' vs '+byId[opponent].name;
const A=[{cid:species,star:Math.min(3,Math.max(1,+q.get('star')||1)),c:3,r:5}],B=[{cid:opponent,star:1,c:3,r:2}];
const seed=87, battle=createBattle(A,B,seed,{formation:true});
const list = () => battle.units.map(u=>({key:'b'+u.uid,cid:u.cid,star:u.star,side:u.side,zone:'board',c:u.c,r:u.r,unit:u}));
const board=new Board(document.querySelector('#gl3'),document.querySelector('#overlay'),{base:new URL('../../Agora/bestiary/',location.href).href,deferArena:true});
board.setArena('combat');board.nocturne(true);board.setArenaPhase('combat');board.drift=0;board.noFinishers=true;
const resize=()=>{const box=stage.getBoundingClientRect();board.resize(box.width,box.height);board.home.multiplyScalar(.76);board.C.position.copy(board.home);board.look.set(0,.45,0);board.C.lookAt(board.look);};resize();window.addEventListener('resize',resize);
const point=f=>f.body.getWorldPosition(new THREE.Vector3());
board.sync(list(),battle);
const proof=window.__duel={species,after,seed,ready:false,done:false,trace:[],samples:[],models:{},frameIntervals:[]};
const waitModel=()=>{proof.models=Object.fromEntries([species,opponent].map(id=>[id,board.hasModel(id)]));
  if(Object.values(proof.models).every(x=>x==='ok')){proof.ready=true;start.disabled=false;status.textContent='Real models loaded · start the duel';}
  else if(Object.values(proof.models).includes('none')){status.textContent='Model load failed; this is not visual proof.';}
  else setTimeout(waitModel,200);};
waitModel();
// Local test clock; actual Board/sim/model pipeline, fixed-step capture.
let running=false;
const originalFrame=board.frame.bind(board), originalPaint=board.paintFrame.bind(board);
// Test-only visual RNG: make shuffled attack clips comparable. Simulation RNG
// is independently seeded and never overridden. Production rendering is untouched.
const seededVisual=(key,fn)=>{let x=(key^0x9e3779b9)>>>0;const saved=Math.random;Math.random=()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)/4294967296};try{return fn()}finally{Math.random=saved}};
const stepOne=()=>{
  battle.step(.05);
  const events=battle.events.splice(0);proof.trace.push({t:+battle.t.toFixed(3),events:JSON.parse(JSON.stringify(events)),units:battle.units.map(u=>({cid:u.cid,c:u.c,r:u.r,hp:u.hp,mana:u.mana,alive:u.alive}))});
  if(battle.units.some(u=>!board.figs.has('b'+u.uid)))board.sync(list(),battle);
  const tick=Math.round(battle.t/.05);seededVisual(tick*31+seed,()=>board.events(events));for(let i=0;i<3;i++)seededVisual(tick*97+seed+i,originalFrame);
  proof.samples.push({t:+battle.t.toFixed(3),figs:[...board.figs.values()].filter(f=>f.unit).map(f=>{
    const p=point(f),g=f.g.position;return{cid:f.cid,x:p.x,y:p.y,z:p.z,homeX:g.x,homeZ:g.z,dead:f.dead,pattern:f.concordDuel?.profile?.pattern??null,contact:f.concordDuel?.specialStrike?.hit??null,contactGap:f.concordDuel?.contactGap??null,clip:f.lastTake||f.active?.getClip?.()?.name||null};})});
  if(battle.over){proof.done=true;proof.winner=battle.winner}
};
window.__step=(n,paint=false)=>{
  for(let i=0;i<n&&!battle.over;i++)stepOne();
  if(paint)originalPaint();
  status.textContent=battle.units.map(u=>byId[u.cid].name+': '+Math.round(u.hp)+'/'+u.maxhp).join(' · ')+' · '+battle.t.toFixed(2)+'s';
  return {t:battle.t,done:proof.done,strike:proof.trace.find(s=>s.events.some(e=>e.t==='atk'&&(q.get('focus')!=='outgoing'||e.a===1)))?.t};
};
window.__fps=()=>{const times=[];for(let i=0;i<5;i++){const st=performance.now();originalPaint();board.R?.getContext?.()?.finish?.();times.push(performance.now()-st);}return times;};
start.onclick=()=>{
 if(running||!proof.ready)return;running=true;start.disabled=true;for(const f of board.figs.values()){f.takes=[];f.lastTake=null}board.frame=()=>{};board.paintFrame=()=>{};
 board.clock.getDelta=()=>{board.clock.elapsedTime+=.05/3;return .05/3;};
};

