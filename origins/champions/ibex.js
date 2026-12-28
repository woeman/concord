// The Ibex of Almaqah. Ibex heads run in rows along Sabaean temples and stand on incense burners, in today's Yemen; Almaqah was the chief god of Saba.
// The frieze he wears is drawn for Concord after those carvings, with no writing on it. The moon between his horns, and his leap, are Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),M=new Vector3(),moon=0xffe9bd,amber=0xffb45e,stone=0xe9d9bd,dust=0xbba583,smoke=0xcbbba4;
const SPINE=['spine_01','spine_02','chest'];
// The path of one horn: a wide hook, thick in the middle
function hook(k,p,size,turn,t,col,wide=1){const q=ease(t*7),f=(1-t)**1.5;
  for(const [w,c,a] of [[.22,col,.8],[.07,moon,1.4]])k.curve((at,v)=>{const b=(-.7+1.7*v*q)*PI*.62,r=(.60+.12*v)*size*wide,x=cos(b)*r-.40*size,y=sin(b)*r-.08*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},w*size,c,a*f,14)}
// A full moon standing at p, facing us: a ring, heavy below, `r` across
function ring(k,p,r,a,s=0){if(a<=0||r<.02)return;for(const [w,c,g] of [[.26,amber,.55],[.085,moon,1.5]])k.curve((at,v)=>{const b=-PI/2+v*TAU;return on(k,at,p,cos(b)*r,sin(b)*r)},w*r*1.5,c,g*a,28);on(k,C,p,0,-r*.92);k.gleam(C,.62*r,moon,.8*a);k.gleam(p,1.2*r,amber,.22*a)}
const signature={
  col:moon,
  strike:{ // a hook to each side, a butt, and the clash of rams: up on the hind legs and down
    recover:.6,life:.55,lands:{attack:.484,attack2:.484,attack3:.47,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?moon:amber;
      if(n<2)hook(k,p,size,n?PI-.5:.5,t,col);
      else{hook(k,p,size,.9,t,col,.8);hook(k,p,size,PI-.9,t,col,.8);if(n===3){C.copy(e.p).setY(.06);k.cracks(C,t,seed,.9*size,moon,k.lite?4:6);k.haze(C,t,seed,.7*size,dust,.6*f,k.lite?3:6)}}
      for(let i=0;i<(k.lite?5:8);i++){const b=i/8*TAU+k.rand(seed+i)*.6,r=(.16+.5*ease(t*5))*size;k.dash(on(k,k.a,p,cos(b)*r,sin(b)*r),on(k,k.b,p,cos(b)*r*1.45,sin(b)*r*1.45),.07*size,i%2?col:moon,1.1*f)}
      k.gleam(p,.36*size,col,f*.8);k.sparks(p,t*.5,seed,moon,.7,k.lite?4:7);shed(k,e.p,t*.5,seed,stone,.05,6,1.5,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // High Ground: a moon rises over the one he has chosen, he leaves the ground, and both come down together
    recover:1.05,after:1.1,life:.8,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.65)/.4);
      if(after<.12){M.copy(to);M.y=.6+1.7*ease(pre*1.6)*(1-ease((pre-.80)/.20)*.72);ring(k,M,.52*size*ease(pre*1.7),ease(pre*2.2)*(1-clamp(after/.12)),s)}
      C.copy(p).setY(.06);if(pre<1){k.haze(C,pre,seed,.9*size,dust,.55*(1-pre),k.lite?3:6);if(pre>.35&&pre<.95)k.sparks(C,(pre-.35)*.8,seed,amber,.8,k.lite?4:7)}
      if(after<0||gone<=0)return;
      const f=(1-clamp(after/.6))**1.2,n=k.lite?6:9;
      for(let i=0;i<n;i++){const j=seed+i*5.3,b=i/n*TAU+.3*k.rand(j),r=(.62+.36*(i%2))*size,m=(.17+.15*k.rand(j+2))*(i%2?.8:1)*size,u=ease(after*7-(i%3)*.14)*gone;if(u>.03){C.set(to.x+cos(b)*r,(u*1.25-.85)*m,to.z+sin(b)*r);toss('chip',C,m,k.rand(j)*TAU,k.rand(j+4)*TAU,.6*k.rand(j+5),i%3?0xc9ad84:0xe6d3b0)}} // the high ground itself: crags thrown up round the one he landed on
      C.copy(to).setY(.08);k.cracks(C.clone(),clamp(after/.75),seed,1.35*size,moon,k.lite?5:8);k.floor(C,(.4+.9*ease(after/.35))*size,moon,.45*f,7,s);k.haze(C,clamp(after/.8),seed+3,1.3*size,dust,.8*f,k.lite?5:9);shed(k,C,after,seed+7,stone,.08,k.lite?7:12,2.1,4.8,{a:gone});
      M.copy(to);M.y=.6;ring(k,M,(.45+1.0*ease(after/.4))*size,(1-clamp(after/.4))**1.6*.8);k.gleam(M,.8*size,moon,f*.7);k.lamp?.(M,moon,f*1.1);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;hook(k,p,1.25*size,.7,t,moon);hook(k,p,1.25*size,PI-.7,t,amber);k.gleam(p,.6*size,moon,(1-t)**1.4);k.sparks(p,t*.6,seed,moon,.9,k.lite?6:10)}
  },
  hit:{T:.42,give:.45,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.028*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,stone,.04,6,1.3,4.8,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.32*e.size,smoke,.45*f,4)}
  },
  death:{ // he tries once to rise, and goes over with his horns to the ground
    T:2.0,gate:1.4,sink:1.5,drop:1.9,lands:1.42,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<1.3){M.copy(p);M.y=1.25*size;ring(k,M,.30*size,.6*(1-ease(s/1.1)))}
      const d=s-1.42;if(d<0)return;const g=1-ease((d-.30)/.25);C.copy(p).setY(.12);k.haze(C,clamp(d/.6),seed,1.3*size,dust,.85*g,k.lite?6:9);shed(k,p,d,seed+9,stone,.07,k.lite?6:12,1.9,4.8,{a:g});if(d<.5)k.cracks(C,d/.5,seed,1.1*size,moon,k.lite?4:6)}
  }
};
export default {
  id:'ibex',model:'models/ibex.glb',sound:'sounds/ibex.mp3',card:'art/ibex-1.jpg',icon:'art/ibex-spell.webp',focus:[50,35],stance:{size:[1.0,1.14,1.34],light:1},
  forms:[['The Mountain Ibex',50,35],['The Carved Collar',50,35],['Alabaster and Moon',50,35]],
  data:{name:'The Ibex of Almaqah',cost:4,realm:'sheba',kinds:['beast'],role:'juggernaut',range:1,hpMul:1,atkMul:.98,vellum:'',look:['#e9d9bd','#ffb45e'],
    myth:'Ibex heads stand in rows on the temples of Saba, in today’s Yemen, and on burners for incense. Almaqah was the chief god there, and the ibex was his animal.',
    ab:{name:'High Ground',type:'charge',p:350,stun:1.5,txt:'Leaps onto its target: {p} damage, and knocks it down for 1.5 seconds.'}},
  lore:['A mason at Marib','They asked for a row of forty, all the same. I carved thirty nine from memory. The last one I did from life, because it had come down to watch.'],
  spell:[moon,null,null,.72],signature,
  sounds:{strike0:[0.05,0.4116],strike1:[0.5516,0.4122],hit0:[1.0537,0.2531],hit1:[1.3968,0.2539],cast:[1.7407,1.6838],death:[3.5146,2.0989],lands:0.72},
};
