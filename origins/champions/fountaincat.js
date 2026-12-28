// The Fountain Leopard: spotted big cats carved at Qasr al-Abd, Iraq al-Amir, between about 200 and 175 BC, to pour water from their mouths.
// The palace belonged to the Tobiads, a Jewish family, long after Moab. No story of the cats is known, so none is told here: that one of
// them comes out of its own water is Concord's invention. Waiting to be judged (Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,drift,clamp,ease} from './kit.js';
const {sin,cos,PI,abs}=Math,C=new Vector3(),H=new Vector3(),M=new Vector3(),water=0x7fc4cf,pale=0xe4fbff,deep=0x23606c,rose=0xd9a08c,gold=0xffc46a;
const SPINE=['spine_01','spine_02','chest'],TAIL=['tail_2','tail_3','tail_4','tail_5'];
const drops=(k,p,s,seed,n,power,a)=>{for(let i=0;i<(k.lite?Math.ceil(n*.6):n);i++){const j=seed+i*5.3,b=k.rand(j)*TAU,v=(.4+1.1*k.rand(j+1))*power,r=(1.2+1.7*k.rand(j+2))*power,y=p.y+r*s-4.9*s*s;if(y<.07)continue;
  C.set(p.x+cos(b)*v*s,y,p.z+sin(b)*v*s);const z=s+.035;H.set(p.x+cos(b)*v*z,p.y+r*z-4.9*z*z,p.z+sin(b)*v*z);k.dash(C,H,.045,i%3?water:pale,1.2*a)}};
// Rings going out over still water, n of them, u from 0 to 1
function rings(k,p,r,u,n,a){for(let i=0;i<n;i++){const q=clamp(u*1.35-i*.16);if(q<=0||q>=1)continue;k.curve((at,v)=>{const b=v*TAU,w=r*ease(q)*(1+.02*sin(b*5+i*2));return at.set(p.x+cos(b)*w,.075,p.z+sin(b)*w)},.040*(1-q)+.015,i%2?water:pale,a*(1-q),k.lite?22:38)}}
// Four claws drawn down through p, each a line of thrown water with a bright edge
function claws(k,p,size,turn,t,col){const q=ease(t*7),f=(1-t)**1.4;for(let i=0;i<4;i++){const o=(i-1.5)*.17,L=(.50-.07*abs(i-1.5))*size;
  const at=(v,out)=>{const y=(1-2*v*q)*L,x=o*size+.13*size*(1-(y/L)**2);return on(k,out,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))};
  k.curve((A,v)=>at(v,A),.13*size*(1-.4*t),deep,.85*f,11,0,0,k.smoke);k.curve((A,v)=>at(v,A),.05*size,col||pale,1.35*f,11)}}

