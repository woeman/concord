// The Dog of Tyre: Melqart's dog bit a sea snail on the beach and came back with a purple mouth, and that is how the dye was found. Pollux
// tells it, in the 100s AD, many centuries after Tyre was already selling the cloth. That his bite marks people is Concord's own.
// Waiting to be judged (Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,quill,clamp,ease} from './kit.js';
const {sin,cos,PI,abs}=Math,C=new Vector3(),H=new Vector3(),M=new Vector3(),dye=0xb03fc4,glow=0xe58cff,deep=0x5b1668,wine=0x7d2391,shell=0xf1dcb0,gold=0xffc46a,bone=0xfff2da;
const SPINE=['spine_01','spine_02','chest'],TAIL=['tail_2','tail_3','tail_4','tail_5'],EARS=['ear_L_1','ear_R_1'];
// Two rows of teeth that shut on p and stay a moment
function jaws(k,p,size,t,col,turn=0,n=5){
  const shut=ease(t*11),f=1-ease((t-.5)/.5),R=.44*size,open=(1-shut)*.42*size;
  for(const m of [1,-1]){
    const base=(u,by=0)=>{const x=u*R*(1+by),y=m*(open+(.07+by*.5)*size+R*.36*(1-u*u)*(1-.65*shut));return on(k,H,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))};
    for(let i=0;i<n;i++){const u=(i-(n-1)/2+(m>0?.25:-.25))/((n-1)/2+.3);quill(k,base(u),turn-m*PI/2+u*m*.22,(abs(u)>.4&&abs(u)<.8?.36:.25)*size,.105*size,bone,f,'fang')}
    k.curve((at,v)=>at.copy(base(v*2-1,.05)),.17*size,wine,.95*f,16,0,0,k.smoke);k.curve((at,v)=>at.copy(base(v*2-1,.12)),.05*size,col||glow,1.1*f,16);
  }}
// Dye on the floor, spreading, with the coil of a murex shell in it
function stain(k,p,r,t,a,seed){if(a<.02)return;const q=ease(t*3.2);C.copy(p).setY(.055);k.floor(C,r*1.05*q,dye,.75*a,6,seed);
  for(let i=0;i<(k.lite?6:11);i++){const b=i*2.4+seed,d=r*q*(.55+.6*k.rand(seed+i));C.set(p.x+cos(b)*d,.05,p.z+sin(b)*d);k.floor(C,r*(.10+.16*k.rand(seed+i*3)),wine,.8*a,1)}
  for(const [w,c] of [[.10,dye],[.035,glow]])k.curve((at,v)=>{const b=seed+v*TAU*2.6,d=r*q*(.10+.86*v**1.4);return at.set(p.x+cos(b)*d,.07,p.z+sin(b)*d)},w*(c===dye?1:1.1),c,a,k.lite?26:46)}

