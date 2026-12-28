// The Lion of Al-Lat: 3.5 metres of limestone that stood at her temple in Palmyra, with a gazelle between his paws and a blessing for whoever
// sheds no blood there. Broken in 2015, mended by 2017. No story about him is known, so none is told here. That he can raise the temple's
// columns round his friends is Concord's invention. Waiting to be judged (Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {stand} from '../solids.js';
import {TAU,on,near,bend,falling,shed,drift,clamp,ease} from './kit.js';
const {sin,cos,PI,abs}=Math,C=new Vector3(),H=new Vector3(),lime=0xe6d3ac,dust=0xcdb68c,gold=0xffbe55,warm=0xffe2a6,deep=0x8a5a20,ROCK=[0xe6d3ac,0xcbb38a,0xf2e4c4,0xb89a6c];
const SPINE=['spine_01','spine_02','chest'],TAIL=['tail_2','tail_3','tail_4','tail_5'];
// The mark of a stone paw: four toes and the pad, pressed into the air in front of us
function paw(k,p,size,t,turn,col){const q=ease(t*8),f=(1-t)**1.4,r=(1.25-.25*q)*size;
  const pad=(x,y,w,h)=>{const X=x*cos(turn)-y*sin(turn),Y=x*sin(turn)+y*cos(turn);for(const [m,c,a] of [[1,col,.95],[.45,warm,1.2]])k.curve((at,v)=>{const b=v*TAU;return on(k,at,p,(X+cos(b)*w*.5)*r,(Y+sin(b)*h*.5)*r)},.10*m*size,c,a*f,12)};
  pad(0,-.12,.34,.24);for(let i=0;i<4;i++){const x=(i-1.5)*.19;pad(x,.18-.32*x*x*4,.13,.18)}}
// One limestone column at x,z, `h` of it out of the ground, with light running up its flutes
function pillar(k,x,z,h,r,a,seed){if(h<.05||a<.02)return;const w=r*Math.min(1,a*2);
  stand('column',x,.04,z,w,h,seed,.02,lime);stand('column',x,.04,z,w*1.45,.10,seed+.4,0,ROCK[1]);stand('column',x,h-.02,z,w*1.55,.12,seed+.4,0,ROCK[2]);
  for(let i=-1;i<=1;i++)k.curve((at,v)=>at.set(x,.10+(h-.14)*v,z).addScaledVector(k.right,i*r*.55).addScaledVector(k.view,r*1.15),r*(i?.30:.42),i?gold:warm,(i?.8:1.1)*a,8);
  k.gleam(C.set(x,h+.10,z),r*2.6,gold,.7*a)}

