// The Watcher at the King's Gate: the armed figure carved on the inner side of a city gate at Hattusa in the 14th or 13th century BC.
// Nobody knows his name. He is taken for a god, and he faces the city, not the road. A SAMPLE, waiting to be judged (28 Dec 2026).
import {Vector3} from 'three';
import {bump,swell} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {stand} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),bronze=0xffc27a,storm=0x9fd2ff,lime=0xcfc6b2,dust=0xb8ac96;
const SPINE=['spine_01','spine_02','spine_03'];
// The bright path of an axe through the air: a crescent on the plane that faces us
function cut(k,p,size,turn,arc,t,col){const f=(1-t)**1.5,q=ease(t*7);for(const [w,c,a] of [[.17,col,1.1],[.055,k.pearl,1.5]])k.curve((at,v)=>{const b=turn+(v-.5)*arc*q,r=.52*size;return on(k,at,p,cos(b)*r,sin(b)*r*.8)},w*size,c,a*f,16)}
const signature={
  col:bronze,
  strike:{ // his whole weight goes through the axe, so the body needs nothing more than the clip
    recover:.62,life:.5,lands:{attack:.484,attack2:.484,attack3:.40,attack4:.52},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.4,way=[-.9,.1,2.2,1.0][(e.blow||0)%4];
      cut(k,p,size,way,2.5,t,e.crit?storm:bronze);k.gleam(p,.40*size,bronze,f*.8);k.sparks(p,t*.5,seed,bronze,.8,k.lite?6:11);shed(k,e.p,t*.5,seed,lime,.045,5,1.3,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Hold the Gate: one low sweep, and where it passes, the stones of a gate stand up
    recover:1.0,after:1.35,life:.75,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.80)/.2),way=Math.atan2(to.z-p.z,to.x-p.x);
      if(after<0){for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*3.3,b=way+(i/8-.5)*2.5,r=(1.05-.15*k.rand(j))*size;C.set(p.x+cos(b)*r,.08,p.z+sin(b)*r);k.gleam(C,.10*size,storm,ease(pre*1.6-i*.05)*.8)}return}
      const up=ease(after/.16)*gone;
      for(let i=0;i<7;i++){ // a low threshold of dressed blocks across his front, tallest at the two ends where the gate stood
        const j=seed+i*5.1,b=way+(i/6-.5)*2.5,r=1.04*size,end=i===0||i===6,h=(end?1.05:.24+.12*k.rand(j))*size,rise=ease(clamp(after*6-Math.abs(i-3)*.18))*gone,x=p.x+cos(b)*r,z=p.z+sin(b)*r;
        stand('column',x,.05-(1-rise)*.12,z,(end?.17:.15)*size,h*rise,-b+PI/6,end?.05:.02,end?lime:0xb9b09c);C.set(x,.10,z);k.gleam(C,.24*size,storm,gone*.4);
        if(end){H.set(x,h*rise+.04,z);k.gleam(H,.20*size,storm,gone*.75)}
      }
      k.curve((at,v)=>{const b=way+(v-.5)*2.7,r=(1.0+.25*ease(after*4))*size;return at.set(p.x+cos(b)*r,.42*size,p.z+sin(b)*r)},.20*size*(1-clamp(after*2.2)),storm,1.5*(1-clamp(after*2.2)),18);
      C.copy(p).addScaledVector(H.set(cos(way),0,sin(way)),1.0*size).setY(.1);if(after<.6)k.cracks(C,after/.6,seed,1.1*size,storm,k.lite?4:6);k.haze(C,clamp(after/.9),seed,1.0*size,dust,.6*gone,k.lite?4:7);if(after<.8)shed(k,C,after,seed,lime,.07,k.lite?6:10,1.9,4.8,{a:1-ease((after-.5)/.3)});
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;cut(k,p,1.15*size,.1,3.0,t,storm);k.gleam(p,.55*size,storm,(1-t)**1.4);k.sparks(p,t*.6,seed,storm,.9,k.lite?7:12)}
  },
  hit:{T:.42,give:.3,life:.55, // chips of the old stone come off him
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,lime,.05,7,1.4,4.8,{a:f});k.sparks(e.p,t*.45,e.seed,bronze,.6,7)}
  },
  death:{ // to one knee on his axe, and then he comes down like a statue pushed from its base
    T:1.95,gate:1.35,sink:1.5,drop:1.9,lands:1.36,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;
      if(s<.6){const f=1-ease(s/.6);shed(k,p,s,seed,lime,.06,8,1.5,4.8,{a:f})}
      const d=s-1.36;if(d<0)return;const g=1-ease((d-.34)/.25);C.copy(p).setY(.12);k.haze(C,clamp(d/.7),seed,1.25*size,dust,.8*g,k.lite?6:9);shed(k,p,d,seed+9,lime,.085,k.lite?7:13,2.0,4.8,{a:g});if(d<.55)k.cracks(C,d/.55,seed,1.0*size,storm,k.lite?4:6);k.floor(p,(.4+.9*ease(d/.4))*size,storm,(1-clamp(d/.55))*.45,6,d)}
  }
};
export default {
  id:'watcher',model:'models/watcher.glb',sound:'sounds/watcher.mp3',card:'art/watcher-1.jpg',icon:'art/watcher-spell.webp',focus:[50,20],stance:{size:[1.22,1.14,1.32],light:1.5},
  // each star is a figure of its own (forms.js)
  forms:[['The Watcher',50,20],['The Watcher Armed',50,20],['The Gate Itself',50,24]],
  data:{name:'The Watcher',cost:3,realm:'headwaters',kinds:['guardian','brawler'],role:'bulwark',range:1,vellum:'',look:['#a4702e','#9fd2ff'],
    myth:'An armed figure carved on a gate of Hattusa, the Hittite capital, in the 14th or 13th century BC. He faces into the city. His name was not written, and nobody has been sure of it since.',
    ab:{name:'Hold the Gate',type:'cleave',p:260,txt:'Sweeps his axe low: the target and those beside it take {p}.'}},
  lore:['Lost property','Found: one god, armed, barefoot, facing the wrong way. No name inside the collar. Claims to be on duty. He has been told twice that the city closed three thousand years ago and says that is all the more reason.'],
  spell:[storm,null,null,.62],signature,
  sounds:{strike0:[.05,.4817],strike1:[.6217,.4349],hit0:[1.1465,.2764],hit1:[1.513,.2352],cast:[1.8382,1.789],death:[3.7172,1.9943],lands:.62},
};
