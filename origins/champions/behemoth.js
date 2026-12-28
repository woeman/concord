// Behemoth (Israel), from the Book of Job, chapter 40: he eats grass like an ox, his bones are tubes of bronze, he moves his tail like a cedar, he lies under the lotus,
// and the willows of the brook surround him. That he was a river beast is an old guess. The garden on his back is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),A=new Vector3(),B=new Vector3(),O=new Vector3(),U=new Vector3(),V=new Vector3(),W=new Vector3(),bronze=0xe08a3c,hot=0xffd09a,water=0x4c8ca4,foam=0xdcf0f0,mud=0x6e5c44,leaf=0x7c8c44;
const SPINE=['spine_01','spine_02','chest'];
// A mouth as wide as a door: two broad arcs of blunt teeth that shut on p
function maw(k,p,size,t,col,turn=0){
  const shut=ease(t*6),f=(1-t)**1.5,c=cos(turn),n=sin(turn);
  for(const s of [1,-1]){
    k.curve((at,v)=>{const x=(v-.5)*1.05*size,y=s*(.50-.40*shut-.34*(2*v-1)**2*(1-.6*shut))*size;return on(k,at,p,x*c-y*n,x*n+y*c)},.13*size,col,.9*f,12);
    for(const m of [1,-1]){const x=m*.27*size,y0=s*(.50-.42*shut)*size,y1=s*(.24-.36*shut)*size;on(k,A,p,x*c-y0*n,x*n+y0*c);on(k,B,p,x*.86*c-y1*n,x*.86*n+y1*c);k.dash(A,B,.16*size,k.pearl,1.3*f)}
  }
}
const signature={
  col:bronze,
  strike:{ // two great bites, both forefeet brought down, and a toss of the whole head
    recover:.6,life:.55,lands:{attack:.494,attack2:.494,attack3:.61,attack4:.57},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?hot:bronze;
      if(n<2)maw(k,p,size,t,col,n?-.22:.22);
      else if(n===2){C.copy(e.p).setY(.06);k.cracks(C,t,seed,1.0*size,col,k.lite?4:7);k.haze(C,t,seed,.85*size,mud,.7*f,k.lite?3:6)}
      else{const q=ease(t*6);for(const [w,c,a] of [[.24,col,.8],[.08,k.pearl,1.4]])k.curve((at,v)=>{const b=-.9+2.0*v*q;return on(k,at,p,(-.30+.62*sin(b*.9))*size,(-.42+.95*v*q)*size)},w*size,c,a*f,12)}
      k.gleam(p,.34*size,col,f*.8);k.sparks(p,t*.5,seed,hot,.7,k.lite?4:7);shed(k,e.p,t*.5,seed,mud,.045,5,1.3,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Bones of Bronze: he comes down with all his weight, and the ground answers along the whole column: ribs of bronze heave up through it, pair after pair, and sink again
    recover:1.0,after:1.1,life:.8,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,way=Math.atan2(to.z-p.z,to.x-p.x),cx=cos(way),cz=sin(way),far=Math.max(1.7,Math.hypot(to.x-p.x,to.z-p.z)+1.5);
      if(after<0){if(pre>.35){C.copy(p).setY(.10);k.haze(C,pre,seed,.9*size,mud,.45*sin((pre-.35)/.65*PI),k.lite?3:5)}return}
      const n=k.lite?4:6;
      for(let i=0;i<n;i++){
        const d=after-i*.055;if(d<0)continue;
        const r=.45+(far-.45)*i/(n-1),X=p.x+cx*r,Z=p.z+cz*r,up=ease(d/.13)*(1-ease((d-.42)/.30)),wd=.60*size,f=1-ease((d-.45)/.28);
        if(up>.03)for(const m of [-1,1]){ // a rib is solid bronze: it grows out of the floor bent inward, and goes back the way it came
          V.set(cz*m,0,-cx*m);U.set(0,1,0).addScaledVector(V,-.10).normalize();O.copy(V).addScaledVector(U,-V.dot(U)).normalize();W.crossVectors(U,O);
          const L=(1.30+.14*sin(i*2.1))*size;C.set(X-cz*m*wd*.84,.02,Z+cx*m*wd*.84).addScaledVector(U,-L*(1-up)*1.05);lay('rib',C,U,O,W,L,L,i%2?0xd08a48:0xb8703a);
          if(d<.45){C.set(X-cz*m*wd*.84,.12,Z+cx*m*wd*.84);k.gleam(C,.40*size,hot,.8*(1-d/.45))}
        }
        C.set(X,.07,Z);if(d<.5)k.cracks(C,d/.5,seed+i*3.7,.75*size,i%2?hot:bronze,k.lite?3:5);
        if(d<.6){k.haze(C,d/.6,seed+i*5.1,.62*size,mud,.55*(1-d/.6),k.lite?2:4);shed(k,C,d,seed+i*11,i%3?mud:leaf,.055,k.lite?2:4,1.6,4.8,{a:1-ease((d-.4)/.2)})}
        for(let q=0;q<(k.lite?2:4);q++){const j=seed+i*7+q*2.3,b=k.rand(j)*TAU,v=(.5+.7*k.rand(j+1))*size,y=.1+(1.9+1.3*k.rand(j+2))*size*d-4.6*d*d;if(y>.05){B.set(X+cos(b)*v*d,y,Z+sin(b)*v*d);k.gleam(B,.075*size,q%2?foam:water,1.0*f)}}
      }
      const f=(1-clamp(after/.45))**1.4;C.copy(p).setY(.08);C.x+=cx*.5;C.z+=cz*.5;k.floor(C,(.5+1.2*ease(after/.35))*size,bronze,.26*f,7,after);C.copy(to).setY(.5*size);k.gleam(C,.65*size,hot,.6*f);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;maw(k,p,1.25*size,t,hot);k.gleam(p,.6*size,bronze,(1-t)**1.4);k.sparks(p,t*.6,seed,hot,.9,k.lite?6:10)}
  },
  hit:{T:.42,give:.2,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.018*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,mud,.045,6,1.2,4.6,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.35*e.size,mud,.5*f,4)}
  },
  death:{ // his forelegs go, he tries to rise, and the ground takes him
    T:2.3,gate:1.6,sink:1.8,drop:2.2,lands:1.43,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.3),{p,size,seed}=e;
      const d=s-1.43;if(d<0||d>.66)return;const g=1-ease((d-.32)/.30);C.copy(p).setY(.12);k.haze(C,clamp(d/.65),seed,1.4*size,mud,.9*g,k.lite?6:10);shed(k,p,d,seed+9,mud,.08,k.lite?6:11,1.8,4.8,{a:g});if(d<.5)k.cracks(C,d/.5,seed,1.2*size,bronze,k.lite?4:7)}
  }
};
export default {
  id:'behemoth',model:'models/behemoth.glb',sound:'sounds/behemoth.mp3',card:'art/behemoth-1.jpg',icon:'art/behemoth-spell.webp',focus:[55,42],stance:{size:[1.06,1.16,1.30],light:1},
  forms:[['The River Beast',55,42],['Bones of Bronze',55,42],['Under the Willows',55,42]],
  data:{name:'Behemoth',cost:5,realm:'israel',kinds:['beast'],role:'juggernaut',range:1,hpMul:.87,atkMul:.86,vellum:'',look:['#4a4040','#e08a3c'],
    myth:'He eats grass like an ox, says the Book of Job. His bones are tubes of bronze, he moves his tail like a cedar, and a river in flood does not trouble him.',
    ab:{name:'Bones of Bronze',type:'stampede',p:235,stun:1,txt:'Tramples his target’s whole column: {p} to every rival in it and a 1 second stun.'}},
  lore:['A reed cutter of the Jordan','We thought it was an island. We had tied up to it and lit a fire before it breathed.'],
  spell:[bronze,null,null,.9],signature,
  sounds:{"strike0":[0.05,0.4449],"strike1":[0.5849,0.4462],"hit0":[1.1212,0.2599],"hit1":[1.4711,0.2622],"cast":[1.8233,2.1],"death":[4.0133,2.0999],"lands":0.95},
};