const signature={
  col:water,
  strike:{ // a paw, the other, his teeth, and both forepaws from above: the clip does the moving
    recover:.55,life:.55,lands:{attack:.43,attack2:.43,attack3:.46,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?gold:0;
      if(n===2)for(const m of [-1,1])for(let i=0;i<3;i++){const s=1-ease(t*9),x=(i-1)*.20*size,y=m*(.10+.34*s-.05*abs(i-1))*size;k.curve((at,v)=>on(k,at,p,x*(1-.2*v),y+m*(.20-.30*v)*size),(.10-.03*(i===1))*size,i===1?col||water:col||pale,1.2*f,7)}
      else if(n===3)for(const m of [-1,1]){on(k,M,p,m*.24*size,0);claws(k,M,1.0*size,m*.16,t,col)}
      else claws(k,p,1.15*size,n?-.62:.62,t,col);
      drops(k,e.p,t*.55,seed,n===3?14:9,1.0,1-ease((t-.6)/.4));k.gleam(p,.34*size,col||water,f*.65);if(n===3){C.copy(e.p).setY(.06);rings(k,C,.9*size,t,3,.8)}
    }
  },
  cast:{ // From Still Water: a pool opens under him and goes quiet, another opens under his prey, and he comes up out of that one
    recover:1.0,after:1.4,life:.75,lands:{cast:1.07},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.85)/.5);
      const old=1-ease((after-.1)/.5),R=.92*size;
      if(old>0){C.copy(p).setY(.05);k.floor(C,R*.92*ease(pre*2.2),0x0b5d78,.30*old,6,seed);rings(k,C,R*.95,(pre*1.6)%1,2,.45*old*(1-ease((pre-.45)/.15)));if(pre>.62)rings(k,C,R*1.35,clamp((pre-.62)/.38),2,.5*old)}
      const there=ease(clamp((pre-.30)/.4))*gone;
      if(there>.02){C.copy(to).setY(.05);k.floor(C,R*there,0x1d87a3,.5*gone,6,seed+2);if(after<0)rings(k,C,R*there,(s*1.9)%1,2,.6)}
      if(after<0){const go=clamp((pre-.70)/.30);if(go>0){ // the water he pulls after him as he goes over
          for(let j=0;j<4;j++){const w=(j-1.5)*.17*size,tail=clamp((go-.45)/.8);k.curve((at,v)=>{const u=tail+(ease(go)-tail)*v;at.lerpVectors(p,to,u);const nx=-(to.z-p.z),nz=to.x-p.x,L=Math.hypot(nx,nz)||1;at.x+=nx/L*w*(1+.4*sin(u*8+j));at.z+=nz/L*w;at.y=.12+(1.15-.12*j)*sin(u*PI)*size*.8;return at},(j===1?.20:.10)*size,[water,pale,water,deep][j],(j===3?.7:1)*(1-.3*go),k.lite?12:20)}
          C.copy(p).setY(.1);drops(k,C.clone(),go*e.contact*.3,seed,k.lite?8:14,1.3,1-go*.5)}return}
      if(gone<=0)return;
      // the crown of water that stands up round him where he comes down
      const up=sin(PI*clamp(after/.62));if(up>.02){const n=k.lite?9:16;for(let i=0;i<n;i++){const b=i/n*TAU+.2*k.rand(seed+i),h=(.75+.55*k.rand(seed+i*2))*size*up,r=(.62+.35*clamp(after/.62))*size;k.curve((at,v)=>{const q=r*(1+.42*v*v);return at.set(to.x+cos(b)*q,.06+h*(v-.25*v*v),to.z+sin(b)*q)},(.17-.05*(i%2))*size,i%3?water:pale,.95*(1-.35*clamp(after/.62)),8,0,0,i%3===2?k.smoke:k.glow)}}
      C.copy(to).setY(.35);if(after<.9)drops(k,C.clone(),after,seed+3,k.lite?14:26,1.7,1-ease((after-.55)/.35));C.copy(to).setY(.05);rings(k,C,1.55*size,after/.95,4,1.1*gone);
      drift(k,to,after,seed,.9*size,.7*size,k.lite?5:9,pale,.5*gone,.1);k.lamp(C.copy(to).setY(.7),water,gone*(after<.3?1.5:.8));
    },
    mark(k,e,t){const p=near(k,e.p),{size}=e;for(const m of [-1,1]){on(k,M,p,m*.26*size,.04*size);claws(k,M,1.35*size,m*.30,t,0)}k.gleam(p,.6*size,pale,(1-t)**1.5*.9)}
  },
  hit:{T:.42,give:.4,life:.55, // chips of pink stone and a splash
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.035*s*h.side);bend(o,TAIL,'y',.08*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,rose,.045,5,1.3,4.6,{a:f});drops(k,e.p,t*.55,e.seed+4,7,.95,f)}
  },
  death:{ // the water stops, he lies down, and what was left in him runs out over the floor
    T:2.0,gate:1.4,sink:1.6,drop:1.9,lands:1.40,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<.55)drops(k,p,s,seed,8,1.1,1-ease(s/.55));const d=s-1.40;if(d<0)return;const g=1-ease((d-.32)/.26),q=ease(d/.4);C.copy(p).setY(.05);k.floor(C,1.05*size*q,0x1d87a3,.45*g,6,seed);rings(k,C,1.3*size,d/.55,3,.9*g);shed(k,p,d,seed+7,rose,.05,k.lite?4:7,1.2,4.8,{a:g})}
  }
};
export default {
  id:'fountaincat',model:'models/fountaincat.glb',sound:'sounds/fountaincat.mp3',card:'art/fountaincat-1.jpg',icon:'art/fountaincat-spell.webp',focus:[50,24],stance:{size:[1.0,1.16,1.32],light:1.0},
  forms:[['The Dry Fountain',50,24],['The Fountain Leopard',50,24],['The Palace Cat',50,24]],
  data:{name:'Fountain Leopard',cost:2,realm:'moab',kinds:['trickster'],role:'assassin',range:1,mana:80,hpMul:.86,atkMul:.86,vellum:'',look:['#c98a76','#7fc4cf'],
    myth:'Spotted big cats were carved at Qasr al-Abd, in Jordan, about 200 to 175 BC, to pour water from their mouths. The palace was built by the Tobiads, a Jewish family, long after the kingdom of Moab. What the cats meant to them is not recorded.',
    ab:{name:'From Still Water',type:'leap',p:170,stun:.4,txt:'Springs out of still water at the furthest rival: {p} damage and a short stun.'}},
  lore:['Plumbing','The palace has reported a fault. The left-hand fountain is running well, but in the wrong room. The engineer followed the wet pawprints as far as the kitchens. He advises that nobody turn it off.'],
  spell:[water,null,null,.62],signature,
  sounds:{strike0:[.05,.5083],strike1:[.6483,.519],hit0:[1.2573,.3009],hit1:[1.6482,.2745],cast:[2.0127,2.0967],death:[4.1994,2.1],lands:1.07}, // his own, from forge/voices/fountaincat.py
};
