// Sample champions on Agora's own board, with Agora's own fight: the three stars side by side, every movement, and a real fight.
// samples.html?of=kingsgate. Nothing in the game links here.
import './agora.mjs';
import {Vector3} from 'three';
import {Board} from '../../Agora/bestiary/js/board.js';
import {createBattle} from '../../Agora/bestiary/js/sim.js';
import {byId} from '../../Agora/bestiary/js/data.js';

const $=id=>document.getElementById(id),q=new URLSearchParams(location.search),who=q.get('of')||'kingsgate',show=$('show');
const board=new Board($('cv'),$('ov'),{base:'../../Agora/bestiary/'});
board.nocturne(q.get('light')!=='day'); // the Saga's courts are night courts, and only there does Agora draw a champion's own strikes and spell
$('name').textContent=byId[who].name;
const eye={yaw:.25,pitch:.30,far:6.4,at:new Vector3(0,.72,1.0)};
function look(){const w=show.clientWidth,h=show.clientHeight;if(!w||!h)return;board.resize(w,h);const C=board.C,far=eye.far*Math.max(1,1.25*h/w);C.fov=34;C.position.set(eye.at.x+Math.sin(eye.yaw)*Math.cos(eye.pitch)*far,eye.at.y+Math.sin(eye.pitch)*far,eye.at.z+Math.cos(eye.yaw)*Math.cos(eye.pitch)*far);C.lookAt(eye.at);C.updateProjectionMatrix();board.home?.copy(C.position);board.look?.copy(eye.at)} // home and look too, or the board puts its own view back after every jolt
let battle=null,last=0;
const settled=async()=>{for(const end=performance.now()+60000;performance.now()<end;){if([...board.figs.values()].every(f=>f.acts)&&Object.values(board.models).every(m=>m.state!=='loading'))return;await new Promise(r=>setTimeout(r,80))}};
async function line(){ // all three stars, facing us
  battle=null;board.sync([1,2,3].map(s=>({key:'s'+s,cid:who,star:s,side:'A',zone:'board',c:s*2-1,r:4})));
  for(const f of board.figs.values()){f.to.set((f.star-2)*1.75,0,1);f.g.position.copy(f.to)}
  Object.assign(eye,{far:6.4});eye.at.set(0,.85,1);look();$('say').textContent='Loading…';await settled();$('say').textContent='One star, two stars, three stars. Drag to look round, scroll to come closer.';
}
function play(name){if(battle)return line().then(()=>play(name));for(const f of board.figs.values()){const a=f.acts?.[name];if(!a)continue;for(const b of Object.values(f.acts))if(b!==a)b.fadeOut(.15);a.reset().fadeIn(.15).play();f.active=name==='walk'?null:a;f.walking=false;if(name!=='walk')a.clampWhenFinished=true}}
async function fight(){
  const foes=['ghoul','humbaba','kusarikku'],B=createBattle([1,2,3].map(s=>({cid:who,star:s,c:s*2-1,r:4,items:[]})),foes.map((cid,i)=>({cid,star:2,c:i*2+1,r:3,items:[]})),+(q.get('seed')||5),{formation:true});
  board.sync(B.units.map(u=>({key:'b'+u.uid,cid:u.cid,star:u.star,side:u.side,zone:'board',unit:u,r:u.r,c:u.c})),B);Object.assign(eye,{far:7.4,yaw:.5,pitch:.42});eye.at.set(0,.5,.2);look();$('say').textContent='Loading…';await settled();$('say').textContent='';battle=B;last=0;
}
board.onTick=dt=>{if(!battle||battle.over)return;last+=dt;while(last>=.05){last-=.05;battle.step(.05)}const ev=battle.events.splice(0);if(ev.length)board.events(ev)};
const nav=[['Three stars',line],['Walk',()=>play('walk')],['Strike 1',()=>play('attack')],['Strike 2',()=>play('attack2')],['Strike 3',()=>play('attack3')],['Strike 4',()=>play('attack4')],['Spell',()=>play('cast')],['Hit',()=>play('hit2')],['Fall',()=>play('death')],['Triumph',()=>play('display')],['Fight',fight]];
for(const [t,f] of nav){const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=f;$('moves').append(b)}
let drag=null;show.onpointerdown=e=>{drag=[e.clientX,e.clientY];show.setPointerCapture(e.pointerId)};show.onpointermove=e=>{if(!drag)return;eye.yaw-=(e.clientX-drag[0])*.007;eye.pitch=Math.min(1.4,Math.max(-.02,eye.pitch+(e.clientY-drag[1])*.005));drag=[e.clientX,e.clientY];look()};show.onpointerup=show.onpointercancel=()=>{drag=null};
show.addEventListener('wheel',e=>{e.preventDefault();eye.far=Math.min(14,Math.max(1.6,eye.far*Math.exp(e.deltaY*.001)));look()},{passive:false});
addEventListener('resize',look);look();
globalThis.SAMPLE={board,line,play,fight,eye,look,who,get battle(){return battle}};
await line();
