// Asag, the demon whose children are stones. In Ninurta's Exploits (Lugal-e, ETCSL 1.6.2) the plants make him king, stones are born
// to him in the mountains, and he is so terrible to look at that the fish boil in the rivers.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {toss} from '../solids.js';
const {sin,cos}=Math,C=new Vector3(),H=new Vector3(),rock=0x8e7a60,dark=0x655847,moss=0x737340,steam=0xb9b3a6,lava=0xff6a2a;
const PILE=['spine_01','spine_02','head'],tone=i=>[rock,dark,0xa08c6e,rock,moss][i%5];
// A stone coming down at x,z: `u` 0 to 1 is the fall, then `s` seconds of lying where it broke, sinking as `a` goes to 0.
function fall(k,x,z,y,r,seed,u,s,a){
  const h=3.6*(1-u*u);if(a<.03||u<=0)return;const spin=seed+(u<1?u*5:5);
  C.set(x,y+h-(1-a)*r*1.2,z);toss('chip',C,r*(u<1?Math.min(1,u*4):1),spin,spin*.7,seed,tone(Math.floor(seed*3.1)));
}
// Boulders shouldering up out of the floor round whoever stands there, large and half buried
function heave(k,p,size,seed,up,gone,n,r0=.5){
  for(let i=0;i<n;i++){const j=seed+i*5.7,b=(i+.5*k.rand(j))/n*TAU,r=(r0+.18*k.rand(j+1))*size,rise=ease(clamp(up*1.5-.4*k.rand(j+2)))*gone,m=(.13+.13*k.rand(j+3))*size;if(rise<.03)continue;
    C.set(p.x+cos(b)*r,.04+m*(1.5*rise-1.05),p.z+sin(b)*r);toss('chip',C,m,j+rise*.5,j*1.7,j*.6,tone(i))}
}
const signature={
  col:lava,
  strike:{ // he brings his weight down, and the ground answers under the one he means
    recover:.6,life:.75,lands:{attack:.484,attack2:.484,attack3:.42,attack4:.552},
    pose(){},
    mark(k,e,t){
      const {size,seed,p}=e,s=t*.75,up=ease(clamp(s/.09)),gone=1-ease((s-.42)/.28),f=(1-clamp(t*1.6))**1.5,q=near(k,p);
      heave(k,p,size,seed,up,gone,k.lite?4:(e.crit?8:6));C.copy(p).setY(.08);if(s<.5)k.cracks(C,s/.5,seed,.75*size,e.crit?lava:0xd9a06a,k.lite?3:5);
      shed(k,p,s,seed,rock,.075,k.lite?4:8,1.7,4.8,{a:gone});C.copy(p).setY(.10);k.haze(C,clamp(s/.6),seed,.6*size,steam,.5*gone,k.lite?2:4);k.gleam(q,.34*size,e.crit?0xffd08a:lava,f*.6);
    }
  },
  cast:{ // Army of Stones: his children come when he calls, and they come from above
    recover:1.0,after:.75,life:1.35,lands:{cast:.80},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,to=e.to||p,pre=clamp(s/e.contact),after=s-e.contact;
      if(after<0){ // stones lift off the ground round him; the first shadow falls where they are going
        const n=k.lite?6:11;for(let i=0;i<n;i++){const j=seed+i*4.3,b=k.rand(j)*TAU+pre*1.4,u=ease(clamp(pre*1.5-.5*k.rand(j+1)));C.set(p.x+cos(b)*(.75+.3*k.rand(j+2))*size,.05+u*(.5+1.5*k.rand(j+3))*size+pre*pre*pre*2.2,p.z+sin(b)*(.75+.3*k.rand(j+2))*size);if(u>.02)toss('chip',C,(.05+.05*k.rand(j+4))*size*u,j+pre*4,j,pre*3,tone(i))}
        C.copy(p).setY(.08);k.floor(C,(.5+.6*pre)*size,lava,.45*pre*pre,6,s);C.copy(to).setY(.08);k.floor(C,(1.0-.4*pre)*size,lava,.55*pre*pre,7,s);return}
      if(after<.5){C.copy(p).setY(.08);k.cracks(C,after/.5,seed,1.0*size,lava,k.lite?4:6);k.haze(C,after/.5,seed,.9*size,steam,.5*(1-after/.5),k.lite?3:5)}
    },
    mark(k,e,t){ // on everyone it falls on
      const {size,seed,p}=e,s=t*1.35,gone=1-ease((s-1.0)/.32),n=k.lite?5:9;
      for(let i=0;i<n;i++){const j=seed+i*6.1,b=i/n*TAU*1.6+k.rand(j),r=(i?.24+.52*k.rand(j+1):0)*size,m=(i?.12+.11*k.rand(j+2):.30)*size,at=i*.045,u=clamp((s-at+.10)/.16);fall(k,p.x+cos(b)*r,p.z+sin(b)*r,i?m*.45:.75*size*(1-ease((s-.12)/.25))+m*.4,m,j,u,s-at,gone);
        if(u>=1&&s-at<.4&&i%3===0){H.set(p.x+cos(b)*r,.1,p.z+sin(b)*r);k.haze(H,(s-at)/.4,j,.45*size,steam,.6*(1-(s-at)/.4),2)}}
      heave(k,p,size,seed+40,ease(clamp(s/.14)),gone,k.lite?4:6,.72);C.copy(p).setY(.08);if(s<.7)k.cracks(C,s/.7,seed,1.05*size,lava,k.lite?4:7);
      shed(k,p,s,seed,rock,.085,k.lite?5:9,2.1,4.8,{a:gone});C.copy(p).setY(.12);k.haze(C,clamp(s/1.0),seed+3,.95*size,steam,.65*gone,k.lite?4:6);if(s<.3)k.gleam(near(k,p),.6*size,lava,(1-s/.3)**1.5*.9);
    }
  },
  hit:{T:.42,give:.22,life:.6, // it is like hitting a hill: chips, and a little steam
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,PILE,'z',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,rock,.06,7,1.4,4.8,{a:f});C.copy(e.p);k.haze(C,t,e.seed,.34*(e.size||1),steam,.35*f,2)}
  },
  death:{ // nothing holds the stones together any more
    T:2.2,gate:1.4,sink:1.8,drop:1.7,lands:1.25,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.2),{p,size,seed}=e;
      if(s<.7)shed(k,p,s,seed,rock,.07,7,1.3,4.8,{a:1-ease(s/.7)});
      const d=s-1.22;if(d<0)return;const g=1-ease((d-.5)/.4);C.copy(p).setY(.12);k.haze(C,clamp(d/.9),seed,1.25*size,steam,.8*g,k.lite?5:9);shed(k,p,d,seed+9,rock,.12,k.lite?7:12,1.9,4.8,{a:g});if(d<.6)k.cracks(C.setY(.08),d/.6,seed,1.1*size,lava,k.lite?4:6)}
  }
};
export default {
  id:'asag',model:'models/asag.glb',sound:'sounds/asag.mp3',card:'art/asag-1.jpg',icon:'art/asag-spell.webp',focus:[50,30],stance:{size:[1.05,1.22,1.20],light:1.25},
  forms:[['Asag',50,34],['Asag, Father of Stones',50,28],['Asag, the Mountain that Walks',50,30]],
  data:{name:'Asag',cost:4,realm:'sumer',kinds:['deathless'],role:'sorcerer',range:3,hpMul:1.08,atkMul:1.08,vellum:'',look:['#756c5e','#ff6a2a'],
    myth:'A demon of the mountains whose children are stones. In a Sumerian poem the plants name him king, and his stones raid the cities. He is so terrible to look at that the fish boil in the rivers.',
    ab:{name:'Army of Stones',type:'storm',p:260,r:1,stun:.8,txt:'Brings rocks down on its target and those beside it: {p} damage, and they are stunned for 0.8 seconds.'}},
  lore:['From a shepherd in the hill country','The stream was hot this morning, and the fish lay cooked along the bank. Then I counted the boulders on the slope. There were nine yesterday. I have not gone back to see how many there are now.'],
  spell:[lava,'wind',null,.80],signature,
  sounds:{strike0:[0.05,0.5192],strike1:[0.6592,0.5156],hit0:[1.2648,0.2948],hit1:[1.6496,0.2646],cast:[2.0042,1.9092],death:[4.0033,2.0743],lands:0.8},
};
