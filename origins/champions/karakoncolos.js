// Karakoncolos, the midwinter stranger: hairy, belled, and full of questions. Turkish folklore; Evliya Celebi wrote of him in the
// 1600s. He stops people in the street, and every answer must have the word kara, black, in it. That he fights with frost and
// the threads of the wool he spoils is Concord's invention.
import {Vector3} from 'three';
import {bump,swell,shiver} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,drift,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),frost=0x9cc6ff,snow=0xe4f1ff,wool=0x1b1c22,fur=0x23252d;
const SPINE=['spine_01','spine_02','spine_03'],CAPE=['cape_01','cape_02','cape_03'];

const signature={
  col:frost,
  strike:{ // four nails, high to low, and the cold they leave
    recover:.5,life:.55,
    pose(p,o,a){const s=a.n%2?1:-1,back=swell(p,0,.6,.74,1),go=swell(p,.76,1,1.1,1.9);o.z=-.06*back+.12*go;o.ry=.16*s*(back-go);o.turn('head','z',.18*s*(go-back));bend(o,CAPE,'x',-.10*go+.05*back)},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,s=e.blow%2?1:-1,q=ease(t*5.5),f=(1-t)**1.3;
      for(let i=0;i<4;i++){const x=(i-1.5)*.13;
        k.curve((at,v)=>{const u=v*q;return on(k,at,p,(s*(.36-.66*u)+x+.05*sin(u*PI))*size,(.36-.74*u-.06*Math.abs(i-1.5))*size)},.072*size,wool,.9*f,8,0,0,k.smoke);
        k.curve((at,v)=>{const u=v*q;return on(k,at,p,(s*(.36-.66*u)+x+.05*sin(u*PI))*size,(.36-.74*u-.06*Math.abs(i-1.5))*size)},.045*size,i%2?frost:snow,1.15*f,8)}
      k.gleam(p,.36*size,frost,f*.6);k.sparks(p,t*.5,seed,snow,.45,7);shed(k,p,t*.55,seed,fur,.045,4,1.1,1.6,{a:f});
    }
  },
  cast:{ // Where Are You Going? He asks, and threads of spoiled wool go out from his claws; whoever cannot answer is tied where they stand
    recover:.95,after:.75,life:1.05,lands:{cast:.62},
    pose(p,o){const rise=swell(p,0,.55,.78,1),ask=swell(p,.82,1.04,1.35,1.9);o.turn('head','z',.30*ask);o.turn('head','x',-.14*rise+.06*ask);bend(o,CAPE,'x',.08*rise-.08*ask);o.y=.03*rise},
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,fly=clamp((s-e.contact*.62)/(e.contact*.40)),gone=1-ease((t-.66)/.34),cold=ease(s/.4)*gone;
      drift(k,e.p,s,seed,.75*size,1.3*size,k.lite?10:20,snow,cold*.9,1.4);k.floor(e.p,.85*size*ease(s/.5),frost,cold*.45,7,s);
      if(fly<=0)return;
      for(let h=-1;h<2;h+=2){joint(e,h<0?'arm_R_04':'arm_L_04',H,.7);
        for(let i=0;i<3;i++){const j=seed+i*3.1+h,wave=.10+.10*k.rand(j),lift=.24+.16*i;
          const path=(at,v)=>{const u=v*fly;at.lerpVectors(H,to,u);at.y+=lift*sin(u*PI)*size;return at.addScaledVector(k.right,(h*.14*sin(u*PI)+wave*sin(u*11+j*4-s*9)*sin(u*PI))*size)};
          k.curve(path,.055*size,wool,gone,18,0,0,k.smoke);k.curve(path,.020*size,frost,gone*.55,14)}
      }
    },
    mark(k,e,t){ // three turns of thread, drawn tight, and a hook of light over the head: the question, still waiting
      const {p,size,seed}=e,tie=ease(t*3.2),f=1-ease((t-.72)/.28);
      for(let i=0;i<4;i++){const y=(-.30+.19*i)*size,tilt=(i%2?1:-1)*.12*size,r=(.62-.26*tie+.02*sin(t*40+i)*(1-t))*size;
        const ring=(at,v)=>{const b=seed+i*1.7+v*TAU*1.04*tie;return at.set(p.x+cos(b)*r,Math.max(.09,p.y+y+tilt*sin(b)),p.z+sin(b)*r)};
        k.curve(ring,.060*size,wool,f,22,0,0,k.smoke);k.curve(ring,.022*size,frost,f*.75,18)}
      k.floor(p,.72*size*tie,snow,f*.65,7,t);k.sparks(p,t*.8,seed,snow,.55,8);
      const up=ease((t-.10)/.22);if(up>0){on(k,C,p,0,(.62+.10*up)*size);const c=C.clone();
        k.curve((at,v)=>{const b=PI*.95-v*PI*1.45*up;return v<.78?on(k,at,c,cos(b)*.13*size,(.15+sin(b)*.13)*size):on(k,at,c,.0+.02*size*(1-v),(.03-.13*(v-.78)/.22)*size)},.034*size,snow,f*up*1.15,16);
        on(k,H,c,0,-.19*size);k.gleam(H,.075*size,snow,f*up*1.3)}
    }
  },
  hit:{T:.44,give:1.15,life:.6,
    pose(t,o,h){const s=bump(t)*h.power;o.turn('head','z',.30*s*h.side);bend(o,SPINE,'y',.09*s*h.side);bend(o,CAPE,'x',-.10*s)},
    draw(k,e,t){const f=1-ease((t-.55)/.45);shed(k,e.p,t*.6,e.seed,fur,.055,6,1.2,1.5,{a:f});k.sparks(e.p,t*.6,e.seed+4,snow,.6,6)}
  },
  death:{ // the twelve nights are over: snow blows across him, and there was nobody there
    T:1.5,gate:.95,sink:1.0,lands:1.05,
    pose(q,o,F,t){const s=swell(t,0,.1,.2,.4);o.turn('head','z',.45*ease(t/.4)*F.side);o.ry=.2*s*F.side},
    draw(k,e,t){const s=falling(e,t,1.5),{p,size,seed}=e,a=ease(s/.3)*(1-ease((s-1.15)/.32));
      k.haze(C.copy(p).setY(.15),clamp(s/1.45),seed,1.25*size,0xaebfd4,.62*a,k.lite?6:10);drift(k,p,s*1.7,seed,1.1*size,1.5*size,k.lite?16:34,snow,a*1.1,2.6);k.floor(p,1.05*size*ease(s/.6),frost,a*.5,7,s);
      shed(k,p,s*.7,seed,fur,.05,7,1.2,1.2,{a});on(k,C,p,0,.30*size);k.gleam(C,.20*size,frost,swell(s,.7,.85,.95,1.25))}
  }
};
export default {
  id:'karakoncolos',model:'models/karakoncolos.glb',sound:'sounds/karakoncolos.mp3',card:'art/karakoncolos-1.jpg',icon:'art/karakoncolos-spell.webp',focus:[52,18],stance:{light:1.75},
  data:{name:'Karakoncolos',cost:1,realm:'headwaters',kinds:['trickster'],role:'trapper',range:1,vellum:'',look:['#2a2d38','#9cc6ff'],hpMul:1.25,atkMul:1.2,
    myth:'A shaggy winter spirit of Turkish folk tales. He stops you in the snow and asks where you are going, and every answer must have the word kara, black, in it.',
    ab:{name:'Where Are You Going?',type:'web',p:125,stun:1.1,txt:'Asks its target and the rival beside it, who have no answer: {p} damage and a 1.1 second stun.'}},
  lore:['Oral examination','He asks where you came from, where you are going, and what you had for breakfast. The only marking criterion is the word black. The Faculty sat the test, gave a fine answer about grey areas, and was found in spring.'],
  spell:[frost,null,null,.55],signature,
  sounds:{strike0:[.05,.4006],strike1:[.5406,.3635],hit0:[.9941,.2626],hit1:[1.3467,.3106],cast:[1.7472,1.8354],death:[3.6727,1.7817],lands:.55}, // from forge/sounds.py
};
