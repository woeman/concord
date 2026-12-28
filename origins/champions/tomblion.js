// The Lion of the Tombs: winged lions are cut above a tomb door at Hegra (IGN 39) and gave a temple at Petra its modern name.
// The Nabataeans left no story about them, so none is told here. A SAMPLE, waiting to be judged (28 Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {stand,toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),M=new Vector3(),rose=0xc9805c,pale=0xe2b48e,dust=0xc79a78,gold=0xffc45e,ROCK=[0xe0956c,0xc9805c,0xf0c8a0,0xd6a27e];
const SPINE=['spine_01','spine_02','chest'],TAIL=['tail_2','tail_3','tail_4','tail_5'];
// Four claws drawn side by side through the air, on the plane that faces us
function rake(k,p,size,turn,t,col){const f=(1-t)**1.5,q=ease(t*7);
  for(let i=0;i<4;i++)for(const [w,c,a] of [[.085,col,1.0],[.028,k.pearl,1.5]])k.curve((at,v)=>{const x=(v-.5)*1.15*q*size,y=((i-1.5)*.17+.20*(.25-(v-.5)**2)*4-.1)*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},w*size,c,a*f*(1-.12*Math.abs(i-1.5)),12)}
// Two rows of teeth that meet
function bite(k,p,size,t,col){const shut=ease(t*7),f=1-ease((t-.4)/.6),n=k.lite?5:7;
  for(let j=0;j<n;j++)for(const jaw of [-1,1]){const a=((j+.5)/n*.84+.08)*PI,x=cos(a)*.44*size,y=jaw*sin(a)*.44*size*(1-.55*shut);k.dash(on(k,k.a,p,x*1.1,y+jaw*.06),on(k,k.b,p,x*.86,y*.74),.075*size,j%2?col:k.pearl,1.3*f*shut)}}
