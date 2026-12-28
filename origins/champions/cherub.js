// The Throne Sphinx: on the coffin of King Ahiram of Byblos, about 1000 BC, a pair of winged sphinxes carries the king's throne. Ivories found at
// Megiddo and Samaria show the same creature. No story about them is known, so none is told here. That their wings close round their friends,
// and the lamp left burning on the empty seat, are Concord's inventions. Waiting to be judged (Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,drift,clamp,ease} from './kit.js';
const {sin,cos,exp,PI}=Math,C=new Vector3(),D=new Vector3();
const gold=0xffc566,warm=0xffe9bd,blue=0x5a86ff,STONE=[0xe2d6bc,0xcdbd9c,0xf4ead2,0xb9a683];
const SPINE=['spine','chest'];
// A wing drawn in light on the plane that faces us: seven long strokes from one shoulder, opening like a fan as `open` grows
function fan(k,p,side,size,open,a,col,edge){const n=k.lite?5:7;for(let i=0;i<n;i++){const u=i/(n-1),b=PI/2-side*(.25+1.25*u)*open,l=(.86-.40*u)*size*open;
  k.curve((at,v)=>{const w=b+side*.45*v*v;return on(k,at,p,side*.07*size+cos(w)*l*v,-.10*size+sin(w)*l*v)},(.13-.05*u)*size,i%3===2?edge:col,a*(1-.35*u),9)}}
// Two great wings of light that rise out of the floor round everyone near p, one on each side of `turn`. `up`: how far they have risen, `shut`: how nearly they meet overhead
function shelter(k,p,r,h,up,shut,a,turn){if(up<=.02||a<=.02)return;const n=k.lite?4:5;
  for(const m of [1,-1])for(let i=0;i<n;i++){const u=i/(n-1),b=turn+m*(.30+(PI-.62)*u),q=ease(clamp(up*1.6-.6*u)),tall=h*(.55+.45*sin(.25+u*(PI-.4)))*q;if(q<=.02)continue;
    for(let j=0;j<1;j++){const l=tall*(j?.55:1),w=j?.10:.17;k.curve((at,v)=>{const g=r*(1-.42*shut*v*v)*(1+.05*j),c=b+m*.42*v*v;return at.set(p.x+cos(c)*g,.05+l*sin(v*PI*.46),p.z+sin(c)*g)},w*(1-.3*u),j?warm:i%3===2?blue:gold,a*(j?.55:.62),k.lite?7:10)}
    C.set(p.x+cos(b+m*.42)*r*(1-.42*shut),.05+tall*.99,p.z+sin(b+m*.42)*r*(1-.42*shut));k.gleam(C,.10,warm,.8*a*q)}}

