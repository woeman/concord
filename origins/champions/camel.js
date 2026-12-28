// The Caravan Camel of Palmyra. The city grew rich on caravans that crossed the desert to the Euphrates, and its sculptors carved the camels, loads and all, about 100 to 250 AD.
// Orion and the Great Bear are on the saddle cloth because travellers in the desert steered by the stars; the cloth itself is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {stand} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),D=new Vector3(),amber=0xffb45c,pale=0xffe8c0,sand=0xd8a868,dust=0xa88a62,water=0x58b8d8,foam=0xd8f4fa,hair=0xb88454,stone=0xb09a78;
const SPINE=['spine_01','spine_02','chest'];
// A little whirl of sand that stands up out of the ground at p, `h` tall
function whirl(k,p,s,seed,r,h,a){if(a<=0)return;const up=ease(s*4);
  for(let i=0;i<3;i++){const v=(i+.35)/3,b=seed+i*2.1-s*9;C.set(p.x+cos(b)*.18*r,.08+h*v*up,p.z+sin(b)*.18*r);k.haze(C,clamp(s*1.1+i*.05),seed+i*5,(.45+.75*v)*r,i%2?dust:sand,.75*a,k.lite?2:4)}
  for(let i=0;i<(k.lite?9:18);i++){const j=seed+i*3.3,v=(k.rand(j)+s*1.7)%1,b=k.rand(j+1)*TAU-s*12-v*4,q=(.25+.85*v)*r;C.set(p.x+cos(b)*q,.08+h*v*up,p.z+sin(b)*q);k.gleam(C,.06*(1+.5*k.rand(j+2)),i%3?amber:pale,1.3*sin(v*PI)*a)}}
