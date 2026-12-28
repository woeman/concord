// Ugallu, the Great Storm-beast: a man's body, a lion's head, an eagle's feet, a dagger and a mace. Little clay figures of him were set by doors
// in Assyria and Babylonia, most of them in the 700s and 600s BC, to keep evil out. That he can become the storm, and leap through a line, is
// Concord's own.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),A=new Vector3(),D=new Vector3(),U=new Vector3(),W=new Vector3(),blue=0x86a8ff,white=0xf4f0ff,gold=0xffd48a,storm=0x3a4260,pale=0x9aa6cc,clay=0xb0673c;
const SPINE=['spine_01','spine_02'];
// Lightning from a to b that snaps to a new path a few times while it lasts
function stroke(k,a,b,seed,step,w,f,col,wild=.45){
  if(f<.03)return;const n=k.lite?6:9,at=[];for(let i=0;i<=n;i++){const z=i===0||i===n?0:wild,j=seed+step*17.3+i*4.7;at.push(new Vector3().lerpVectors(a,b,i/n).add(W.set((k.rand(j)-.5)*z,(k.rand(j+1)-.5)*z*.7,(k.rand(j+2)-.5)*z)))}
  const path=(p,v)=>{const x=v*n,i=Math.min(n-1,x|0);return p.lerpVectors(at[i],at[i+1],x-i)};k.curve(path,w,col,f,n*2+1);k.curve(path,w*.36,white,f*1.5,n*2+1);
  if(!k.lite)for(const i of [3,6]){D.copy(at[i]);U.set((k.rand(seed+i+step)-.5)*.9,-.35,(k.rand(seed+i*3+step)-.5)*.9);k.curve((p,v)=>p.copy(D).addScaledVector(U,v).add(W.set(sin(v*9)*.05,0,cos(v*7)*.05)),w*.45,col,f*.7,6)}
}
const signature={
  col:blue,
  strike:{ // stab, slash, the other hand, and the lunge: each leaves a cut that crackles
    recover:.55,life:.5,lands:{attack:.44,attack2:.43,attack3:.488,attack4:.447},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?gold:blue,a=[-1.25,.12,1.15,0][n],q=ease(t*8);
      if(n===3){for(let i=0;i<(k.lite?4:7);i++){const b=i*2.4+seed,r=(.12+.5*q)*size;on(k,A,p,cos(b)*r*.3,sin(b)*r*.3);on(k,C,p,cos(b)*r,sin(b)*r);k.curve((at,v)=>at.lerpVectors(A,C,v),.09*size*f,i%2?col:white,f,4)}}
      else for(const [w,c,o] of [[.17,col,0],[.06,white,0],[.07,col,.16]])k.curve((at,v)=>{const x=(v*2-1)*.62*size,y=(.16*(1-(v*2-1)**2)+o)*size,z=v>q?q*2*.62*size-.62*size:x;return on(k,at,p,z*cos(a)-y*sin(a),z*sin(a)+y*cos(a))},w*size*(1-t*.6),c,f*(o?.7:1.2),12);
      if(t<.55){on(k,A,p,cos(a)*.6*size,sin(a)*.6*size+.3);stroke(k,A,p,seed,t*14|0,.07*size,f,col,.3)}
      k.gleam(p,.38*size,col,f*.9);k.sparks(p,t*.5,seed,n===2?gold:blue,.8,k.lite?5:9)
    }
  },
  cast:{ // Great Storm-beast: cloud gathers at his feet, he goes up into it, and comes down behind them with the lightning in his fist
    recover:1.0,after:1.4,life:.8,lands:{cast:.86},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.8)/.45),old=1-ease((after-.1)/.5);
      if(gone<=0)return;
      if(old>0){C.copy(p).setY(.12);k.haze(C,clamp(s/1.25),seed,(.7+.5*pre)*size,storm,.75*old*ease(pre*3),k.lite?4:7);C.setY(.05);k.floor(C,.95*size*ease(pre*2),blue,.6*old,7,s*1.4);
        if(after<0&&pre>.2){joint(e,'arm_R_03',D,1.2);A.copy(D);C.set(A.x+.3*sin(seed),A.y+1.5*size,A.z);stroke(k,C,A,seed,s*12|0,.07*size,.9*ease((pre-.2)*2),blue,.35)}}
      const go=clamp((s-e.contact*.62)/(e.contact*.38));
      if(go>0&&old>0)for(let j=0;j<3;j++){const tail=clamp((after-.02)/.3);k.curve((q,v)=>{const u=tail+(Math.max(tail,ease(go))-tail)*v,h=sin(u*PI)*(1.5+.25*j)*size;return q.set(p.x+(to.x-p.x)*u+.12*sin(u*13+j*2+s*9),.25+h,p.z+(to.z-p.z)*u+.12*cos(u*11+j*3))},[.34,.13,.05][j]*size,[storm,blue,white][j],old*[.8,1,1.3][j],k.lite?14:22)}
      if(after<0)return;
      const f=1-clamp(after/.5);
      if(f>0){A.set(to.x+.2,3.1*size,to.z);C.set(to.x,.05,to.z);stroke(k,A,C,seed+5,after*13|0,.24*size,1.7*f,blue,.6);
        for(let i=0;i<(k.lite?3:5);i++){const b=i/(k.lite?3:5)*TAU+seed,g=1-clamp((after-.05*i)/.4);if(after<.05*i)continue;A.set(to.x,.12,to.z);const q=new Vector3(to.x+cos(b)*1.15*size,.06,to.z+sin(b)*1.15*size);stroke(k,A,q,seed+i*31,(after*13|0)+i,.10*size,g,i%2?gold:blue,.35)}}
      C.set(to.x,.1,to.z);if(after<.7){k.cracks(C,after/.7,seed,1.15*size,blue,k.lite?5:8);k.floor(C,(.5+1.0*ease(after/.3))*size,blue,(1-after/.7)*.8,8,after)}
      k.haze(C,clamp(after/1.1),seed+2,1.15*size,storm,.7*gone,k.lite?4:8);k.lamp(C.setY(.9),blue,gone*(after<.3?1.6:.7))
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3;k.gleam(p,.6*size,white,f*1.1);k.sparks(p,t*.6,seed,blue,1.1,k.lite?7:13)}
  },
  hit:{T:.42,give:.35,life:.5,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.5,e.seed,clay,.04,5,1.3,4.4,{a:f});k.sparks(e.p,t*.45,e.seed,blue,.6,6)}
  },
  death:{ // on his face at the door he was set to keep, and the weather goes out of him along the floor
    T:1.9,gate:1.35,sink:1.6,drop:1.9,lands:1.36,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.9),{p,size,seed}=e,r=s-.66;
      if(r>0){const g=1-ease((r-.75)/.45);C.copy(p).setY(.12);k.haze(C,clamp(r/1.2),seed,1.35*size,storm,.8*g*ease(r*4),k.lite?6:10);C.setY(.05);k.floor(C,(.4+1.1*ease(r/.6))*size,blue,.55*g,7,s);
        if(r<.8)for(let i=0;i<2;i++){const b=seed+i*PI+r;A.set(p.x,.25,p.z);const q=new Vector3(p.x+cos(b)*1.1*size,.06,p.z+sin(b)*1.1*size);stroke(k,A,q,seed+i*9,r*11|0,.08*size,(1-r/.8),pale,.35)}}
      const d=s-1.36;if(d>0){const g=1-ease((d-.3)/.3);shed(k,C.copy(p).setY(.1),d,seed+5,clay,.055,k.lite?5:10,1.7,4.8,{a:g})}}
  }
};
export default {
  id:'ugallu',model:'models/ugallu.glb',sound:'sounds/ugallu.mp3',card:'art/ugallu-1.jpg',icon:'art/ugallu-spell.webp',focus:[50,24],stance:{size:[1.18,1.55,1.82],light:1.05},
  // each star is a figure of its own (forms.js)
  forms:[['Ugallu, a Guard of Clay',50,22],['Ugallu of the Storm Mane',50,22],['Ugallu, the Great Storm-beast',50,22]],
  data:{name:'Ugallu',cost:5,realm:'babylon',kinds:['beast'],role:'assassin',range:1,hpMul:.75,atkMul:.8,vellum:'',look:['#5f7fb8','#d8a25c'],
    myth:'His name means great storm-beast. He has a lion’s head, an eagle’s feet, a dagger and a mace. Small clay figures of him were set by doors in Assyria and Babylonia, most of them in the 700s and 600s BC, to keep evil out of the house.',
    ab:{name:'Great Storm-beast',type:'blink',p:230,txt:'Leaps into the back row with his dagger raised and brings the lightning down on a rival for {p}.'}},
  lore:['House rules, by the door','Wipe your feet. State your name. If you are a fever, a debt or a bad dream, kindly read the small clay gentleman on your left. He does not need to read you. He has been standing here since before the house was built, and he has never once sat down.'],
  spell:[blue,'blink',null,.86],signature,
  sounds:{feel:['blade','flesh','storm_','lion'],strike0:[.05,.4731],strike1:[.6131,.4988],hit0:[1.2018,.2321],hit1:[1.524,.2332],cast:[1.8472,2.0691],death:[4.0062,2.0997],lands:.86},
};
