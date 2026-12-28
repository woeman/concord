// The Goat in the Thicket: a goat of gold, lapis and shell standing in a flowering tree, one of a pair from the Royal Cemetery at Ur, about 2500 BC,
// now in the British Museum and the Penn Museum. What it meant is not known. That its leaves heal is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,exp,PI}=Math,C=new Vector3(),D=new Vector3(),X=new Vector3(),Y=new Vector3(),Z=new Vector3(),gold=0xffc65a,pale=0xffe9b0,lapis=0x4a7dff,GILT=[0xffc552,0xe89a2c,0xffdf8c],BLUE=0x2c50c8,SHELL=0xf4e6cc;
const SPINE=['spine_01','spine_02','chest'];
const tint=(j,i)=>i%5===3?BLUE:i%7===5?SHELL:GILT[i%3];
// One leaf of beaten gold at C, turning: `t` is how far it has turned
function leaf(t,size,col){if(size<.01)return;X.set(cos(t),sin(t*.7)*.6,sin(t)).normalize();Z.set(-sin(t),cos(t*1.3)*.5,cos(t));Y.crossVectors(Z,X).normalize();Z.crossVectors(X,Y);lay('feather',C,X,Z,Y,size,size*.62,col)}
// Leaves shaken loose: out, round, and slowly down
function leaves(k,p,s,seed,n,wide,a,size=.17){if(s<0||a<=0)return;if(k.lite)n=Math.ceil(n*.6);for(let i=0;i<n;i++){const j=seed+i*6.1,b=k.rand(j)*TAU+s*1.3,r=wide*(.25+.75*k.rand(j+1))*(1-exp(-3*s)),y=p.y+(.2+1.0*k.rand(j+2))*(1-exp(-4*s))-.62*s*s;C.set(p.x+cos(b)*r,Math.max(.06,y),p.z+sin(b)*r);leaf(j+s*(4+3*k.rand(j+3)),size*a*(.8+.4*k.rand(j+4)),tint(j,i))}}
// A rosette that opens at p, facing us: gold petals outside, lapis inside, as on the tree
function rosette(k,p,r,open,a,turn=0){if(open<=0||a<=0)return;
  for(const [n,l,w,col,off,lift] of [[8,1,.36,gold,0,0],[8,.5,.22,lapis,PI/8,.03]])for(let i=0;i<n;i++){const b=turn+off+i/n*TAU,c=cos(b),s=sin(b);C.copy(p).addScaledVector(k.right,c*r*l*open*.55).addScaledVector(k.up,s*r*l*open*.55).addScaledVector(k.view,.06+lift);
    X.copy(k.right).multiplyScalar(c).addScaledVector(k.up,s).addScaledVector(k.view,.35*(1-open)).normalize();Z.crossVectors(k.view,X).normalize();Y.crossVectors(X,Z);lay('feather',C,X,Z,Y,r*l*open*a,r*w*open*a,col===gold?GILT[i%3]:BLUE)}
  k.gleam(p,.30*r*open,pale,a*.9)}
