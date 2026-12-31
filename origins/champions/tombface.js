// The Face over the Door. Human faces, some with snakes about them, and imaginary beings are carved above tomb doors at Hegra (Mada'in
// Salih, 1st century), and writing on many of those tombs warns off anyone who would open, sell or share them. What the faces meant is
// not known. That one climbs down and walks, and all that it does to its rivals, is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {lay,stand} from '../solids.js';
const {sin,cos,PI,atan2}=Math,C=new Vector3(),H=new Vector3(),X=new Vector3(),Y=new Vector3(),Z=new Vector3();
const amber=0xffa040,gold=0xffcf7a,rose=0xb0603c,cream=0xc9a074,wine=0x7a3628,tooth=0xb8935c,power=0x6fb4ff,ROCK=[rose,cream,wine],SPINE=['hips'];
// Jaws that shut on a place: two teeth from above and two from below, along the angle b
function bite(k,p,b,size,q,fade){
  if(fade<.04)return;const c=cos(b),s=sin(b);
  for(let i=0;i<4;i++){const top=i<2?1:-1,side=i%2?1:-1,x=side*.13*size,y=top*(.42-.28*q)*size;C.copy(p).addScaledVector(k.right,x*c-y*s).addScaledVector(k.up,x*s+y*c);
    X.copy(k.right).multiplyScalar(top*s).addScaledVector(k.up,-top*c).normalize();Z.copy(k.view);Y.crossVectors(Z,X).normalize();Z.crossVectors(X,Y);lay('fang',C,X,Y,Z,.29*size*fade,.080*size*fade,tooth)}
}
// PRIVATE V2 · stone mass barely yields. The head comes round first,
// then serpent carvings gather toward the old strike; no new hit or jump.
function monument(p,o,a,full){
  const win=(l,r,h,t)=>ease(clamp((p-l)/(r-l)))*(1-ease(clamp((p-h)/(t-h))));
  const look=win(.08,.58,1.12,1.90),turn=win(.04,.42,.60,.96),thrust=win(.48,.98,1.05,1.68);
  const side=(a.n||0)%2?1:-1;
  o.y-=.032*look;o.z+=.028*thrust;o.rx+=.035*thrust;
  // A heavier searching turn which resolves toward the target before contact.
  o.turn('head','y',side*(full?.18:.10)*turn);o.turn('head','x',.10*look-.070*thrust);
  const count=(o.f?.star||1)===3?13:(o.f?.star===2?7:2);
  for(let i=0;i<count;i++){
    const start=.27+.055*(i%3), gather=win(start,.76,1.06,1.73),q=(full?.19:.12)*gather;
    o.turn('sn_'+i+'_1','x',q*.45);
    o.turn('sn_'+i+'_1','y',side*.055*gather*(1-thrust));
    o.turn('sn_'+i+'_2','x',q);
    o.turn('sn_'+i+'_3','x',-q*.34+.025*thrust);
    o.turn('sn_'+i+'_jaw','x',.065*thrust);
  }
  if(full&&o.f?.star>1){
    const door=.075*thrust;
    o.turn('door_L','y',door);o.turn('door_R','y',-door);
  }
}
const signature={
  col:amber,
  strike:{ // the snakes of one side, then the other, then the whole weight of him, then every snake at once
    recover:.6,life:.6,lands:{attack:.506,attack2:.506,attack3:.529,attack4:.506},
    pose(p,o,a){monument(p,o,a,false);},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,fade=1-ease((t-.5)/.4),g=1-ease((t-.65)/.35);
      if(n===2){C.copy(e.p).setY(.09);if(t<.8)k.cracks(C.clone(),t/.8,seed,.95*size,amber,k.lite?4:7);shed(k,e.p,t*.6,seed,rose,.085,k.lite?6:10,1.9,5,{a:g});shed(k,e.p,t*.6,seed+7,cream,.055,6,1.5,4.6,{a:g});k.haze(C.setY(.14),clamp(t*1.1),seed,.8*size,0x9a7050,.6*g,k.lite?4:6)}
      else{const m=n===3?3:n+1>1?2:2;for(let i=0;i<m;i++){const j=seed+i*3.7,d=i*.07,q=ease((t-d)*11);on(k,H,p,(i-(m-1)/2)*.42*size*(n===1?-1:1),(k.rand(j)-.5)*.35*size);if(t>d)bite(k,H.clone(),(k.rand(j+1)-.5)*1.1+(n===1?-.5:.5),.9*size,q,fade)}shed(k,e.p,t*.58,seed,ROCK[n%3],.045,5,1.2,4.6,{a:g})}
      k.gleam(p,.36*size,e.crit?gold:amber,f*.75);k.sparks(p,t*.5,seed,gold,.55,k.lite?4:8);
    }
  },
  cast:{ // No Trespass: he looks at one of them, his door opens, and a door of stone shuts in front of them. What power they had goes in at his
    recover:1.05,after:1.3,life:.7,lands:{cast:1.0},
    pose(p,o,a){monument(p,o,a,true);},
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,c=e.contact,pre=clamp(s/c),after=s-c,gone=1-ease((after-.80)/.28),dx=e.p.x-to.x,dz=e.p.z-to.z,l=Math.hypot(dx,dz)||1,ux=dx/l,uz=dz/l;
      joint(e,'head',H,1.2);const hx=H.x-ux*.38,hy=H.y+.10,hz=H.z-uz*.38,look=clamp((s-c*.55)/(c*.42));
      k.floor(e.p,.9*size*ease(pre*1.5),amber,.5*pre*(1-ease((after-.6)/.4)),6,s*.5);
      if(look>0&&after<.55)for(let i=-1;i<2;i+=2){const ox=-uz*i*.075,oz=ux*i*.075,a=(1-ease((after-.15)/.35));k.curve((at,v)=>{const u=v*ease(look);return at.set(hx+ox+(to.x-hx)*u,hy+(to.y+.35-hy)*u,hz+oz+(to.z-hz)*u)},(.075+.05*look)*size,i>0?amber:gold,1.1*look*a,10)}
      if(look>0)k.gleam(C.set(hx,hy,hz),.5*size*look,amber,.9*look*(1-ease(after/.6)));
      const rise=ease(clamp((s-c*.70)/(c*.22)))*gone; // the two leaves come up out of the floor, standing open, and shut as he lands the look
      if(rise>.03){const w=.44*size,h=.98*size,open=(1-ease(clamp((after+.10)/.14)))*1.85+.05*sin(after*46)*Math.exp(-after*11)*(after>0),bx=to.x+ux*.60*size,bz=to.z+uz*.60*size;
        for(let m=-1;m<2;m+=2){const qx=-uz*m,qz=ux*m,vx=-qx*cos(open)+ux*sin(open),vz=-qz*cos(open)+uz*sin(open);stand('door',bx+qx*w,-h*(1-rise),bz+qz*w,w*.985,h,atan2(-vz,vx),0,m>0?0xd08c60:0xc27c54);stand('column',bx+qx*w*1.10,-h*(1-rise),bz+qz*w*1.10,.10*size,h*1.10,.5,0,0xdcae80)}
        if(after>0){const a=(1-ease((after-.75)/.3));for(let i=0;i<2;i++)k.curve((at,v)=>at.set(bx+ux*.09,.05+h*v*rise,bz+uz*.09),(.05+.06*i)*size,i?amber:gold,a*(i?.7:1.3),6);C.set(bx,.10,bz);if(after<.5){k.haze(C,clamp(after/.5),seed,.8*size,0xa87a58,.6,k.lite?4:6);k.cracks(C.clone().setY(.08),after/.5,seed,.8*size,amber,k.lite?3:5)}}}
      if(after>0&&gone>0){ // their power, drawn off
        const a=gone*ease(after*5);for(let i=0;i<3;i++){const o=seed+i*2.1;k.curve((at,v)=>{const b=v*5+s*7+o,r=.20*size*sin(v*PI);return at.set(to.x+(hx-to.x)*v-uz*cos(b)*r,to.y+.4+(hy-.4-to.y)*v+.75*size*sin(v*PI)+sin(b)*r,to.z+(hz-to.z)*v+ux*cos(b)*r)},.075*size,i?power:0xd6ecff,a*.9,18)}
        for(let i=0;i<(k.lite?5:10);i++){const j=seed+i*3.3,v=(k.rand(j)+after*(1.1+.5*k.rand(j+1)))%1,b=v*5+s*7+i,r=.24*size*sin(v*PI);C.set(to.x+(hx-to.x)*v-uz*cos(b)*r,to.y+.4+(hy-.4-to.y)*v+.75*size*sin(v*PI)+sin(b)*r,to.z+(hz-to.z)*v+ux*cos(b)*r);k.gleam(C,.10*size,power,sin(v*PI)*a*1.2)}
        k.lamp?.(C.copy(to).setY(.8),power,gone*.8)}
      else if(gone<=0&&after<1.32){C.copy(to).setY(.1);}
      if(after>.80)shed(k,C.set(to.x+ux*.6*size,.45*size,to.z+uz*.6*size),after-.80,seed,rose,.075,k.lite?6:11,1.3,5,{a:1-ease((after-1.12)/.18)});
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3;k.gleam(p,.7*size,power,f);k.sparks(p,t*.7,seed,power,.9,k.lite?6:12)}
  },
  hit:{T:.46,give:.45,life:.6, // sandstone: it chips, and the dust hangs
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.02*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,rose,.055,6,1.2,4.8,{a:f});shed(k,e.p,t*.6,e.seed+4,cream,.04,4,1.4,4.6,{a:f});k.haze(near(k,e.p),clamp(t),e.seed,.3,0xb08660,.35*f,3)}
  },
  death:{ // he goes over like a wall, and the light goes out behind the door
    T:2.05,gate:1.45,sink:1.5,drop:1.95,lands:1.22,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.05),{p,size,seed}=e,d=s-1.20;if(d<0){shed(k,p,s-.2,seed+2,cream,.05,4,.7,4.6,{a:1-ease((s-.8)/.3)});return}
      const g=1-ease((d-.42)/.30);C.copy(p).setY(.12);k.haze(C,clamp(d/.75),seed,1.35*size,0xa87a58,.85*g,k.lite?6:10);shed(k,p,d,seed+9,rose,.10,k.lite?7:13,2.0,5,{a:g});shed(k,p,d,seed+5,cream,.06,6,1.6,5,{a:g});if(d<.55)k.cracks(C.clone().setY(.08),d/.55,seed,1.2*size,amber,k.lite?4:7);
      for(let i=0;i<5;i++){const j=seed+i*2.7,u=clamp((d-.05*i)/.75);if(u<=0||u>=1)continue;C.set(p.x+(k.rand(j)-.5)*.6*size,.3+1.5*u*size,p.z+(k.rand(j+1)-.5)*.6*size);k.gleam(C,.09*size,power,sin(u*PI)*.9)}} // what it had taken goes free
  }
};
export default {
  id:'tombface',model:'models/tombface.glb',sound:'sounds/tombface.mp3',card:'art/tombface-1.jpg',icon:'art/tombface-spell.webp',focus:[50,40],stance:{size:[.90,1.12,1.24],light:1},
  forms:[['A Face in a Fallen Stone',50,46],['The Face over the Door',50,38],['The Tomb That Walks',50,34]],
  data:{name:'The Face over the Door',cost:2,realm:'nabataeans',kinds:['deathless'],role:'hexer',range:3,vellum:'',look:['#b0603c','#ffa040'],
    myth:'At Hegra, in today’s Saudi Arabia, Nabataean masons carved human faces and imaginary beings over the doors of tombs. Nobody knows what they meant. Writing on the tombs curses anyone who opens them without the right.',
    ab:{name:'No Trespass',type:'silence',p:170,stun:.6,txt:'A door of stone shuts on its target: {p} damage, a short stun, and its power drained away.'}},
  lore:['Notice, cut in stone','This tomb is private. It is not to be opened, sold, let, shared or borrowed. The fine is payable to the god, the king and the governor, in that order. The face is not decoration. The face is how we will know.'],
  spell:[amber,null,null,.58],signature,
  sounds:{strike0:[.05,.5529],strike1:[.6929,.5632],hit0:[1.3461,.228],hit1:[1.6641,.2546],cast:[2.0087,1.9322],death:[4.0309,2.0987],lands:.65}, // his own, from forge/voices/tombface.py
};
