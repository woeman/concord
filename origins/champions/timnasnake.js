// The Copper Snake of Timna. A cast copper snake about twelve centimetres long, its head covered with gold, found by Beno Rothenberg in 1969 in the small desert
// shrine beside the copper mines of Timna. It was left there in the 1100s BC, when Midianite potters and miners used the shrine and hung it with red and yellow cloth.
// It has no pole and is not the snake of the Bible's story. Its size and the smelter at three stars are Concord's.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),D=new Vector3(),K=new Vector3(),copper=0xff7a3c,gold=0xffcf5a,white=0xfff0c8,green=0x4fd0a8,ember=0xff4a12,dust=0x9a6a48;
const BITS=[0xc8673a,0x56a890,0xd8a040];
// Two fangs that go in side by side, and the bright metal they leave
function fangs(k,p,size,turn,t,col){
  const drop=ease(t*7),f=1-ease((t-.38)/.62);
  for(const m of [-1,1])for(const [w,c,a] of [[.15,col,.9],[.055,white,1.4]])k.curve((at,v)=>{const y=(.52-1.0*v*drop)*size,x=m*(.17+.10*sin(v*PI))*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},w*size*(1-.3*t),c,a*f,8);
  for(let i=0;i<(k.lite?4:8);i++){const j=turn*9+i*4.1,b=i/8*TAU+k.rand(j),r=(.12+.55*ease(t*2.2)*(.5+.6*k.rand(j+1)))*size,y=-.9*t*t;on(k,C,p,cos(b)*r,sin(b)*r+y);on(k,H,p,cos(b)*r*.70,sin(b)*r*.70+y);k.dash(H,C,.045*size,i%3?gold:col,1.2*f)}
}
const signature={
  col:gold,
  strike:{ // two bites, a slash across, and a stab from above
    recover:.55,life:.5,lands:{attack:.52,attack2:.52,attack3:.57,attack4:.67},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,c=e.crit?ember:copper;
      if(n===2)for(const [w,q,a] of [[.20,copper,.9],[.06,white,1.4]])k.curve((at,v)=>{const b=-2.4+2.2*v*ease(t*6);return on(k,at,p,cos(b)*.64*size,-sin(b)*.26*size-.05)},w*size,q,a*f,12);
      else fangs(k,p,size*(n===3?1.3:1),[.30,-.30,0,0][n],t,c);
      if(n===3){C.copy(e.p).setY(.05);k.floor(C,(.35+.8*ease(t*2))*size,gold,f*.7,6,t);k.haze(C,t,seed,.8*size,dust,.5*f,k.lite?3:6)}
      k.gleam(p,.32*size,c,f*.8);shed(k,e.p,t*.5,seed,BITS[n%3],.035,4,1.2,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Bright Bite: a flash of gold swept across everything before it, and a green stain left in each of them
    recover:.95,after:1.2,life:.8,lands:{cast:.80},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact;
      joint(e,'jaw',H,1.);D.set(to.x-p.x,0,to.z-p.z).normalize();K.set(-D.z,0,D.x);
      if(after<0){k.gleam(H,.36*size*pre,gold,pre*.9);k.gleam(H,.13*size*pre,white,pre*1.3);k.floor(p,.95*size*ease(pre*1.2),copper,.45*pre,6,s*.5);
        for(let i=0;i<(k.lite?3:7);i++){const j=seed+i*4.7,u=(k.rand(j)+s*1.5)%1,b=k.rand(j+1)*TAU,r=(.25+.45*k.rand(j+2))*size;C.set(p.x+cos(b+u*2)*r,(.05+1.2*u)*size,p.z+sin(b+u*2)*r);k.gleam(C,.06*size,i%2?gold:copper,sin(u*PI)*pre)}
        return}
      const reach=Math.max(1.0,Math.hypot(to.x-p.x,to.z-p.z)*.92); // the sweep: a crescent of light from one side to the other
      if(after<.42){const q=ease(after/.20),f=1-ease((after-.12)/.30);for(const [w,c,a,h] of [[.42,ember,.55,.50],[.22,gold,1.,.55],[.07,white,1.6,.58]])k.curve((o,v)=>{const b=-1.05+2.1*v*q,r=reach*(1+.06*sin(v*PI));return o.set(p.x+(D.x*cos(b)+K.x*sin(b))*r,h*size,p.z+(D.z*cos(b)+K.z*sin(b))*r)},w*size*(1-.3*after),c,a*f,k.lite?12:20);
        k.lamp(C.copy(to).setY(.8),gold,1.1*f);k.sparks(C.setY(.55*size),after,seed,white,.9,k.lite?5:9)}
      const g=clamp((after-.10)/.25)*(1-ease((t-.80)/.20));if(g>0){ // what stays in the wound: green rust, creeping
        for(let i=0;i<(k.lite?4:8);i++){const j=seed+i*3.3,u=(k.rand(j)+after*.8)%1,b=k.rand(j+1)*TAU,r=(.18+.30*k.rand(j+2))*size;C.set(to.x+cos(b)*r,(.10+.9*u)*size,to.z+sin(b)*r);k.gleam(C,.085*size*(1-u*.5),green,sin(u*PI)*g*.9)}
        k.floor(C.copy(to).setY(.05),.62*size,green,.45*g,6,-after)}
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;fangs(k,p,1.4*size,.2,t,copper);k.gleam(p,.55*size,gold,(1-t)**1.4);k.gleam(p,.40*size,green,sin(clamp(t*1.2)*PI)*.7);k.sparks(p,t*.6,seed,gold,1.,k.lite?6:10)}
  },
  hit:{T:.42,give:.4,life:.5, // struck metal: it rings, and flakes fly
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,['head'],'z',.10*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.5,e.seed,BITS[e.seed*7%3|0],.035,5,1.3,4.6,{a:f});k.sparks(e.p,t*.5,e.seed,gold,.8,k.lite?3:6)}
  },
  death:{ // it falls with a clang, and the last heat goes out of the copper
    T:1.95,gate:1.25,sink:1.5,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;
      if(s<.5)k.sparks(C.copy(p).setY(1.2*size),s,seed,gold,.9,k.lite?4:8);
      const d=s-1.22;if(d<0)return;const g=1-ease((d-.38)/.3);C.copy(p).setY(.1);k.haze(C,clamp(d/.7),seed,1.2*size,dust,.7*g,k.lite?5:8);k.floor(C,(.4+1.0*ease(d/.5))*size,copper,(1-clamp(d/.6))*.7,6,d*.3);
      for(let i=0;i<(k.lite?3:7);i++){const j=seed+i*3.1,b=k.rand(j)*TAU,r=(.2+.5*k.rand(j+1))*size,y=(.1+1.3*ease(d/.8)*(.5+k.rand(j+2)))*size;C.set(p.x+cos(b)*r,y,p.z+sin(b)*r);k.gleam(C,.07*size,i%3?ember:green,g)}}
  }
};
export default {
  id:'timnasnake',model:'models/timnasnake.glb',sound:'sounds/timnasnake.mp3',card:'art/timnasnake-1.jpg',icon:'art/timnasnake-spell.webp',focus:[55,40],stance:{size:[1.30,1.14,1.08],light:1.05},
  forms:[['Raw Copper, Gone Green',50,50],['The Gold Head and the Striped Cloth',50,40],['Out of the Smelter',55,30]],
  data:{name:'The Copper Snake of Timna',cost:2,realm:'israel',kinds:['serpent'],role:'trapper',range:2,hpMul:.95,atkMul:.95,vellum:'',look:['#e08a48','#ffcf5a'],
    myth:'Diggers found a small copper snake with a gold head in a miners\' shrine at Timna, in the Negev desert. It was left there more than 3,100 years ago, along with scraps of red and yellow cloth.',
    ab:{name:'Bright Bite',type:'cleave',p:160,poison:36,txt:'Slashes the target and those beside it for {p} damage each, and leaves green rust that goes on biting for 3 seconds.'}},
  lore:['Label, small case, room four','Snake. Copper, with gold leaf. Length twelve centimetres. Purpose unknown. The night guard asks that it be placed facing the wall, and gives no reason.'],
  spell:[gold,null,null,.80],signature,
  sounds:{strike0:[0.05,0.5431],strike1:[0.6831,0.6442],hit0:[1.4173,0.3397],hit1:[1.8471,0.2969],cast:[2.234,1.9666],death:[4.2905,2.0998],lands:0.8},
};