// Casts whose leaves are in the air. Agora says who was healed, at the moment it shows the number; the leaves then go to exactly those.
const giving=[];
function fall(k,e,t){ // two or three leaves come down on the one who is healed, a rosette opens under it and light rises
  const {p,to,size,seed}=e,s=t*e.life,go=clamp(s/.34),after=s-.30,gone=1-ease((after-.55)/.35);
  if(go<1)for(let i=0;i<(k.lite?3:5);i++){const u=clamp(go*1.25-i*.06);if(u<=0||u>=1)continue;const h=1.1+.35*k.rand(seed+i),q=(at,v)=>{const w=clamp(u-.28*v);return at.set(to.x+(p.x-to.x)*w+sin(w*PI)*.3*(k.rand(seed+i*3)-.5),to.y+.5+(p.y-to.y-.5)*w+sin(w*PI)*h,to.z+(p.z-to.z)*w+sin(w*PI)*.3*(k.rand(seed+i*3+1)-.5))};
    for(let m=1;m<6;m++){q(C,m/6);k.gleam(C,.085*(1-m/8),i%3===1?lapis:gold,1.1*(1-m/7))}q(C,0);leaf(seed+i+u*11,.24,tint(0,i))}
  if(after<=0||gone<=0)return;
  D.copy(p).setY(.07);k.floor(D,(.35+.35*ease(after*4))*size,gold,.34*gone,8,s);
  for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*4.3,u=(k.rand(j)+after*1.1)%1,b=k.rand(j+1)*TAU+u*2.4;C.set(p.x+cos(b)*.46*size,.1+1.25*u*size,p.z+sin(b)*.46*size);if(i%3)k.gleam(C,.06*size,i%2?gold:pale,1.3*sin(u*PI)*gone);else leaf(j+u*6,.15*size*sin(u*PI)*gone,tint(0,i))}
  k.gleam(p,.6*size,gold,.55*(1-clamp(after/.4)));
}
const signature={
  col:gold,
  strike:{ // he shakes the tree, butts the trunk or stamps on it, and a flower of thin gold flies out and opens on whoever he is looking at
    recover:.6,life:.6,lands:{attack:.47,attack2:.47,attack3:.52,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,big=n===3?1.3:1;
      rosette(k,D.copy(p),.40*size*big,ease(t*5),1-ease((t-.45)/.4),seed+t*1.4);
      for(let i=0;i<5;i++){const b=seed+i/5*TAU,r=(.3+.6*ease(t*4))*size*big;k.dash(on(k,k.a,p,cos(b)*r*.6,sin(b)*r*.6),on(k,k.b,p,cos(b)*r,sin(b)*r),.07*size,e.crit?pale:i%2?lapis:gold,1.2*f)}
      k.gleam(p,.34*size*big,e.crit?pale:gold,f*.8);k.sparks(p,t*.55,seed,pale,.7,k.lite?4:8);leaves(k,e.p,t*.6,seed+3,n>1?6:4,.6*size,1-ease((t-.65)/.35),.13);
    }
  },
  cast:{ // Golden Leaves: the whole tree lights, lets go, and leaves come down on the two who are hurt most
    recover:1.05,after:1.15,life:.7,lands:{cast:.97},
    pose(){},
    healed(board,f){for(let i=giving.length-1;i>=0;i--){const g=giving[i];if(g.done||f.side!==g.a.side)continue;board.battleLight?.sign(fall,f,{life:1.2,follow:true,target:g.a,col:gold})}},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.7)/.4);
      const open=Math.abs(after)<.12,at=giving.findIndex(g=>g.e===e);if(open&&at<0)giving.push({e,a:e.actor});else if(!open&&at>=0)giving.splice(at,1);
      const top=joint(e,'tree_3',D,1.1);
      k.floor(X.copy(p).setY(.07),(.4+.4*ease(pre))*size,gold,.32*ease(pre*1.5)*gone,8,s);
      for(let i=0;i<3;i++){const b=i/3*TAU+s*5;for(let m=0;m<7;m++){const v=m/7,w=b-v*1.5,h=clamp(pre*1.15-v*.35),r=(.62-.28*h)*size;C.set(top.x+cos(w)*r,.1+(top.y+.1)*h,top.z+sin(w)*r);k.gleam(C,.085*size*(1-.7*v),i===1?lapis:gold,1.1*(1-v)*ease(pre*3)*(1-ease(after/.18)))}}
      for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*3.7,u=(k.rand(j)+s*1.5)%1,b=k.rand(j+1)*TAU+u*3;C.set(top.x+cos(b)*.5*size*(1-.5*u),.1+top.y*u,top.z+sin(b)*.5*size*(1-.5*u));k.gleam(C,.055*size,i%3?gold:pale,1.2*sin(u*PI)*ease(pre*2)*(1-ease(after/.3)))}
      if(after<0||gone<=0)return;
      const f=(1-clamp(after/.55))**1.3;k.gleam(top,.95*size,gold,.55*f);
      for(let i=0;i<(k.lite?8:14);i++){const j=seed+i*2.3,b=i/14*TAU+k.rand(j)*.3,r=(.35+1.15*(1-exp(-4.5*after)))*size;C.set(top.x+cos(b)*r,top.y+.3*sin(j)+.12-.5*after*after,top.z+sin(b)*r);k.gleam(C,.10*size,i%3?gold:lapis,1.2*f)}
      leaves(k,top,after,seed,k.lite?10:18,1.5*size,gone,.20*size);k.lamp?.(top,gold,f);
    }
  },
  hit:{T:.44,give:.75,life:.6, // flakes of shell and a leaf
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,SHELL,.035,5,1.3,4.6,{a:f});leaves(k,e.p,t*.6,e.seed+5,3,.5,f,.12);k.sparks(e.p,t*.6,e.seed,gold,.5,4)}
  },
  death:{ // his feet come off the tree, and he and it go down together
    T:2.0,gate:1.4,sink:1.5,drop:1.9,lands:1.44,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;leaves(k,p,s-.25,seed,k.lite?6:11,1.0*size,1-ease((s-1.55)/.35));
      const d=s-1.44;if(d<0)return;const g=1-ease((d-.30)/.25);C.copy(p).setY(.12);k.haze(C.clone(),clamp(d/.7),seed,1.1*size,0x9a8058,.7*g,k.lite?5:8);leaves(k,p,d,seed+9,k.lite?6:10,1.2*size,g,.15);shed(k,p,d,seed+4,SHELL,.05,k.lite?5:9,1.6,4.8,{a:g});k.sparks(p,d,seed,pale,1,k.lite?5:9)}
  }
};
export default {
  id:'ramthicket',model:'models/ramthicket.glb',sound:'sounds/ramthicket.mp3',card:'art/ramthicket-1.jpg',icon:'art/ramthicket-spell.webp',focus:[50,30],stance:{turn:-.55,size:[.95,1.12,1.42],light:1},
  forms:[['The Bare Tree',50,30],['Gold, Lapis and Shell',50,30],['The Tree in Flower',50,30]],
  data:{name:'The Goat in the Thicket',cost:2,realm:'sumer',kinds:['beast'],role:'mystic',range:3,vellum:'mesopotamian',look:['#2c50c8','#ffc65a'],
    myth:'A goat of gold, lapis and shell stands with its feet in a flowering tree. Two of them lay in a grave at Ur, about 2500 BC. Nobody knows what they meant.',
    ab:{name:'Golden Leaves',type:'heal',n:2,p:90,txt:'Shakes the tree: heals the two most hurt allies for {p}.'}},
  lore:['A conservator','I have spent a winter putting him back together, one leaf at a time. I still can’t tell you if he is eating the tree or holding it up. He looks as if he knows.'],
  spell:[gold,null,null,.60],signature,
  sounds:{strike0:[0.05,0.5018],strike1:[0.6418,0.4847],hit0:[1.2165,0.2619],hit1:[1.5684,0.265],cast:[1.9233,1.8717],death:[3.885,2.0456],lands:0.6},
};