const signature={
  col:dye,
  strike:{ // bite, bite, both paws, and the pounce: the clip does the moving
    recover:.5,life:.5,lands:{attack:.423,attack2:.423,attack3:.47,attack4:.66},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?gold:glow;
      if(n===2)for(const m of [-1,1])for(let i=0;i<3;i++)k.curve((at,v)=>on(k,at,p,(m*.24+(i-1)*.13-m*.10*v)*size,(.42-.84*v*ease(t*8))*size),(.10-.02*abs(i-1))*size*(1-t*.5),i===1?col:dye,f,9);
      else jaws(k,p,size*(n===3?1.05:.74),t,e.crit?gold:0,[.22,-.22,0,0][n],5);
      k.gleam(p,.32*size,col,f*.7);shed(k,e.p,t*.5,seed,n===3?wine:deep,.055,n===3?11:7,1.3,3.2,{a:1-ease((t-.6)/.4)});
    }
  },
  cast:{ // Purple Bite: he drops, is a streak of dye across the floor, and is behind them with his mouth shut
    recover:.9,after:1.5,life:.8,lands:{cast:.65},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.95)/.5),go=clamp((s-e.contact*.60)/(e.contact*.40));
      if(gone<=0)return;
      const x=to.x-p.x,z=to.z-p.z,L=Math.hypot(x,z)||1,nx=-z/L,nz=x/L,old=1-ease((after-.25)/.5);
      if(old>0){C.copy(p).setY(.06);k.floor(C,.75*size*ease(pre*1.6),dye,.7*old,6,s*.6);}
      if(after<0)for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*4.7,u=(k.rand(j)+s*1.7)%1,b=k.rand(j+1)*TAU,r=(.75-.55*u)*size;C.set(p.x+cos(b)*r,.07+.5*u*u*size,p.z+sin(b)*r);k.gleam(C,.08*size,i%3?dye:glow,sin(u*PI)*pre)}
      if(go>0&&old>0)for(let j=0;j<4;j++){ // the streak, and three paths of wet pawprints' worth of dye beside it
        const w=(j-1.5)*.15*size,tail=clamp((after-.02)/.35);k.curve((at,v)=>{const u=tail+(Math.max(tail,ease(go))-tail)*v,b=sin(u*PI)*(.16*sin(u*9+j*2)+(j-1.5)*.10);return at.set(p.x+x*u+nx*(w+b),.10+(j===1?.45:.22)*sin(u*PI)*size,p.z+z*u+nz*(w+b))},(j===1?.22:.11)*size,[dye,glow,dye,wine][j],old*(j===1?1.1:.9),k.lite?14:24)}
      if(after<0)return;
      stain(k,to,.98*size,after/1.2,gone,seed);
      C.copy(to).setY(.55*size);if(after<.6)shed(k,C,after,seed+3,wine,.085,k.lite?10:18,1.9,3.4,{a:1-ease((after-.35)/.25)});
      if(after<.45){const q=ease(after/.45);k.curve((at,v)=>{const b=v*TAU;return at.set(to.x+cos(b)*1.35*q*size,.09,to.z+sin(b)*1.35*q*size)},.20*(1-q)+.03,glow,1-q,k.lite?22:36)}
      for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*6.1,u=clamp(after*1.1-.05*i);if(u<=0||u>=1)continue;const b=i*2.4,r=(.35+.35*k.rand(j))*size;C.set(to.x+cos(b)*r,.12+1.1*u*size,to.z+sin(b)*r);k.gleam(C,.10*size*(1-u),i%2?glow:dye,sin(u*PI)*gone)} // the mark, still coming off them
      k.lamp(C.copy(to).setY(.8),dye,gone*(after<.3?1.5:.8));
    },
    mark(k,e,t){const p=near(k,e.p),{size}=e;jaws(k,p,1.25*size,t,0,0,6);k.gleam(p,.6*size,glow,(1-t)**1.6*.9);k.sparks(p,t*.6,e.seed,dye,.9,k.lite?6:10)}
  },
  hit:{T:.38,give:.4,life:.5, // a few drops of dye
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.05*s*h.side);bend(o,TAIL,'y',.10*s*h.side);bend(o,EARS,'z',.14*s*h.side)},
    draw(k,e,t){shed(k,e.p,t*.5,e.seed,e.seed*7&1?wine:deep,.05,7,1.3,3.2,{a:1-ease((t-.6)/.4)})}
  },
  death:{ // he lies down on his side, and the dye runs out under him
    T:1.8,gate:1.35,sink:1.5,drop:1.8,lands:1.22,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.8),d=s-1.22;if(s<.5)shed(k,e.p,s,e.seed,deep,.055,7,1.3,3.2,{a:1-ease(s/.5)});if(d<0)return;const g=1-ease((d-.45)/.35);stain(k,e.p,.85*e.size,d/.9,g*.8,e.seed)}
  }
};
export default {
  id:'tyredog',model:'models/tyredog.glb',sound:'sounds/tyredog.mp3',card:'art/tyredog-1.jpg',icon:'art/tyredog-spell.webp',focus:[50,24],stance:{size:[1.0,1.18,1.36],light:1.0},
  forms:[['The Dog on the Beach',50,24],['The Dog of Tyre',50,24],['The Purple Hound',50,24]],
  data:{name:'Dog of Tyre',cost:2,realm:'phoenicia',kinds:['beast'],role:'assassin',range:1,mana:80,hpMul:.84,atkMul:.84,vellum:'',look:['#8e2f96','#c79a5c'],
    myth:'Melqart was walking on the beach at Tyre when his dog bit a sea snail and came back with a purple mouth. That, says the writer Pollux in the 100s AD, is how the famous dye was found. It is a late tale: Tyre had sold purple cloth for centuries.',
    ab:{name:'Purple Bite',type:'blink',p:125,txt:'Darts behind a rival and bites it for {p}. The stain does not wash out.'}},
  lore:['Lost property','Found on the beach: one dog, purple about the mouth. He will not say where he has been. A dyer has offered a talent of silver for him, a second dyer has offered two, and the snail has asked that he be kept on a lead.'],
  spell:[dye,'blink',null,.65],signature,
  sounds:{strike0:[.05,.4939],strike1:[.6339,.4982],hit0:[1.2221,.2254],hit1:[1.5375,.2264],cast:[1.8539,1.8521],death:[3.796,1.9658],lands:.65}, // his own, from forge/voices/tyredog.py
};
