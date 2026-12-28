// The Grinning Mask. Clay masks with a fixed grin were laid in Punic graves; one of the finest is from San Sperate in Sardinia, 300s BC. They are
// thought to have frightened evil away from the dead. That one of them floats, gathers others and laughs aloud is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {lay} from '../solids.js';
import {TAU,on,near,bend,falling,shed,joint,clamp,ease} from './kit.js';
const {sin,cos,PI,abs}=Math,C=new Vector3(),A=new Vector3(),B=new Vector3(),H=new Vector3();
const bone=0xffe6bc,fire=0xff8a3a,glaze=0x9ff0d8,CLAY=0xb8694a,DUST=0x8d5a44,LINEN=0xc4b494,TOOTH=0xe6d2a8,INK=0x1c1420,WINE=0x4a2450;
// A grin by itself on the air, `w` across: a mouth full of fire that curls up at the ends, with two rows of blunt clay teeth in it. `open` parts them
const DN=new Vector3(),RT=new Vector3();
function grin(k,p,w,open,a,col=fire,tilt=0){
  if(a<.03||open<.02)return;const ct=cos(tilt),st=sin(tilt),at=(o,x,y)=>on(k,o,p,(x*ct-y*st)*w,(x*st+y*ct)*w),up=x=>.62*x*x-.05,lo=x=>up(x)-(.10+.36*open)*(1-(2*x)**2)**.7;
  k.haze(at(C,0,-.08),.35,3,.52*w,INK,.95*a,k.lite?1:3);
  const m=k.lite?7:11;for(let i=0;i<m;i++){const x=((i+.5)/m-.5)*1.02,h=up(x)-lo(x);k.gleam(at(C,x,(up(x)+lo(x))/2),(.075+.62*h)*w,col,.62*a)} // the fire behind the teeth
  for(const f of [up,lo])k.curve((o,v)=>{const x=(v-.5)*1.04;return at(o,x,f(Math.max(-.499,Math.min(.499,x))))},.15*w,col,1.1*a,k.lite?8:14);
  const n=k.lite?5:7,s=ease(Math.min(1,a*2));RT.copy(k.right).multiplyScalar(ct).addScaledVector(k.up,st);DN.copy(k.up).multiplyScalar(ct).addScaledVector(k.right,-st);
  for(let i=0;i<n;i++){const x=((i+.5)/n-.5)*.86,h=(up(x)-lo(x))*.40+.02,big=(1-.35*(2*x)**2)*s;
    lay('column',near(k,at(A,x,up(x)),.10),RT,B.copy(DN).negate(),k.view,.052*w*big,h*w*big,TOOTH);lay('column',near(k,at(A,x*.94,lo(x*.94)),.10),RT,DN,k.view,.050*w*big,h*.85*w*big,TOOTH)}
}
const signature={
  col:fire,
  strike:{ // it laughs at one of them, and the laugh bites. The mouth is a different one each time
    recover:.6,life:.62,lands:{attack:.46,attack2:.46,attack3:.46,attack4:.46},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,big=n===3?1.3:e.crit?1.15:1,shut=t<.22?1-ease(t/.22):.42*abs(sin((t-.22)*13))*(1-t),f=1-ease((t-.55)/.4),side=n%2?1:-1,w=.86*size*big;
      if(n===2)for(let i=0;i<3;i++){const u=clamp(t*1.25-i*.10);if(u<=0)continue;grin(k,on(k,H,p,(i-1)*.36*size,(.12*(i%2)+.10*u)*size),.52*size,.35+.75*(1-ease(u*4)),f,i===1?fire:glaze,(i-1)*-.3)} // three little ones
      else{grin(k,on(k,H,p,0,.04*size),w*(1+.12*(1-ease(t*6))),.22+1.0*shut,f*1.1,n===1?glaze:fire,side*.16)}
      k.gleam(p,.42*size*big,e.crit?bone:fire,(1-t)**2*.8);
      shed(k,e.p,Math.max(0,t-.12)*.62,seed,CLAY,.05,n===3?10:6,1.4,4.9,{a:1-ease((t-.65)/.35)});shed(k,e.p,t*.62,seed+7,LINEN,.05,3,1.0,1.6,{a:f});
      C.copy(e.p).setY(.10);k.haze(C,t,seed,.6*size*big,WINE,.55*f,k.lite?2:4);
    }
  },
  cast:{ // Last Laugh: it draws the whole room's breath in, holds it, and gives it back laughing. The grins go out in rings, three times
    recover:1.05,after:1.3,life:1.25,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.85)/.4);joint(e,'head',B,1.1*size);
      C.copy(p).setY(.07);k.floor(C,(.6+.7*ease(pre))*size,INK,.85*ease(pre*1.4)*gone,8,s*.4);
      if(after<0){ // smoke and old linen run in along the ground and up to the mouth
        for(let i=0;i<(k.lite?6:14);i++){const j=seed+i*3.7,v=(k.rand(j)+s*1.35)%1,b=k.rand(j+1)*TAU+v*2.4,r=1.75*(1-v)**1.2*size;C.set(p.x+cos(b)*r,.12+(B.y-.12)*v*v,p.z+sin(b)*r);k.haze(C,.4,j,(.24-.12*v)*size,i%3?INK:WINE,.8*sin(v*PI)*pre,1);if(i%4===0)k.gleam(C,.07*size,glaze,sin(v*PI)*pre)}
        k.gleam(near(k,A.copy(B)),.55*size*pre*pre,fire,.5*pre*pre);return}
      for(let r=0;r<3;r++){const d=after-r*.20,u=clamp(d/.80);if(d<=0||u>=1)continue;const R=(.35+1.95*ease(u))*size,a=(1-u)**1.1,n=k.lite?5:9;
        C.copy(p).setY(.08+.012*r);k.floor(C,R,r===1?glaze:fire,.75*a,7,r+s*.4);
        for(let i=0;i<n;i++){const j=seed+i*5.3+r*17,b=(i+r*.5)/n*TAU+seed;C.set(p.x+cos(b)*R,(.16+.22*sin(u*PI))*size,p.z+sin(b)*R);k.haze(C,.4,j,(.20+.16*u)*size,i%2?WINE:INK,.75*a,1);if(i%3===0)k.gleam(C,.10*size,fire,a)}} // each laugh shoves the smoke outward
      near(k,B,.7);const ha=abs(sin(after*PI/.20)); // the big one over it, that opens three times
      if(after<.95){const a=(1-ease((after-.62)/.33));H.copy(B);H.y+=(.60+.20*after)*size;grin(k,H,1.15*size,.35+.85*ha,a,fire,.05*sin(after*31));}
      if(after<.4)k.gleam(B,1.0*size,bone,(1-after/.4)**1.7*.55);k.lamp?.(B,fire,(1-clamp(after/.9))*.9);shed(k,p,after,seed,CLAY,.045,k.lite?5:9,1.7,4.8,{a:gone});
    },
    mark(k,e,t){ // each of those who heard it: the grin stays over them, and their strength runs down out of it
      const {p,size,seed}=e,s=t*1.25,a=1-ease((s-.85)/.35);on(k,H,near(k,p,.5),0,.58*size);grin(k,H,.60*size,.25+.8*abs(sin(s*15))*(1-ease(s/.7)),a*1.05,fire,.12*sin(s*22)*(1-clamp(s)));
      for(let i=0;i<(k.lite?4:9);i++){const j=seed+i*4.7,v=(k.rand(j+1)+s*1.1)%1,b=k.rand(j)*TAU+s*.8,r=(.26+.22*k.rand(j+2))*size;C.set(p.x+cos(b)*r,(1.1*(1-v)**2+.06)*size,p.z+sin(b)*r);k.haze(C,.35,j,.14*size,i%3?INK:WINE,.9*a*sin(v*PI),1)}
      C.copy(p).setY(.08);k.floor(C,.62*size,INK,.8*a,7,s);if(s<.3)k.gleam(near(k,p),.5*size,fire,(1-s/.3)**1.5*.7);
    }
  },
  hit:{T:.42,give:.3,life:.6, // it is fired clay: it rings, and a corner comes off
    pose(t,o,h){bend(o,['head'],'z',.05*bump(t,.18)*h.power*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,CLAY,.05,7,1.4,4.8,{a:f});shed(k,e.p,t*.6,e.seed+5,DUST,.03,4,1.1,4.6,{a:f});k.gleam(near(k,e.p),.22*e.size,bone,(1-t)**2*.6)}
  },
  death:{ // it breaks on the floor. The laugh gets out, goes up, and shuts
    T:2.0,gate:1.35,sink:1.6,drop:1.7,lands:1.02,
    pose(){},
    draw(k,e,t){
      const s=falling(e,t,2.0),{p,size,seed}=e,d=s-.98;if(d<0)return;const g=1-ease((d-.65)/.4);
      shed(k,p,d,seed,CLAY,.085,k.lite?8:14,1.7,4.8,{a:g});shed(k,p,d,seed+41,DUST,.045,k.lite?5:10,2.1,4.9,{a:g});shed(k,p,d,seed+77,LINEN,.07,5,1.2,1.3,{a:g});
      C.copy(p).setY(.09);k.haze(C,clamp(d/1.05),seed,1.0*size,0x9a7a62,.55*g,k.lite?4:7);k.floor(C,1.05*size,INK,.6*g,8,d);if(d<.5)k.cracks(C.setY(.08),d/.5,seed,.9*size,fire,k.lite?4:6);
      const u=clamp((d-.10)/.85);if(u>0&&u<1){H.copy(near(k,p,.5));H.y=(.5+1.1*u)*size;grin(k,H,.80*size,.15+.9*abs(sin(u*12))*(1-u),1-ease((u-.6)/.4),glaze,.2*sin(u*9))}
    }
  }
};
export default {
  id:'grinmask',model:'models/grinmask.glb',sound:'sounds/grinmask.mp3',card:'art/grinmask-1.jpg',icon:'art/grinmask-spell.webp',focus:[50,40],stance:{size:[1.06,1.22,1.42],light:1.15},
  forms:[['The Cracked Grin',50,42],['The Grin with Hands',50,38],['A Whole Room Laughing',50,40]],
  data:{name:'The Grinning Mask',cost:4,realm:'phoenicia',kinds:['deathless'],role:'hexer',range:3,hpMul:1.30,atkMul:1.22,vellum:'',look:['#6a3226','#ff8a3a'],
    myth:'People of Phoenicia\'s western colonies laid clay masks with a fixed grin in their graves. This one follows a mask from San Sperate in Sardinia, made in the 300s BC. They were probably meant to frighten evil away from the dead.',
    ab:{name:'Last Laugh',type:'scream',p:290,r:2,weak:.3,txt:'Laughs at rivals within 2 squares: {p} damage and they hit 30% softer for 3 seconds.'}},
  lore:['From the potter, to a customer who complained','You asked for a face that would scare off anything that came near your father. You now say that it is laughing at you. Madam, it is laughing at everyone. That is how it works. Please put it in the grave and close the grave.'],
  spell:[fire,'wind',null,1.0],signature,
  sounds:{strike0:[0.05, 0.5165],strike1:[0.6565, 0.5231],hit0:[1.2696, 0.16],hit1:[1.5196, 0.2058],cast:[1.8154, 2.1],death:[4.0054, 2.0995],lands:1.0},
};
