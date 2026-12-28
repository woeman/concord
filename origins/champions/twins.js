// The Twins of Ain Ghazal. About thirty plaster people were found buried in two pits at Ain Ghazal in Amman, made about 7250 to 6500 BC: lime
// plaster over bundles of reeds, eyes rimmed with bitumen, some of them with two heads on one body. Nobody knows who they were or why they were
// buried. That they get up, share one body out among five heads and stare people down is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {stand} from '../solids.js';
import {TAU,on,near,bend,falling,shed,clamp,ease,joint} from './kit.js';
const {sin,cos,PI,abs,atan2,exp}=Math,C=new Vector3(),H=new Vector3(),A=new Vector3(),B=new Vector3();
const lime=0xfff0d2,amber=0xffa63a,ochre=0xd8862c,PLASTER=0xd8c6a2,REED=0x9a6c3a,EARTH=0x5a3c26,BITUMEN=0x241a14;
// One of their eyes: a wide almond with a thick rim, a ring and a hot middle. It opens and does not blink. `look` slides the ring across
function eye(k,p,w,open,a,look=0,fine=1){
  if(a<.03||open<.03)return;const h=.60*w*open;
  for(const m of [1,-1])for(const [r,c,q] of [[.13,amber,1],[.05,lime,1.3]])k.curve((at,v)=>{const x=v*2-1;return on(k,at,p,x*w*.5,m*h*.5*(1-x*x)*(m>0?1.12:.90))},r*w,c,q*a,k.lite?9:15);
  const r=.19*w;k.curve((at,v)=>{const b=v*TAU;return on(k,at,p,look*w*.16+cos(b)*r,sin(b)*r*Math.min(1,open*1.3))},.085*w,amber,1.2*a,k.lite?10:16);on(k,A,p,look*w*.16,0);k.gleam(A,.15*w*open,lime,1.3*a);if(fine)k.curve((at,v)=>{const x=v*1.8-.9;return on(k,at,p,x*w*.56,h*.72*(1-x*x*.55)+.10*w)},.075*w,ochre,.8*a,8); // the painted brow
}
const signature={
  col:amber,
  strike:{ // an arm like a club, then both of them, then the heads. What it leaves is broken plaster and one eye that saw it land
    recover:.6,life:.6,lands:{attack:.46,attack2:.46,attack3:.46,attack4:.46},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,q=ease(t*7),g=1-ease((t-.65)/.35),big=n===2?1.35:n===3?1.15:1,m=k.lite?7:11;
      for(let i=0;i<m;i++){const b=(i+.6*k.rand(seed+i))/m*TAU,l=(.30+.36*k.rand(seed+i*3))*size*big,c0=.13*size;let r=c0;on(k,A,p,cos(b)*c0,sin(b)*c0);for(let j=1;j<4;j++){const d=b+(k.rand(seed+i*5+j)-.5)*.7;r=c0+l*q*j/3;on(k,B,p,cos(d)*r,sin(d)*r);k.dash(A,B,(.075-.016*j)*size,i%3?lime:amber,f*1.15);A.copy(B)}} // it cracks like a wall
      k.gleam(p,.36*size*big,e.crit?lime:amber,f*.75);shed(k,e.p,t*.6,seed,PLASTER,.06,n===2?12:7,1.5,4.9,{a:g});shed(k,e.p,t*.6,seed+9,n===3?EARTH:REED,.045,4,1.2,4.7,{a:g});
      if(n===2){C.copy(e.p).setY(.08);k.cracks(C,t,seed,.95*size,amber,k.lite?4:6);k.haze(C,t,seed,.7*size,0xb8a888,.45*g,k.lite?3:5)}
      if(n===3)eye(k,on(k,H,p,0,.12*size),.62*size,ease(t*8)*(1-ease((t-.7)/.3)),f+.25*g);
    }
  },
  cast:{ // Never Blink: he plants himself, the reeds and plaster they are made of come up round him, and over them two great eyes open and stay open
    recover:1.05,after:1.75,life:.95,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,top=joint(e,'head',B,1.6*size).y+.52*size,R=.74*size,gone=1-ease((after-1.25)/.42);
      C.copy(p).setY(.06);k.floor(C,(.5+.6*ease(pre))*size,amber,.45*pre*(after<0?1:gone),6,s*.25);
      if(after<0){for(let i=0;i<(k.lite?7:12);i++){const j=seed+i*3.1,b=k.rand(j)*TAU,u=(k.rand(j+1)+pre*1.3)%1,r=(1.5-1.1*u)*size;C.set(p.x+cos(b)*r,.08+.55*u*size,p.z+sin(b)*r);k.gleam(C,.06*size,i%3?lime:amber,1.1*sin(u*PI)*pre)} // dust drawn in to him
        eye(k,on(k,H,C.copy(p).setY(top),0,0),1.0*size,.10*ease((pre-.6)/.3),.8*ease((pre-.55)/.3),0,0);return} // a line of light, where the lids are still shut
      if(gone<=0)return;
      const n=16,w=TAU*R/n,va=atan2(k.view.z,k.view.x);
      for(let i=0;i<n;i++){ // what they are made of: bundles of reeds, every other one still in its plaster, up in turn from the front round to the back
        const b=va+(i+.5)/n*TAU,far=abs(((i+.5)/n*2+1)%2-1),u=clamp((after-.10*(1-far))/.13),up=(1-(1-u)**3)*(1+.08*sin(after*34)*exp(-after*10))*gone,wet=i%2,h=(wet?.34+.16*k.rand(seed+i*1.7):.50+.20*k.rand(seed+i*1.7))*size;if(up<.03)continue;
        stand(wet?'column':'reeds',p.x+cos(b)*R,-h*(1-up),p.z+sin(b)*R,(wet?.42:.24)*w,h,k.rand(seed+i)*TAU,.10*(k.rand(seed+i*2)-.5),wet?PLASTER:0xc8985a);
      }
      for(let j=0;j<2;j++)k.curve((at,v)=>{const b=v*TAU;return at.set(p.x+cos(b)*R*1.03,.10+.30*j*ease(after*5)*size,p.z+sin(b)*R*1.03)},j?.04:.10,j?lime:amber,.7*gone,k.lite?22:38);
      if(after<.9)k.cracks(C.copy(p).setY(.07),after/.9,seed,1.5*size,amber,k.lite?5:8);k.haze(C,clamp(after/1.),seed,1.2*size,0xb8a888,.5*gone,k.lite?3:6);shed(k,p,after,seed+3,PLASTER,.08,k.lite?7:13,1.9,4.9,{a:gone});
      const o=ease(after/.10)*gone,look=.9*sin(clamp((after-.35)/.8)*TAU),wd=.98*size; // both eyes snap open, look one way, then the other, and never shut till it is over
      C.copy(p).setY(top);for(const m of [1,-1])eye(k,on(k,H,C,m*.60*size,.02*sin(after*4)).addScaledVector(k.view,.25),wd,o,1.15*gone,look);
      const ring=after*1.6;if(ring<1)k.curve((at,v)=>{const b=v*TAU,r=(.7+2.3*ease(ring))*size;return at.set(p.x+cos(b)*r,.10,p.z+sin(b)*r)},.12*size*(1-ring)+.02,lime,.9*(1-ring),k.lite?24:40); // how far the stare carries
      k.lamp?.(C,amber,gone*(.6+.5*exp(-after*5)));
    },
    mark(k,e,t){const p=near(k,e.p),{size}=e,g=1-ease((t-.72)/.28);k.gleam(p,.45*size,amber,(1-t)**1.6*.7);eye(k,on(k,H,p,0,.42*size),.60*size,ease(t*9)*g,1.1*g,0) // whoever is caught in it has one of the eyes on them
      ;k.curve((at,v)=>{const b=v*TAU;return at.set(e.p.x+cos(b)*.44*size,.08,e.p.z+sin(b)*.44*size)},.06*size,amber,.8*g,k.lite?12:20)}
  },
  hit:{T:.42,give:.3,life:.55, // he is a wall: bits come off him
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,['spine_01','spine_02'],'y',.025*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,PLASTER,.05,7,1.4,4.8,{a:f});shed(k,e.p,t*.55,e.seed+4,EARTH,.035,3,1.0,4.6,{a:f});k.gleam(near(k,e.p),.2*e.size,lime,(1-t)**2*.6)}
  },
  death:{ // pushed over, he goes down flat like the statue he is, still staring
    T:2.1,gate:1.5,sink:1.55,drop:2.0,lands:1.14,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.1),{p,size,seed}=e,d=s-1.14;if(d<0){shed(k,p,s,seed,PLASTER,.045,6,.9,4.6,{a:1-ease((s-.7)/.3)});return}
      const g=1-ease((d-.5)/.34);C.copy(p).setY(.12);k.haze(C,clamp(d/.8),seed,1.25*size,0xb8a888,.7*g,k.lite?4:8);shed(k,p,d,seed+9,PLASTER,.10,k.lite?8:15,2.0,5,{a:g});shed(k,p,d,seed+5,REED,.06,6,1.5,4.7,{a:g});shed(k,p,d,seed+7,EARTH,.07,6,1.4,4.9,{a:g})}
  }
};
export default {
  id:'twins',model:'models/twins.glb',sound:'sounds/twins.mp3',card:'art/twins-1.jpg',icon:'art/twins-spell.webp',focus:[50,24],stance:{size:[.92,1.08,1.22],light:1},
  forms:[['The Plaster Child',50,26],['The Twins of Ain Ghazal',50,26],['The Whole Household',50,30]],
  data:{name:'The Twins of Ain Ghazal',cost:2,realm:'moab',kinds:['deathless'],role:'bulwark',range:1,vellum:'',look:['#d8c6a2','#ffa63a'],
    myth:'About thirty plaster people were found buried in two pits at Ain Ghazal in Amman. They were made of lime plaster over reeds, about 7250 to 6500 BC, and some have two heads on one body. Nobody knows who they were.',
    ab:{name:'Never Blink',type:'taunt',p:240,r:2,dur:2.5,txt:'They shield themselves for {p} and stare: nearby rivals must attack them for 2.5 seconds.'}},
  lore:['From the dig','Two heads, one pair of hands, and whoever made them was very careful about the eyes. We put a cloth over them at night. In the morning the cloth is always folded.'],
  spell:[amber,null,null,.60],signature,
  sounds:{strike0:[.05,.3979],strike1:[.5379,.392],hit0:[1.0199,.1559],hit1:[1.2658,.1754],cast:[1.5312,2.002],death:[3.6233,2.0806],lands:.6}, // their own, from forge/voices/twins.py
};
