// The phoenix of Arabia. Herodotus (2.73) heard in Egypt that it was red and gold and shaped like an eagle, and that when its father died it
// packed him in an egg of myrrh and carried him out of Arabia to the temple of the sun. He says he does not believe it.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,near,bend,falling,shed,clamp,ease} from './kit.js';
import {toss,lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),D=new Vector3(),U=new Vector3(),W=new Vector3(),fire=0xff7a1e,gold=0xffc65a,deep=0xc8301a,myrrh=0x8a5630,ash=0x6d5f58;
const SPINE=['chest','neck_1','neck_2'];
// One tongue of fire: broad at the foot, bent by its own wind, h tall. t runs from 0 to 1 while it lives.
function tongue(k,x,y,z,h,w,seed,s,f){if(f<=.02)return;const a=TAU*k.rand(seed),b=s*7+seed;const path=(q,v)=>q.set(x+cos(a)*.16*h*v*v+sin(b+v*4.5)*.09*h*v,y+h*v,z+sin(a)*.16*h*v*v+cos(b*.9+v*4)*.09*h*v);k.curve(path,w,deep,.7*f,9);k.curve(path,w*.62,fire,1.1*f,9);if(!k.lite)k.curve((q,v)=>path(q,v*.62),w*.32,gold,1.3*f,7)}
function ring(k,p,r,h,n,seed,s,f){for(let i=0;i<n;i++){const a=i/n*TAU+seed,j=seed+i*3.1,u=(s*1.6+k.rand(j))%1,g=f*sin(PI*Math.min(1,u*1.15));tongue(k,p.x+cos(a)*r*(.8+.35*k.rand(j+1)),.04,p.z+sin(a)*r*(.8+.35*k.rand(j+1)),h*(.6+.7*k.rand(j+2))*(.5+.5*u),.13*h,j,s,g)}}
function sparks(k,p,s,seed,n,r,h,f){for(let i=0;i<n;i++){const j=seed+i*5.3,a=TAU*k.rand(j),u=(s*(.7+.6*k.rand(j+1))+k.rand(j+2))%1;C.set(p.x+cos(a+u*2)*r*(.4+.7*u),p.y+h*u,p.z+sin(a+u*2)*r*(.4+.7*u));k.gleam(C,.05+.04*k.rand(j+3),i%3?fire:gold,f*(1-u))}}
function plumes(k,p,s,seed,n,reach,f){for(let i=0;i<n;i++){const j=seed+i*7.7,a=TAU*k.rand(j),q=reach*(.5+.5*k.rand(j+1))*(1-Math.exp(-2.4*s)),y=p.y+(.9*k.rand(j+2)+.25)*s*2.2-2.1*s*s;if(y<.05||f<=0)continue;C.set(p.x+cos(a)*q,y,p.z+sin(a)*q);const t=s*(3+4*k.rand(j+3))+a;D.set(cos(a+t),sin(t*.7)*.6,sin(a+t)).normalize();U.set(-D.z,.2,D.x).normalize();W.crossVectors(D,U).normalize();U.crossVectors(W,D);lay('feather',C,D,U,W,.25*f,.16*f,i%2?0xb23a22:0xd98a2e)}}
const signature={
  col:fire,
  strike:{ // a wing that is partly fire: where it lands, something catches
    recover:.62,life:.6,lands:{attack:.44,attack2:.44,attack3:.40,attack4:.55},
    pose(){},
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.2,s=t*.6;
      for(let i=0;i<(k.lite?3:5);i++){const j=seed+i*2.9,a=TAU*k.rand(j),r=.20*size;tongue(k,p.x+cos(a)*r,p.y-.22*size,p.z+sin(a)*r,(.42+.35*k.rand(j+1))*size*(.6+.6*ease(t*4)),.15*size,j,s,f)}
      k.gleam(p,.46*size,e.crit?gold:fire,f);k.sparks(p,s,seed,gold,.85,k.lite?6:11);plumes(k,p,s,seed,k.lite?1:3,.7,1-ease((t-.6)/.4))}
  },
  cast:{ // Egg of Myrrh: the egg goes up alight, comes down on the target and breaks, and everything near it burns
    recover:1.0,after:1.45,life:.8,lands:{cast:.99},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.75)/.6);
      if(after<0){const u=ease(clamp((pre-.28)/.72)),q=.5+.5*pre;C.lerpVectors(p,to,u);C.y=.7*size+2.4*size*sin(PI*Math.min(1,.12+u*.88))*(1-.25*u)-.45*size*u;if(pre>.2){const r=.21*size*ease((pre-.2)*6);toss('chip',C,r,s*3+seed,s*2,seed,myrrh);k.gleam(C,.60*size*q,fire,1.0*q);for(let i=1;i<6;i++){const v=clamp((pre-.28-i*.035)/.72),w=ease(v);D.lerpVectors(p,to,w);D.y=.7*size+2.4*size*sin(PI*Math.min(1,.12+w*.88))*(1-.25*w)-.45*size*w;k.gleam(D,(.40-.05*i)*size,i%2?deep:fire,.55*(1-i/7))}}
        k.floor(to,(.4+.5*pre)*size,fire,.35*pre,6,s);return}
      C.set(to.x,.1,to.z);const f=gone*clamp(1.3-after*.4);
      if(after<.5){const g=(1-after/.5)**1.5;D.set(to.x,.45*size,to.z);k.gleam(D,(1.0+.7*ease(after*4))*size,gold,1.1*g)}
      ring(k,to,(.35+.75*ease(after/.3))*size,1.05*size,k.lite?6:11,seed,after,f);ring(k,to,.30*size,1.55*size,k.lite?3:5,seed+40,after,f);
      sparks(k,C,after,seed,k.lite?6:14,1.1*size,2.1*size,f);shed(k,C,after,seed,myrrh,.09*size,k.lite?6:11,2.4,4.8,{a:1-ease((after-.6)/.3)});
      if(after<.8){k.cracks(C,after/.8,seed,1.2*size,fire,k.lite?5:8);k.floor(C,(.5+1.1*ease(after/.3))*size,fire,(1-after/.8)*.8,8,after)}
      k.haze(C.setY(.5*size),clamp(after/1.2),seed,1.15*size,ash,.42*gone,k.lite?3:6);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3;k.gleam(p,.62*size,gold,f*1.1);k.sparks(p,t*.6,seed,fire,1.1,k.lite?7:13)}
  },
  hit:{T:.42,give:.3,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.035*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);plumes(k,e.p,t*.55,e.seed,k.lite?2:4,.8,f);sparks(k,e.p,t*.55,e.seed,k.lite?3:7,.4,.8,f);k.sparks(e.p,t*.45,e.seed,fire,.6,6)}
  },
  death:{ // he comes down, the fire takes him, and it is not the end of him
    T:2.0,gate:1.35,sink:1.5,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;
      if(s<.8)plumes(k,p,s,seed,k.lite?3:6,1.0,1-ease(s/.8));
      const d=s-1.10;if(d<0)return;const g=ease(d/.15)*(1-ease((d-.55)/.35));C.copy(p).setY(.05);ring(k,C,.45*size,1.0*size,k.lite?5:9,seed,d,g);ring(k,C,.15*size,1.5*size,k.lite?2:4,seed+30,d,g);D.copy(p).setY(.1);sparks(k,D,d,seed,k.lite?6:14,.8*size,2.0*size,g);
      D.copy(p).setY(.3*size);k.gleam(D,1.0*size,fire,.7*g);k.haze(D,clamp(d/.9),seed,1.0*size,ash,.5*g,k.lite?4:7);k.floor(p,(.4+.7*ease(d/.4))*size,fire,.5*g,6,d)}
  }
};
export default {
  id:'phoenix',model:'models/phoenix.glb',sound:'sounds/phoenix.mp3',card:'art/phoenix-1.jpg',icon:'art/phoenix-spell.webp',focus:[50,24],stance:{size:[1.78,1.78,2.35],light:1.2},
  // each star is a figure of its own (forms.js)
  forms:[['The Phoenix of Arabia',50,24],['The Phoenix on the Nest',50,24],['The Phoenix Burning',50,28]],
  data:{name:'The Phoenix of Arabia',cost:5,realm:'sheba',kinds:['deathless'],role:'sorcerer',range:3,hpMul:.9,atkMul:.9,vellum:'',look:['#a8342a','#ffb347'],
    myth:'Herodotus was told in Egypt of a red and gold bird, shaped like an eagle, that comes from Arabia once in five hundred years. It brings its dead father to the temple of the sun, sealed in an egg of myrrh. Herodotus did not believe it. The fire is a later story.',
    ab:{name:'Egg of Myrrh',type:'storm',p:270,r:1,stun:.5,txt:'Drops a burning egg of myrrh on its target: {p} to it and everything beside it, and a short stun.'}},
  lore:['Customs declaration','One egg, solid myrrh, very heavy. Contents: my father. Purpose of journey: burial. Length of stay: brief, then five hundred years. The officer asked whether the egg was commercial. It is not.'],
  spell:[fire,null,null,.99],signature,
  sounds:{"strike0":[0.05,0.5108],"strike1":[0.6508,0.5125],"hit0":[1.2533,0.2625],"hit1":[1.6059,0.26],"cast":[1.9559,2.1],"death":[4.1459,2.1],lands:.99},
};
