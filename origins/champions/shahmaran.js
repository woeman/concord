// Shahmaran, queen of the snakes. Her numbers, words, portrait and still figure are Agora's own; what she never had was
// movement, a voice, a way of fighting and an icon for her spell. See Agora's js/signatures.js for how a signature works.
import {Vector3} from 'three';
import {clamp,ease,bump,swell} from '../../../Agora/bestiary/js/signatures/moves.js';
const {sin,cos,PI,max}=Math,TAU=2*PI;
const A=new Vector3(),B=new Vector3(),C=new Vector3(),D=new Vector3(),P=new Vector3(),Q=new Vector3(),W=new Vector3(),W2=new Vector3(),N=new Vector3(),E=new Vector3();
const jade=0x3fd6b0,scale=0x14645c,life=0xff5a3c,gold=0xffcf7a;

const on=(k,out,p,x,y)=>out.copy(p).addScaledVector(k.right,x).addScaledVector(k.up,y);
const near=(k,p,d=.36)=>N.copy(p).addScaledVector(k.view,d);
const joint=(e,name,out,up=.45)=>{const b=e.actor?.joints?.map.get(name);return b?b.getWorldPosition(out):out.copy(e.p).setY(e.p.y+up)};
const chain=(o,names,axis,n)=>{if(n)for(const name of names)o.turn(name,axis,n)};
const COLUMN=['spine_01','spine_02','spine_03'],TORSO=['spine_04','spine_05','spine_06'],TAIL=['tail_01','tail_02','tail_03','tail_04','tail_05'],HAIR=['hair_01','hair_02','hair_03','hair_04'];
const LEFT=['snake_L_01','snake_L_02','snake_L_03','snake_L_04'],RIGHT=['snake_R_01','snake_R_02','snake_R_03','snake_R_04'];

// A snake along a path, thick behind the head and thin at the tail; u runs from the tail to the head. Two passes: a dark
// body, then a narrower back banded like scales, and a line of light where it catches the lamps.
const girth=v=>(.16+.84*sin(Math.min(1,v*1.25)*PI/2))*(v>.94?1-9*(v-.94):v>.86?.82+.18*sin((v-.86)/.08*PI/2)*1.9:1-.18*ease((v-.72)/.14));
function snake(k,path,width,al,{from=0,to=1,n=16,lit=jade}={}){
  if(al<.02||to-from<.03)return;
  if(k.lite)n=Math.ceil(n*.75);
  const span=to-from;n=max(4,Math.ceil(n*Math.min(1,span*1.2)));
  for(let pass=0;pass<2;pass++)for(let i=0;i<=n;i++){
    const v=i/n,u=from+span*v,w=width*girth(v)*(pass?.70:1);
    path(Q,u);path(D,u+.012);path(A,max(0,u-.012));
    W2.subVectors(D,A);if(W2.lengthSq()<1e-9)W2.copy(k.right);W2.cross(k.view).normalize().multiplyScalar(w);
    if(pass)Q.addScaledVector(k.view,.02);
    if(i)k.smoke.strip(P,W,Q,W2,pass?(i%2?0x239a86:0x0f5a54):0x062322,al,al,9,0,0,0);
    P.copy(Q);W.copy(W2);
  }
  k.curve((at,v)=>path(at,from+span*v).addScaledVector(k.up,width*.30).addScaledVector(k.view,.04),width*.17,lit,al*.5,n);
}
function fangs(k,p,size,q,f,col){
  for(let i=-1;i<2;i+=2){
    k.curve((at,v)=>{const u=v*q;on(k,at,p,i*(.15-.08*u*u)*size,(.36-.64*u)*size)},.06*size,k.pearl,1.3*f,7);
    on(k,C,p,i*.07*size,-.27*size);k.gleam(C,.13*size,col,f*q);
  }
}

