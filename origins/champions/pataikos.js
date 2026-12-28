// The Pataikos. Herodotus (3.37) says the Phoenicians carried them about on the prows of their warships, and that they looked like dwarfs.
// He does not say what they were for: that they brought luck or kept off harm is a modern guess. Painted eyes on bows are known from many
// ancient ships. That one of them walks, boxes and takes his ship along is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {stand} from '../solids.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI,abs,atan2,round}=Math,C=new Vector3(),H=new Vector3();
const gold=0xffc566,foam=0xcfeaf0,sea=0x4fb0c4,wine=0x9a5cc0,oak=0x8a6038,red=0x8e3626,blue=0x3c5c7c,WOOD=[0x8a6038,0x6e4a2c,0xa87a4c,red,blue];
// The painted eye of a ship, drawn in light on the plane that faces us: two lids, a ring and a black middle. `open` 0 to 1
function eye(k,p,w,open,a,side){
  if(a<.03||open<.03)return;const h=.44*w*open;
  for(const m of [1,-1])for(const [r,c,q] of [[.15,gold,1],[.055,0xfff0cc,1.2]])k.curve((at,v)=>{const x=v*2-1;return on(k,at,p,x*w*.5,m*h*(1-x*x)*(m>0?1.1:.85))},r*w,c,q*a,14);
  k.curve((at,v)=>{const x=v*1.5-1;return on(k,at,p,side*x*w*.52,h*1.5*(1-x*x*.8)+.05*w)},.10*w,gold,.8*a,10); // the brow
  k.curve((at,v)=>{const b=v*TAU;return on(k,at,p,cos(b)*.17*w,sin(b)*.17*w*Math.min(1,open*1.2))},.09*w,sea,1.1*a,14);k.gleam(p,.17*w*open,foam,1.2*a);
}
// Water thrown up from the floor in a fan: `t` seconds since it was hit
function splash(k,p,t,seed,r,h,n,a){
  if(t<0||a<.03)return;if(k.lite)n=Math.ceil(n*.6);
  for(let i=0;i<n;i++){const j=seed+i*3.7,b=(i+k.rand(j)*.8)/n*TAU,v=.6+.7*k.rand(j+1),y=.06+(3.1*h*v)*t-4.6*t*t;if(y<.04)continue;const d=r*(.35+1.5*t*v);C.set(p.x+cos(b)*d,y,p.z+sin(b)*d);H.set(C.x-cos(b)*.05,y-(3.1*h*v-9.2*t)*.05,C.z-sin(b)*.05);k.dash(H,C,.055*(.6+.8*k.rand(j+2)),i%3?foam:sea,a)}
  k.curve((at,v)=>{const b=v*TAU,d=r*(.4+1.9*ease(t*1.6));return at.set(p.x+cos(b)*d,.07,p.z+sin(b)*d)},.05*r*(1-clamp(t*1.4))+.02,foam,a*(1-clamp(t*1.3)),k.lite?18:30);
}
const signature={
  col:gold,
  strike:{ // one star boxes and butts, two swings the oar, three rams and sweeps. The clip does the moving: this is what it leaves
    recover:.6,life:.55,lands:{attack:.46,attack2:.46,attack3:.46,attack4:.54},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,q=ease(t*7),g=1-ease((t-.65)/.35),big=n===3?1.3:1,turn=[.2,-.5,.9,0][n];
      for(let i=0;i<8;i++){const b=turn+i/8*TAU,l=(i%2?.30:.48)*size*big;on(k,C,p,cos(b)*(.12+.20*q)*size,sin(b)*(.12+.20*q)*size);on(k,H,p,cos(b)*(.12*size+l*(.4+.6*q)),sin(b)*(.12*size+l*(.4+.6*q)));k.dash(C,H,(i%2?.05:.085)*size,i%2?0xfff0cc:gold,f*1.1)} // a knock, wood on whatever you are
      k.gleam(p,.34*size*big,e.crit?0xffe9b0:gold,f*.8);shed(k,e.p,t*.55,seed,WOOD[round(k.rand(seed)*4)],.05,n===3?9:5,1.4,4.8,{a:g});
      if(n===0||n===3)splash(k,e.p,t*.55,seed+3,.42*size*big,1.0*size,n===3?16:9,g*.9);
      if(n===3){C.copy(e.p).setY(.08);k.cracks(C,t,seed,.8*size,gold,k.lite?3:5)}
    }
  },
  cast:{ // Good Luck Aboard: he stamps, and the side of a ship comes up out of the floor round him and whoever is beside him. Its eyes open
    recover:1.0,after:1.75,life:.9,lands:{cast:.65},wards:1,
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,R=1.24,gone=1-ease((after-1.20)/.45);
      C.copy(p).setY(.06);k.floor(C,(.4+.7*ease(pre))*size,sea,.55*pre*(after<0?1:gone),6,s*.4);
      if(after<0){for(let j=0;j<2;j++)k.curve((at,v)=>{const b=v*TAU,r=R*(1.2-(.9-.35*j)*pre);return at.set(p.x+cos(b)*r,.07+.02*sin(b*7+s*9),p.z+sin(b)*r)},.05+.05*j,j?foam:sea,pre*.8,k.lite?20:32);return}
      if(gone<=0)return;
      const n=14,w=TAU*R/n,va=atan2(k.view.z,k.view.x); // boards, each one painted, that stand up one after another from his front round to his back
      for(let i=0;i<n;i++){
        const b=va+(i+.5)/n*TAU,far=abs(((i+.5)/n*2+1)%2-1),u=clamp((after-.12*(1-far))/.16),up=(1-(1-u)**3)*(1+.10*sin(after*30)*Math.exp(-after*9))*gone,h=(.46+.13*cos((b-va)*2)*.5)*(.98+.06*k.rand(seed+i));if(up<.03)continue;
        const x=p.x+cos(b)*R,z=p.z+sin(b)*R,tx=-sin(b),tz=cos(b);stand('door',x-tx*w*.5,-h*(1-up),z-tz*w*.5,w*.97,h,atan2(-tz,tx),0,i%4===1?0xa84a36:i%4===3?0x4a7294:0xa67a4c);
      }
      const top=.60*ease(after/.25)*gone;for(let j=0;j<2;j++)k.curve((at,v)=>{const b=v*TAU;return at.set(p.x+cos(b)*R*1.02,top-(j?.22:.0),p.z+sin(b)*R*1.02)},j?.04:.09,j?gold:0xffe2a6,.75*gone,k.lite?26:44);
      splash(k,p,after,seed,R*1.0,1.15,k.lite?16:30,gone);
      const o=ease((after-.18)/.16)*(1-ease((after-1.05)/.22))*(abs(after-.72)<.06?.12:1); // the eyes open, and once they blink
      for(const m of [1,-1])eye(k,on(k,H,C.copy(p).setY(1.02*Math.max(.9,size)+.05*sin(after*5)),m*.52,.0).addScaledVector(k.view,R*.75),.60,o,1.1*gone,m);
      k.lamp?.(C.copy(p).setY(.9),gold,gone);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=1-ease((t-.4)/.6);k.gleam(p,.40*size,gold,(1-t)**1.6*.8);eye(k,on(k,H,p,0,.10*size),.52*size,ease(t*7)*(1-ease((t-.75)/.25)),f,1);
      k.curve((at,v)=>{const b=v*TAU;return at.set(e.p.x+cos(b)*.45*size,.08+.05*sin(b*5+t*12),e.p.z+sin(b)*.45*size)},.07*size,foam,f,20)}
  },
  hit:{T:.42,give:.35,life:.55, // he is solid wood: splinters, and flakes of old paint
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,['spine_01','spine_02'],'y',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,oak,.045,6,1.4,4.8,{a:f});shed(k,e.p,t*.55,e.seed+4,e.seed&1?red:blue,.05,4,1.0,1.3,{a:f});k.gleam(near(k,e.p),.22*e.size,gold,(1-t)**2*.6)}
  },
  death:{ // over he goes, all of a piece, and it sounds like a dropped log
    T:1.95,gate:1.45,sink:1.5,drop:1.9,lands:1.17,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e,d=s-1.17;if(d<0){shed(k,p,s,seed,oak,.045,5,.9,4.6,{a:1-ease((s-.6)/.3)});return}
      const g=1-ease((d-.42)/.30);C.copy(p).setY(.12);k.haze(C,clamp(d/.75),seed,1.05*size,0x9c8468,.6*g,k.lite?4:7);shed(k,p,d,seed+9,oak,.085,k.lite?6:11,1.8,5,{a:g});shed(k,p,d,seed+5,red,.05,5,1.3,1.4,{a:g});splash(k,p,d,seed,.7*size,1.0*size,k.lite?9:16,g)}
  }
};
export default {
  id:'pataikos',model:'models/pataikos.glb',sound:'sounds/pataikos.mp3',card:'art/pataikos-1.jpg',icon:'art/pataikos-spell.webp',focus:[50,24],stance:{size:[.90,1.02,1.22],light:1},
  forms:[['The Bare Figure',50,26],['The Pataikos',50,26],['The Prow of the Warship',50,30]],
  data:{name:'The Pataikos',cost:1,realm:'phoenicia',kinds:['trickster'],role:'bulwark',range:1,vellum:'',look:['#8a6038','#ffc566'],
    myth:'Herodotus says the Phoenicians carried little figures called Pataikoi on the prows of their warships, and that they looked like dwarfs. He does not say why. That they were there for luck is a guess.',
    ab:{name:'Good Luck Aboard',type:'shield',p:110,r:1,txt:'Shields himself and the allies beside him for {p}.'}},
  lore:['Ship’s rules','No whistling. Nobody counts the waves out loud. Nobody touches the little man at the front. He has been in eleven wrecks and is in excellent condition. The ships are not discussed.'],
  spell:[gold,null,null,.60],signature,
  sounds:{strike0:[.05,.3617],strike1:[.5017,.3632],hit0:[.9548,.1866],hit1:[1.2314,.1859],cast:[1.5073,1.8154],death:[3.4128,2.1],lands:.65}, // his own, from forge/voices/pataikos.py
};
