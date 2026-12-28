// The Bull of Heaven, sent down against Uruk. It ate the pasture, snapped the palms and drank the river (Gilgamesh and the Bull of Heaven,
// ETCSL 1.8.1.2). The lapis beard and gold horns are from the bull lyres of the Royal Cemetery at Ur. A SAMPLE, waiting to be judged (28 Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),M=new Vector3(),A=new Vector3(),amber=0xffa23c,gold=0xffd48a,blue=0x4a86ff,pale=0xa8d4ff,dust=0x8f7860,clay=0x6a4c36;
const SPINE=['spine_01','spine_02','chest'];
// The path of one horn, thick where it bites and thin where it leaves
function gore(k,p,size,turn,t,col){const q=ease(t*7),f=(1-t)**1.5;
  for(const [w,c,a] of [[.20,col,.9],[.07,k.pearl,1.5]])k.curve((at,v)=>{const b=(-.55+1.5*v*q)*PI*.62,r=(.62+.10*v)*size,x=cos(b)*r-.42*size,y=sin(b)*r-.10*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},w*size,c,a*f,14)}
const signature={
  col:amber,
  strike:{ // two horns, a ram and both forefeet: the clip does all the moving
    recover:.6,life:.55,lands:{attack:.484,attack2:.484,attack3:.47,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?gold:amber;
      if(n<2)gore(k,p,size,n?PI-.5:.5,t,col);
      else if(n===2){for(let i=0;i<(k.lite?6:9);i++){const b=i/9*TAU+k.rand(seed+i)*.5,r=(.18+.55*ease(t*5))*size;k.dash(on(k,k.a,p,cos(b)*r,sin(b)*r),on(k,k.b,p,cos(b)*r*1.55,sin(b)*r*1.55),.10*size,i%2?col:k.pearl,1.3*f)}k.gleam(p,.55*size,col,f)}
      else{C.copy(e.p).setY(.06);k.cracks(C,t,seed,1.0*size,col,k.lite?4:7);k.haze(C,t,seed,.8*size,dust,.7*f,k.lite?3:6)}
      k.gleam(p,.32*size,col,f*.8);k.sparks(p,t*.5,seed,gold,.7,k.lite?4:7);shed(k,e.p,t*.5,seed,clay,.05,5,1.4,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Drink the River: water runs over the ground to his mouth in three long pulls, and then he bites
    recover:1.0,after:1.1,life:.75,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,way=Math.atan2(to.z-p.z,to.x-p.x);
      joint(e,'jaw',A,.4);A.x+=cos(way)*.30*size;A.z+=sin(way)*.30*size;const mouthY=Math.max(.06,A.y-.10);
      if(after<.1){
        const run=clamp(pre*1.7),fade=1-ease((pre-.86)/.14),n=k.lite?4:7;
        for(let i=0;i<n;i++){ // rivers, each with bends of its own
          const j=seed+i*5.3,b=way+(i-(n-1)/2)*.62+(k.rand(j)-.5)*.3,L=(1.1+.75*k.rand(j+1))*size,bw=(.20+.10*k.rand(j+2))*size,lie=.8*bw,wob=.16*size;
          for(const [w,c,a,kind] of [[1,0x2a6cf0,.95,6],[.8,0x123a9c,.8,0]])k.curve((at,v)=>{const u=1-v*run*.98,r=L*u,o=wob*sin(u*7+j+s*5)*u*(1-.4*u);return at.set(A.x+cos(b)*r-sin(b)*o,lie+(mouthY-lie)*(1-u)**5,A.z+sin(b)*r+cos(b)*o)},bw*w*(.55+.45*sin(pre*PI)),c,a*fade*Math.min(1,pre*5),18,kind,s+i);
          for(let q=0;q<2;q++){const u=1-((s*1.9+k.rand(j+q*3))%1),r=L*u,o=wob*sin(u*7+j+s*5)*u*(1-.4*u);M.set(A.x+cos(b)*r-sin(b)*o,.09,A.z+sin(b)*r+cos(b)*o);if(run>1-u)k.gleam(M,.13*size,pale,.6*fade)}
        }
        M.set(A.x,mouthY,A.z);k.gleam(M,.42*size,blue,.7*pre*fade);k.floor(M,(.9-.5*(pre*3%1))*size,pale,.45*(pre*3%1)*fade,8,s);
      }
      if(after<0)return;
      const f=(1-clamp(after/.55))**1.3;C.copy(to).setY(.55*size);k.gleam(C,1.0*size,blue,f*.9);
      for(let i=0;i<(k.lite?8:14);i++){const j=seed+i*3.7,b=i/14*TAU,r=(.35+1.0*ease(after*2.6))*size*(.8+.4*k.rand(j)),h=Math.max(.05,.35+1.7*after*(1.2+k.rand(j+1))-4.4*after*after);M.set(to.x+cos(b)*r,h,to.z+sin(b)*r);k.gleam(M,.12*size,i%3?pale:k.pearl,1.2*f)}
      C.setY(.08);k.floor(C,(.4+1.4*ease(after/.4))*size,blue,.9*f,7,after);if(after<.5)k.cracks(C,after/.5,seed,.8*size,amber,k.lite?3:4);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;gore(k,p,1.35*size,.5,t,gold);gore(k,p,1.35*size,PI-.5,t,gold);k.gleam(p,.7*size,blue,(1-t)**1.4);k.sparks(p,t*.6,seed,pale,.9,k.lite?6:10)}
  },
  hit:{T:.42,give:.3,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.025*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,clay,.045,7,1.3,4.8,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.35*e.size,dust,.5*f,4)}
  },
  death:{ // his knees go, he tries to rise, and his whole weight comes down on its side
    T:1.95,gate:1.35,sink:1.5,drop:1.9,lands:1.40,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;
      const d=s-1.40;if(d<0)return;const g=1-ease((d-.30)/.25);C.copy(p).setY(.12);k.haze(C,clamp(d/.6),seed,1.4*size,dust,.9*g,k.lite?6:10);shed(k,p,d,seed+9,clay,.08,k.lite?7:13,1.9,4.8,{a:g});if(d<.5)k.cracks(C,d/.5,seed,1.2*size,amber,k.lite?4:7)}
  }
};
export default {
  id:'gugalanna',model:'models/gugalanna.glb',sound:'sounds/gugalanna.mp3',card:'art/gugalanna-1.jpg',icon:'art/gugalanna-spell.webp',focus:[50,35],stance:{size:[1.06,1.18,1.32],light:.95},
  forms:[['The Wild Bull',50,35],['The Bull of Heaven',50,35],['The Stars of Taurus',50,35]],
  data:{name:'Bull of Heaven',cost:4,realm:'mesopotamia',kinds:['beast','devourer'],role:'devourer',range:1,vellum:'mesopotamian',look:['#2c3a78','#ffc45e'],
    myth:'Sent down from the sky against Uruk. It ate the pasture, snapped the palms and drank the river in great slurps, until Gilgamesh and Enkidu met it.',
    ab:{name:'Drink the River',type:'devour',p:330,exec:.22,txt:'Drinks the river dry, then bites for {p}; a rival under 22% health is swallowed.'}},
  lore:['A shepherd at Uruk','It drank, and there was a bank where the water had been. It drank again, and I could see the far side. Nobody spoke. Then it looked up.'],
  spell:[blue,null,null,1.0],signature,
  sounds:{strike0:[0.05,0.3757],strike1:[0.5157,0.3893],hit0:[0.995,0.2428],hit1:[1.3278,0.2407],cast:[1.6585,1.6497],death:[3.3982,1.8951],lands:0.62},
};
