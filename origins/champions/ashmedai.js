// Ashmedai, king of the demons. In the Talmud (Gittin 68a to b) he is caught when his well is filled with wine, and bound with a chain. When the chain comes off
// he sets one wing on the earth and one in the sky and throws the king who held him four hundred parasangs away. Then he sits in the king's
// place, and is found out because he never takes off his stockings: his feet are a cock's. What he takes out of a rival here is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),D=new Vector3(),H=new Vector3(),U=new Vector3(),W=new Vector3(),gold=0xffc45e,hot=0xfff0c0,wine=0xb0203a,rose=0xff6a5c,ink=0x23242f,soft=0x3a3f58,power=0x8fb8ff,clay=0x7a3a30;
const SPINE=['spine_01','spine_02'];
// Black feathers in the air round a place: `turn` winds them, `r` how far out
function plume(at,a,tilt,f,len,i){if(f<.03)return;D.set(cos(a),sin(tilt)*.8,sin(a)).normalize();U.set(-D.z,.25,D.x).normalize();W.crossVectors(D,U).normalize();U.crossVectors(W,D);lay('feather',at,D,U,W,len*f,len*.42*f,i%3?ink:soft)}
function loose(k,p,s,seed,n,reach,f){for(let i=0;i<n;i++){const j=seed+i*7.7,a=TAU*k.rand(j),q=reach*(.4+.6*k.rand(j+1))*(1-Math.exp(-2.4*s)),y=p.y+(1.0*k.rand(j+2)+.3)*s*2-1.6*s*s;if(y<.05||f<=0)continue;C.set(p.x+cos(a)*q,y,p.z+sin(a)*q);plume(C,a+s*(3+3*k.rand(j+3)),s*4+a,f,.30,i)}}
const signature={
  col:gold,
  strike:{ // a turn of the wrist from across the floor, and black feathers arrive like knives
    recover:.6,life:.6,lands:{attack:.473,attack2:.506,attack3:.495,attack4:.54},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,q=ease(t*7),m=k.lite?2:n===3?5:3;
      for(let i=0;i<m;i++){const a=(n===1?PI:0)+(i-(m-1)/2)*.5+.35,l=(1-q)*.75*size+.10*size;H.copy(p).addScaledVector(k.right,cos(a)*l).addScaledVector(k.up,sin(a)*l+.1*size);D.copy(k.right).multiplyScalar(-cos(a)).addScaledVector(k.up,-sin(a)).normalize();U.copy(k.view);W.crossVectors(D,U).normalize();lay('feather',H,D,U,W,.42*size*(1-ease((t-.45)/.35)),.17*size*(1-ease((t-.45)/.35)),i%2?soft:ink)}
      k.gleam(p,.42*size,e.crit?hot:gold,f);k.sparks(p,t*.55,seed,rose,.7,k.lite?4:8);loose(k,p,t*.6,seed,k.lite?1:3,.6*size,1-ease((t-.6)/.4))
    }
  },
  cast:{ // One Wing on Earth: he beckons, their power comes to his hand, and he throws it over his shoulder
    recover:1.15,after:1.3,life:.75,lands:{cast:.70},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,p,to,seed}=e,c=e.contact,u=clamp(s/c),after=s-c,TOSS=.47;joint(e,'arm_R_03',H,1.2);
      if(after<TOSS+.05){ // a thread of light from them to his fist, winding in
        const a=after<0?ease(u*1.6)*.8:1-ease((after-TOSS+.15)/.2),from=after<0?0:ease(after/TOSS);
        for(let i=0;i<(k.lite?2:3);i++){const o=seed+i*2.1;k.curve((q,v)=>{const x=from+(1-from)*v*(after<0?ease(u*1.4):1),b=x*6-s*8+o,r=(.05+.16*sin(x*PI))*size;return q.set(H.x+(to.x-H.x)*x+cos(b)*r*.6,H.y+(to.y+.5-H.y)*x+sin(b)*r+.35*size*sin(x*PI),H.z+(to.z-H.z)*x+sin(b)*r*.6)},(i?.045:.075)*size,i===1?gold:power,a,16)}
        const g=after<0?.25*u:.35+.35*ease(after/TOSS);k.gleam(H,g*size,power,1.0);k.gleam(H,g*.45*size,hot,1.1)}
      if(after>=TOSS){ // and away it goes, up and behind him, and bursts
        const v=clamp((after-TOSS)/.5),dx=p.x-to.x,dz=p.z-to.z,l=Math.hypot(dx,dz)||1;C.set(p.x+dx/l*1.6*size*v,1.5*size+2.2*size*v-1.9*size*v*v,p.z+dz/l*1.6*size*v);const at=C.clone(),b=clamp((after-TOSS-.42)/.36);
        if(v<1)k.gleam(at,.34*size,power,1-.5*v);if(v<1)k.gleam(at,.16*size,hot,1);if(b>0&&b<1){k.gleam(at,(.4+.8*b)*size,power,(1-b)**1.5);k.sparks(at,b*.5,seed,hot,1.0,k.lite?6:12);loose(k,at,b*.5,seed+3,k.lite?3:7,1.0*size,1-b)}}
      C.copy(p).setY(.05);k.floor(C,(.7+.5*ease(u))*size,wine,.55*ease(u*1.5)*(1-ease((after-.7)/.5)),7,s)
    },
    mark(k,e,t){ // what is left behind: a cold ring, and feathers closing on it
      const p=near(k,e.p),{size,seed}=e,s=t*.75,f=1-ease((t-.65)/.35),n=k.lite?5:9;
      for(let i=0;i<n;i++){const a=i/n*TAU+s*3.4,r=(.85-.45*ease(t*2.2))*size;C.set(e.p.x+cos(a)*r,.25+.65*size*k.rand(seed+i)+.2*s,e.p.z+sin(a)*r);plume(C,a+PI/2,.6,f,.34*size,i)}
      k.gleam(p,.7*size,power,(1-t)**1.5);C.copy(e.p).setY(.05);k.floor(C,.75*size,power,.6*f,5,s);k.haze(p,t,seed,.5*size,ink,.45*f,k.lite?2:4)
    }
  },
  hit:{T:.42,give:.4,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);loose(k,e.p,t*.55,e.seed,k.lite?2:4,.7,f);k.sparks(e.p,t*.45,e.seed,rose,.5,5)}
  },
  death:{ // he sinks inside the robe, and it is suddenly only a robe
    T:2.0,gate:1.35,sink:1.6,drop:1.9,lands:1.40,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<.9)loose(k,p,s*.8,seed,k.lite?3:6,.9*size,1-ease((s-.4)/.5));
      const d0=s-.95;if(d0>0){const g=1-ease((d0-.6)/.4);shed(k,C.copy(p).setY(.1),d0,seed+5,clay,.05*size,k.lite?4:9,1.8,4.8,{a:g})} // the wine jars break
      const d=s-1.40;if(d<0)return;const g=1-ease((d-.35)/.3);C.copy(p).setY(.12);const at=C.clone();k.haze(at,clamp(d/.7),seed,1.1*size,ink,.7*g,k.lite?5:9);loose(k,at,d,seed+30,k.lite?5:12,1.3*size,g);C.copy(p).setY(.05);k.floor(C,1.0*size,wine,.5*g,7,d);k.gleam(at.setY(.6),.7*size,power,.8*(1-ease(d/.4)))}
  }
};
export default {
  id:'ashmedai',model:'models/ashmedai.glb',sound:'sounds/ashmedai.mp3',card:'art/ashmedai-1.jpg',icon:'art/ashmedai-spell.webp',focus:[50,26],stance:{size:[1.14,2.55,2.86],light:1.05},
  move:'ground', // a king walks; and at three stars one wing never leaves the earth
  // each star is a figure of its own (forms.js)
  forms:[['Ashmedai, a Guest in Stockings',50,24],['Ashmedai, off the Chain',50,24],['Ashmedai on the King’s Seat',50,24]],
  data:{name:'Ashmedai',cost:4,realm:'israel',kinds:['trickster'],role:'hexer',range:3,vellum:'',look:['#8e1c1e','#ffc45e'],
    myth:'King of the demons in the Talmud. He was caught when his well was filled with wine. Set loose, he put one wing on the earth and one in the sky, threw the king four hundred parasangs away and took his place. His stockings gave him away: he has a cock’s feet.',
    ab:{name:'One Wing on Earth',type:'silence',p:300,stun:.6,txt:'Takes its target’s power and throws it over his shoulder: {p} damage, a short stun, and all of its mana gone.'}},
  lore:['Palace laundry list','One robe, red. One sash, gold. Stockings, fourteen pairs, with a note: wash these apart from the rest, and do not ask. The queen asks every week. The king says that he feels the cold.'],
  spell:[power,null,null,.70],signature,
  sounds:{feel:['force','flesh','dark_','demon'],strike0:[.05,.5954],strike1:[.7354,.5955],hit0:[1.4209,.226],hit1:[1.7368,.2302],cast:[2.057,2.1],death:[4.247,2.1],lands:.7},
};