const signature={
  col:jade,
  // One hand is thrown out, and the snake on that shoulder goes with it. Two teeth, and a turn of the body round what they hold.
  strike:{
    recover:.55,life:.6,
    pose(p,o,a){
      const s=a.n%2?1:-1,back=swell(p,0,.6,.74,1),go=swell(p,.76,1,1.12,2);
      o.z=-.05*back+.10*go;o.ry=.10*s*(go-back);
      chain(o,s>0?RIGHT:LEFT,'x',-.10*back+.16*go);chain(o,HAIR,'x',.05*back-.06*go);chain(o,TAIL,'y',.06*s*(back-go));
    },
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,s=e.blow%2?1:-1,q=ease(t*6),f=(1-t)**1.2,hold=ease((t-.08)/.32),off=1-ease((t-.6)/.4);
      fangs(k,p,size,q,f,jade);
      snake(k,(at,u)=>{const b=seed+s*u*TAU*1.15,r=(.46-.10*hold)*size;return at.set(e.p.x+cos(b)*r,e.p.y+(-.30+.46*u)*size,e.p.z+sin(b)*r)},.044*size,off*.95,{to:hold,n:26});
      k.gleam(p,.40*size,jade,f*.7);k.sparks(p,t*.5,seed,gold,.5,5);
    }
  },
  // Queen of Snakes. Two snakes of light leave her hands and close round her rival; what comes back along them is red.
  cast:{
    recover:1.05,after:1.0,life:.7,lands:{cast:.56},
    pose(p,o){
      const rise=swell(p,0,.5,.7,1),hold=swell(p,.8,1,1.2,1.5),take=swell(p,1.25,1.6,1.75,2);
      o.y=.05*rise+.03*take;o.z=.06*hold;chain(o,HAIR,'x',.05*rise-.07*hold+.05*take);o.turn('head','x',-.10*take);chain(o,TAIL,'x',-.05*take);
    },
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,out=ease(clamp((s-e.contact*.30)/(e.contact*.70))),after=s-e.contact,gone=1-ease((t-.80)/.20);
      const back=clamp(after/.62),heart=joint(e,'spine_06',new Vector3(),.7).addScaledVector(k.view,.12);
      for(let i=-1;i<2;i+=2){
        const hand=joint(e,i<0?'arm_R_03':'arm_L_03',new Vector3(),.6);
        const start=(i<0?PI:0)+seed,ring=(at,v)=>{const b=start+i*v*TAU*1.05,r=(.42-.05*sin(s*9))*size;return at.set(to.x+cos(b)*r,to.y+(-.24+.44*v)*size,to.z+sin(b)*r)};
        const path=(at,u)=>{ // from the hand, swaying as it goes, then once round the one it is after
          u=Math.min(1.02,u);const v=u/.60,m=ease((u-.44)/.26);
          at.lerpVectors(hand,to,Math.min(1,v));const sway=sin(Math.min(1,v)*PI);at.y+=.16*sway*size;at.addScaledVector(k.right,i*sway*(.14+.08*sin(v*8-s*13))*size);
          return m>0?at.lerp(ring(E,max(0,(u-.52)/.48)),m):at;
        };
        snake(k,path,.050*size,gone,{to:out,n:46});
        path(C,out);k.gleam(C,.16*size,jade,gone);
        if(after>0){ // the life runs home along the same two bodies, in beats
          for(let j=0;j<(k.lite?3:6);j++){
            const v=back*1.7-j*.12;if(v<=0||v>=1)continue;
            path(C,.95*(1-v));if(v>.8)C.lerp(heart,(v-.8)/.2);
            k.gleam(C,(.17-.012*j)*size,life,gone*1.25);k.gleam(C,.06*size,k.pearl,gone);
          }
          k.curve((at,v)=>path(at,.95*(1-v*Math.min(1,back*1.7))),.034*size,life,gone*.9,k.lite?10:20);
        }
      }
      if(after>0){
        const beat=.75+.25*sin(s*22),full=ease((after-.3)/.35);
        k.floor(to,.62*size,life,(1-back)*.45*gone,1);
        k.gleam(heart,(.22+.34*full)*size,life,full*gone*beat);k.gleam(heart,.13*size,k.pearl,full*gone*beat);k.floor(e.p,.95*size*full,jade,.42*full*gone,4,s*.6);
        k.lamp(heart,life,full*gone*.9);
      }
    },
    mark(k,e,t){const p=near(k,e.p),f=(1-t)**1.3;fangs(k,p,e.size*1.25,ease(t*6),f,life);k.gleam(p,.62*e.size,life,f*.8);k.sparks(p,t*.6,e.seed,life,.7,9)}
  },
  hit:{
    T:.46,give:.7,life:.6,
    pose(t,o,h){const s=bump(t)*h.power;chain(o,TORSO,'y',.10*s*h.side);chain(o,HAIR,'z',.10*s*h.side);chain(o,LEFT,'x',-.10*s);chain(o,RIGHT,'x',-.10*s);o.turn('head','z',.16*s*h.side)},
    draw(k,e,t){ // a few scales, and they ring
      const f=1-ease((t-.5)/.5),s=t*.6;
      for(let i=0;i<(k.lite?4:8);i++){
        const j=e.seed+i*7.7,b=k.rand(j)*TAU,v=.4+.9*k.rand(j+1),y=e.p.y+(.5+1.1*k.rand(j+2))*s-4.6*s*s;
        A.set(e.p.x+cos(b)*v*s,max(.09,y),e.p.z+sin(b)*v*s);const n=j+s*12,l=.05+.03*k.rand(j+3);
        B.copy(A).addScaledVector(k.right,cos(n)*l).addScaledVector(k.up,sin(n)*l);W.subVectors(B,A).cross(k.view).normalize().multiplyScalar(l*.6);W2.copy(W).multiplyScalar(.2);
        k.smoke.strip(A,W,B,W2,i%3?scale:0x2aa08c,f,f,9,0,0,0);k.gleam(B,.045,i%3?jade:gold,f*.8);
      }
      k.gleam(e.p,.28,jade,(1-t)**3*.7);
    }
  },
  // The story says the snakes have never been told that she is dead. Her head goes down, and her people leave her quietly.
  death:{
    T:1.6,gate:.98,sink:1.0,drop:1.7,
    pose(q,o,F,t){
      const shock=swell(t,0,.10,.18,.40),bow=ease((t-.16)/.62);
      chain(o,COLUMN,'x',-.08*shock+.17*bow);chain(o,TORSO,'x',-.10*shock+.15*bow);o.turn('neck_02','x',.14*bow);o.turn('head','x',-.20*shock+.30*bow);o.turn('head','z',.16*bow*F.side);
      o.turn('arm_L_01','z',-.62*bow);o.turn('arm_R_01','z',.62*bow);chain(o,LEFT,'x',.16*bow);chain(o,RIGHT,'x',.16*bow);chain(o,HAIR,'x',.10*bow);
      o.rz=.10*bow*F.side;o.y=-.05*bow;
    },
    draw(k,e,t){
      const s=e.falling?.t??t*1.6,{p,size,seed}=e,fade=1-ease((s-1.25)/.32),open=ease((s-.34)/.3);if(fade<=0)return;
      k.floor(p,1.05*size*ease(s/.4),0x0c2421,fade*.8,8,seed,k.smoke);k.floor(p,1.1*size*open,jade,fade*.4,4,s*.5);
      const n=k.lite?5:9;
      for(let i=0;i<n;i++){ // each its own way, over the stone, and gone
        const b=i*TAU/n+.5*k.rand(seed+i),go=ease((s-.36-.035*(i*5%n))/.85),side=i%2?1:-1;if(go<=0)continue;
        snake(k,(at,u)=>{const r=(.30+1.45*(go*1.15-.42*(1-u)))*size,w=.11*sin(r*7/size-s*7+i)*size*side;return at.set(p.x+cos(b)*max(.2*size,r)-sin(b)*w,.10,p.z+sin(b)*max(.2*size,r)+cos(b)*w)},.040*size,fade*(1-ease((go-.78)/.22)),{n:18,lit:i%3?jade:gold});
      }
      const up=ease((s-.5)/.8);on(k,C,p,0,(.35+.75*up)*size);k.gleam(C,.24*size*(1-.4*up),gold,swell(s,.4,.62,.9,1.35)*.9); // what she knew
    }
  }
};

export default {
  id:'shahmaran',
  model:'models/shahmaran.glb',sound:'sounds/shahmaran.mp3',card:'art/shahmaran-1.jpg',icon:'art/shahmaran-spell.webp',
  spell:[jade,null,null,.56],         // the colour of her light, and when her spell lands
  signature,
  sounds:{strike0:[.05,.3855],strike1:[.5255,.3957],hit0:[1.0112,.272],hit1:[1.3733,.2645],cast:[1.7277,1.8988],death:[3.7166,1.8313],lands:.56}, // from forge/sounds.py
};
