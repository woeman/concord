// The Re'em of ancient Israel. The Hebrew Bible names a wild ox too strong to yoke (Job 39:9-12); the Talmud (Zevahim 113b) says it was too big for Noah's ark,
// and that only its nose was let in. It was very likely the aurochs, the wild ox of the ancient Near East. The hill and the trees on his back are Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),M=new Vector3(),A=new Vector3(),X=new Vector3(),Y=new Vector3(),Z=new Vector3(),amber=0xffb066,pale=0xffe2b4,sea=0x6fb4c4,foam=0xd6f0f4,dust=0x8f7860,clay=0x6a4c36,wood=0x9a6a42;
const SPINE=['spine_01','spine_02','chest'];
// The path of one horn: wide and low, thick where it bites
function gore(k,p,size,turn,t,col){const q=ease(t*7),f=(1-t)**1.5;
  for(const [w,c,a] of [[.22,col,.85],[.07,pale,1.4]])k.curve((at,v)=>{const b=(-.5+1.4*v*q)*PI*.60,r=(.66+.10*v)*size,x=cos(b)*r-.44*size,y=sin(b)*r-.12*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},w*size,c,a*f,14)}
// Drops thrown up from p and falling back
function spray(k,p,s,seed,r,n,h){if(s<0||s>.75)return;for(let i=0;i<(k.lite?n*.6:n);i++){const j=seed+i*3.7,b=i/n*TAU+k.rand(j)*.4,q=r*(.7+(.5+.7*k.rand(j+1))*s*1.5),y=.08+h*(1.4+k.rand(j+2))*s*1.9-4.2*s*s*h;if(y>.05){M.set(p.x+cos(b)*q,y,p.z+sin(b)*q);k.gleam(M,.10*h*(1.3-s),i%3?sea:foam,1.1*(1-s/.75))}}}
// The two leaves of the ark's door: they close on him, will not meet, and go down flat when he stamps
function doors(k,p,face,size,pre,after){
  const shut=ease((pre-.12)/.5),up=ease(pre/.22),fall=after>0?ease(after*4.2):0,sink=after>0?ease((after-.75)/.35):0,h=1.45*size*up*(1-sink);if(h<.05)return;
  for(const m of [-1,1]){const hx=face+PI/2,open=(1.35-1.02*shut)*m,shake=after<0&&pre>.62?.035*sin(pre*90):0;
    A.set(p.x+cos(face)*.62*size+cos(hx)*m*.98*size*(1+.25*fall),-.02-.22*sink,p.z+sin(face)*.62*size+sin(hx)*m*.98*size*(1+.25*fall));
    const w=hx+PI*(m>0?1:0)+open*-1+shake;X.set(cos(w),0,sin(w));Z.set(cos(face),0,sin(face)).addScaledVector(X,-(cos(face)*X.x+sin(face)*X.z)).normalize();
    Y.set(0,cos(fall*1.5),0).addScaledVector(Z,sin(fall*1.5));Z.crossVectors(X,Y).multiplyScalar(.42);lay('door',A,X,Y,Z,.62*size*(1-sink*.6),h,wood)}
}
const signature={
  col:amber,
  strike:{ // two horns, a ram and both forefeet: the clip does all the moving
    recover:.6,life:.55,lands:{attack:.484,attack2:.484,attack3:.47,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?pale:amber;
      if(n<2)gore(k,p,size,n?PI-.4:.4,t,col);
      else if(n===2)for(let i=0;i<(k.lite?6:9);i++){const b=i/9*TAU+k.rand(seed+i)*.5,r=(.18+.55*ease(t*5))*size;k.dash(on(k,k.a,p,cos(b)*r,sin(b)*r),on(k,k.b,p,cos(b)*r*1.5,sin(b)*r*1.5),.10*size,i%2?col:pale,1.2*f)}
      else{C.copy(e.p).setY(.06);k.cracks(C,t,seed,1.0*size,amber,k.lite?4:7);k.haze(C,t,seed,.8*size,dust,.7*f,k.lite?3:6)}
      k.gleam(p,.32*size,col,f*.8);k.sparks(p,t*.5,seed,amber,.7,k.lite?4:7);shed(k,e.p,t*.5,seed,clay,.05,6,1.4,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Too Big for the Ark: the door closes on him and will not shut; he stamps it flat, and the flood runs in to him from all round
    recover:1.05,after:1.35,life:.75,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.80)/.20),face=e.to&&(e.to.x-p.x||e.to.z-p.z)?Math.atan2(e.to.z-p.z,e.to.x-p.x):PI/2;
      doors(k,p,face,size,pre,after);
      C.copy(p).setY(.06);if(after<0){if(pre>.55)k.haze(C,pre,seed,.9*size,dust,.5*(pre-.55),k.lite?3:5);return}
      const n=k.lite?2:3;
      for(let i=0;i<n;i++){const u=clamp(after*1.25-i*.20);if(u<=0||u>=1)continue;const r=(1.95-1.15*ease(u))*size,a=sin(u*PI);   // rings of flood that close on him: rivals are drawn in
        for(const [w,c,g] of [[.20,sea,.75],[.07,foam,1.0]])k.curve((at,v)=>{const b=v*TAU,q=r*(1+.045*sin(b*5+i*2+s*4)+.03*sin(b*9-s*5));return at.set(p.x+cos(b)*q,.09+.05*sin(b*7+s*6),p.z+sin(b)*q)},w*size,c,g*a*gone,k.lite?26:40)}
      spray(k,C,after,seed,.55*size,k.lite?9:16,.95*size);
      if(after<.8)k.cracks(C,after/.8,seed,1.4*size,amber,k.lite?5:8);k.haze(C,clamp(after/1.0),seed+3,1.25*size,dust,.65*gone,k.lite?4:8);shed(k,p,after,seed+7,wood,.085,k.lite?7:12,2.0,4.8,{a:gone});
      joint(e,'spine_02',A,.7).addScaledVector(k.view,.2*size);k.gleam(A,.7*size,amber,.7*(1-clamp(after/.5)));k.lamp?.(A,amber,(1-clamp(after/.7))*.9);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;k.gleam(p,.6*size,foam,(1-t)**1.4*.8);k.sparks(p,t*.6,seed,foam,.8,k.lite?5:8)}
  },
  hit:{T:.42,give:.22,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.020*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,clay,.045,6,1.3,4.8,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.35*e.size,dust,.5*f,4)}
  },
  death:{ // his knees go, he tries to rise, and a hill comes down on its side
    T:2.0,gate:1.4,sink:1.5,drop:1.9,lands:1.42,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e,d=s-1.42;if(d<0)return;const g=1-ease((d-.30)/.25);C.copy(p).setY(.12);k.haze(C,clamp(d/.6),seed,1.4*size,dust,.9*g,k.lite?6:10);shed(k,p,d,seed+9,clay,.08,k.lite?7:13,1.9,4.8,{a:g});spray(k,C,d,seed+4,.5*size,k.lite?6:10,.7*size);if(d<.5)k.cracks(C,d/.5,seed,1.2*size,amber,k.lite?4:7)}
  }
};
export default {
  id:'reem',model:'models/reem.glb',sound:'sounds/reem.mp3',card:'art/reem-1.jpg',icon:'art/reem-spell.webp',focus:[50,35],stance:{size:[.92,1.10,1.44],light:1},
  forms:[['The Calf',50,40],['The Rope That Broke',50,38],['The Hill That Walks',50,40]],
  data:{name:'The Re’em',cost:3,realm:'israel',kinds:['beast'],role:'bulwark',range:1,hpMul:.95,atkMul:.95,vellum:'',look:['#6d4b34','#e2a765'],
    myth:'A wild ox of the Hebrew Bible, too strong to yoke. The Talmud says it was so big that only its nose fitted in Noah’s ark.',
    ab:{name:'Too Big for the Ark',type:'taunt',p:260,r:2,dur:2.5,txt:'Shields itself for {p}, and nearby rivals must attack it for 2.5 seconds.'}},
  lore:['A carpenter, before the rain','I measured the door, and then I measured him. I went back and measured the door again.'],
  spell:[amber,null,null,.95],signature,
  sounds:{strike0:[0.05,0.4161],strike1:[0.5561,0.4334],hit0:[1.0795,0.2433],hit1:[1.4127,0.244],cast:[1.7467,2.0998],death:[3.9365,2.1],lands:0.95},
};
