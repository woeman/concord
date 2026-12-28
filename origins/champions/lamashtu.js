// Lamashtu, the lion-headed demon of Mesopotamian amulets, 900 to 500 BC. Her incantations begin by naming her seven names; the
// amulets show Pazuzu driving her off by boat, with a snake in each hand. Her harm to children is left out here.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,quill,clamp,ease} from './kit.js';
import {toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),X=new Vector3(),ember=0xe8873c,ink=0x17141a,clay=0xa8683c,pale=0xffc98a;
const BACK=['spine_01','spine_02','head'];
// Four claws raked down across whoever stands at q: solid hooks that open and are gone, with a hot line left behind each
function rake(k,q,size,seed,s,side,crit){
  const u=ease(clamp(s/.11)),a=1-ease((s-.13)/.20);if(a<.03)return;
  for(let i=0;i<4;i++){const w=(i-1.5)*.17*size,b=-PI/2+side*(.42+.06*i),y=(.42-.80*u)*size-Math.abs(i-1.5)*.05*size,x=side*(.30-.62*u)*size*.7+w;
    on(k,H,q,x,y);quill(k,H,b,.40*size*(.6+.4*u),.13*size,0x2a2228,a,'fang',side*.5);
    const n=k.lite?2:4;for(let j=0;j<n;j++){const v=j/n*u;on(k,X,q,x+side*(.30*(u-v))*size*1.35,y+.80*(u-v)*size);k.gleam(X,(.10-.015*j)*size,crit?pale:ember,a*.55)}}
}
// One of her shadows: a dark lion-head of smoke standing at x,z, two coals for eyes, its mouth coming open
function shade(k,p,b,r,h,size,open,a,seed){
  if(a<.03)return;C.set(p.x+cos(b)*r,h,p.z+sin(b)*r);
  k.haze(C,.45,seed,.40*size,ink,.95*a,k.lite?2:4);on(k,H,C,0,-.30*size);k.haze(H,.5,seed+3,.34*size,ink,.8*a,k.lite?1:3);
  if(k.lite)return;for(const e of [-1,1]){on(k,H,C,e*.085*size,.05*size);k.gleam(near(k,H,.2),.055*size,pale,a);on(k,H,C,e*.15*size,.20*size);k.haze(H,.4,seed+7+e,.10*size,ink,a,1);
    on(k,X,C,e*.05*size,-.05*size-.05*open*size);quill(k,near(k,X,.22),-PI/2,.10*size*open,.045*size,0xe9dcc0,a*open,'fang')}
}
const signature={
  col:ember,
  strike:{ // the claws arrive a square or two before she does
    recover:.6,life:.7,lands:{attack:.529,attack2:.506,attack3:.552,attack4:.648},
    pose(){},
    mark(k,e,t){
      const {size,seed,p}=e,s=t*.7,q=near(k,p),side=k.rand(seed)>.5?1:-1,f=(1-clamp(t*1.8))**1.5;
      rake(k,q,size,seed,s,side,e.crit);if(e.crit)rake(k,q,size,seed+5,s-.07,-side,true);
      shed(k,p,s,seed,clay,.045,k.lite?3:6,1.4,4.8,{a:1-ease((s-.4)/.25)});C.copy(p).setY(.10);k.haze(C,clamp(s/.55),seed,.55*size,ink,.7*(1-ease((s-.3)/.35)),k.lite?2:4);k.gleam(q,.30*size,e.crit?pale:ember,f*.6);
    }
  },
  cast:{ // Name Her Seven Names
    recover:1.0,after:1.15,life:1.25,lands:{cast:.88},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,pre=clamp(s/e.contact),after=s-e.contact;
      C.copy(p).setY(.07);k.floor(C,(.55+.55*pre)*size,ink,.85*pre*(1-ease((after-.6)/.5)),8,s*.5);
      if(after<0){ // dark water draws in to her feet while she takes the breath
        const n=k.lite?6:14;for(let i=0;i<n;i++){const j=seed+i*3.9,b=k.rand(j)*TAU+pre*2.2,v=(k.rand(j+1)+pre*1.6)%1,r=(1.5*(1-v)+.35)*size;C.set(p.x+cos(b)*r,.10+.25*v*size,p.z+sin(b)*r);k.haze(C,.4,j,.15*size,ink,.9*pre*sin(v*PI),1)}
        C.copy(p).setY(.09);k.floor(C,(1.3-.6*pre)*size,ember,.45*pre*pre,7,-s*.8);return}
      // seven names: seven rings, and seven shadows that open their mouths one after another
      for(let i=0;i<7;i++){const at=i*.085,v=clamp((after-at)/.55);if(v<=0)continue;const b=i/7*TAU+seed,a=ease(clamp(v*5))*(1-ease((v-.55)/.45));
        shade(k,p,b,(.55+.95*ease(v))*size,(.62+.12*sin(v*PI))*size,size*.95,ease(clamp(v*4)),a,seed+i*9);
        C.copy(p).setY(.08+.015*i);if(!k.lite||i%2===0)k.floor(C,(.4+1.75*ease(v))*size,i%2?0x6a4a6e:ember,.55*(1-v),7,b)}
      if(after<.35){C.copy(p).setY(p.y+1.2*size);k.gleam(near(k,C),.7*size,pale,(1-after/.35)**1.6*.6)}
    },
    mark(k,e,t){ // on each who heard it: the strength goes out of them, downward
      const {size,seed,p}=e,s=t*1.25,a=1-ease((s-.8)/.4),n=k.lite?4:9;
      for(let i=0;i<n;i++){const j=seed+i*4.7,b=k.rand(j)*TAU+s*.8,v=(k.rand(j+1)+s*1.1)%1,r=(.30+.22*k.rand(j+2))*size;C.set(p.x+cos(b)*r,(1.15*(1-v)*(1-v)+.06)*size,p.z+sin(b)*r);k.haze(C,.35,j,.13*size,i%3?ink:0x4b3350,.9*a*sin(v*PI),1)}
      C.copy(p).setY(.08);k.floor(C,.62*size,ink,.8*a,7,s);if(s<.6)k.cracks(C.setY(.09),s/.6,seed,.6*size,ember,k.lite?3:5);if(s<.3)k.gleam(near(k,p),.45*size,ember,(1-s/.3)**1.5*.7);
    }
  },
  hit:{T:.42,give:.22,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,BACK,'z',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,clay,.045,6,1.4,4.8,{a:f});C.copy(e.p);k.haze(C,t,e.seed,.30*(e.size||1),ink,.5*f,2)}
  },
  death:{ // the seal holds: she goes down into what held her
    T:2.2,gate:1.5,sink:1.8,drop:1.6,lands:1.20,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.2),{p,size,seed}=e,d=s-1.05;if(d<0)return;const g=1-ease((d-.55)/.45);C.copy(p).setY(.10);k.floor(C,1.25*size*ease(clamp(d/.4)),ink,.9*g,9,d);k.haze(C,clamp(d/.95),seed,1.05*size,ink,.7*g,k.lite?4:7);shed(k,p,d,seed+9,clay,.07,k.lite?5:9,1.5,4.8,{a:g});if(d<.5)k.cracks(C.setY(.08),d/.5,seed,.95*size,ember,k.lite?4:6)}
  }
};
export default {
  id:'lamashtu',model:'models/lamashtu.glb',sound:'sounds/lamashtu.mp3',card:'art/lamashtu-1.jpg',icon:'art/lamashtu-spell.webp',focus:[50,26],stance:{size:[1.12,1.24,1.32],light:1.2},
  forms:[['Lamashtu, Held in Clay',50,26],['Lamashtu, Sent Down the River',50,24],['Lamashtu of the Seven Names',50,26]],
  data:{name:'Lamashtu',cost:4,realm:'babylon',kinds:['deathless'],role:'hexer',range:3,hpMul:1.30,atkMul:1.22,vellum:'',look:['#4a3f3a','#e8873c'],
    myth:'A demon with the head of a lioness. Babylonian families hung up clay and stone amulets against her, with the demon Pazuzu on them, driving her away down the river in a boat.',
    ab:{name:'Name Her Seven Names',type:'scream',p:290,r:2,weak:.3,txt:'Roars at rivals within 2 squares: {p} damage and they hit 30% softer for 3 seconds.'}},
  lore:['From a seller of amulets near the Ishtar Gate','People ask why I carve so ugly a face on the front, and I tell them that is Pazuzu, and he is on our side. Then they turn it over and ask about the lioness in the boat. I tell them she is leaving. That is the whole point of the picture.'],
  spell:[ember,'wind',null,.88],signature,
  sounds:{strike0:[0.05,0.5703],strike1:[0.7103,0.5662],hit0:[1.3665,0.3486],hit1:[1.8051,0.3426],cast:[2.2377,2.1],death:[4.4277,2.0992],lands:0.88},
};
