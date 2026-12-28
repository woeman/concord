// Hannahanna's Bee. In the Hittite tale of Telipinu (CTH 324) the god of the harvest goes missing and everything withers. The great gods
// cannot find him. The old goddess Hannahanna sends a bee: it finds him asleep, stings his hands and feet, and cleans him with wax.
// The plates of wax, the crowned queen and her swarm are Concord's invention. A SAMPLE (28 Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),D=new Vector3(),H=new Vector3(),X=new Vector3(),Y=new Vector3(),Z=new Vector3(),A=new Vector3(),B=new Vector3(),U=new Vector3();
const amber=0xffa526,honey=0xffc95c,dark=0x4a2a12,gold=0xc98a2c,wax=0xd9b984,pale=0xf0d8a4,TAIL=['abd_1','abd_2','abd_3','abd_4'];
// One small bee at `at`, flying the way `way` points: a body, a dark tail and two wings that blur
function one(at,way,r,s,j){
  if(r<.012)return;X.copy(way).normalize();U.set(0,1,0);Z.crossVectors(X,U);if(Z.lengthSq()<.01)Z.set(1,0,0);Z.normalize();Y.crossVectors(Z,X);
  lay('chip',at,X,Y,Z,r*1.25,r*.95,gold);A.copy(at).addScaledVector(X,-r*1.25);lay('chip',A,X,Y,Z,r*1.35,r*.78,dark);
  for(let m=-1;m<2;m+=2){const f=.55+.55*sin(s*95+j*3+m);B.copy(Z).multiplyScalar(m*cos(f)).addScaledVector(Y,sin(f)).addScaledVector(X,-.45).normalize();D.crossVectors(X,B).normalize();U.crossVectors(D,B);A.copy(at).addScaledVector(B,r*1.25);lay('feather',A,B,U,D,r*2.0,r*1.0,0xc99a4e)}
}
// Honey thrown out of a wound: fat drops that fall
function drops(k,p,s,seed,n,wide,a){if(s<0||a<=0)return;if(k.lite)n=Math.ceil(n*.6);for(let i=0;i<n;i++){const j=seed+i*4.3,b=k.rand(j)*TAU,v=wide*(.4+.9*k.rand(j+1)),y=p.y+(1.1+1.3*k.rand(j+2))*wide*s-3.4*s*s;C.set(p.x+cos(b)*v*s*1.6,Math.max(.05,y),p.z+sin(b)*v*s*1.6);k.gleam(C,(.05+.05*k.rand(j+3))*wide*(y<.05?1.4:1),i%3?amber:honey,a*1.1)}}
const signature={
  col:amber,
  strike:{ // a dart from the sting: she aims with her whole body
    recover:.55,life:.55,lands:{attack:.506,attack2:.506,attack3:.437,attack4:.506},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,q=ease(t*8);
      if(n<2){const ang=PI*(n?.80:.20),fade=1-ease((t-.55)/.4);X.copy(k.right).multiplyScalar(-cos(ang)).addScaledVector(k.up,-sin(ang)*.75).normalize();Z.copy(k.view);Y.crossVectors(Z,X).normalize();Z.crossVectors(X,Y);
        C.copy(p).addScaledVector(X,(-.62+.46*q)*size);if(fade>.05)lay('fang',C,X,Y,Z,.40*size*fade,.055*size*fade,0x3a1f0c);C.addScaledVector(X,-.20*size);if(fade>.05)lay('chip',C,X,Y,Z,.07*size*fade,.07*size*fade,amber);
        k.curve((at,v)=>at.copy(p).addScaledVector(X,(-1.15+1.05*v*q)*size),.075*size,honey,f*1.1,8)}
      else for(let i=0;i<(k.lite?4:7);i++){const j=seed+i*3.1,b=i*2.4+t*7,r=(.55-.30*q+.25*t)*size;on(k,C,p,cos(b)*r,sin(b)*r*.8);D.copy(k.right).multiplyScalar(-sin(b)).addScaledVector(k.up,cos(b));one(C.clone(),D.clone(),.055*size*(1-ease((t-.6)/.4)),t,j)}
      k.gleam(p,.42*size,amber,f);k.sparks(p,t*.5,seed,honey,.6,k.lite?4:8);drops(k,p,t*.55,seed,7,.55*size,1-ease((t-.6)/.4));
    }
  },
  cast:{ // Wake Up: she dances the way, and the hive goes there
    recover:1.,after:1.05,life:.85,lands:{cast:.995},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,c=e.contact,after=s-c,gone=1-ease((after-.72)/.30),call=clamp(s/(c*.5)),n=k.lite?9:16;joint(e,'hips',H,.9);
      for(let r=0;r<3;r++){const u=(s*1.7+r/3)%1;k.curve((at,v)=>{const b=v*TAU;return at.set(H.x+cos(b)*(.25+.75*u)*size,.12+.02*r,H.z+sin(b)*(.25+.75*u)*size)},.045*size,r?amber:honey,call*(1-u)*.9*(1-ease(after/.3)),20)}
      if(gone<=0)return;
      for(let i=0;i<n;i++){ // out of the ring round her, in a rope, and round what they find
        const j=seed+i*5.9,born=.10*c+.30*c*(i/n),f=clamp((s-born)/(c*.62)),turn=s*(5.5+1.5*k.rand(j))+i/n*TAU,r0=.85*size*ease((s-born)/.25);if(s<born)continue;const g=ease(clamp((f-.38)/.62)),r1=(.42+.30*k.rand(j+1))*size,rr=r0*(1-g)+r1*g,h=(1-g)*(H.y+.15*sin(turn*1.3))+g*(to.y+(k.rand(j+2)-.4)*.9*size+.12*sin(s*6+j));
        C.set(H.x+(to.x-H.x)*g+cos(turn)*rr*(1-.55*sin(g*PI)),Math.max(.12,h+.55*sin(g*PI)*size),H.z+(to.z-H.z)*g+sin(turn)*rr*(1-.55*sin(g*PI)));
        D.set(-sin(turn)*rr*3+(to.x-H.x)*sin(g*PI)*2,.1,cos(turn)*rr*3+(to.z-H.z)*sin(g*PI)*2);one(C,D,.062*size*gone*(.8+.4*k.rand(j+3)),s,j);if(!k.lite&&i%2)k.gleam(C,.12*size,amber,.45*gone)}
      if(after>0){k.floor(to,(.3+.8*ease(after*4))*size,amber,gone*.6,6,s);k.lamp?.(C.copy(to).setY(.8),amber,gone*.8)}
    },
    mark(k,e,t){ // hands and feet: four stings at once, then wax closes on the place
      const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.3,q=ease(t*7),fade=1-ease((t-.55)/.45);
      for(let i=0;i<4;i++){const b=PI*.25+i*PI*.5;X.copy(k.right).multiplyScalar(-cos(b)).addScaledVector(k.up,-sin(b)).normalize();Z.copy(k.view);Y.crossVectors(Z,X).normalize();Z.crossVectors(X,Y);C.copy(p).addScaledVector(X,(-.62+.36*q)*size);if(fade>.05)lay('fang',C,X,Y,Z,.34*size*fade,.05*size*fade,0x3a1f0c);k.curve((at,v)=>at.copy(p).addScaledVector(X,(-1.0+.85*v*q)*size),.06*size,i%2?honey:amber,f*1.2,8)}
      k.gleam(p,.7*size,honey,f);k.sparks(p,t*.6,seed,honey,.9,k.lite?6:12);drops(k,p,t*.7,seed,k.lite?7:13,.9*size,fade);
    }
  },
  hit:{T:.44,give:.8,life:.6,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,TAIL,'y',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,wax,.045,5,1.1,4.6,{a:f});shed(k,e.p,t*.6,e.seed+3,0x8a5a28,.05,5,.8,1.2,{a:f});drops(k,e.p,t*.55,e.seed,4,.5,f)}
  },
  death:{ // she curls up, and what is left of the swarm goes home
    T:1.9,gate:1.3,sink:1.4,drop:1.8,lands:1.25,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.9),{p,size,seed}=e,n=k.lite?5:9;
      for(let i=0;i<n;i++){const j=seed+i*3.7,u=clamp((s-.25-i*.07)/1.5);if(u<=0||u>=1)continue;const b=j+u*7,r=(.3+.7*u)*size;C.set(p.x+cos(b)*r,.4+2.6*u*u*size,p.z+sin(b)*r);D.set(-sin(b),.9*u,cos(b));one(C,D,.055*size*sin(u*PI)**.5,s,j)}
      const d=s-1.25;if(d<0)return;const g=1-ease((d-.34)/.25);C.copy(p).setY(.12);k.haze(C,clamp(d/.7),seed,.85*size,0xa8763a,.7*g,k.lite?5:8);drops(k,C.clone(),d,seed+5,k.lite?6:11,.8*size,g);k.floor(p,.7*size*ease(d*4),amber,g*.5,6,d)}
  }
};
export default {
  id:'bee',model:'models/bee.glb',sound:'sounds/bee.mp3',card:'art/bee-1.jpg',icon:'art/bee-spell.webp',focus:[50,40],stance:{size:[.90,1.,1.26],light:1},
  forms:[['The Bee Nobody Asked',50,40],['The Bee in Wax and Gold',50,40],['The Queen of the Missing God',50,34]],
  data:{name:'Hannahanna’s Bee',cost:1,realm:'headwaters',kinds:['trickster'],role:'hunter',range:3,vellum:'',look:['#b9782c','#ffc95c'],
    myth:'In a Hittite tale the harvest god Telipinu goes missing and no god can find him. The goddess Hannahanna sends a bee, which stings his hands and feet to wake him and cleans him with wax.',
    ab:{name:'Wake Up',type:'multi',n:2,p:125,txt:'The hive finds the two nearest rivals and stings each for {p}.'}},
  lore:['Search party, minutes','The Sun God sent an eagle. The Storm God went himself and broke his hammer on a gate. Hannahanna sent a bee, and was laughed at. The bee was back by evening. Nobody has apologised to it.'],
  spell:[amber,null,null,.58],signature,
  sounds:{strike0:[.05,.4228],strike1:[.5628,.4586],hit0:[1.1114,.2392],hit1:[1.4406,.2676],cast:[1.7982,1.479],death:[3.3672,1.8272],lands:.58}, // the Double-headed Eagle's voice, for now
};
