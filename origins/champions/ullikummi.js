// Ullikummi, the man of basalt: blind, deaf, and growing. The Song of Ullikummi is Hurrian, kept in Hittite (CTH 345). He was set on
// the shoulder of Ubelluri, grew an acre every month until he reached the sky, and the gods sent for the old copper blade that had
// once cut heaven from earth, to cut him loose at the feet.
import {Vector3} from 'three';
import {bump,swell} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,post,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),ice=0x86dcf0,stone=0x36434b,pale=0x74868f,dust=0x6b7780,copper=0xffa066;
const SPINE=['spine_01','spine_02','spine_03'];
// Posts of basalt round a point. `r0` how far out, `h` how tall, `up` 0 to 1 how far they have grown.
function grove(k,p,seed,n,r0,h,up,a,wide=.10,arc=TAU,from=0){
  if(k.lite)n=Math.ceil(n*.65);
  for(let i=0;i<n;i++){const j=seed+i*4.7,b=from+arc*(i+.5*k.rand(j))/n,r=r0*(.86+.28*k.rand(j+1)),q=ease(clamp(up*1.5-.5*k.rand(j+2))),x=p.x+cos(b)*r,z=p.z+sin(b)*r,y=h*(.45+.75*k.rand(j+3))*q,w=wide*(.8+.5*k.rand(j+4));
    post(k,x,z,y,w,j);for(let m=0;m<2;m++){const c=b+1.9+m*2.6*k.rand(j+5)+m;post(k,x+cos(c)*w*1.75,z+sin(c)*w*1.75,y*(.42+.34*k.rand(j+6+m)),w*.95,j+9+m,m?0x4b565e:0x65727a)} // they stand in threes, shoulder to shoulder
    if(y>.05){C.set(x,.10,z);k.gleam(C,w*2.6,ice,a*.32)}}
}
const signature={
  col:ice,
  strike:{ // the ground answers for him
    recover:.7,life:.7,
    pose(p,o){const back=swell(p,0,.62,.78,1),go=swell(p,.80,1,1.12,1.95);o.y=.02*back-.03*go;bend(o,SPINE,'x',-.02*back+.03*go)},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,up=ease(t*6),sink=1-ease((t-.55)/.45),f=(1-t)**1.3;
      grove(k,e.p,seed,4,.36*size,.55*size,up*sink,sink,.075*size,PI*1.2,e.heading-PI*.6);
      C.copy(e.p).setY(.12);k.cracks(C,t,seed,.7*size,ice,k.lite?3:4);k.haze(C,t,seed,.55*size,dust,.5,4);k.gleam(p,.40*size,ice,f*.6);shed(k,e.p,t*.65,seed,stone,.07,7,1.5,4.8,{a:1-ease((t-.7)/.3)});
    }
  },
  cast:{ // An Acre a Month: he grows, and nobody beside him can look at anything else
    recover:1.1,after:1.25,life:.7,lands:{cast:.83},
    pose(p,o){const down=swell(p,0,.5,.72,.98),up=swell(p,.80,1.06,1.6,2);o.y=-.03*down+.05*up;o.scale=1},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.80)/.20);
      if(after<0){C.copy(p).setY(.12);k.floor(p,(.4+.7*pre)*size,ice,pre*.6,7,s);for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*3.3,u=(k.rand(j)+s*1.6)%1,b=k.rand(j+1)*TAU,r=(1.15-.8*u)*size;C.set(p.x+cos(b)*r,.09,p.z+sin(b)*r);k.gleam(C,.09*size,ice,sin(u*PI)*pre)}return}
      const up=ease(after/.34),r=.98*size;
      grove(k,p,seed,k.lite?7:9,r,.48*size,up*gone,gone,.088*size);                     // a ring of columns shoulders up round him
      C.copy(p).setY(.12);if(after<.7)k.cracks(C,after/.7,seed,1.5*size,ice,k.lite?5:8);
      k.haze(C,clamp(after/1.1),seed,1.35*size,dust,.6*gone,k.lite?4:8);k.floor(p,(.5+1.5*ease(after/.5))*size,ice,(1-clamp(after/.75))*.8,7,s);k.floor(p,1.25*size,ice,gone*.45,4,s*.3);
      for(let i=0;i<3;i++){const u=clamp(after*1.35-i*.16);if(u<=0||u>=1)continue;const y=.1+1.5*size*u,q=(.52-.12*u)*size;k.curve((at,v)=>{const b=v*TAU+i;return at.set(p.x+cos(b)*q,y,p.z+sin(b)*q)},.045*size,ice,sin(u*PI)*.85,18)} // each line is a month
      joint(e,'spine_02',H,.7).addScaledVector(k.view,.2*size);k.gleam(H,.55*size,ice,swell(after,0,.12,.3,.8)*.8);k.lamp(H,ice,gone*.8);
    }
  },
  hit:{T:.42,give:.15,life:.6,
    pose(t,o,h){const s=bump(t,.14)*h.power;o.rz=.012*s*h.side},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,stone,.06,8,1.5,4.8,{a:f});shed(k,e.p,t*.6,e.seed+31,pale,.035,4,1.3,4.8,{a:f});k.sparks(e.p,t*.5,e.seed,ice,.7,8)}
  },
  death:{ // the old copper blade goes through at the ankles
    T:1.6,gate:1.05,sink:1.15,drop:1.9,lands:1.19,
    pose(q,o,F,t){},
    draw(k,e,t){const s=falling(e,t,1.6),{p,size,seed}=e,cut=ease(s/.13),f=1-ease((s-.12)/.42);
      if(f>0){const w=.95*size;C.copy(p).setY(.20*size);on(k,H,C,-w+2*w*cut,.05*size*(2*cut-1));const a=C.clone().addScaledVector(k.right,-w);a.y-=.05*size;k.dash(a,H,.16*size,copper,1.3*f);k.dash(a,H,.045*size,k.pearl,1.6*f);k.gleam(H,.26*size,copper,f*(1-cut*.4));k.sparks(C,s*.8,seed,copper,1.0,14)}
      const d=s-.90;if(d<0)return;const g=1-ease((d-.42)/.26);C.copy(p).setY(.12);k.haze(C,clamp(d/.8),seed,1.4*size,dust,.85*g,k.lite?6:10);shed(k,p,d,seed,stone,.11,k.lite?8:14,2.1,4.8,{a:g});shed(k,p,d,seed+31,pale,.055,7,1.8,4.8,{a:g});if(d<.6)k.cracks(C,d/.6,seed,1.05*size,ice,k.lite?4:6)}
  }
};
export default {
  id:'ullikummi',model:'models/ullikummi.glb',sound:'sounds/ullikummi.mp3',card:'art/ullikummi-1.jpg',icon:'art/ullikummi-spell.webp',focus:[52,20],stance:{light:1.9},
  data:{name:'Ullikummi',cost:5,realm:'headwaters',kinds:['guardian'],role:'bulwark',range:1,vellum:'',look:['#36434b','#86dcf0'],hpMul:1.05,atkMul:.9,
    myth:'The man of basalt in a Hurrian song kept by the Hittites. Blind and deaf, he grew an acre every month until he stood against the sky, and the gods cut him loose at the feet with the blade that once parted heaven from earth.',
    ab:{name:'An Acre a Month',type:'taunt',p:560,r:2,dur:3,txt:'Grows: shields itself for {p}, and nearby rivals must attack it for 3 seconds.'}},
  lore:['Growth and development','Height, week one: a cubit. Month one: an acre. The goddess of love went down to sing to him, dressed in her best. A wave explained to her that he was deaf, and also blind. We have all had a week like that.'],
  spell:[ice,null,null,.62],signature,
  sounds:{strike0:[.05,.4817],strike1:[.6217,.4349],hit0:[1.1465,.2764],hit1:[1.513,.2352],cast:[1.8382,1.789],death:[3.7172,1.9943],lands:.62},
};
