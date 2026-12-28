// The Ziz. In Bava Batra 73b travellers on a ship see a bird standing in water that only reaches its ankles, and take the sea for shallow.
// A voice tells them that a carpenter's axe fell in there seven years ago and has not yet touched the bottom. Elsewhere its wings hide the sun.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,near,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),D=new Vector3(),U=new Vector3(),W=new Vector3(),day=0xffd890,rim=0xffa63c,night=0x24355e,dusk=0x5a78b8,sea=0x6fb6c4,foam=0xe6f2f0;
const SPINE=['chest','neck_1','neck_2','neck_3'];
// Water thrown up from a spot: drops that rise, slow and fall, and a ring running outward.
function splash(k,p,s,seed,n,r,h,f){if(f<=0)return;for(let i=0;i<n;i++){const j=seed+i*4.3,a=TAU*k.rand(j),v=.5+.6*k.rand(j+1),y=.06+(2.6*v*s-4.2*s*s)*h;if(y<.05)continue;C.set(p.x+cos(a)*r*v*(.3+2.2*s),y,p.z+sin(a)*r*v*(.3+2.2*s));k.gleam(C,(.05+.05*k.rand(j+2))*r*1.3,i%3?sea:foam,.8*f)}k.floor(p,r*(.4+2.0*ease(s*1.6)),sea,.5*f,5,s)}
function plumes(k,p,s,seed,n,reach,f){for(let i=0;i<n;i++){const j=seed+i*7.7,a=TAU*k.rand(j),q=reach*(.5+.5*k.rand(j+1))*(1-Math.exp(-2.2*s)),y=p.y+(.9*k.rand(j+2)+.3)*s*2-1.7*s*s;if(y<.05||f<=0)continue;C.set(p.x+cos(a)*q,y,p.z+sin(a)*q);const t=s*(3+4*k.rand(j+3))+a;D.set(cos(a+t),sin(t*.7)*.6,sin(a+t)).normalize();U.set(-D.z,.2,D.x).normalize();W.crossVectors(D,U).normalize();U.crossVectors(W,D);lay('feather',C,D,U,W,.27*f,.16*f,i%2?0xe2bd7c:0x3c5480)}}
// The sun going out: a dark disc slides over a bright one until only a thin ring of light is left.
function eclipse(k,p,r,u,s,f){if(f<=.02)return;k.gleam(p,r*2.5,day,.95*f*(1-u)**.8);
  const slide=(1-ease(u))*1.8*r;C.copy(p).addScaledVector(k.right,slide).addScaledVector(k.up,slide*.35).addScaledVector(k.view,.12);
  k.smoke.tile(C,k.right,k.up,r*1.22,r*1.22,0x070b1a,f*clamp(u*3),8,0);k.smoke.tile(C,k.right,k.up,r*1.12,r*1.12,0x0b1228,f*clamp(u*3),8,0);
  if(u>.3)for(let i=0,n=k.lite?2:3;i<n;i++){const o=i/n*TAU/6,wide=i===1;for(let j=0;j<3;j++)k.curve((q,v)=>{const a=(j+v)*TAU/3+o;q.copy(p).addScaledVector(k.view,.14).addScaledVector(k.right,cos(a)*r*1.02).addScaledVector(k.up,sin(a)*r*1.02)},(wide?.55:.10)*r,i?rim:0xfff0c4,(wide?.6:.9)*(u-.3)/.7*f,14)}
  if(u>.5)for(let i=0;i<(k.lite?7:12);i++){const a=i/12*TAU+.3,l=r*(.45+.5*k.rand(i*3.3))*(u-.5)*2*(.85+.15*sin(s*7+i));k.curve((q,v)=>{const m=r*1.08+l*v;q.copy(p).addScaledVector(k.right,cos(a)*m).addScaledVector(k.up,sin(a)*m)},.05*r,day,.55*f,4)}}
