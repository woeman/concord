// The Sea-horse of Byblos: a winged sea-horse swims above a purple-shell on the silver coins of Byblos, 365 to 360 BC. No story of his
// is known, so none is told here. That he throws waves, and leaves a wake of purple, is Concord's invention. Waiting to be judged (Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,drift,clamp,ease} from './kit.js';
const {sin,cos,PI,abs}=Math,C=new Vector3(),H=new Vector3(),purple=0x9a3fc0,deep=0x3a1450,mid=0x6a2a86,rose=0xe08ad0,foam=0xfff0f6,gold=0xffc070;
const TAIL=['tail_3','tail_4','tail_5','tail_6','tail_7'],NECK=['neck_1','neck_2'];
const drops=(k,p,s,seed,n,power,a,col=purple)=>{for(let i=0;i<(k.lite?Math.ceil(n*.6):n);i++){const j=seed+i*5.3,b=k.rand(j)*TAU,v=(.4+1.1*k.rand(j+1))*power,r=(1.2+1.6*k.rand(j+2))*power,y=p.y+r*s-4.9*s*s;if(y<.08)continue;
  C.set(p.x+cos(b)*v*s,y,p.z+sin(b)*v*s);const z=s+.035;H.set(p.x+cos(b)*v*z,p.y+r*z-4.9*z*z,p.z+sin(b)*v*z);k.dash(C,H,.05,i%3?col:foam,1.2*a)}};
// The spiral of a purple-shell, drawn on the plane that faces us, with spines round its last turn
function shell(k,p,size,grow,f,turn=0){const T=2.6*TAU,at=(o,u)=>{const b=turn+u*T,r=.40*size*u**1.3;return on(k,o,p,cos(b)*r,sin(b)*r)};
  k.curve((o,v)=>at(o,v*grow),.11*size,mid,.8*f,k.lite?20:34,0,0,k.smoke);k.curve((o,v)=>at(o,v*grow),.045*size,rose,1.1*f,k.lite?18:30);
  for(let i=0;i<9;i++){const u=1-i*.042;if(u>grow)continue;const b=turn+u*T,r=.40*size*u**1.3;k.dash(on(k,k.a,p,cos(b)*r,sin(b)*r),on(k,k.b,p,cos(b+.12)*(r+.17*size),sin(b+.12)*(r+.17*size)),.055*size,i%2?foam:rose,1.1*f)}}
// A breaking wave, seen from the side it runs to: X where its front stands, dir the way it goes, across z
function wave(k,X,z,dir,h,back,s,a){for(let l=0;l<3;l++){const zz=z+(l-1)*.26,q=(.98-.17*l)*h;
  k.curve((at,u)=>at.set(X-dir*(back*(1-u)-.06*l)+dir*(u>.8?.16*sin((u-.8)/.2*PI):0),.08+q*(u<.80?ease(u/.80)**2:1-.9*(u-.80))+.05*sin(u*13-s*16+l),zz+.05*sin(u*9+l+s*7)),(.32-.05*l)*Math.max(.7,h),l?(l>1?foam:purple):mid,a*(l?.72:.95),14,5,s*1.6+l,l?k.glow:k.smoke)}}

