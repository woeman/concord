// The Warrior of Shihan, from a broken basalt slab found in Moab, about 1200 to 1150 BC (Louvre AO 5055). Nobody knows his name, and
// he may be a god, so he says nothing at all: only stone, a spear, and what the spear does.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {toss,stand} from '../solids.js';
const {sin,cos}=Math,C=new Vector3(),D=new Vector3(),rock=0x7d756c,dark=0x5a544f,pale=0xb0a596,gold=0xffc35a,dust=0xb7a992;
const BODY=['spine_01','spine_02','head'],tone=i=>[rock,dark,pale,rock][i%4];
// Slabs of basalt breaking up through the floor, leaning out from where the spear went in
function burst(k,p,size,seed,up,gone,n,r0,tall){
  for(let i=0;i<n;i++){const j=seed+i*5.3,b=(i+.45*k.rand(j))/n*TAU,r=(r0+.10*k.rand(j+1))*size,h=(tall*(.6+.7*k.rand(j+2)))*size*ease(clamp(up*1.4-.3*k.rand(j+3)))*gone;if(h<.03)continue;
    C.set(p.x+cos(b)*r,.04+h*.42,p.z+sin(b)*r);toss('chip',C,h*.62,.5*sin(b),j,1.1-.5*cos(b),tone(i))}
}
// The spear itself, standing where it struck
function spear(k,p,size,seed,s,gone){const h=1.75*size*gone;if(h<.1)return;const q=s<.25?.05*sin(s*90)*(1-s/.25):0,t=k.rand(seed)*TAU;stand('column',p.x,.03,p.z,.034*size,h,t,.16+q,0x9a7a52);C.set(p.x,.10,p.z);toss('chip',C,.10*size*gone,seed,1,0,pale)}
const signature={
  col:gold,
  strike:{ // whichever way he uses the spear, the stone answers under the one he means
    recover:.55,life:.6,lands:{attack:.60,attack2:.462,attack3:.518,attack4:.575},
    pose(){},
    mark(k,e,t){
      const {size,seed,p}=e,s=t*.6,up=ease(clamp(s/.07)),gone=1-ease((s-.30)/.26),f=(1-clamp(t*1.7))**1.5;
      burst(k,p,size,seed,up,gone,k.lite?3:(e.crit?7:5),.26,.34);C.copy(p).setY(.08);if(s<.4)k.cracks(C,s/.4,seed,.6*size,e.crit?gold:0xd8b080,k.lite?3:5);
      shed(k,p,s,seed,rock,.055,k.lite?4:7,1.6,4.8,{a:gone});C.copy(p).setY(.10);k.haze(C,clamp(s/.5),seed,.45*size,dust,.45*gone,k.lite?2:3);k.gleam(near(k,p),.30*size,gold,f*(e.crit?.8:.5));
    }
  },
  cast:{ // Long Spear
    recover:1.0,after:.9,life:1.5,lands:{cast:.78},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,to=e.to||p,pre=clamp(s/e.contact),after=s-e.contact;
      if(after<0){C.copy(p).setY(.08);k.floor(C,(.45+.35*pre)*size,gold,.40*pre*pre,5,s);C.copy(to).setY(.08);k.floor(C,(.9-.45*pre)*size,gold,.55*pre*pre,6,-s);return}
      if(after>.35){const a=clamp((after-.35)/.15)*(1-ease((after-.62)/.2));if(a>0){C.copy(p).setY(.10);k.haze(C,clamp((after-.35)/.5),seed+2,.5*size,dust,.5*a,k.lite?2:3)}}
    },
    mark(k,e,t){
      const {size,seed,p}=e,s=t*1.5,gone=1-ease((s-1.05)/.32),up=ease(clamp(s/.10));
      spear(k,p,size,seed,s,gone);burst(k,p,size,seed+11,up,gone,k.lite?5:9,.46,.50);burst(k,p,size,seed+40,ease(clamp((s-.05)/.12)),gone,k.lite?3:6,.24,.28);
      C.copy(p).setY(.08);if(s<.8)k.cracks(C,s/.8,seed,1.0*size,gold,k.lite?4:8);shed(k,p,s,seed,rock,.08,k.lite?5:10,2.1,4.8,{a:gone});C.copy(p).setY(.12);k.haze(C,clamp(s/.9),seed,.75*size,dust,.6*gone,k.lite?3:5);
      if(s<.3)k.gleam(near(k,p),.6*size,gold,(1-s/.3)**1.5);if(s>.2)k.floor(C.setY(.08),.55*size,gold,.35*gone,6,s*.6)
    }
  },
  hit:{T:.40,give:.25,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,BODY,'z',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,rock,.05,7,1.4,4.8,{a:f});C.copy(e.p);k.haze(C,t,e.seed,.28*(e.size||1),dust,.3*f,2)}
  },
  death:{ // the slab comes down after him
    T:2.3,gate:1.6,sink:1.9,drop:1.7,lands:1.50,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.3),{p,size,seed}=e;if(s<.6)shed(k,p,s,seed,rock,.06,6,1.3,4.8,{a:1-ease(s/.6)});
      const d=s-1.48;if(d<0)return;const g=1-ease((d-.4)/.4);C.copy(p).setY(.12);k.haze(C,clamp(d/.8),seed,1.1*size,dust,.75*g,k.lite?4:8);shed(k,p,d,seed+9,rock,.09,k.lite?6:11,1.8,4.8,{a:g});if(d<.6)k.cracks(D.copy(p).setY(.08),d/.6,seed,.95*size,gold,k.lite?4:6)}
  }
};
export default {
  id:'shihan',model:'models/shihan.glb',sound:'sounds/shihan.mp3',card:'art/shihan-1.jpg',icon:'art/shihan-spell.webp',focus:[50,30],stance:{size:[1.04,1.14,1.18],light:1.2},
  forms:[['The Warrior of Shihan',50,34],['The Warrior Set Free',50,32],['The Warrior in Gold and Stone',50,32]],
  data:{name:'The Warrior of Shihan',cost:3,realm:'moab',kinds:['guardian'],role:'hunter',range:3,hpMul:.95,atkMul:.95,vellum:'',look:['#6b6762','#ffc35a'],
    myth:'A warrior with a spear, carved in basalt in Moab more than three thousand years ago. The slab was found in pieces between Shihan and Dhiban. He is probably a god, but no writing gives his name.',
    ab:{name:'Long Spear',type:'strike',p:310,stun:1.2,txt:'Hurls his spear at one rival: {p} damage, and they are stunned for 1.2 seconds.'}},
  lore:['From a mason at Dhiban','My father told me to leave the old stone where it stood. I asked who the man was. He said the ones who knew are gone, and that the stone has never told anybody. I still set down my tools when I walk past.'],
  spell:[gold,'quill',null,.78],signature,
  sounds:{strike0:[0.05,0.5538],strike1:[0.6938,0.5206],hit0:[1.3044,0.2278],hit1:[1.6222,0.1728],cast:[1.885,1.9625],death:[3.9375,2.1],lands:0.78},
};
