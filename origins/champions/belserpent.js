// The Serpent of Bel's Temple. On a carved beam of the great temple at Palmyra (AD 32) the gods fight a monster with snakes for legs. No writing names it; it is often read as Tiamat,
// and that is only a reading, so it is not called so here. The temple was blown up in 2015. The armour, the trident and the beam on his back are Concord's.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),amber=0xffb45a,pale=0xffe6b8,olive=0x8c9a4a,dust=0xc89a62,lime=0xb9a888,rock=0x8f8068,blood=0xff5a3c;
const STONE=[lime,rock,0xd2c4a4,rock];
// A snake that comes up out of the floor and winds round whoever stands there. up: how much of it has risen; tight: how close it holds
function coil(k,p,size,seed,up,tight,f,turns=2.6){
  const r0=(.62-.24*tight)*size,h=1.25*size*up,s=seed%7;if(up<.03||f<.02)return;
  for(const [w,c,a,o] of [[.26,olive,.75,0],[.15,amber,.8,.01],[.05,pale,1.2,.03]])k.curve((at,v)=>{const u=v*up,b=s+u*turns*TAU,r=r0*(1.12-.28*u)*(1-.35*(v>.92?(v-.92)/.08:0));return at.set(p.x+cos(b)*r,.10+h*v+o,p.z+sin(b)*r)},w*size*(.55+.45*up),c,a*f,k.lite?20:36);
  const b=s+up*turns*TAU,r=r0*.55;H.set(p.x+cos(b)*r,.14+h,p.z+sin(b)*r);k.gleam(H,.24*size,amber,.9*f);
}
function grit(k,p,size,s,seed,n,f){for(let i=0;i<n;i++){const j=seed+i*4.3,b=k.rand(j)*TAU,r=(.25+(.6+.7*k.rand(j+1))*s*1.6)*size,y=.10+(1.4+1.2*k.rand(j+2))*s-4.6*s*s;if(y<.02||f<.05)continue;C.set(p.x+cos(b)*r,y,p.z+sin(b)*r);toss('chip',C,(.05+.05*k.rand(j+3))*size*f,s*7+j,j,.8,STONE[i%4])}}
const signature={
  col:amber,
  strike:{ // a fist, a hook with a snake behind it, every snake at once, and both arms brought down
    recover:.55,life:.5,lands:{attack:.45,attack2:.52,attack3:.53,attack4:.60},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,c=e.crit?blood:amber,s=t*.5;
      if(n===1||n===2){const m=n===2?3:1;for(let q=0;q<m;q++){const a=[0,-.8,.8][q],g=1-ease((t-.35)/.5),sh=ease(t*7);for(const y of [-1,1])for(let i=0;i<2;i++){const x=(i-.5)*.26*size+(q?a*.32*size:0);on(k,C,p,x,y*(.34-.24*sh)*size);on(k,H,p,x*.9,y*(.10-.10*sh)*size-y*.05*size);k.dash(C,H,.085*size,pale,1.3*g)}}}
      else for(let i=0;i<(k.lite?4:7);i++){const b=(i+.5*k.rand(seed+i))/7*TAU,r0=(.10+.34*ease(t*2.2))*size,r1=r0+(.10+.24*k.rand(seed+i+9))*size*(1-t);on(k,C,p,cos(b)*r0,sin(b)*r0);on(k,H,p,cos(b)*r1,sin(b)*r1);k.dash(C,H,.06*size,pale,1.3*f)}
      k.gleam(p,(n===3?.55:.38)*size,c,f*.9);C.copy(e.p).setY(.10);k.haze(C,t,seed,(n===3?.8:.5)*size,dust,.55*(1-t),k.lite?2:4);grit(k,e.p,size,s,seed,k.lite?3:6+n,1-ease((t-.6)/.4));
      if(n===3){C.copy(e.p).setY(.07);k.cracks(C,t,seed,.75*size,c,k.lite?3:5)}
    }
  },
  cast:{ // Coil and Hold: he closes his arms, and snakes come up out of the floor and close round his rivals
    recover:.95,after:.95,life:1.35,lands:{cast:.95},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,to=e.to||p,pre=clamp(s/e.contact),after=s-e.contact;
      if(after<0){C.copy(p).setY(.08);k.floor(C,(.6+.5*ease(pre))*size,amber,.45*pre,6,s*.7);C.copy(p).setY(.12);k.haze(C,pre,seed,.9*size,dust,.5*pre,k.lite?3:6);
        C.copy(to).setY(.07);k.floor(C,(1.0-.35*pre)*size,olive,.65*pre*pre,6,-s*1.4);if(pre>.55)coil(k,to,size,seed,(pre-.55)/.45*.75,0,.9);return}
      if(after<.3){C.copy(p).setY(.12);k.haze(C,after/.3,seed+3,1.1*size,dust,.4*(1-after/.3),k.lite?2:4)}
    },
    mark(k,e,t){const {p,size,seed}=e,s=t*1.35,g=1-ease((s-1.0)/.33),q=.06*sin(s*13)*(1-t);coil(k,p,size,seed,ease(clamp(.75+s*4)),clamp(ease(s*6)+q),g);if(!k.lite)coil(k,p,size*.82,seed+3.1,ease(clamp(s*5)),clamp(ease(s*5)+q),g*.8,-2.1);
      C.copy(p).setY(.07);if(s<.7)k.cracks(C,s/.7,seed,.85*size,amber,k.lite?3:6);k.floor(C,.62*size,amber,.4*g,6,s*.8);C.setY(.12);k.haze(C,clamp(s/.9),seed,.8*size,dust,.6*g,k.lite?3:6);if(s<.5)grit(k,p,size,s,seed,k.lite?4:9,1-ease((s-.3)/.2));if(s<.25)k.gleam(near(k,p),.6*size,pale,(1-s/.25)**1.5)}
  },
  hit:{T:.42,give:.3,life:.5, // old stone comes away
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,['spine_02','head'],'z',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);grit(k,e.p,(e.size||1)*.8,t*.5,e.seed,k.lite?3:6,f);C.copy(e.p);k.haze(C,t,e.seed,.38*(e.size||1),dust,.4*f,k.lite?2:3)}
  },
  death:{ // he goes down as a wall goes down, and the dust stands where he stood
    T:2.0,gate:1.35,sink:1.6,drop:1.7,lands:1.20,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<.5)grit(k,p,size,s,seed,k.lite?3:7,1-ease(s/.5));
      const d=s-1.18;if(d<0)return;const g=1-ease((d-.42)/.38);C.copy(p).setY(.14);k.haze(C,clamp(d/.8),seed,1.35*size,dust,.8*g,k.lite?5:9);if(d<.5)grit(k,p,size*1.2,d,seed+9,k.lite?5:12,1-ease((d-.3)/.2));if(d<.6)k.cracks(H.copy(p).setY(.07),d/.6,seed,1.05*size,amber,k.lite?4:7)}
  }
};
export default {
  id:'belserpent',model:'models/belserpent.glb',sound:'sounds/belserpent.mp3',card:'art/belserpent-1.jpg',icon:'art/belserpent-spell.webp',focus:[50,30],stance:{size:[1.06,1.14,1.26],light:1.1},
  forms:[['A Broken Statue on Two Snakes',50,30],['Four Snakes and a Broken Trident',50,30],['Eight Snakes and the Temple Beam',50,30]],
  data:{name:'The Serpent of Bel\'s Temple',cost:4,realm:'palmyra',kinds:['serpent'],role:'trapper',range:1,hpMul:1.15,atkMul:1.12,vellum:'',look:['#8c7a4a','#ffb45a'],
    myth:'On a carved beam of the Temple of Bel at Palmyra, finished in AD 32, the gods fight a monster with snakes for legs. It is often read as Tiamat, but no writing there gives a name. The temple was blown up in 2015.',
    ab:{name:'Coil and Hold',type:'roots',p:235,stun:1.3,txt:'Snakes come up out of the floor and bind his target and those beside it: {p} damage each, and they are held for 1.3 seconds.'}},
  lore:['From a guide who worked at the temple','I showed people the beam every day for twenty years. They always asked me which one was the hero. I always told them to look at his feet first. Now I tell it without the beam.'],
  spell:[amber,null,null,.95],signature,
  sounds:{strike0:[0.05,0.589],strike1:[0.729,0.5483],hit0:[1.3673,0.2902],hit1:[1.7475,0.2904],cast:[2.1279,1.9884],death:[4.2064,2.0993],lands:0.95},
};
