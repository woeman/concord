// The Gallu: officers of the underworld. In Inana's Descent (ETCSL 1.4.1) they come up with her when she leaves the land of the dead
// and hem her in like a reed fence. They eat nothing, drink nothing and take no gifts, so nobody can buy them off.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {stand,toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),ember=0xff7a34,coal=0xff4a1c,clay=0x8d8274,ash=0x5b5450,reed=0x9a7d4c;
const SPINE=['spine_01','spine_02','spine_03'];
// Three scratches drawn across, the way fingers go through wet clay
function drag(k,p,size,turn,t,col){const f=(1-t)**1.5,q=ease(t*7);for(let i=0;i<3;i++)k.curve((at,v)=>{const x=(v-.5)*1.15*size*q,y=((i-1)*.20-.16*cos((v-.5)*PI)+.08)*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},.085*size,i===1?ember:col,1.25*f,12)}
// The fence: reeds stand up on every side of whoever is taken and lean in over them. `up` is how far they have come, 0 to 1.
function fence(k,p,size,seed,up,gone,n){
  for(let i=0;i<n;i++){
    const j=seed+i*4.7,b=(i+.3*k.rand(j))/n*TAU,r=(.62-.10*up)*size,rise=ease(clamp(up*1.7-.7*k.rand(j+1)))*gone,h=(1.05+.35*k.rand(j+2))*size*rise;if(h<.03)continue;
    stand('reeds',p.x+cos(b)*r,.05-(1-Math.min(1,h/.25))*.08,p.z+sin(b)*r,.034*size,h,b,.16*(k.rand(j+3)-.5),reed);
  }
  // and one rope of clay rings pulled tight round them all
  const y=.52*size*ease(up*1.4),r=(.86-.24*ease(up*1.2))*size*gone,m=k.lite?9:14;if(gone>.05)for(let i=0;i<m;i++){const b=i/m*TAU+up*.6;C.set(p.x+cos(b)*r,.08+y,p.z+sin(b)*r);toss('hoop',C,.050*size*gone,i%2?PI/2:0,-b,0,clay)}
}
const signature={
  col:ember,
  strike:{
    recover:.62,life:.5,lands:{attack:.46,attack2:.55,attack3:.40,attack4:.53},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.4,way=[.1,2.7,-.5,-1.4][(e.blow||0)%4];
      drag(k,p,size,way,t,e.crit?0xffd08a:coal);k.gleam(p,.36*size,ember,f*.7);k.sparks(p,t*.5,seed,ember,.75,k.lite?5:9);shed(k,e.p,t*.5,seed,clay,.045,5,1.3,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Take Her Away: he opens his arms, and when they close the fence is already round you
    recover:1.0,after:.55,life:1.15,lands:{cast:.77},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,pre=clamp(s/e.contact),after=s-e.contact;
      if(after<0){C.copy(p).setY(.08);k.floor(C,(.4+.7*ease(pre))*size,coal,.55*pre*pre,6,s);for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*3.1,b=k.rand(j)*TAU,u=(pre*1.3+k.rand(j+1))%1;C.set(p.x+cos(b)*(1-u*.7)*size,.08+u*.9*size,p.z+sin(b)*(1-u*.7)*size);k.gleam(C,.05*size,ember,pre*sin(u*PI))}return}
      C.copy(p).setY(.08);k.floor(C,(1.1+.5*ease(after*3))*size,coal,(1-clamp(after/.5))*.5,6,s);
    },
    mark(k,e,t){ // on each of the two he takes
      const {size,seed,p}=e,s=t*1.15,up=ease(clamp(s/.20)),gone=1-ease((s-.86)/.24);
      fence(k,p,size,seed,up,gone,k.lite?9:14);C.copy(p).setY(.08);if(s<.55)k.cracks(C,s/.55,seed,.9*size,coal,k.lite?4:6);k.haze(C,clamp(s/.8),seed,.8*size,ash,.5*gone,k.lite?3:5);k.floor(C,.85*size,coal,.5*gone,6,s);
      if(s<.35)k.gleam(near(k,p),.5*size,ember,(1-s/.35)**1.4);
    }
  },
  hit:{T:.42,give:.4,life:.55, // dry clay flakes off, and for a moment you can see what is burning inside
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.04*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,clay,.05,7,1.3,4.6,{a:f});k.gleam(e.p,.30*(e.size||1),coal,(1-t)**2*.6);k.sparks(e.p,t*.45,e.seed,ember,.5,5)}
  },
  death:{ // he goes back to what he was made from
    T:1.9,gate:1.3,sink:1.5,drop:1.6,lands:1.25,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.9),{p,size,seed}=e;
      if(s<.6)shed(k,p,s,seed,clay,.055,7,1.3,4.6,{a:1-ease(s/.6)});
      const d=s-1.2;if(d<0)return;const g=1-ease((d-.36)/.28);C.copy(p).setY(.10);k.haze(C,clamp(d/.7),seed,1.1*size,ash,.75*g,k.lite?5:8);shed(k,p,d,seed+9,clay,.075,k.lite?7:12,1.6,4.6,{a:g});k.floor(p,(.4+.8*ease(d/.4))*size,coal,(1-clamp(d/.6))*.5,6,d)}
  }
};
export default {
  id:'gallu',model:'models/gallu.glb',sound:'sounds/gallu.mp3',card:'art/gallu-1.jpg',icon:'art/gallu-spell.webp',focus:[50,26],stance:{size:[1.20,1.24,1.22],light:1.35},
  forms:[['The Gallu',50,26],['The Gallu, Bailiff',50,24],['The Four Gallu',50,34]],
  data:{name:'The Gallu',cost:1,realm:'sumer',kinds:['deathless'],role:'trapper',range:1,hpMul:1.2,atkMul:1.2,vellum:'',look:['#8d8274','#ff7a34'],
    myth:'Officers of the underworld. In a Sumerian poem they follow Inana up from the land of the dead and hem her in like a reed fence, until somebody is given to them in her place. They eat nothing, drink nothing and accept no gifts.',
    ab:{name:'Take Her Away',type:'web',p:120,stun:1.2,txt:'Seizes its target and one beside it: {p} damage, and neither can move for 1.2 seconds.'}},
  lore:['Notice of removal','They called at supper. We offered water, and they did not drink. We offered bread, and they did not eat. We asked whom they had come for, and they looked round the table as if it made no difference.'],
  spell:[coal,null,null,.5],signature,
  sounds:{strike0:[0.05,0.3671],strike1:[0.5071,0.4532],hit0:[1.0503,0.2394],hit1:[1.3797,0.2887],cast:[1.7583,1.8483],death:[3.6966,2.099],lands:0.75},
};