const signature={
  col:gold,
  strike:{ // a paw, the other paw, his forehead, and all of him: the clip does the moving
    recover:.6,life:.55,lands:{attack:.518,attack2:.518,attack3:.484,attack4:.743},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?gold:dust;
      if(n===2)for(let i=0;i<3;i++){const r=(.20+.16*i+.34*ease(t*3))*size;k.curve((at,v)=>{const b=v*TAU;return on(k,at,p,cos(b)*r,sin(b)*r*.86)},(.13-.03*i)*size,i?gold:lime,f*(1-.2*i),18)}
      else paw(k,p,size*(n===3?1.35:1),t,[.25,-.25,0,0][n],col);
      if(n===3){C.copy(e.p).setY(.08);k.cracks(C,t,seed,.95*size,gold,k.lite?4:6);k.floor(C,(.3+.9*ease(t*2.4))*size,gold,.6*f,6,t)}
      k.gleam(p,.36*size,warm,f*.7);shed(k,e.p,t*.55,seed,ROCK[n],.05,n===3?9:6,1.3,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // No Blood Here: he says it, and the temple stands up again round everyone beside him
    recover:1.0,after:1.7,life:.9,lands:{cast:.68},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-1.15)/.5),R=1.22;
      C.copy(p).setY(.06);k.floor(C,(.4+.6*ease(pre))*size,gold,.6*pre*(after<0?1:gone),6,s*.5);
      if(after<0){for(let i=0;i<(k.lite?6:12);i++){const j=seed+i*4.7,u=(k.rand(j)+s*1.3)%1,b=k.rand(j+1)*TAU,r=(1-u*.75)*R;C.set(p.x+cos(b)*r,.08+.7*u*u*size,p.z+sin(b)*r);k.gleam(C,.08*size,i%3?gold:warm,sin(u*PI)*pre)}return} // dust of the temple, drawn back to him
      if(gone<=0)return;
      const n=8,H0=1.35,ring=ease(after/.22);
      for(let j=0;j<2;j++){const r=j?R*ring:R*ring*.86;k.curve((at,v)=>{const b=v*TAU;return at.set(p.x+cos(b)*r,.07,p.z+sin(b)*r)},j?.13:.05,j?gold:warm,.9*gone,k.lite?26:44)}
      for(let i=0;i<(k.lite?16:30);i++){const b=i/(k.lite?16:30)*TAU+s*.25,r=R*.93*ring,h=.05+.05*k.rand(seed+i);k.dash(C.set(p.x+cos(b)*(r-h),.075,p.z+sin(b)*(r-h)),H.set(p.x+cos(b+.04)*(r+h),.075,p.z+sin(b+.04)*(r+h)),.035,warm,1.0*gone)} // the letters of the blessing, going round
      for(let i=0;i<n;i++){const b=(i+.5)/n*TAU,u=clamp((after-.03*i)/.20),h=H0*(1-(1-u)**3)*(.25+.75*gone);pillar(k,p.x+cos(b)*R,p.z+sin(b)*R,h,.105,gone,b)}
      const roof=ease((after-.30)/.2)*gone;if(roof>.02)for(let i=0;i<n;i++){const b=(i+.5)/n*TAU,c=b+TAU/n*roof;for(const [y,w,q] of [[H0+.13,.17,gold],[H0+.24,.07,warm]])k.dash(C.set(p.x+cos(b)*R,y,p.z+sin(b)*R),H.set(p.x+cos(b)*R*(1-roof)+cos(c)*R*roof,y,p.z+sin(b)*R*(1-roof)+sin(c)*R*roof),w,q,1.1*roof)} // the beams that join them
      if(after<.5){const q=ease(after/.5);k.curve((at,v)=>{const b=v*TAU;return at.set(p.x+cos(b)*2.1*q,.09,p.z+sin(b)*2.1*q)},.22*(1-q)+.03,warm,1-q,k.lite?24:40)}
      drift(k,p,after,seed,R,H0,k.lite?8:14,warm,.8*gone,.12);k.lamp(C.copy(p).setY(.9),gold,gone*1.1);
    },
    mark(k,e,t){const p=near(k,e.p),{size}=e,f=1-ease((t-.4)/.6);k.gleam(p,.42*size,warm,(1-t)**1.6*.8);
      for(let i=0;i<2;i++){const r=(.46+.05*i)*size*(.7+.3*ease(t*5));k.curve((at,v)=>{const b=v*TAU;return on(k,at,p,cos(b)*r*.86,sin(b)*r)},(i?.04:.10)*size,i?warm:gold,f,20)}}
  },
  hit:{T:.40,give:.25,life:.55, // chips of limestone
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.025*s*h.side);bend(o,TAIL,'y',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,ROCK[e.seed*7&3],.05,8,1.4,4.8,{a:f});C.copy(e.p);C.y-=.1;k.haze(C,t,e.seed,.35*e.size,dust,.5*f,4)}
  },
  death:{ // he lets himself down slowly, and the gazelle lies down beside him
    T:2.1,gate:1.45,sink:1.6,drop:2.0,lands:1.30,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.1),{p,size,seed}=e;if(s<.6)shed(k,p,s,seed,ROCK[1],.06,8,1.4,4.8,{a:1-ease(s/.6)});
      const d=s-1.30;if(d<0)return;const g=1-ease((d-.4)/.3);C.copy(p).setY(.12);k.haze(C,clamp(d/.75),seed,1.3*size,dust,.9*g,k.lite?6:9);shed(k,p,d,seed+9,lime,.08,k.lite?7:12,1.7,4.8,{a:g});if(d<.55)k.cracks(C,d/.55,seed,1.0*size,gold,k.lite?4:6);drift(k,p,d,seed,.7*size,1.0*size,8,gold,g*.7,.1)}
  }
};
export default {
  id:'allatlion',model:'models/allatlion.glb',sound:'sounds/allatlion.mp3',card:'art/allatlion-1.jpg',icon:'art/allatlion-spell.webp',focus:[50,24],stance:{size:[1.0,1.22,1.38],light:.95},
  forms:[['The Broken Lion',50,24],['The Lion of Al-Lat',50,24],['The Temple Stands',50,24]],
  data:{name:'Lion of Al-Lat',cost:3,realm:'mesopotamia',kinds:['guardian'],role:'bulwark',range:1,mana:150,vellum:'',look:['#cbb38a','#ffbe55'],
    myth:'A limestone lion 3.5 metres tall stood at the temple of Al-Lat in Palmyra, a gazelle safe between his paws. Words cut on him bless whoever sheds no blood there. He was broken in 2015 and restored by 2017.',
    ab:{name:'No Blood Here',type:'shield',p:130,r:1,txt:'Shields himself and every ally beside him for {p}.'}},
  lore:['Conditions of entry','No blood is to be shed on these premises. The lion has been asked how he enforces this. He has never had to. The gazelle has been asked if she feels safe. She was asleep.'],
  spell:[gold,null,null,.62],signature,
  sounds:{strike0:[.05,.4401],strike1:[.5801,.4567],hit0:[1.1268,.2998],hit1:[1.5166,.3052],cast:[1.9118,1.3403],death:[3.3421,1.4725],lands:.47},
};