const signature={
  col:amber,
  strike:{ // a forefoot stamped down, a bellow, or both feet together: far off, the sand gets up under whoever it is looking at
    recover:.6,life:.72,lands:{attack:.572,attack2:.572,attack3:.594,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.3,big=n===3?1.3:1,col=e.crit?pale:amber;
      whirl(k,e.p,t*.72,seed,.46*size*big,1.05*size*big,1-ease((t-.5)/.5));
      if(n===2)for(let i=0;i<3;i++){const u=clamp(t*2.1-i*.18);if(u>0&&u<1)k.curve((at,v)=>{const b=(v-.5)*2.1+PI/2;return on(k,at,p,cos(b)*(.2+.55*u)*size,sin(b)*(.2+.55*u)*size-.25*size)},.06*size,pale,1.1*sin(u*PI),14)}   // the bellow itself
      k.gleam(p,.32*size*big,col,f*.8);k.sparks(p,t*.55,seed,col,.7,k.lite?4:8);shed(k,e.p,t*.55,seed,stone,.035,5,1.3,4.6,{a:1-ease((t-.65)/.35)});C.copy(e.p).setY(.09);k.floor(C,.6*size*big,amber,.35*f,6,t);
    }
  },
  cast:{ // Next Well: it smells water, and stamps; a well opens in the sand before it, and the cool runs out to every ally
    recover:1.05,after:1.35,life:.8,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.95)/.38),face=e.to&&(e.to.x-p.x||e.to.z-p.z)?Math.atan2(e.to.z-p.z,e.to.x-p.x):PI/2;
      D.set(p.x+cos(face)*.62*size,.08,p.z+sin(face)*.62*size);
      if(after<0){const a=ease(pre*1.6);for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*4.1,u=(k.rand(j)+s*.9)%1,b=k.rand(j+1)*TAU+s*1.5,r=(1.5-1.3*u)*size;C.set(D.x+cos(b)*r,.10+.06*sin(j+s*6),D.z+sin(b)*r);k.gleam(C,.075*size,i%3?water:foam,1.1*sin(u*PI)*a)}k.floor(C.copy(D),.45*size*a,water,.35*a,7,s);return} // drops under the sand run together where the well will be
      const up=ease(after*5)*gone,n=k.lite?7:11;
      for(let i=0;i<n;i++){const b=i/n*TAU+seed,r=.40*size,h=(.30+.10*k.rand(seed+i))*size*up;if(h>.03)stand('column',D.x+cos(b)*r,.0,D.z+sin(b)*r,.095*size,h,b+k.rand(seed+i)*.5,.10*(k.rand(seed+i+3)-.5),stone)}      // the ring of worn stones round its mouth
      C.copy(D).setY(.14);k.floor(C,.40*size*up,water,.34*gone,9,s);k.floor(C,.24*size*up,foam,.14*gone,6,-s*1.4);
      for(let i=0;i<(k.lite?8:14);i++){const j=seed+i*2.9,u=(k.rand(j)+after*1.5)%1,b=k.rand(j+1)*TAU,q=(.05+.42*u)*size,y=.14+(2.5*u-2.5*u*u)*1.25*size;C.set(D.x+cos(b)*q,y,D.z+sin(b)*q);k.gleam(C,.085*size*(1-.4*u),i%3?water:foam,1.25*gone*(1-u*u))}      // it leaps up, and falls back
      const rings=k.lite?2:3;for(let i=0;i<rings;i++){const u=clamp(after*1.05-i*.17);if(u<=0||u>=1)continue;const r=(.5+3.1*ease(u))*size;k.curve((at,v)=>{const b=v*TAU;return at.set(D.x+cos(b)*r,.09+.03*sin(b*9+s*7),D.z+sin(b)*r)},.17*size*(1-.5*u),i%2?amber:water,.9*sin(u*PI)*gone,k.lite?26:40)}
      k.gleam(C.copy(D).setY(.5),.8*size,water,.6*(1-clamp(after/.5)));k.lamp?.(C,water,(1-clamp(after/.8))*.8);
      for(let i=1;i<5;i++){if(!e.actor?.joints?.map?.has(`lamp_${i}`))break;joint(e,`lamp_${i}`,C,.5).y-=.24*size;k.gleam(C,.30*size,amber,.9*gone)}      // at three stars its lamps flare
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;k.gleam(p,.6*size,foam,(1-t)**1.4*.8);k.sparks(p,t*.6,seed,water,.8,k.lite?5:8)}
  },
  hit:{T:.42,give:.22,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.022*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,hair,.05,6,1.1,1.8,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.35*e.size,dust,.6*f,4)}
  },
  death:{ // it kneels as if to be unloaded, and lays its neck along the sand
    T:2.2,gate:1.6,sink:1.7,drop:2.1,lands:1.28,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.2),{p,size,seed}=e;for(const [at,w] of [[.60,.6],[1.28,1.1],[1.82,.5]]){const d=s-at;if(d<0||d>.62)continue;const g=1-ease((d-.30)/.30);C.copy(p).setY(.10);k.haze(C.clone(),clamp(d/.65),seed+at,w*size,dust,.8*g,k.lite?4:8);if(w>1)shed(k,p,d,seed+9,stone,.045,k.lite?4:8,1.4,4.8,{a:g})}}
  }
};
export default {
  id:'camel',model:'models/camel.glb',sound:'sounds/camel.mp3',card:'art/camel-1.jpg',icon:'art/camel-spell.webp',focus:[50,35],stance:{size:[.88,1.02,1.30],light:1},
  forms:[['One Water Skin',50,38],['Bells and Bales',50,38],['The Silk Canopy',50,40]],
  data:{name:'The Caravan Camel',cost:1,realm:'palmyra',kinds:['beast'],role:'mystic',range:3,vellum:'',look:['#a8703c','#ffc878'],
    myth:'Palmyra grew rich on caravans that crossed the desert to the Euphrates. Its sculptors carved the camels in stone, loads and all.',
    ab:{name:'Next Well',type:'haste',p:.4,dur:5,txt:'Finds water: allies attack 40% faster for 5 seconds.'}},
  lore:['A driver, to his son','Count your days by the wells. When the bells go faster, she has smelled the next one.'],
  spell:[water,null,null,.95],signature,
  sounds:{strike0:[0.05,0.6964],strike1:[0.8364,0.6064],hit0:[1.5328,0.2621],hit1:[1.8849,0.264],cast:[2.2389,2.0991],death:[4.4281,2.1],lands:0.95},
};
