// Kusarikku, the bull-man who keeps the door. Agora's own champion: his numbers, clips and timing are Agora's and stay as they are.
// Concord gives him a new body (forge/bull/) and this charge. On seals and wall plaques he stands at a doorway holding a
// ring-topped gatepost, and he serves the sun god Shamash, whose sign is a disc with an eight-pointed star. That the gateposts
// come up out of the ground when he hits is Concord's invention.
import {Vector3} from 'three';
import {swell} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,shed,clamp,ease} from './kit.js';
import {stand} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),D=new Vector3(),S=new Vector3(),amber=0xffa840,gold=0xffd98a,dust=0x9a8468,stone=0x6d5f52,brick=0xa8744c;

// A gatepost of bound reeds with its ring, turned to face him; `up` 0 to 1 how far it has risen.
function gatepost(x,z,h,r,up,turn,lean){
  const y=h*up;if(y<.05)return;
  stand('reeds',x,.03-(1-up)*.1,z,r,y,turn,lean,0xd2ac6c);stand('column',x,.02,z,r*1.7,Math.min(.11,y),turn,0,stone);
  stand('hoop',x,y-.02,z,r*2.1,r*2.1,turn,lean,0xe0a24a);
}
const cast={
  recover:.6,after:1.0,life:.8,
  pose(p,o){ // he paws twice, drops his horns, and comes up through the blow
    const paw=ease(p/.3)*(1-ease((p-.5)/.25)),ram=swell(p,.55,.92,1.04,1.7),toss=swell(p,1.0,1.18,1.4,2);
    o.rx=.10*paw+.22*ram-.10*toss;o.y=-.05*paw+.05*toss;
    o.turn('head','x',.22*paw+.26*ram-.12*toss);o.turn('neck','x',.14*ram-.04*toss);o.turn('head','z',.14*sin(p*16)*paw);o.turn('spine_02','x',-.08*toss);
  },
  draw(k,e,t){
    const s=t*e.life,{p,to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.82)/.18);
    D.copy(to).sub(p).setY(0);const far=D.length();if(far<.05)D.set(0,0,-1);else D.divideScalar(far);
    const back=Math.atan2(-D.z,-D.x);
    // dust and stones off his hooves, thrown behind him
    if(pre<1){
      C.copy(p).setY(.10).addScaledVector(D,-.30*size);k.haze(C,pre,seed,(.65+.5*pre)*size,dust,.75,k.lite?4:8);
      shed(k,C,(s%.34)*1.1,seed+Math.floor(s/.34)*17,stone,.055,k.lite?4:8,1.3,4.8,{az:back,push:3.2,a:1-ease((s%.34-.22)/.12)});
      k.floor(p,(.45+.45*pre)*size,amber,.55*pre,7,s);
    }
    if(pre>.45){ // the ground opens along his run
      const go=ease((pre-.45)/.5),f=after<0?1:1-ease(after/.7),L=Math.max(.7*size,far);
      for(let i=0;i<(k.lite?3:5);i++){const u=(i+.6)/5;if(u>go)break;C.copy(p).addScaledVector(D,(u-.35)*L).setY(.12);k.haze(C,clamp((go-u)*.8+Math.max(0,after)*.9),seed+i*5,.55*size,dust,.65*f,3)}
      const wide=.16*size;S.set(-D.z,0,D.x);
      for(let w=-1;w<=1;w+=2)k.curve((at,v)=>{const u=v*go;return at.copy(p).addScaledVector(D,(u-.3)*L).addScaledVector(S,w*wide+.05*size*sin(u*19+seed+w)).setY(.085)},.075*size,amber,f*1.1,16);
    }
    if(after<0)return;
    // and the door stands where he stopped it: two posts, and the sun between them
    S.set(-D.z,0,D.x);const up=ease(after/.13),sink=gone,h=.92*size,turn=Math.atan2(-D.z,D.x);
    for(let w=-1;w<=1;w+=2)gatepost(to.x+S.x*w*.66*size+D.x*.24*size,to.z+S.z*w*.66*size+D.z*.24*size,h,.085*size,up*sink,turn,0);
    C.copy(to).setY(.12);if(after<.75)k.cracks(C,after/.75,seed,1.35*size,amber,k.lite?5:9);
    k.haze(C,clamp(after/1.0),seed,1.25*size,dust,.7*gone,k.lite?5:9);
    shed(k,C,after*.95,seed+50,stone,.085,k.lite?7:13,2.0,4.8,{a:gone});shed(k,C,after*.95,seed+91,brick,.050,k.lite?5:9,2.3,4.8,{a:gone});
    k.floor(to,(.5+1.3*ease(after/.4))*size,amber,(1-clamp(after/.6))*1.0,7,s);
    const rise=ease((after-.05)/.30),sun=rise*(1-ease((after-.62)/.30));
    if(sun>.02){
      C.copy(to).setY((.55+.72*rise)*size).addScaledVector(k.view,-.12*size);const R=.30*size*(.7+.3*rise),spin=.25*after;
      k.gleam(C,.75*size,amber,sun*.55);k.gleam(C,.17*size,gold,sun*1.2);
      k.curve((at,v)=>at.copy(C).addScaledVector(k.right,cos(v*TAU)*R).addScaledVector(k.up,sin(v*TAU)*R),.045*size,gold,sun*1.1,28);
      for(let i=0;i<8;i++){const b=spin+i*PI/4,q=i%2?.62:.92;k.curve((at,v)=>{const r=R*(.12+(q-.12)*v);return at.copy(C).addScaledVector(k.right,cos(b)*r).addScaledVector(k.up,sin(b)*r)},(i%2?.035:.065)*size,i%2?amber:gold,sun*1.15,5)}
      k.lamp(C,amber,sun);
    }
  }
};
export default {id:'kusarikku',moves:{cast}};
