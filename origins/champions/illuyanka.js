// Illuyanka: the serpent who beat the storm god of the Hittites and took his heart and his eyes. Told on tablets from Hattusa (CTH 321)
// and cut in a relief at Malatya, 1050 to 850 BC. Why he keeps the heart beating in his own chest is Concord's invention.
import {Vector3} from 'three';
import {bump,swell} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),D=new Vector3(),storm=0x3f8cff,white=0xdcefff,bronze=0xb98a3e,moss=0x44513a,rock=0x6d6357;
const NECK=['neck_2','neck_4','neck_6'],GOLD=[0x6b5a2c,0x44513a,0x8a6c34,0x3a4a40];
// Four long fangs that meet, and the small teeth behind them
function jaws(k,p,size,turn,t,col){
  const shut=ease(t*8),f=1-ease((t-.38)/.62),n=k.lite?5:7;
  for(let j=0;j<n;j++)for(const way of [-1,1]){const x=(j/(n-1)-.5)*.92*size,long=j===1||j===n-2,l=(long?.46:.20)*size,y=way*(.40-.30*shut+.05*Math.abs(j-(n-1)/2))*size,X=x*cos(turn)-y*sin(turn),Y=x*sin(turn)+y*cos(turn),x2=x*.92,y2=y-way*l;
    k.dash(on(k,k.a,p,X,Y),on(k,k.b,p,x2*cos(turn)-y2*sin(turn),x2*sin(turn)+y2*cos(turn)),(long?.095:.06)*size,long?k.pearl:col,1.35*f*shut)}
}
// One forked thread of lightning from a to b, a new shape every few hundredths of a second
function thread(k,a,b,seed,width,col,alpha,n=9){const q=seed;k.curve((at,v)=>{const w=sin(v*PI);at.lerpVectors(a,b,v);at.y+=(k.rand(q+v*31.7)-.5)*.42*w+.22*w;at.addScaledVector(k.right,(k.rand(q+v*17.3+4)-.5)*.42*w);return at},width,col,alpha,n)}
const signature={
  col:storm,
  strike:{ // two bites, the side of his head, and his whole weight from above
    recover:.55,life:.55,lands:{attack:.51,attack2:.51,attack3:.51,attack4:.68},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4;
      if(n===2){for(const [w,c,a] of [[.20,bronze,.9],[.06,k.pearl,1.2]])k.curve((at,v)=>{const b=-2.5+2.2*v*ease(t*6);return on(k,at,p,cos(b)*.62*size,-sin(b)*.30*size-.05)},w*size,c,a*f,12)}
      else jaws(k,p,size*(n===3?1.3:1),[.12,-.12,0,PI/2*.0][n],t,e.crit?storm:bronze);
      if(n===3){C.copy(e.p).setY(.05);k.floor(C,(.4+.8*ease(t*2))*size,bronze,f*.7,7,t);k.haze(C,t,seed,.8*size,rock,.6*f,k.lite?4:7)}
      k.gleam(p,.38*size,e.crit?storm:bronze,f*.7);k.sparks(p,t*.5,seed,e.crit?storm:bronze,.6,k.lite?4:7);shed(k,e.p,t*.5,seed,GOLD[n],.045,5,1.2,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Stolen Heart: he strikes, tears the storm out of them, and swallows it; it goes down his neck, and beats
    recover:1.05,after:1.25,life:.7,lands:{cast:.77},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.84)/.16);
      joint(e,'head',H,1.);D.copy(to).setY(.62*size);
      if(after<0){k.gleam(H,.34*size*pre,storm,pre*.8);k.floor(p,.9*size*ease(pre*1.2),storm,.45*pre,7,s*.6);for(let i=0;i<(k.lite?3:6);i++){const j=seed+i*4.7,u=(k.rand(j)+s*1.6)%1,b=k.rand(j+1)*TAU;C.copy(D);C.x+=cos(b)*.5*u*size;C.y+=(k.rand(j+2)-.4)*.7*size;C.z+=sin(b)*.5*u*size;k.gleam(C,.07*size,storm,(1-u)*pre)}return}
      const pull=ease(clamp((after-.10)/.30)),down=ease(clamp((after-.44)/.34)),lit=(1-ease(clamp((after-.02)/.18)));
      if(after<.34){const f=1-ease(after/.34);k.gleam(D,1.0*size,storm,f*1.1);k.sparks(D,after*1.3,seed,white,1.1,k.lite?8:14);k.floor(C.copy(to).setY(.05),(.4+1.0*ease(after/.3))*size,storm,f*.8,7,s)}
      // the heart itself, on its way out of them and into him
      joint(e,'neck_3',C,.7);const at=k.a.set(0,0,0);if(down<=0)at.lerpVectors(D,H,pull),at.y+=.42*size*sin(pull*PI);else at.lerpVectors(H,C,down);
      const X=at.x,Y=at.y,Z=at.z,beat=1+.30*Math.max(0,sin(after*19))*(after>.7?1:.4),a=gone*(down>0?.85:1);C.set(X,Y,Z);
      k.gleam(C,(.42+.16*lit)*size*beat,storm,1.25*a);k.gleam(C,.17*size*beat,white,1.3*a);
      if(down<=0)for(let i=0;i<(k.lite?2:4);i++){thread(k,D,C,seed+i*13+Math.floor(s*24)*3.1,.055*size,i?storm:white,(1-pull*.6)*1.2,k.lite?7:10);if(i<2)thread(k,C,H,seed+i*29+Math.floor(s*24)*5.3,.045*size,storm,pull,7)}
      else for(let i=0;i<(k.lite?3:5);i++){const b=i/5*TAU+seed,q=seed+i*7+Math.floor(s*20)*2.7;D.set(X+cos(b)*.45*size,Y+(k.rand(q)-.3)*.7*size,Z+sin(b)*.45*size);thread(k,C,D,q,.04*size,i%2?white:storm,a*(.4+.6*Math.max(0,sin(after*19))),6)}
      k.lamp(C.set(X,Y,Z),storm,1.2*a);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;jaws(k,p,1.35*size,0,t,storm);k.gleam(p,.7*size,storm,(1-t)**1.4);k.sparks(p,t*.6,seed,white,1.,k.lite?6:11)}
  },
  hit:{T:.44,give:.35,life:.55, // scales, and rain shaken off them
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,NECK,'z',.035*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,GOLD[e.seed*7&3],.05,7,1.4,4.6,{a:f});for(let i=0;i<(k.lite?3:6);i++){const j=e.seed+i*3.7,b=k.rand(j)*TAU,s=t*.5,v=.9+k.rand(j+1);C.set(e.p.x+cos(b)*v*s,e.p.y+1.7*s-4.9*s*s,e.p.z+sin(b)*v*s);H.copy(C);H.y+=.09;k.dash(C,H,.035,white,.8*f)}}
  },
  death:{ // he falls across his own coils, and what he stole goes back up to the sky
    T:1.95,gate:1.3,sink:1.45,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;
      if(s<.5)shed(k,p,s,seed,moss,.055,8,1.5,4.6,{a:1-ease(s/.5)});
      const d=s-1.24;if(d<0)return;const g=1-ease((d-.36)/.26);C.copy(p).setY(.1);k.haze(C,clamp(d/.7),seed,1.25*size,rock,.8*g,k.lite?5:8);shed(k,p,d,seed+9,rock,.075,k.lite?6:11,1.8,4.8,{a:g});k.floor(C,(.4+1.1*ease(d/.5))*size,storm,(1-clamp(d/.6))*.6,7,d);
      const up=ease(d/.6);for(const m of [-1,1]){on(k,H,p,m*.14*size*(1+up),.35+2.3*up*size);k.gleam(H,.20*size,storm,1.2*g);k.gleam(H,.08*size,white,1.3*g);D.copy(H);D.y-=.5*size*up;k.dash(D,H,.05*size,storm,.8*g)}}
  }
};
export default {
  id:'illuyanka',model:'models/illuyanka.glb',sound:'sounds/illuyanka.mp3',card:'art/illuyanka-1.jpg',icon:'art/illuyanka-spell.webp',focus:[55,30],stance:{size:[1.0,1.22,1.48],light:.95},
  forms:[['The Serpent in the Rock',55,30],['The Rope Breaks',50,30],['The Storm in His Chest',50,30]],
  data:{name:'Illuyanka',cost:4,realm:'hittites',kinds:['serpent'],role:'devourer',range:1,hpMul:1.12,atkMul:1.1,vellum:'',look:['#5d6b3c','#3f8cff'],
    myth:'The serpent who beat the storm god of the Hittites and took his heart and eyes. Tablets from Hattusa tell it, and a carving at Malatya, about three thousand years old, may show the last fight.',
    ab:{name:'Stolen Heart',type:'drain',p:350,txt:'Tears the storm out of its target: {p} damage, and it heals as much.'}},
  lore:['Lost property','One heart, large, still beating. Two eyes, blue, excellent condition. The owner describes himself as the weather. The finder says that he won them fairly, and would like it noted that nobody has asked how he is.'],
  spell:[storm,null,null,.60],signature,
  sounds:{strike0:[0.05,0.4763],strike1:[0.6162,0.4783],hit0:[1.1846,0.27],hit1:[1.5446,0.2717],cast:[1.9062,2.099],death:[4.0953,2.0959],lands:0.6},
};