const signature={
  col:rim,
  strike:{ // a bill like a spear, or a wing; and everything he does splashes
    recover:.62,life:.6,lands:{attack:.44,attack2:.44,attack3:.40,attack4:.55},
    pose(){},
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3,s=t*.6;k.gleam(p,.42*size,e.crit?day:rim,f);k.sparks(p,s,seed,day,.8,k.lite?5:9);D.copy(e.p).setY(.05);splash(k,D,s,seed,k.lite?5:10,.5*size,.55,f);plumes(k,p,s,seed,k.lite?1:3,.7*size,1-ease((t-.6)/.4))}
  },
  cast:{ // Blot Out the Sun: it stands above the field for a moment, bright, and then a wing goes across it
    recover:1.0,after:1.35,life:.8,lands:{cast:.99},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,p,to,seed}=e,u=clamp(s/e.contact),after=s-e.contact,f=ease(clamp(u*3.2))*(1-ease((after-.75)/.55));
      D.lerpVectors(p,to,.5);D.y=2.1+.3*size;const Q=D.clone();
      eclipse(k,Q,.44*size,clamp((u-.35)/.65),s,f);
      if(after>0){const g=(1-after/1.3);if(g>0){C.set(Q.x,.06,Q.z);k.haze(C.setY(.35),clamp(after/1.3),seed,2.6*size,0x101a36,.46*g,k.lite?4:8);C.set(Q.x,.05,Q.z);k.floor(C,(.8+3.4*ease(after/.45))*size,dusk,.75*g,7,after)}plumes(k,Q,after*.8,seed,k.lite?5:11,2.6*size,1-ease((after-.9)/.4))}
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.2;C.copy(p);k.gleam(C,.55*size,dusk,f*.9);k.haze(p,t,seed,.7*size,night,.55*f,k.lite?2:4);k.curve((q,v)=>{const a=v*TAU;q.copy(p).addScaledVector(k.right,cos(a)*.42*size*(1-.3*t)).addScaledVector(k.up,sin(a)*.42*size*(1-.3*t))},.03*size,rim,f,18)}
  },
  hit:{T:.42,give:.3,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);plumes(k,e.p,t*.55,e.seed,k.lite?2:4,.8,f);k.sparks(e.p,t*.45,e.seed,day,.5,5)}
  },
  death:{ // a very tall thing falls into its own water
    T:2.0,gate:1.35,sink:1.5,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<.8)plumes(k,p,s,seed,k.lite?3:5,1.0,1-ease(s/.8));const d=s-1.22;if(d<0)return;const g=1-ease((d-.5)/.35);W.copy(p).setY(.05);const at=W.clone();splash(k,at,d,seed,k.lite?10:22,1.1*size,1.5,g);splash(k,at,d*.8,seed+60,k.lite?4:9,.6*size,2.1,g);shed(k,at.setY(.2),d,seed,0x8f7c62,.06*size,k.lite?4:8,1.6,4.8,{a:g});k.haze(at,clamp(d/.9),seed,1.1*size,0xa8c4cc,.45*g,k.lite?3:6)}
  }
};
export default {
  id:'ziz',model:'models/ziz.glb',sound:'sounds/ziz.mp3',card:'art/ziz-1.jpg',icon:'art/ziz-spell.webp',focus:[50,24],stance:{size:[1.60,1.72,2.45],light:1.15},
  move:'ground', // a wader, and at three stars its legs are towers: it fights from its square
  // each star is a figure of its own (forms.js)
  forms:[['The Ziz, Taken for a Heron',50,24],['The Ziz, New from the Egg',50,24],['The Ziz, Head among the Stars',50,24]],
  data:{name:'The Ziz',cost:4,realm:'israel',kinds:['winged'],role:'sorcerer',range:3,hpMul:.86,atkMul:.86,vellum:'',look:['#3c5480','#ffd890'],
    myth:'In the Talmud, travellers on a ship see a bird standing in water up to its ankles, with its head in the sky. They think the sea is shallow and want to bathe. A voice warns them: an axe fell in here seven years ago, and it has not reached the bottom yet.',
    ab:{name:'Blot Out the Sun',type:'blind',p:145,miss:.5,dur:3,txt:'Spreads a wing over the sun: every rival takes {p} and misses half its blows for 3 seconds.'}},
  lore:['Notice to bathers','The water here looks shallow because of the bird. It is not shallow. The bird is large. One axe, dropped seven years ago, is still on its way down. The owner may stop asking.'],
  spell:[rim,null,null,.99],signature,
  sounds:{"strike0":[0.05,0.5718],"strike1":[0.7118,0.5453],"hit0":[1.3471,0.2496],"hit1":[1.6867,0.2549],"cast":[2.0316,2.1],"death":[4.2216,2.1],"lands":0.99},
};