const signature={
  col:gold,
  strike:{ // the wings beat once and a wing of light opens on whoever is looked at; the last blow is both wings together
    recover:.6,life:.6,lands:{attack:.40,attack2:.42,attack3:.462,attack4:.735},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.3,o=ease(t*4.5),big=n===3?1.35:1,c=e.crit?gold:warm;
      if(n!==1)fan(k,p,1,.80*size*big,o,f*1.1,c,blue);if(n!==0)fan(k,p,-1,.80*size*big,o,f*1.1,c,blue);
      const r=(.16+.42*o)*size*big;k.curve((at,v)=>{const b=v*TAU;return on(k,at,p,cos(b)*r,sin(b)*r)},.07*size*f+.01,gold,f*.9,20);
      k.gleam(p,.40*size*big,c,f*.85);k.sparks(p,t*.6,seed,gold,.6,k.lite?4:7);
      if(n===3){C.copy(e.p).setY(.07);k.floor(C,(.3+.8*o)*size,gold,.5*f,6,t)}
    }
  },
  cast:{ // Beside the Throne: the wings go up, and two great wings rise out of the floor round everyone who stands beside it
    recover:1.0,after:1.1,life:.7,lands:{cast:.90},wards:1,
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.60)/.40);if(gone<=0)return;
      const top=joint(e,'head',D,1.2);C.copy(p).setY(.07);k.floor(C,(.35+.5*ease(pre))*size,gold,.40*ease(pre*1.4)*gone,8,s*.4);
      for(let i=0;i<(k.lite?6:11);i++){const j=seed+i*4.1,u=(k.rand(j)+s*.9)%1,b=k.rand(j+1)*TAU+u*1.6,r=(.62-.35*u)*size;C.set(p.x+cos(b)*r,.1+(top.y+.3)*u,p.z+sin(b)*r);k.gleam(C,.065*size,i%4?gold:blue,1.2*sin(u*PI)*ease(pre*2)*gone)}
      if(after<0){k.gleam(top,.55*size*pre,warm,.45*pre*pre);return}
      const f=(1-clamp(after/.6))**1.3,q=1-exp(-5*after);k.gleam(top,1.0*size,gold,.6*f);const c=near(k,top,.2);fan(k,c,1,1.15*size,ease(after*6),f,gold,blue);fan(k,c,-1,1.15*size,ease(after*6),f,gold,blue);
      k.curve((at,v)=>{const b=v*TAU;return at.set(p.x+cos(b)*1.5*q,.09,p.z+sin(b)*1.5*q)},.16*(1-q)+.03,warm,f,k.lite?22:36);k.lamp(top,gold,f);
      shelter(k,p,1.25,1.5,ease(after/.34),ease((after-.16)/.4),gone,Math.atan2(k.view.z,k.view.x)+PI);
      for(let i=1;i<2;i++){const r=1.22+.09*i;k.curve((at,v)=>{const b=v*TAU;return at.set(p.x+cos(b)*r,.08,p.z+sin(b)*r)},i?.04:.11,i?warm:gold,.9*gone*q,k.lite?26:44)}
      drift(k,p,after,seed,1.15,1.3,k.lite?6:12,gold,.8*gone,.15);
    },
    mark(k,e,t){const p=near(k,e.p),f=1-ease((t-.4)/.6);k.gleam(p,.40*e.size,warm,(1-t)**1.6*.8);fan(k,p,1,.55*e.size,ease(t*5),f,gold,blue);fan(k,p,-1,.55*e.size,ease(t*5),f,gold,blue)}
  },
  hit:{T:.40,give:.3,life:.55, // chips of what they are carved from
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.022*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,STONE[e.seed*7&3],.045,7,1.4,4.8,{a:f});k.sparks(e.p,t*.55,e.seed,gold,.5,k.lite?2:4)}
  },
  death:{ // the wings come down, the head after them, and what light there was goes up
    T:2.0,gate:1.4,sink:1.5,drop:1.9,lands:1.36,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<.6)shed(k,p,s,seed,STONE[1],.05,7,1.3,4.8,{a:1-ease(s/.6)});
      const d=s-1.36;if(d<0)return;const g=1-ease((d-.35)/.28);C.copy(p).setY(.12);k.haze(C,clamp(d/.7),seed,1.2*size,0xcdbd9c,.8*g,k.lite?5:8);shed(k,p,d,seed+9,STONE[0],.07,k.lite?6:10,1.7,4.8,{a:g});if(d<.5)k.cracks(C,d/.5,seed,.9*size,gold,k.lite?4:6);
      for(let i=0;i<(k.lite?4:8);i++){const j=seed+i*3.3,b=k.rand(j)*TAU,u=clamp(d/.62);C.set(p.x+cos(b)*.5*size,.15+1.5*u*(.5+.5*k.rand(j+1)),p.z+sin(b)*.5*size);k.gleam(C,.08*size,i%3?gold:warm,1.2*sin(u*PI))}}
  }
};
export default {
  id:'cherub',model:'models/cherub.glb',sound:'sounds/cherub.mp3',card:'art/cherub-1.jpg',icon:'art/cherub-spell.webp',focus:[50,26],stance:{size:[1.0,1.12,1.16],light:.95},
  forms:[['The Stone Sphinx',50,26],['Ivory, Gold and Blue Glass',50,26],['The King’s Throne',50,26]],
  data:{name:'The Throne Sphinx',cost:3,realm:'phoenicia',kinds:['guardian'],role:'mystic',range:3,hpMul:1.15,atkMul:1.2,vellum:'',look:['#e2d6bc','#ffc566'],
    myth:'On the coffin of King Ahiram of Byblos, carved about 1000 BC, a pair of winged sphinxes carries his throne. A lion’s body, a person’s face, a bird’s wings: whoever sat there had the best of three guards.',
    ab:{name:'Beside the Throne',type:'shield',p:170,r:1,txt:'Raises its wings round itself and every ally beside it, a shield of {p}.'}},
  lore:['The keeper of the seat','The king is late. He has been late for three thousand years. We trim the lamp, we hold up the chair, and we do not let anyone else try it. You may look.'],
  spell:[gold,null,null,.62],signature,
  sounds:{strike0:[0.05,0.4469],strike1:[0.5869,0.4537],hit0:[1.1307,0.1951],hit1:[1.4158,0.1507],cast:[1.6565,2.0987],death:[3.8452,2.1],lands:0.9},
};
