// The Rat of the Dam (Sheba). The great dam at Marib was real, and last broke about 570 to 575 AD; the story that large rats gnawed through it was told by later Arab writers.
// The collar of dam blocks and the wall on its back are Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),A=new Vector3(),B=new Vector3(),amber=0xffb050,pale=0xfff0d0,water=0x4c9cb8,deep=0x24586c,foam=0xe0f4f6,stone=0xc09a68,dust=0xa48c68,hair=0x6a4830;
const SPINE=['spine_01','spine_02','chest'];
// Two pairs of long front teeth closing on p: the upper pair from above, the lower from below
function teeth(k,p,size,t,col,turn=0){
  const shut=ease(t*7),f=(1-t)**1.5;
  for(const s of [1,-1])for(const m of [1,-1]){const x=m*.085*size,y0=s*(.52-.36*shut)*size,y1=s*(.20-.24*shut)*size,c=cos(turn),n=sin(turn);on(k,A,p,x*c-y0*n,x*n+y0*c);on(k,B,p,x*c-y1*n,x*n+y1*c);k.dash(A,B,.15*size,col,1.1*f);k.dash(A,B,.06*size,k.pearl,1.5*f)}
}
const signature={
  col:amber,
  strike:{ // two bites that shake, both hands raked down, and a gnawing
    recover:.6,life:.55,lands:{attack:.437,attack2:.437,attack3:.50,attack4:.50},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?pale:amber;
      if(n<2)teeth(k,p,size,t,col,n?-.5:.5);
      else if(n===2)for(let i=0;i<4;i++){const q=ease(t*6-i*.12);if(q>0)k.curve((at,v)=>{const u=v*q;return on(k,at,p,(-.30+.20*i+.14*sin(u*2.6))*size,(.50-1.0*u)*size)},.075*size,i%2?col:k.pearl,1.2*f,10)}
      else{const u=t*3%1;if(t<.8)teeth(k,p,.85*size,u*.55,col,PI/2+.25*sin(t*20));shed(k,e.p,t*.6,seed+4,stone,.05,k.lite?4:7,1.5,4.8,{a:1-ease((t-.6)/.4)})}
      k.gleam(p,.32*size,col,f*.8);k.sparks(p,t*.5,seed,col,.7,k.lite?4:7);shed(k,e.p,t*.5,seed,stone,.035,4,1.2,4.8,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Through the Wall: a piece of the dam stands up before its rival. It is through in one bite, and the water comes after it
    recover:1.0,after:1.15,life:.75,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,way=Math.atan2(to.z-p.z,to.x-p.x),cx=cos(way),cz=sin(way),wx=to.x-cx*.42*size,wz=to.z-cz*.42*size;
      const rows=k.lite?3:4,cols=k.lite?4:5,gone=1-ease((after-.72)/.38);
      if(gone>0)for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){
        const j=seed+r*7.3+c*3.1,side=(c-(cols-1)/2+(r%2?.25:-.25))*.25*size,h=(.10+.205*r)*size,m=.155*size*(.92+.2*k.rand(j)),up=ease(pre*2.3-r*.28-.1*k.rand(j+1));
        if(after<0){if(up<=0)continue;const q=pre>.55?(pre-.55)*.05*sin(s*70+j):0;C.set(wx-cz*side+q,h-(1-up)*.5*size,wz+cx*side+q);if(C.y>-m)toss('chip',C,m*Math.min(1,.4+up),.2*(k.rand(j+2)-.5),.3*k.rand(j+3),.2*(k.rand(j+4)-.5),stone);continue}
        const v=(1.6+1.8*k.rand(j+5))*size,d=(1-Math.exp(-2.4*after))/2.4,out=side*(1+3.2*d),y=Math.max(m*.5,h+(1.5+1.6*k.rand(j+6))*size*d-3.6*after*after),spin=y>m*.5+.01?after*(6+5*k.rand(j+7)):j;
        C.set(wx+cx*v*d-cz*out,y,wz+cz*v*d+cx*out);toss('chip',C,m*gone,spin,spin*.6,j,stone);
      }
      if(after<0){if(pre>.3){C.set(wx,.12,wz);k.haze(C,pre,seed,.7*size,dust,.5*sin((pre-.3)/.7*PI),k.lite?3:5)}return}
      // the flood through the gap: dark water with white on top, low along the floor
      const n=k.lite?4:7,run=ease(after*2.6),f=1-ease((after-.55)/.5);
      if(f>0)for(let i=0;i<n;i++){const j=seed+i*5.3,b=way+(i-(n-1)/2)*.26,L=(1.7+.7*k.rand(j))*size,bw=(.24+.12*k.rand(j+1))*size;
        for(const [w,c,a,lift] of [[1,water,.62,0],[.30,foam,.34,.05]])k.curve((at,v)=>{const u=v*run,o=.10*size*sin(u*8+j-s*9)*u;return at.set(wx+cos(b)*L*u-sin(b)*o,(.42*(1-u)**3+.07+lift)*size,wz+sin(b)*L*u+cos(b)*o)},bw*w*(1-.35*after),c,a*f,16,6,s*2+i)}
      for(let i=0;i<(k.lite?9:18);i++){const j=seed+i*2.9,b=way+(k.rand(j)-.5)*1.9,v=(1.1+1.6*k.rand(j+1))*size,y=.3*size+(1.5+1.6*k.rand(j+2))*size*after-4.6*after*after;if(y>.05){C.set(wx+cos(b)*v*after,y,wz+sin(b)*v*after);k.gleam(C,.09*size,i%3?foam:water,1.1*f)}}
      C.copy(to).setY(.08);k.floor(C,(.4+.9*run)*size,water,.13*f,7,after);C.setY(.5*size);k.gleam(C,.6*size,pale,.7*(1-clamp(after/.35))**1.5);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;teeth(k,p,1.5*size,t,pale);k.gleam(p,.6*size,amber,(1-t)**1.4);k.sparks(p,t*.6,seed,foam,.9,k.lite?6:10)}
  },
  hit:{T:.42,give:.26,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.026*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,hair,.045,7,1.2,1.8,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.35*e.size,dust,.5*f,4)}
  },
  death:{ // it spins once and drops on its side; under the wall, its legs give
    T:1.9,gate:1.35,sink:1.4,drop:1.8,lands:1.05,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.9),{p,size,seed}=e,d=s-1.05;if(d<0||d>.62)return;const g=1-ease((d-.30)/.30);C.copy(p).setY(.10);k.haze(C,clamp(d/.65),seed,1.0*size,dust,.8*g,k.lite?4:8);shed(k,p,d,seed+9,stone,.05,k.lite?5:9,1.5,4.8,{a:g})}
  }
};
export default {
  id:'damrat',model:'models/damrat.glb',sound:'sounds/damrat.mp3',card:'art/damrat-1.jpg',icon:'art/damrat-spell.webp',focus:[50,40],stance:{size:[.92,1.06,1.26],light:1},
  forms:[['Teeth like Chalk',50,40],['Teeth of Iron',50,40],['The Broken Dam',50,40]],
  data:{name:'The Rat of the Dam',cost:3,realm:'sheba',kinds:['trickster'],role:'devourer',range:1,vellum:'',look:['#6a4428','#ffb85c'],
    myth:'Large rats gnawed through the great dam at Marib, says the legend. The dam was real: it watered Sheba for over a thousand years, and last broke in the 570s.',
    ab:{name:'Through the Wall',type:'devour',p:300,exec:.24,txt:'Bites through for {p}; a rival under 24% health is finished.'}},
  lore:['A keeper of the dam','I put my ear to the stone to hear the water. I heard teeth.'],
  spell:[amber,null,null,.9],signature,
  sounds:{"strike0":[0.05,0.4443],"strike1":[0.5843,0.4666],"hit0":[1.1409,0.2225],"hit1":[1.4534,0.2206],"cast":[1.764,2.0997],"death":[3.9536,1.7496],"lands":0.95},
};
