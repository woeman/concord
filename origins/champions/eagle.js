// The Eagle of Baalshamin: a great eagle spreads its wings over smaller eagles, with stars between them, on a lintel from the temple of
// Baalshamin, Lord of the Skies, at Palmyra. The temple was dedicated in the first and second centuries AD and blown up in 2015.
import {Vector3} from 'three';
import {bump,swell} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),A=new Vector3(),D=new Vector3(),U=new Vector3(),W=new Vector3(),gold=0xffc062,white=0xfff2cc,night=0x6f9dff,lime=0xcdbd9c,dust=0xb7a588;
const SPINE=['chest','neck_1','neck_2'];
// One stroke of lightning from a to b, never the same twice, that snaps to a new path a few times while it lasts
function stroke(k,a,b,seed,step,w,f,col){
  const n=k.lite?6:9,at=[];for(let i=0;i<=n;i++){const u=i/n,z=i===0||i===n?0:.5,j=seed+step*17.3+i*4.7;at.push(new Vector3().lerpVectors(a,b,u).add(W.set((k.rand(j)-.5)*z,(k.rand(j+1)-.5)*z*.4,(k.rand(j+2)-.5)*z)))}
  const path=(p,v)=>{const x=v*n,i=Math.min(n-1,x|0);return p.lerpVectors(at[i],at[i+1],x-i)};k.curve(path,w,col,f,n*2+1);k.curve(path,w*.36,white,f*1.5,n*2+1);
  if(!k.lite)for(const i of [3,5]){D.copy(at[i]);U.set((k.rand(seed+i+step)-.5)*1.1,-.45,(k.rand(seed+i*3+step)-.5)*1.1);k.curve((p,v)=>p.copy(D).addScaledVector(U,v).add(W.set(sin(v*9)*.05,0,cos(v*7)*.05)),w*.45,col,f*.7,6)}
}
// A feather of pale stone, thrown off and turning as it falls
function plumes(k,p,s,seed,n,reach,f){for(let i=0;i<n;i++){const j=seed+i*7.7,a=TAU*k.rand(j),q=reach*(.5+.5*k.rand(j+1))*(1-Math.exp(-2.4*s)),y=p.y+(.9*k.rand(j+2)+.25)*s*2.2-2.1*s*s;if(y<.05||f<=0)continue;C.set(p.x+cos(a)*q,y,p.z+sin(a)*q);const t=s*(3+4*k.rand(j+3))+a;D.set(cos(a+t),sin(t*.7)*.6,sin(a+t)).normalize();U.set(-D.z,.2,D.x).normalize();W.crossVectors(D,U).normalize();U.crossVectors(W,D);lay('feather',C,D,U,W,.26*f,.17*f,lime)}}
const signature={
  col:gold,
  strike:{ // the wing comes down, and the sky answers with a short stroke on whoever it pointed at
    recover:.62,life:.5,lands:{attack:.44,attack2:.44,attack3:.40,attack4:.55},
    pose(){},
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3,s=t*.5;
      if(t<.62){A.set(p.x+.35*sin(seed),p.y+2.3*size,p.z+.25*cos(seed));stroke(k,A,p,seed,t*14|0,(e.crit?.15:.11)*size,1.35*f,e.crit?night:gold)}
      k.gleam(p,.44*size,gold,f);k.sparks(p,s,seed,gold,.85,k.lite?6:11);plumes(k,p,s,seed,k.lite?2:4,.75,1-ease((t-.6)/.4))}
  },
  cast:{ // Lord of the Skies: a ring of stars gathers over the target, and the sky comes down through it
    recover:1.0,after:1.3,life:.8,lands:{cast:.99},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.7)/.5),top=2.75*size,n=k.lite?7:12;
      for(let i=0;i<n;i++){const a=i/n*TAU+s*1.5+seed,r=(1.75-.95*ease(pre))*size,o=ease(pre*2.2-i*.07);C.set(to.x+cos(a)*r,top+.12*sin(a*3),to.z+sin(a)*r);if(o*gone>.02)k.gleam(C,(i%3?.13:.22)*size,i%3?night:white,o*gone*1.1)}
      k.curve((q,v)=>{const a=v*TAU+s*1.5,r=(1.75-.95*ease(pre))*size;return q.set(to.x+cos(a)*r,top,to.z+sin(a)*r)},.07*size,night,.8*ease(pre*1.4)*gone,28);
      if(after<0){C.copy(p).setY(p.y+.9*size);k.gleam(C,.55*size*pre,gold,.6*pre);return}
      const f=1-clamp(after/.55);
      if(f>0){const step=after*13|0;A.set(to.x,top,to.z);C.set(to.x,.05,to.z);stroke(k,A,C,seed,step,.26*size,1.8*f,gold);
        for(let i=0;i<(k.lite?3:6);i++){const a=i/(k.lite?3:6)*TAU+seed,d=.05*i;if(after<d)continue;const g=1-clamp((after-d)/.4);if(g<=0)continue;A.set(to.x+cos(a)*.75*size,top,to.z+sin(a)*.75*size);const e_=new Vector3(to.x+cos(a)*1.05*size,.05,to.z+sin(a)*1.05*size);stroke(k,A,e_,seed+i*31,step+i,.13*size,1.3*g,i%2?night:gold)}}
      C.set(to.x,.1,to.z);if(after<.7){k.cracks(C,after/.7,seed,1.25*size,gold,k.lite?5:8);k.floor(C,(.5+1.1*ease(after/.3))*size,gold,(1-after/.7)*.8,8,after)}
      k.haze(C,clamp(after/1.0),seed,1.2*size,dust,.55*gone,k.lite?4:7);shed(k,C,after,seed,lime,.06,k.lite?6:11,2.2,4.8,{a:1-ease((after-.5)/.3)});
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3;k.gleam(p,.62*size,white,f*1.1);k.sparks(p,t*.6,seed,gold,1.1,k.lite?7:13)}
  },
  hit:{T:.42,give:.3,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.035*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);plumes(k,e.p,t*.55,e.seed,k.lite?2:4,.8,f);shed(k,e.p,t*.55,e.seed,lime,.04,5,1.3,4.8,{a:f});k.sparks(e.p,t*.45,e.seed,gold,.6,6)}
  },
  death:{ // he falls out of the sky like a block from a roof, and one last stroke finds the place
    T:2.0,gate:1.35,sink:1.5,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;
      if(s<.7)plumes(k,p,s,seed,k.lite?3:6,1.0,1-ease(s/.7));
      const d=s-1.24;if(d<0)return;const g=1-ease((d-.4)/.3);C.copy(p).setY(.1);k.haze(C,clamp(d/.75),seed,1.3*size,dust,.75*g,k.lite?6:9);shed(k,p,d,seed+9,lime,.08,k.lite?7:13,2.0,4.8,{a:g});plumes(k,p,d,seed+4,k.lite?4:8,1.3,g);
      if(d<.4){A.set(p.x,3.2*size,p.z);stroke(k,A,C.setY(.05),seed,d*13|0,.17*size,1.5*(1-d/.4),night);C.copy(p).setY(.1);k.cracks(C,d/.4,seed,1.0*size,gold,k.lite?4:6)}}
  }
};
export default {
  id:'eagle',model:'models/eagle.glb',sound:'sounds/eagle.mp3',card:'art/eagle-1.jpg',icon:'art/eagle-spell.webp',focus:[50,24],stance:{size:[1.62,1.66,2.15],light:1.4},
  move:'ground', // one star has a broken wing and three stars stands: he fights from his square
  // each star is a figure of its own (forms.js)
  forms:[['The Eagle of Baalshamin',50,24],['The Eagle with the Lightning',50,24],['The Eagle Who Is the Sky',50,28]],
  data:{name:'The Eagle of Baalshamin',cost:5,realm:'palmyra',kinds:['winged'],role:'sorcerer',range:3,hpMul:.8,atkMul:.8,vellum:'',look:['#c9ae7e','#6f9dff'],
    myth:'A great eagle spreads its wings over smaller eagles and stars on a lintel from the temple of Baalshamin, Lord of the Skies, at Palmyra. The temple was blown up in 2015. Pieces of it are still being counted.',
    ab:{name:'Lord of the Skies',type:'storm',p:270,r:1,stun:.5,txt:'Calls lightning on its target: {p} to it and everything beside it, and a short stun.'}},
  lore:['Notice to visitors','The ceiling is not finished until somebody has carved the sky on it. Do not stand under the eagle in a storm. He has held up the doorway since your grandfather was small, and he would like one of you to say thank you.'],
  spell:[gold,null,null,.99],signature,
  sounds:{strike0:[.05,.471],strike1:[.611,.4833],hit0:[1.1843,.2356],hit1:[1.5099,.2337],cast:[1.8336,1.9229],death:[3.8465,2.0956],lands:.99},
};
