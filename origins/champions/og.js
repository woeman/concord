// Og, the last of the giants. His iron bed was shown at Rabbah, now Amman (Deuteronomy 3:11). In the Talmud (Berachot 54b) he
// tears up a mountain to drop on a camp, and carries it on his head.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {toss,stand} from '../solids.js';
const {sin,cos}=Math,C=new Vector3(),H=new Vector3(),rock=0x857868,dark=0x5c5348,pine=0x2f4524,dust=0xb8ab97,gold=0xffc46a;
const BACK=['spine_01','spine_02','head'];
// The mountain itself, its foot at x,y,z: solids.js has the rock and snow, and the trees stand round the rim
function mountain(k,x,y,z,r,seed,a=1){
  if(a<.03)return;C.set(x,y+.60*r,z);toss('crag',C,r,0,seed,0,0xffffff);if(k.lite)return;
  for(let i=0;i<13;i++){const j=seed+i*5.3,b=i/13*TAU+k.rand(j)*.4,q=r*(.80+.12*k.rand(j+1)),h=r*(.24+.14*k.rand(j+2)),X=x+cos(b)*q,Z=z+sin(b)*q;stand('chip',X,y+r*.70,Z,h*.34,h*.8,j,0,pine);stand('chip',X,y+r*.70+h*.65,Z,h*.24,h*.8,j+1,0,pine)}
}
const signature={
  col:gold,
  strike:{ // everything he carries comes down at once
    recover:.6,life:.75,lands:{attack:.57,attack2:.52,attack3:.48,attack4:.68},
    pose(){},
    mark(k,e,t){
      const {size,seed,p}=e,s=t*.75,gone=1-ease((s-.42)/.28),f=(1-clamp(t*1.7))**1.5,q=near(k,p);
      C.copy(p).setY(.08);if(s<.55)k.cracks(C,s/.55,seed,(e.crit?1.05:.80)*size,e.crit?gold:0xc9b592,k.lite?4:6);
      shed(k,p,s,seed,rock,.085,k.lite?5:10,1.7,4.8,{a:gone});C.copy(p).setY(.10);k.haze(C,clamp(s/.6),seed,.8*size,dust,.6*gone,k.lite?2:5);k.gleam(q,.36*size,e.crit?0xffe2a8:gold,f*.55);
    }
  },
  cast:{ // The Mountain
    recover:1.0,after:.85,life:1.5,lands:{cast:.95},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,to=e.to||p,pre=clamp(s/e.contact),after=s-e.contact;
      if(after<0){ // its shadow gathers on the one it is meant for, then it falls out of the sky
        C.copy(to).setY(.08);k.floor(C,(1.35-.45*pre)*size,dark,.75*pre*pre,8,s*.4);k.floor(C,(.95-.3*pre)*size,gold,.40*pre*pre,6,-s*.5);
        const u=clamp((s-(e.contact-.34))/.34);if(u>0)mountain(k,to.x,(1-u*u)*7.5*size,to.z,.74*size,seed);
        const n=k.lite?4:8;for(let i=0;i<n;i++){const j=seed+i*4.3,b=k.rand(j)*TAU,q=(.4+.5*k.rand(j+1))*size,h=pre*pre*(.25+.5*k.rand(j+2))*size;C.set(to.x+cos(b)*q,.04+h,to.z+sin(b)*q);if(pre>.2)toss('chip',C,.045*size,j+pre*3,j,pre*2,i%2?rock:dark)}
        return}
      if(after<.6){C.copy(to).setY(.08);k.cracks(C,after/.6,seed,1.45*size,gold,k.lite?5:8);k.haze(C,after/.6,seed,1.25*size,dust,.7*(1-after/.6),k.lite?4:8)}
    },
    mark(k,e,t){ // it stands there a moment, then breaks up and sinks
      const {size,seed,p}=e,s=t*1.5,a=1-ease((s-.55)/.45),jolt=s<.25?.05*sin(s*70)*(1-s/.25):0;
      mountain(k,p.x+jolt,-(1-a)*1.6*size,p.z,.74*size,seed,a);
      shed(k,p,s,seed,rock,.11,k.lite?7:13,2.3,4.8,{a:1-ease((s-.9)/.5)});C.copy(p).setY(.14);k.haze(C,clamp(s/1.2),seed+5,1.35*size,dust,.75*(1-ease((s-.6)/.7)),k.lite?5:9);if(s<.3)k.gleam(near(k,p),.75*size,0xffe2a8,(1-s/.3)**1.5*.9);
    }
  },
  hit:{T:.42,give:.22,life:.6,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,BACK,'z',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,rock,.05,6,1.3,4.8,{a:f});C.copy(e.p);k.haze(C,t,e.seed,.32*(e.size||1),dust,.35*f,2)}
  },
  death:{ // the last of them falls, and what he carried falls after him
    T:2.3,gate:1.6,sink:1.9,drop:1.7,lands:1.50,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.3),{p,size,seed}=e,d=s-1.36;if(d<0)return;const g=1-ease((d-.5)/.4);C.copy(p).setY(.12);k.haze(C,clamp(d/.9),seed,1.4*size,dust,.8*g,k.lite?5:9);shed(k,p,d,seed+9,rock,.09,k.lite?6:10,1.7,4.8,{a:g});if(d<.6)k.cracks(C.setY(.08),d/.6,seed,1.2*size,0xc9b592,k.lite?4:7)}
  }
};
export default {
  id:'og',model:'models/og.glb',sound:'sounds/og.mp3',card:'art/og-1.jpg',icon:'art/og-spell.webp',focus:[50,30],stance:{size:[1.10,1.24,1.30],light:1.2},
  forms:[['Og',50,30],['Og of the Iron Bed',50,28],['Og, who Carries the Mountain',50,30]],
  data:{name:'Og, the Last Giant',cost:5,realm:'moab',kinds:['deathless'],role:'juggernaut',range:1,hpMul:.90,atkMul:.90,vellum:'',look:['#857868','#ffc46a'],
    myth:'King of Bashan and the last of the giants. His iron bed, nine cubits long, was shown at Rabbah, which is now Amman. In a later tale he tears up a mountain to drop on his enemies, and carries it on his head.',
    ab:{name:'The Mountain',type:'storm',p:310,r:1,stun:1,txt:'Drops a mountain on his target: {p} damage to it and those beside it, and they are stunned for 1 second.'}},
  lore:['From the keeper of the storehouse at Rabbah','Visitors ask to see the bed. I let them lie on it, and their feet do not reach the middle. Then they laugh. They stop laughing when I show them that the iron is worn smooth, all the way to the end.'],
  spell:[gold,'wind',null,.95],signature,
  sounds:{strike0:[0.05,0.5969],strike1:[0.7369,0.5959],hit0:[1.4228,0.3275],hit1:[1.8403,0.3172],cast:[2.2476,2.1],death:[4.4376,2.1],lands:0.95},
};
