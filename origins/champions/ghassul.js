// The Masked Dancer. On a house wall at Teleilat el-Ghassul, beside the Dead Sea, about 4500 to 3500 BC, somebody painted an eight-pointed star nearly
// two metres across, with masked faces near it. Another wall there shows masked figures walking in line. Nobody knows what either was for. That one
// of them dances, throws paint and heals is Concord's invention, and so is the shape of the robe.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI,exp}=Math,C=new Vector3(),D=new Vector3(),A=new Vector3(),B=new Vector3();
const red=0xe0452a,ochre=0xffb648,cream=0xffe8c0,RUST=0xa8341e,GOLD=0xc88a34,SOOT=0x3a302c,CHALK=0xd8c49a,FLAKE=[RUST,GOLD,CHALK,SOOT,RUST];
// The star as it is on the wall: eight points, each two strokes. `drawn` 0 to 1 lays the strokes one after another; `turn` rolls it
function star(k,p,r,drawn,a,turn=0,w=1){
  if(a<.03||drawn<=0)return;const at=(o,i,q)=>{const b=turn+i*PI/8,l=i%2?r*.60:r;return on(k,o,p,sin(b)*l*q,cos(b)*l*q)};
  for(let i=0;i<16;i++){const u=clamp(drawn*16-i);if(u<=0)break;at(A,i,1);at(B,i+1,1);B.lerpVectors(A,B,u);k.dash(A,B,.135*r*w,red,a);at(A,i,.86);at(B,i+1,.86);B.lerpVectors(A,B,u);k.dash(A,B,.05*r*w,cream,a*.9)}
  k.curve((o,v)=>{const b=turn+v*TAU*Math.min(1,drawn*1.1);return on(k,o,p,sin(b)*r*.47,cos(b)*r*.47)},.05*r*w,ochre,a,k.lite?14:24);
}
// Flakes of paint coming off and turning as they go
const flakes=(k,p,s,seed,n,power,drop,a)=>{for(let i=0;i<3;i++)shed(k,p,s,seed+i*31,FLAKE[(i+Math.round(k.rand(seed)*4))%5],.055,Math.ceil(n/3),power,drop,{a})};
// Casts that have been drawn. Agora says who is healed at the moment it shows the number, and the star goes to exactly that one
const giving=[];
function given(k,e,t){ // a small star draws itself behind the one who is healed, turns once, and goes up in flakes
  const {p,to,size,seed}=e,s=t*e.life,go=clamp(s/.30),after=s-.24,gone=1-ease((after-.62)/.32);
  if(go<1)for(let i=0;i<(k.lite?6:10);i++){const u=clamp(go*1.2-i*.02);if(u<=0||u>=1)continue;C.lerpVectors(to,p,u);C.y+=.5*sin(u*PI)+.10*sin(i*2.4+u*9);C.x+=.10*cos(i*2.4+u*9);k.gleam(C,.10*(1-i/14),i%3===0?ochre:i%3===1?red:cream,1.1*(1-i/12))}
  if(after<=0||gone<=0)return;
  D.copy(p).addScaledVector(k.view,-.25);D.y+=.12;star(k,D,.82*size,ease(after*3.4),1.05*gone,after*1.5);
  C.copy(p).setY(.07);k.floor(C,(.4+.35*ease(after*4))*size,ochre,.36*gone,8,s);
  for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*4.3,u=(k.rand(j)+after*1.1)%1,b=k.rand(j+1)*TAU+u*2.2;C.set(p.x+cos(b)*.44*size,.1+1.3*u*size,p.z+sin(b)*.44*size);k.gleam(C,.065*size,i%2?ochre:cream,1.2*sin(u*PI)*gone)}
  if(after>.5)flakes(k,p,after-.5,seed,8,1.0,.5,gone);
}
const signature={
  col:red,
  strike:{ // a handful of paint: it lands in a splash with drips, and each time leaves a different mark
    recover:.6,life:.6,lands:{attack:.45,attack2:.45,attack3:.46,attack4:.56},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=1-ease((t-.35)/.6),q=ease(t*8),big=n===3?1.35:1,r=.44*size*big,hue=[red,ochre,cream,red][n];
      const m=k.lite?9:14;for(let i=0;i<m;i++){const j=seed+i*2.9,b=(i+.7*k.rand(j))/m*TAU,l=r*(.55+.75*k.rand(j+1));on(k,A,p,cos(b)*r*.25,sin(b)*r*.25);on(k,B,p,cos(b)*l*q,sin(b)*l*q-.12*t*t);k.dash(A,B,(.05+.07*k.rand(j+2))*size,i%4===3?ochre:hue,f);k.gleam(B,.055*size,hue,f)}
      if(n===3)star(k,p,r*1.25,ease(t*4),f*1.1,seed+t*.8);
      else if(n===2)for(let i=0;i<8;i++){on(k,A,p,(i/8-.5)*r*2,(i%2?.16:-.16)*r*2);on(k,B,p,((i+1)/8-.5)*r*2,(i%2?-.16:.16)*r*2);k.dash(A,B,.075*size,red,f*1.1)} // the zigzag of his hem
      k.gleam(p,.40*size*big,e.crit?cream:hue,(1-t)**1.6*.8);flakes(k,e.p,t*.6,seed,n===3?12:7,1.2,2.2,1-ease((t-.65)/.35));
    }
  },
  cast:{ // Star on the Wall: he whirls once round, throws his arms up, and the star of Ghassul is drawn on the air behind him
    recover:1.05,after:1.15,life:.7,lands:{cast:.75},
    pose(){},
    healed(board,f){for(let i=giving.length-1;i>=0;i--){const g=giving[i];if(g.done||f.side!==g.a.side)continue;board.battleLight?.sign(given,f,{life:1.25,follow:true,target:g.a,col:ochre})}},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.72)/.38);
      const open=Math.abs(after)<.12,at=giving.findIndex(g=>g.e===e);if(open&&at<0)giving.push({e,a:e.actor});else if(!open&&at>=0)giving.splice(at,1);
      C.copy(p).setY(.07);k.floor(C,(.45+.5*ease(pre))*size,red,.40*ease(pre*1.5)*gone,8,s);
      for(let i=0;i<4;i++){const h=[red,ochre,cream,red][i];k.curve((o,v)=>{const b=i/4*TAU+pre*TAU*1.5-v*2.2,r=(.62+.10*i)*size;return o.set(p.x+cos(b)*r,.30+(.35*i+.35*v)*size*pre+.25,p.z+sin(b)*r)},.085*size,h,ease(pre*3)*(1-ease(after/.22)),k.lite?10:16)} // paint off his fingers as he turns
      const up=D.copy(p).addScaledVector(k.view,-.45);up.y=1.25*size;
      star(k,up,1.12*size,ease(clamp((pre-.52)/.48)),1.1*gone,after>0?.9*after:0);
      if(after<0||gone<=0)return;const f=(1-clamp(after/.5))**1.3;k.gleam(up,1.2*size,ochre,.5*f);
      for(let i=0;i<(k.lite?8:16);i++){const b=i/16*TAU,r=(.6+1.1*(1-exp(-5*after)))*size;on(k,C,up,cos(b)*r,sin(b)*r);k.gleam(C,.10*size,i%2?ochre:red,1.2*f)}
      flakes(k,up,after,seed,k.lite?12:24,1.7,.7,gone);k.lamp?.(up,ochre,f);
    }
  },
  hit:{T:.42,give:.8,life:.6, // he is plaster and paint, so that is what comes off
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,['spine_01','spine_02','spine_03'],'y',.03*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,CHALK,.045,6,1.3,4.6,{a:f});flakes(k,e.p,t*.6,e.seed+5,6,.9,1.0,f);k.gleam(near(k,e.p),.2*e.size,cream,(1-t)**2*.6)}
  },
  death:{ // his strings are cut; the dust of the wall goes up, and the last of the paint comes down on him
    T:2.0,gate:1.45,sink:1.5,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;flakes(k,C.copy(p).setY(p.y+.5),s-.15,seed,k.lite?9:18,1.0,.42,1-ease((s-1.55)/.35));
      const d=s-1.22;if(d<0)return;const g=1-ease((d-.36)/.28);C.copy(p).setY(.12);k.haze(C,clamp(d/.7),seed,1.0*size,0xb8a888,.65*g,k.lite?4:7);shed(k,p,d,seed+4,CHALK,.06,k.lite?6:11,1.6,4.8,{a:g})}
  }
};
export default {
  id:'ghassul',model:'models/ghassul.glb',sound:'sounds/ghassul.mp3',card:'art/ghassul-1.jpg',icon:'art/ghassul-spell.webp',focus:[50,24],stance:{size:[.92,1.10,1.36],light:1},
  forms:[['The Blank Mask',50,24],['The Horned Dancer',50,26],['The Star of Ghassul',50,30]],
  data:{name:'The Masked Dancer',cost:1,realm:'moab',kinds:['trickster'],role:'mystic',range:3,vellum:'',look:['#a8341e','#ffb648'],
    myth:'Somebody painted masked figures and a great star with eight points on house walls at Teleilat el-Ghassul, about 4500 to 3500 BC. That is far older than Moab. What they meant is not known.',
    ab:{name:'Star on the Wall',type:'heal',n:1,p:120,txt:'Dances a painted star onto the air: heals the most hurt ally for {p}.'}},
  lore:['On a house wall','We plaster over it every year, and every year somebody paints it again. My mother says it was always eight points. My grandmother says seven, and that the dancer added one.'],
  spell:[ochre,null,null,.60],signature,
  sounds:{strike0:[0.05,0.4429],strike1:[0.5829,0.4499],hit0:[1.1229,0.1927],hit1:[1.4055,0.1881],cast:[1.6836,1.9422],death:[3.7158,1.9931],lands:0.65}, // his own, from forge/voices/ghassul.py
};
