// The Shamir. In the Talmud (Gittin 68a) King Solomon must build the Temple without iron, and the shamir, a creature no bigger than a barley grain, splits the
// stones for him. Some tellers make it a worm and some a stone. Its size at three stars, and the tower, are Concord's.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),D=new Vector3(),K=new Vector3(),light=0x49f26a,white=0xdcffd2,deep=0x14a83a,sand=0xd8a066,dust=0xa88458;
const BITS=[0xd8a066,0xc48a52,0xe8bf8c];
// One straight cut, thin as a hair and brighter in the middle; it opens from one end to the other
function slit(k,p,size,turn,t,len=1.){
  const grow=ease(t*6),f=1-ease((t-.35)/.65),c=cos(turn),s=sin(turn);
  for(const [w,col,a] of [[.20,deep,.55],[.085,light,1.],[.030,white,1.5]])k.curve((at,v)=>{const x=(-.62+1.24*v*grow)*size*len;return on(k,at,p,x*c,x*s)},w*size*(1-.4*t),col,a*f,8);
}
const signature={
  col:light,
  strike:{ // two bites, a cut drawn across, and a blow from its full height
    recover:.55,life:.5,lands:{attack:.52,attack2:.52,attack3:.55,attack4:.65},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4;
      slit(k,p,size,[.6,-.6,.04,PI/2][n],t,n>1?1.35:1);if(e.crit||n===3)slit(k,p,size*.8,[-.6,.6,1.1,.1][n],t);
      if(n===3){C.copy(e.p).setY(.05);k.floor(C,(.35+.8*ease(t*2))*size,light,f*.7,4,t);k.haze(C,t,seed,.8*size,dust,.55*f,k.lite?3:6)}
      k.gleam(p,.30*size,light,f*.8);k.sparks(p,t*.5,seed,white,.7,k.lite?3:6);shed(k,e.p,t*.5,seed,BITS[n%3],.05,5,1.2,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Cuts Any Stone: a line of light goes across, and what it crossed is held in a block of cuts
    recover:.95,after:1.3,life:.7,lands:{cast:.86},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.86)/.14);
      joint(e,'jaw',H,1.);D.copy(to).setY(.62*size);
      if(after<0){k.gleam(H,.34*size*pre,light,pre*.9);k.gleam(H,.14*size*pre,white,pre*1.2);k.floor(p,.95*size*ease(pre*1.2),light,.45*pre,4,s*.4);
        for(let i=0;i<(k.lite?3:7);i++){const j=seed+i*4.7,u=(k.rand(j)+s*1.4)%1,b=k.rand(j+1)*TAU,r=(1-u)*.62*size;C.set(H.x+cos(b)*r,H.y+(k.rand(j+2)-.5)*r*1.6,H.z+sin(b)*r);k.dash(C,K.lerpVectors(C,H,.22),.035*size,i%2?light:white,sin(u*PI)*pre)}
        return}
      if(after<.30){ // the line itself, from its mouth and swept over them
        const q=after/.30,a=sin(clamp(q*1.05)*PI)**.5,w=(q-.5)*1.5*size;K.set(-(to.z-p.z),0,to.x-p.x).normalize();C.copy(D).addScaledVector(K,w);C.y=.18+.85*q*size;
        for(const [r,col,b] of [[.26,deep,.5],[.11,light,1.],[.04,white,1.7]])k.dash(H,C,r*size,col,b*a);k.gleam(C,.45*size,light,a);k.sparks(C,after,seed,white,.9,k.lite?5:9)}
      const g=ease(after/.22)*gone,r=.52*size,h=1.18*size; // a cube of light with them inside it: the shape it leaves everything in
      if(g>0){const spin=.35+after*.25,at=(i,y,o)=>{const b=spin+i*PI/2+PI/4;return o.set(to.x+cos(b)*r*1.41,y,to.z+sin(b)*r*1.41)},rise=ease((after-.10)/.25);
        for(let i=0;i<4;i++){for(const y of [.05,.05+h*rise]){at(i,y,C);at(i+1,y,K);k.dash(C,K,.075*size,light,.9*g);k.dash(C,K,.026*size,white,1.3*g)}at(i,.05,C);at(i,.05+h*rise,K);k.dash(C,K,.075*size,light,.9*g*rise)}
        k.floor(C.copy(to).setY(.05),r*1.5,light,.55*g,4,spin);k.lamp(C.setY(.7),light,.8*g)}
      if(after<.6){shed(k,to,after,seed,BITS[0],.075,k.lite?5:9,1.6,4.6,{a:1-ease((after-.35)/.25)});k.haze(C.copy(to).setY(.1),clamp(after/.6),seed,1.1*size,dust,.6*(1-after/.6),k.lite?4:7)}
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;slit(k,p,1.5*size,.12,t,1.2);slit(k,p,1.2*size,1.45,clamp(t*1.1-.08));k.gleam(p,.6*size,light,(1-t)**1.4);k.sparks(p,t*.6,seed,white,1.,k.lite?6:10)}
  },
  hit:{T:.42,give:.4,life:.5, // it rings like a glass, and stone flies
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,['head'],'z',.10*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.5,e.seed,BITS[e.seed*7&1],.055,6,1.3,4.6,{a:f});C.copy(e.p);k.gleam(C,.3*e.size,light,.7*(1-t)**2)}
  },
  death:{ // the stones come down, and its light goes out through them
    T:2.05,gate:1.35,sink:1.6,drop:1.9,lands:1.30,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.05),{p,size,seed}=e;
      if(s>.45&&s<1.2)shed(k,p,s-.45,seed,sand,.07,k.lite?5:9,1.6,4.6,{a:1-ease((s-.9)/.3)});
      const d=s-1.12;if(d<0)return;const g=1-ease((d-.45)/.3);C.copy(p).setY(.1);k.haze(C,clamp(d/.8),seed,1.4*size,dust,.9*g,k.lite?6:10);k.floor(C,(.4+1.0*ease(d/.5))*size,light,(1-clamp(d/.6))*.7,4,d*.4);
      for(let i=0;i<(k.lite?3:6);i++){const j=seed+i*3.1,b=k.rand(j)*TAU,r=(.2+.5*k.rand(j+1))*size,y=(.15+1.5*ease(d/.8)*(.5+k.rand(j+2)))*size;C.set(p.x+cos(b)*r,y,p.z+sin(b)*r);k.gleam(C,.09*size,i%2?light:white,g)}}
  }
};
export default {
  id:'shamir',model:'models/shamir.glb',sound:'sounds/shamir.mp3',card:'art/shamir-1.jpg',icon:'art/shamir-spell.webp',focus:[50,40],stance:{size:[1.20,1.10,1.06],light:1.},
  forms:[['The Worm on the Split Stone',50,45],['Emerald Among Its Blocks',50,35],['The Tower It Is Cutting',45,35]],
  data:{name:'The Shamir',cost:1,realm:'israel',kinds:['serpent'],role:'trapper',range:1,hpMul:1.22,atkMul:1.15,vellum:'',look:['#4fd86a','#d8a066'],
    myth:'King Solomon wanted the Temple built with no sound of iron. The Talmud tells of the shamir, no bigger than a grain of barley, that split the stones for him. Some say it was a worm, some a stone.',
    ab:{name:'Cuts Any Stone',type:'strike',p:180,stun:1.1,txt:'Draws one line of light through its target: {p} damage, and it is held in place, stunned for 1.1 seconds.'}},
  lore:['Mason, third year','No hammers, he said. No chisels, no axes. We laughed. Then the foreman opened a lead box packed with barley bran, and put something very small on the stone, and we all stood back.'],
  spell:[light,null,null,.86],signature,
  sounds:{strike0:[0.05,0.551],strike1:[0.691,0.5427],hit0:[1.3237,0.3097],hit1:[1.7234,0.3031],cast:[2.1165,1.8757],death:[4.0823,2.0253],lands:0.86},
};