const signature={
  col:gold,
  strike:{ // two swipes, a bite and a pounce: the clip does all the moving
    recover:.6,life:.5,lands:{attack:.484,attack2:.484,attack3:.47,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4;
      if(n===2)bite(k,p,size,t,e.crit?gold:pale);else rake(k,p,size*(n===3?1.25:1),[-.75,-2.4,0,-1.45][n],t,e.crit?gold:pale);
      k.gleam(p,.36*size,rose,f*.8);k.sparks(p,t*.5,seed,gold,.6,k.lite?4:7);shed(k,e.p,t*.5,seed,ROCK[n],.045,6,1.3,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Out of the Cliff: he leaps, and where he comes down the cliff comes down with him
    recover:1.0,after:1.4,life:.75,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.82)/.18);
      C.copy(to).setY(.05);
      const n=k.lite?6:10,fall=.34; // boulders already on their way before he lands, each on its own clock
      for(let i=0;i<n;i++){
        const j=seed+i*7.3,b=i/n*TAU+k.rand(j),r=(.30+.62*k.rand(j+1))*size,due=.02+.22*k.rand(j+2),u=clamp((after-due+fall)/fall),m=(.13+.14*k.rand(j+3))*size;if(u<=0)continue;
        const rest=ease(clamp((after-due)*5)),x=to.x+cos(b)*r*(1+.12*rest),z=to.z+sin(b)*r*(1+.12*rest),y=u<1?.05+m*.4+3.1*size*(1-u*u):m*(.45+.5*sin(PI*Math.min(1,(after-due)*4.5))*(after-due<.23));
        toss('chip',H.set(x,y,z),m*gone,j+u*4,j*.7+u*3,j*.3,ROCK[i%4]);
        if(u<1)k.dash(M.set(x,y+.10,z),k.b.set(x,y+.75*size,z),.10*size,dust,.35*u);
      }
      for(let i=0;i<(k.lite?4:7);i++){const j=seed+i*3.1,b=way(p,to)+(i/6-.5)*1.4,q=clamp(pre*1.5-.1*i);C.copy(p).setY(.1);C.x+=cos(b)*.4*size;C.z+=sin(b)*.4*size;if(after<0)k.gleam(C,.16*size,dust,q*(1-pre)*.9)} // dust where he springs from
      if(after<0)return;
      for(let i=0;i<6;i++){ // beds of sandstone thrown up on edge around the place
        const j=seed+i*5.7,b=i/6*TAU+.4,r=(.78+.1*k.rand(j))*size,h=(.26+.34*k.rand(j+1))*size*ease(clamp(after*7-i*.12))*gone;
        if(h>.03)stand('column',to.x+cos(b)*r,.03,to.z+sin(b)*r,(.17+.07*k.rand(j+2))*size,h,b,.34,ROCK[(i+1)%4]);
      }
      C.copy(to).setY(.1);if(after<.65)k.cracks(C,after/.65,seed,1.25*size,gold,k.lite?4:7);k.haze(C,clamp(after/.95),seed,1.15*size,dust,.8*gone,k.lite?5:8);if(after<.8)shed(k,C,after,seed,rose,.08,k.lite?7:13,2.1,4.8,{a:1-ease((after-.5)/.3)});k.floor(C,(.5+1.1*ease(after/.35))*size,gold,(1-clamp(after/.5))*.5,6,after);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;rake(k,p,1.35*size,-1.3,t,gold);k.gleam(p,.6*size,gold,(1-t)**1.4);k.sparks(p,t*.6,seed,gold,.9,k.lite?6:10)}
  },
  hit:{T:.42,give:.3,life:.55, // flakes of sandstone, and a little sand
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.03*s*h.side);bend(o,TAIL,'y',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,ROCK[e.seed*7&3],.05,8,1.4,4.8,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.35*e.size,dust,.5*f,4)}
  },
  death:{ // his forelegs go, he rises once, and he comes down on his side
    T:1.95,gate:1.35,sink:1.5,drop:1.9,lands:1.32,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;
      if(s<.6){const f=1-ease(s/.6);shed(k,p,s,seed,rose,.06,8,1.5,4.8,{a:f})}
      const d=s-1.32;if(d<0)return;const g=1-ease((d-.34)/.25);C.copy(p).setY(.12);k.haze(C,clamp(d/.7),seed,1.3*size,dust,.9*g,k.lite?6:9);shed(k,p,d,seed+9,pale,.085,k.lite?7:13,1.9,4.8,{a:g});if(d<.55)k.cracks(C,d/.55,seed,1.05*size,gold,k.lite?4:6)}
  }
};
function way(p,to){return Math.atan2(to.z-p.z,to.x-p.x)}
export default {
  id:'tomblion',model:'models/tomblion.glb',sound:'sounds/tomblion.mp3',card:'art/tomblion-1.jpg',icon:'art/tomblion-spell.webp',focus:[50,30],stance:{size:[1.0,1.27,1.50],light:.9},
  forms:[['The Lion in the Rock',50,30],['The Lion of the Tombs',50,30],['The Tomb Opens',50,30]],
  data:{name:'Lion of the Tombs',cost:3,realm:'arabia',kinds:['beast','brawler'],role:'diver',range:1,vellum:'',look:['#b8694a','#ffc45e'],
    myth:'Winged lions stand above a tomb door at Hegra and gave a temple at Petra its modern name. The Nabataeans carved them about two thousand years ago. What they meant is not known.',
    ab:{name:'Out of the Cliff',type:'leap',p:270,stun:.8,txt:'Leaps to the rival furthest away and brings rock down: {p} damage and a short stun.'}},
  lore:['Site report','Day 4. The lion over the door is still half in the cliff. Day 9. Less of it is. Day 12. We have asked the mason to stop. He says he finished two thousand years ago and it is not him.'],
  spell:[gold,null,null,.62],signature,
  sounds:{strike0:[.05,.4401],strike1:[.5801,.4567],hit0:[1.1268,.2998],hit1:[1.5166,.3052],cast:[1.9118,1.3403],death:[3.3421,1.4725],lands:.47},
};
