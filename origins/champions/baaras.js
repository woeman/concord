// The Baaras Root. Josephus (Jewish War 7.180 to 185) says it grew in the valley north of Machaerus, was the colour of flame, shone
// toward evening, killed whoever pulled it, and drove out spirits. A dog was tied to it to pull it up. That it walks, and what it does to
// its rivals, is Concord's invention. A SAMPLE, waiting to be judged (28 Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {lay,sprout} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),X=new Vector3(),Y=new Vector3(),Z=new Vector3(),A=new Vector3(),B=new Vector3(),flame=0xff7a22,gold=0xffc65a,wood=0x6b4326,ghost=0xe8e4d6,BARK=[0xa06a40,0x7c4d2c,0xb98350],LEAF=[0xc23a12,0xe06a18,0x8f1e0e];
const SPINE=['spine_01','spine_02','spine_03','trunk_1','trunk_2'];
// A root that breaks out of the floor at x,z, h tall, bent over toward the angle b; `lean` tips it further in
function root(x,z,h,w,b,lean,col){if(h>.05)sprout(x,z,h,w,b,lean,col)}
// Leaves that turn as they fall
function leaves(k,p,s,seed,n,wide,a){if(s<0||a<=0)return;if(k.lite)n=Math.ceil(n*.6);for(let i=0;i<n;i++){const j=seed+i*6.1,b=k.rand(j)*TAU+s*1.4,r=wide*(.25+.75*k.rand(j+1))*(1-Math.exp(-3*s)),y=p.y+(.2+.9*k.rand(j+2))*(1-Math.exp(-4*s))-.75*s*s,t=j+s*(4+3*k.rand(j+3));C.set(p.x+cos(b)*r,Math.max(.06,y),p.z+sin(b)*r);X.set(cos(t),sin(t*.7)*.6,sin(t)).normalize();Z.set(-sin(t),cos(t*1.3)*.5,cos(t));Y.crossVectors(Z,X).normalize();Z.crossVectors(X,Y);lay('feather',C,X,Z,Y,.17*a,.15*a,LEAF[i%3])}}
const signature={
  col:flame,
  strike:{ // a hand torn up out of the ground, or both brought down on it: either way, roots come up under whoever stands there
    recover:.6,life:.62,lands:{attack:.545,attack2:.545,attack3:.55,attack4:.51},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p,.1),{size,seed}=e,n=(e.blow||0)%4,up=ease(t*6)*(1-ease((t-.62)/.38)),m=n===2?5:n===3?4:3,f=(1-t)**1.4;
      for(let i=0;i<m;i++){const j=seed+i*4.7,b=i/m*TAU+k.rand(j)*.9,r=(.34+.10*k.rand(j+1))*size;root(e.p.x+cos(b)*r,e.p.z+sin(b)*r,(.72+.40*k.rand(j+2))*size*up,1.15+.4*k.rand(j+3),b+PI,.22,BARK[i%3])}
      C.copy(e.p).setY(.09);if(t<.7)k.cracks(C.clone(),t/.7,seed,.62*size,flame,k.lite?3:5);k.gleam(p,.34*size,e.crit?gold:flame,f*.8);k.sparks(p,t*.55,seed,gold,.6,k.lite?4:8);shed(k,e.p,t*.55,seed,wood,.045,5,1.2,4.6,{a:1-ease((t-.65)/.35)});if(n>1)leaves(k,e.p,t*.62,seed+3,5,.6*size,1-ease((t-.7)/.3));
    }
  },
  cast:{ // Do Not Pull: it lets go of the ground's fire. Light runs under the floor, and a ring of roots shuts on its target and those beside it
    recover:1.05,after:1.35,life:.9,lands:{cast:.84},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-1.0)/.32),dx=to.x-e.p.x,dz=to.z-e.p.z,run=clamp((s-e.contact*.55)/(e.contact*.45));
      k.floor(e.p,.95*size*ease(pre*1.4),flame,.55*pre*(1-ease(after/.4)),7,s);
      if(run>0&&after<.5)for(let i=0;i<3;i++){const w=(i-1)*.20,q=(at,v)=>{const u=v*run,o=sin(u*9+seed+i*2)*.14*sin(u*PI)+w*sin(u*PI);return at.set(e.p.x+dx*u-dz*o*.4,.085,e.p.z+dz*u+dx*o*.4)};k.curve(q,.16*size,wood,.8*(1-ease(after/.5)),16,0,0,k.smoke);k.curve(q,.07*size,i===1?gold:flame,1.2*(1-ease(after/.5)),16)}
      if(after<0||gone<=0)return;
      const n=k.lite?8:13,shut=ease(after*4.2);
      for(let i=0;i<n;i++){const j=seed+i*5.3,b=i/n*TAU+.25*k.rand(j),r=(i%2?.98:.66)*size,h=(i%2?1.25:.95)*(.8+.4*k.rand(j+1))*size*ease(after*5-i%3*.12)*1.15*gone;root(to.x+cos(b)*r,to.z+sin(b)*r,h,1.1+.45*k.rand(j+2),b+PI,-.18+.62*shut,BARK[i%3])}
      C.copy(to).setY(.09);const c=C.clone();if(after<.8)k.cracks(c,after/.8,seed,1.4*size,flame,k.lite?5:8);k.floor(c,(.4+1.05*ease(after/.3))*size,flame,gone*.55,8,s);k.floor(c,.55*size,gold,gone*.5*(1-.4*sin(s*14)**2),6,-s);
      for(let i=0;i<(k.lite?6:12);i++){const j=seed+i*2.9,u=(k.rand(j)+s*(.7+.5*k.rand(j+1)))%1,b=k.rand(j+2)*TAU+u*1.6;C.set(to.x+cos(b)*.75*size,.1+1.5*u*size,to.z+sin(b)*.75*size);k.gleam(C,.055*size,i%3?flame:gold,sin(u*PI)*gone*1.2)}
      leaves(k,to,after,seed,k.lite?7:13,1.1*size,gone);
      for(let i=0;i<2;i++){const b=seed+i*PI+after*1.5,u=clamp(after/1.1),y=.5+1.5*u;k.curve((at,v)=>{const q=b-v*.9,r=(.5+.35*u+.1*v)*size;return at.set(to.x+cos(q)*r,(y-.45*v)*size,to.z+sin(q)*r)},.10*size,ghost,sin(u*PI)*.75,12,5,s)} // two spirits, driven out by the light
      k.lamp?.(c.setY(.6),flame,gone*1.1);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3;k.gleam(p,.55*size,flame,f);k.sparks(p,t*.7,seed,gold,.9,k.lite?6:12)}
  },
  hit:{T:.46,give:.7,life:.6, // splinters, a leaf or two, and a spark from inside
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.035*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,BARK[(e.seed*7&3)%3],.045,6,1.3,4.6,{a:f});leaves(k,e.p,t*.6,e.seed+5,3,.5,f);k.sparks(e.p,t*.6,e.seed,flame,.5,4)}
  },
  death:{ // the fire goes out of it, and what was inside gets away
    T:2.0,gate:1.4,sink:1.5,drop:1.9,lands:1.36,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;leaves(k,p,s-.2,seed,k.lite?7:14,1.1*size,1-ease((s-1.5)/.4));
      for(let i=0;i<3;i++){const u=clamp((s-.35-i*.18)/1.1);if(u<=0||u>=1)continue;const b=seed+i*2.1+u*2.2;k.curve((at,v)=>{const q=b-v*.8,r=(.25+.55*u)*size;return at.set(p.x+cos(q)*r,(.5+1.9*u-.4*v)*size,p.z+sin(q)*r)},.11*size,ghost,sin(u*PI)*.8,12,5,s)}
      const d=s-1.36;if(d<0){k.gleam(on(k,C,p,0,0),.4*size*(1-s/1.36),flame,.5*(1-s/1.36));return}const g=1-ease((d-.34)/.25);C.copy(p).setY(.12);k.haze(C,clamp(d/.7),seed,1.15*size,0x7a5a40,.8*g,k.lite?6:9);shed(k,p,d,seed+9,wood,.07,k.lite?6:11,1.8,4.8,{a:g});if(d<.5)k.cracks(C.clone(),d/.5,seed,.9*size,flame,k.lite?4:6)}
  }
};
export default {
  id:'baaras',model:'models/baaras.glb',sound:'sounds/baaras.mp3',card:'art/baaras-1.jpg',icon:'art/baaras-spell.webp',focus:[50,30],stance:{size:[.90,1.22,1.46],light:1},
  forms:[['The Root in the Valley',50,30],['The Root That Was Pulled',50,30],['The Tree of Evening Fire',50,40]],
  data:{name:'The Baaras Root',cost:4,realm:'arabia',kinds:['deathless'],role:'trapper',range:3,vellum:'',look:['#6b4326','#ff7a22'],
    myth:'Josephus wrote of a flame-coloured root near the fortress of Machaerus, in today’s Jordan. It shone at evening and killed whoever pulled it up, so people tied it to a dog.',
    ab:{name:'Do Not Pull',type:'roots',p:230,stun:1.2,txt:'Roots shut on its target and those beside it: {p} damage and a 1.2 second hold.'}},
  lore:['Label, tied on','DO NOT PULL. If pulled, do not be the one who pulled it. If you own a dog, the dog is not to be told. The Faculty regrets that the last curator read as far as the second sentence.'],
  spell:[flame,null,null,.60],signature,
  sounds:{strike0:[.05,.4817],strike1:[.6217,.4349],hit0:[1.1465,.2764],hit1:[1.513,.2352],cast:[1.8382,1.789],death:[3.7172,1.9943],lands:.62}, // Ullikummi's voice, for now
};
