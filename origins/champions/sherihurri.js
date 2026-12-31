// Sheri and Hurri, the two bulls who draw the storm god's chariot in Hittite and Hurrian texts; their names may mean day and night. The clay bull of one star is
// from the pairs of bull vessels found at Boğazköy, 1500s BC, now in Ankara.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),M=new Vector3(),A=new Vector3(),amber=0xffa23c,gold=0xffd48a,bolt=0xffe2a0,blue=0x4a86ff,pale=0xa8d4ff,dust=0x8f7860,clay=0x8a4a30;
const SPINE=['spine_01','spine_02','chest'],TWIN=SPINE.map(b=>'b_'+b);
// The path of one horn, thick where it bites and thin where it leaves
function gore(k,p,size,turn,t,col){const q=ease(t*7),f=(1-t)**1.5;
  for(const [w,c,a] of [[.20,col,.9],[.07,k.pearl,1.5]])k.curve((at,v)=>{const b=(-.55+1.5*v*q)*PI*.62,r=(.62+.10*v)*size,x=cos(b)*r-.42*size,y=sin(b)*r-.10*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},w*size,c,a*f,14)}
// PRIVATE V2 · two bulls lower their heads a beat apart and draw together
// along the existing Storm Chariot line. Rank one keeps its single clay bull.
function yokeDrive(p,o,a,full){
  const win=(l,r,h,t)=>ease(clamp((p-l)/(r-l)))*(1-ease(clamp((p-h)/(t-h))));
  const paired=(o.f?.star||1)>1,side=(a.n||0)%2?1:-1;
  const setA=win(.06,.42,.70,1.48),setB=win(paired?.20:.06,.55,.70,1.48);
  const hit=win(.40,1.0,1.06,1.83),brace=win(.05,.28,.35,.66);
  const strength=full?1:.48;
  // The authored charge already closes on its rival. Avoid overrunning a
  // nearby unit; when space is available allow only a short extra draw.
  const u=o.f?.unit,target=u?.target;
  const span=target?Math.hypot(target.c-u.c,target.r-u.r):1;
  const clear=clamp((Number.isFinite(span)?span-1.40:0)/1.60);
  o.z+=strength*(-.12*brace+(.14*clear-.05*(1-clear))*hit);
  o.y-=strength*(.035*brace+.01*hit);o.rx+=strength*.045*(brace+hit);
  const each=(prefix,set,turn)=>{
    o.turn(prefix+'chest','x',strength*.040*set);
    o.turn(prefix+'neck','x',strength*(.12*set+.055*hit));
    o.turn(prefix+'head','x',strength*(-.055*set+.085*hit));
    o.turn(prefix+'head','y',turn*strength*.045*set*(1-hit));
  };
  each('',side>0?setA:setB,-side);
  if(paired){each('b_',side>0?setB:setA,side);o.turn('yoke','x',strength*.025*(brace-hit))}
}
const signature={
  col:amber,
  strike:{ // two pairs of horns, a ram and four forefeet: the clip does all the moving
    recover:.6,life:.55,lands:{attack:.484,attack2:.484,attack3:.47,attack4:.675},
    pose(p,o,a){yokeDrive(p,o,a,false);},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?gold:amber;
      if(n<2){gore(k,p,size,.5,t,col);if(e.star>1||e.rank>1)gore(k,p,size,PI-.5,t,blue)}
      else if(n===2){for(let i=0;i<(k.lite?6:9);i++){const b=i/9*TAU+k.rand(seed+i)*.5,r=(.18+.55*ease(t*5))*size;k.dash(on(k,k.a,p,cos(b)*r,sin(b)*r),on(k,k.b,p,cos(b)*r*1.55,sin(b)*r*1.55),.10*size,i%2?col:k.pearl,1.3*f)}k.gleam(p,.55*size,col,f)}
      else{C.copy(e.p).setY(.06);k.cracks(C,t,seed,1.0*size,col,k.lite?4:7);k.haze(C,t,seed,.8*size,dust,.7*f,k.lite?3:6)}
      k.gleam(p,.32*size,col,f*.8);k.sparks(p,t*.5,seed,gold,.7,k.lite?4:7);shed(k,e.p,t*.5,seed,clay,.05,5,1.4,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Storm Chariot: they drive down the column, wheel marks burn behind them and the storm breaks on everyone in it
    recover:1.05,after:1.0,life:.8,lands:{cast:1.05},
    pose(p,o,a){yokeDrive(p,o,a,true);},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,way=Math.atan2(to.z-p.z,to.x-p.x),cx=cos(way),cz=sin(way),far=Math.max(1.6,Math.hypot(to.x-p.x,to.z-p.z)+1.5);
      const go=ease((pre-.24)/.76)*far,fade=1-ease((after-.25)/.55);
      if(go>.02)for(const m of [-1,1]){ // the two wheels of a chariot nobody sees
        for(const [w,c,a,kind] of [[.24,m<0?0xff7a1c:0x2a6cf0,1.1,6],[.06,bolt,.7,0]])k.curve((at,v)=>at.set(p.x+cx*go*v-cz*m*.30*size,.19*size,p.z+cz*go*v+cx*m*.30*size),w*size,c,a*fade,12,kind,s*.8+m);
        M.set(p.x+cx*go-cz*m*.30*size,.30*size,p.z+cz*go+cx*m*.30*size);if(after<.2)k.gleam(M,.55*size,m<0?amber:blue,.8*(1-ease(after/.2)));
        k.sparks(M,s%.4,seed+m*7+Math.floor(s/.4),m<0?gold:pale,.6,k.lite?3:6);
      }
      if(go>.1&&after<.3){C.set(p.x+cx*go*.6,.08,p.z+cz*go*.6);k.haze(C,clamp(s/1.3),seed,1.0*size,dust,.8*(1-ease(after/.3)),k.lite?4:8)}
      if(after<0)return;
      const f=(1-clamp(after/.6))**1.2;
      for(let i=0;i<3;i++){ // lightning down the line, one stroke after another
        const d=after-i*.09;if(d<0)continue;const L=(1-clamp(d/.34))**1.3,r=far*(.52+.24*i),j=seed+i*9.1+Math.floor(d/.07)*3.3,X=p.x+cx*r,Z=p.z+cz*r;
        for(const [w,c,a] of [[.30,i%2?blue:amber,.8],[.075,k.pearl,1.6]])k.curve((at,v)=>{const q=Math.round(v*9);return at.set(X+(k.rand(j+q)-.5)*.62*v,.05+2.9*v,Z+(k.rand(j+q+40)-.5)*.40*v)},w*size,c,a*L,9);
        C.set(X,.08,Z);k.floor(C,(.4+1.1*ease(d/.35))*size,i%2?blue:amber,.8*L,7,d);if(d<.45)k.cracks(C,d/.45,j,.8*size,i%2?pale:gold,k.lite?3:5);C.y=.4;k.gleam(C,.9*size,bolt,L);
      }
      C.copy(to).setY(.08);k.haze(C,clamp(after/.6),seed+3,1.2*size,dust,.7*f,k.lite?4:8);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;gore(k,p,1.25*size,.5,t,gold);gore(k,p,1.25*size,PI-.5,t,blue);k.gleam(p,.7*size,bolt,(1-t)**1.4);k.sparks(p,t*.6,seed,pale,.9,k.lite?6:10)}
  },
  hit:{T:.42,give:.3,life:.55,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.025*s*h.side);bend(o,TWIN,'y',.018*s*h.side)},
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
  id:'sherihurri',model:'models/sherihurri.glb',sound:'sounds/sherihurri.mp3',card:'art/sherihurri-1.jpg',icon:'art/sherihurri-spell.webp',focus:[50,35],stance:{size:[1.0,1.06,1.46],light:.95},
  forms:[['The Clay Bull',50,35],['The Yoked Pair',50,35],['Day and Night',50,35]],
  data:{name:'Sheri and Hurri',cost:3,realm:'hittites',kinds:['beast'],role:'juggernaut',range:1,vellum:'mesopotamian',look:['#8a2f1c','#ffc45e'],
    myth:'Two bulls who pull the chariot of the storm god. Their names may mean day and night. Potters at the Hittite capital made pairs of them in red clay, with ropes painted on their faces.',
    ab:{name:'Storm Chariot',type:'stampede',p:240,stun:1,txt:'Charges down its column: {p} to every rival in the line and a 1 second stun.'}},
  lore:['A potter at Hattusa','I made them as a pair, because nobody has ever seen one without the other. When the thunder starts I turn their faces to the door, so they know I am ready.'],
  spell:[amber,null,null,1.05],signature,
  sounds:{strike0:[0.05,0.4031],strike1:[0.5431,0.3967],hit0:[1.0297,0.2689],hit1:[1.3886,0.2738],cast:[1.7524,1.4805],death:[3.3229,1.2881],lands:0.55},
};