const signature={
  col:purple,
  strike:{ // a wave from one wing, a wave from the other, the hooves, the tail: the clip does the moving
    recover:.6,life:.6,lands:{attack:.44,attack2:.44,attack3:.53,attack4:.55},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.3,q=ease(t*6),s=n%2?1:-1,col=e.crit?gold:purple;
      if(n===2)for(const m of [-1,1]){const x=m*.17*size;k.curve((at,v)=>{const b=PI*(1.18+.0)+v*PI*1.64;return on(k,at,p,x+cos(b)*.14*size,sin(b)*-.16*size)},.085*size,col,1.2*f,12);k.curve((at,v)=>{const b=PI*1.18+v*PI*1.64;return on(k,at,p,x+cos(b)*.14*size,sin(b)*-.16*size)},.030*size,foam,1.4*f,12)}      // two hoof-prints
      else for(let i=0;i<3;i++){const r=(.50-.11*i)*size*(.7+.4*q),a0=(n===3?-.4:s*.5)+i*.16;k.curve((at,v)=>{const b=a0+(v-.5)*2.5*q+(s>0?PI:0);return on(k,at,p,cos(b)*r-s*.12*size,sin(b)*r*.8)},(.16-.04*i)*size,i?(i>1?foam:rose):mid,(i?1.1:.9)*f,14,0,0,i?k.glow:k.smoke)}
      drops(k,p,t*.6,seed,k.lite?6:11,.95,f,col);k.gleam(p,.36*size,col,f*.55);k.floor(e.p,(.25+.5*ease(t*2))*size,purple,f*.6,7,t);
    }
  },
  cast:{ // Purple Wake: he goes down the row like a breaking sea, and leaves it dyed
    recover:1.05,after:1.0,life:.8,lands:{cast:.80},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.6)/.4);
      k.floor(p,1.0*size*ease(pre*1.3),purple,.6*(1-ease(after/.5)),7,s*.8);
      if(after<0){ // the sea draws back to him, turning like a shell
        for(let i=0;i<(k.lite?7:14);i++){const j=seed+i*4.1,u=(k.rand(j)+s*1.7)%1,b=k.rand(j+1)*TAU+u*3.2,r=(1-u)*1.05*size+.15;C.set(p.x+cos(b)*r,.10+.5*u*u*size,p.z+sin(b)*r);k.gleam(C,.09*size,i%3?rose:foam,sin(u*PI)*pre)}
        for(let i=0;i<2;i++)k.curve((at,v)=>{const b=seed+i*PI+v*TAU*1.1+s*5,r=(.95-.55*v)*size*(1.1-.3*pre);return at.set(p.x+cos(b)*r,.09+.35*v*pre*size,p.z+sin(b)*r)},.13*size,i?rose:purple,.85*pre,18,5,s*2);
      }
      const go=clamp((s-e.contact*.62)/(e.contact*.38));
      if(go>0&&after<.12){const q=ease(go),f=1-ease(after/.12);k.curve((at,v)=>{const u=v*q;at.lerpVectors(p,to,u);at.y=.12+.55*sin(u*PI*.9)*size;return at},.30*size,mid,.9*f,14,5,s*2,k.smoke);k.curve((at,v)=>{const u=v*q;at.lerpVectors(p,to,u);at.y=.16+.62*sin(u*PI*.9)*size;return at},.12*size,foam,f,14,5,s*3)}
      if(after<0||gone<=0)return;
      const run=ease(after/.44)*3.7,high=(1.1-.6*ease((after-.15)/.6))*ease(after/.10)*size;
      for(const d of [-1,1]){const X=to.x+d*run;wave(k,X,to.z,d,high,Math.min(run,1.5),s,gone);
        for(let i=0;i<(k.lite?3:7);i++){const j=seed+i*3.3+d,u=(k.rand(j)+s*2.3)%1;C.set(X+d*(.1+.25*u),.3+high*(.5+.5*k.rand(j+1))-.5*u*u,to.z+(k.rand(j+2)-.5)*.9);k.gleam(C,.075,foam,(1-u)*gone)}}
      for(let i=-3;i<=3;i++){const x=i*1.05;if(abs(x-to.x)>run)continue;C.set(x,.1,to.z);k.floor(C,.74,deep,.75*gone,8,i+s*.2,k.smoke);k.floor(C,.66,purple,.50*gone,7,s+i)}      // the dye stays a moment longer than the water
      k.lamp(C.copy(to).setY(.5),purple,gone*1.1);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=1-ease((t-.45)/.55);shell(k,p,1.15*size,ease(t*3.5),f,seed+t*1.2);drops(k,e.p,t*.7,seed,k.lite?8:16,1.25,f);k.gleam(p,.42*size,rose,(1-t)**1.5*.8)}
  },
  hit:{T:.44,give:.8,life:.6, // spray, and a scale or two
    pose(t,o,h){const s=bump(t)*h.power;bend(o,TAIL,'y',.05*s*h.side);bend(o,NECK,'z',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.5)/.5);drops(k,e.p,t*.6,e.seed,9,.95,f);k.floor(e.p,(.25+.45*ease(t*1.4))*(e.size||1),purple,(1-t)*.5,7,t)}
  },
  death:{ // he lies down, and the sea comes in and takes him
    T:1.95,gate:1.35,sink:1.5,drop:1.9,lands:1.36,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;if(s<.6)drops(k,p,s,seed,8,1.1,1-ease(s/.6));
      const d=s-1.36;if(d<0)return;const g=1-ease((d-.34)/.25),run=ease(d/.5);k.floor(p,(.35+.95*run)*size,deep,.85*g,8,seed,k.smoke);
      for(let i=0;i<3;i++)k.floor(p,(.2+(1.1-.25*i)*((run+i*.33)%1))*size,i?purple:foam,g*.6*(1-((run+i*.33)%1)),7,s+i);C.copy(p).setY(.15);drops(k,C.clone(),d,seed+5,k.lite?8:14,1.2,g);drift(k,p,d,seed,.8*size,.9*size,8,foam,g*.6,.4)}
  }
};
export default {
  id:'seahorse',model:'models/seahorse.glb',sound:'sounds/seahorse.mp3',card:'art/seahorse-1.jpg',icon:'art/seahorse-spell.webp',focus:[42,26],stance:{size:[.95,1.12,1.20],light:1.0},
  forms:[['Foal of the Tide',42,26],['The Sea-horse of Byblos',42,26],['The Prow of Byblos',42,26]],
  data:{name:'Sea-horse of Byblos',cost:2,realm:'phoenicia',kinds:['winged'],role:'hunter',range:2,hpMul:.93,atkMul:.93,vellum:'',look:['#6a2a86','#fff0f6'],
    myth:'A winged sea-horse swims above a murex shell, the source of purple dye, on silver coins of Byblos struck about 365 BC. What story he belonged to is not known.',
    ab:{name:'Purple Wake',type:'row',p:120,stun:.4,txt:'Surges down its target’s row: {p} damage and a short stun to each.'}},
  lore:['Harbour dues','One horse, front half. One fish, back half. The customs house of Byblos has no line for this. The owner asks to be taxed on the average. The Faculty has ruled that he is a ship, on the grounds that he has begun to dress as one.'],
  spell:[purple,null,null,.60],signature,
  sounds:{strike0:[.05,.5285],strike1:[.6685,.524],hit0:[1.2826,.2798],hit1:[1.6524,.2979],cast:[2.0403,2.0987],death:[4.229,2.1],lands:.60},
};
