// Kulullu, the fish-man: one of the eleven that Tiamat makes in the Babylonian Epic of Creation. Later, Mesopotamian builders buried clay figures of him
// under their floors to keep a house safe. That he heals, and that his water is sweet, is Concord's invention. Waiting to be judged (Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,exp,PI}=Math,C=new Vector3(),H=new Vector3(),D=new Vector3(),X=new Vector3(),Y=new Vector3(),Z=new Vector3(),water=0x86c8d2,pale=0xecfcff,deep=0x2a6a78,gold=0xffcb70,scale=0xb98a50;
const SPINE=['spine_01','spine_02','chest'],TAIL=['tail_6','tail_7','tail_8','tail_9'];
const drops=(k,p,s,seed,n,power,a)=>{if(s<0||a<=0)return;for(let i=0;i<(k.lite?Math.ceil(n*.6):n);i++){const j=seed+i*5.3,b=k.rand(j)*TAU,v=(.4+1.1*k.rand(j+1))*power,r=(1.2+1.7*k.rand(j+2))*power,y=p.y+r*s-4.9*s*s;if(y<.07)continue;
  C.set(p.x+cos(b)*v*s,y,p.z+sin(b)*v*s);const z=s+.035;H.set(p.x+cos(b)*v*z,p.y+r*z-4.9*z*z,p.z+sin(b)*v*z);k.dash(C,H,.045,i%3?water:pale,1.2*a)}};
// Rings going out over still water, n of them, u from 0 to 1
function rings(k,p,r,u,n,a){for(let i=0;i<n;i++){const q=clamp(u*1.35-i*.16);if(q<=0||q>=1)continue;k.curve((at,v)=>{const b=v*TAU,w=r*ease(q)*(1+.02*sin(b*5+i*2));return at.set(p.x+cos(b)*w,.075,p.z+sin(b)*w)},.040*(1-q)+.015,i%2?water:pale,a*(1-q),k.lite?22:38)}}
// A small bright fish at `at`, heading along `to`
function fish(at,to,size,col){if(size<.02)return;X.copy(to).normalize();Z.set(-X.z,0,X.x);if(Z.lengthSq()<1e-4)Z.set(1,0,0);Z.normalize();Y.crossVectors(Z,X).normalize();lay('feather',at,X,Y,Z,size,size*.42,col)}
// A wave that breaks over p: it stands up, curls and falls, with a white edge
function breaker(k,p,size,t,turn,big,crit){const up=ease(t*5),f=(1-t)**1.2,n=k.lite?3:5;for(let i=0;i<n;i++){const o=(i/(n-1)-.5)*2,h=(1.05-.35*o*o)*size*big*(.4+.6*up),w=.62*size*big;
  k.curve((at,v)=>{const a=-.55+v*(2.7+.5*up),r=h*.46;return at.copy(p).addScaledVector(k.right,cos(turn)*o*w-sin(turn)*0+cos(a)*r*.55).addScaledVector(k.up,-h*.22+sin(a)*r*(1-.35*t)).addScaledVector(k.view,.05+.10*cos(a))},(.20-.03*Math.abs(o))*size,i%2?water:deep,.85*f,12,0,0,k.smoke);
  k.curve((at,v)=>{const a=.5+v*(1.65+.5*up),r=h*.49;return at.copy(p).addScaledVector(k.right,cos(turn)*o*w+cos(a)*r*.55).addScaledVector(k.up,-h*.22+sin(a)*r*(1-.35*t)).addScaledVector(k.view,.10+.10*cos(a))},.055*size,crit?gold:pale,1.3*f,9)}}
// Casts whose water is on its way. Agora says who was healed, at the moment it shows the number; the water then goes to exactly those.
const giving=[];
function sweet(k,e,t){ // a stream of river water arcs over with a fish in it, turns once round the one who is healed, and is gone
  const {p,to,size,seed}=e,s=t*e.life,go=clamp(s/.42),after=s-.34,gone=1-ease((after-.60)/.35);
  const span=Math.hypot(p.x-to.x,p.z-to.z),arc=(at,v)=>{const w=clamp(v);return at.set(to.x+(p.x-to.x)*w,to.y+.6+(p.y-to.y-.35)*w+sin(w*PI)*(.55+.16*span),to.z+(p.z-to.z)*w)};
  if(span>.2){const head=ease(go),tail=ease(clamp((s-.24)/.34));if(tail<1)for(let j=0;j<3;j++)k.curve((at,v)=>{arc(at,tail+(head-tail)*v);const w=(j-1)*.09*size;at.addScaledVector(k.right,w*sin(v*9+j*2+s*9));at.y+=w*cos(v*8+j+s*8);return at},(j===1?.17:.075)*size,j===1?water:pale,(j===1?.85:1.1),k.lite?12:20,0,0,j===1?k.smoke:k.glow);
    if(go<1){arc(D,head);arc(H,Math.min(1,head+.04));H.sub(D);fish(D,H,.26*size,gold)}}
  if(after<=0||gone<=0)return;
  C.copy(p).setY(.05);k.floor(C,.85*size*ease(after*4),0x2a93a8,.40*gone,6,seed);rings(k,C,.95*size,after/.8,3,.9*gone);
  const turn=after*7.5;for(let j=0;j<2;j++)k.curve((at,v)=>{const a=turn+j*PI-v*2.5,h=clamp(after*1.5-v*.30);return at.set(p.x+cos(a)*.58*size,.12+1.15*h*size,p.z+sin(a)*.58*size)},(.15-.02*j)*size,j?pale:water,.95*gone,k.lite?10:16,0,0,j?k.glow:k.smoke);
  for(let j=0;j<2;j++){const a=turn+j*PI+.12,h=clamp(after*1.5);C.set(p.x+cos(a)*.60*size,.16+1.15*h*size,p.z+sin(a)*.60*size);H.set(-sin(a),.25,cos(a));fish(C,H,.24*size*gone,j?gold:0xd8e6e2)}
  for(let i=0;i<(k.lite?4:8);i++){const j=seed+i*4.3,u=(k.rand(j)+after*1.1)%1,b=k.rand(j+1)*TAU+u*2;C.set(p.x+cos(b)*.42*size,.1+1.3*u*size,p.z+sin(b)*.42*size);k.gleam(C,.055*size,i%3?pale:gold,1.2*sin(u*PI)*gone)}
  k.gleam(p,.55*size,water,.5*(1-clamp(after/.4)));
}
const signature={
  col:water,
  strike:{ // the jar, or his open hand, or the flat of his tail throws a wave, and it breaks over whoever he is looking at
    recover:.6,life:.6,lands:{attack:.45,attack2:.485,attack3:.555,attack4:.80},
    pose(){},
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,big=n===3?1.35:1;breaker(k,p,size,t,n===1?.5:n===2?-.4:0,big,e.crit);drops(k,e.p,t*.6,seed,n===3?14:9,1.05*big,1-ease((t-.6)/.4));C.copy(e.p).setY(.05);rings(k,C,.85*size*big,t,n===3?3:2,.7);k.gleam(p,.32*size*big,e.crit?gold:pale,(1-t)**1.6*.7)}
  },
  cast:{ // Sweet Water: the river comes up round him, and goes to the two who are hurt most
    recover:1.05,after:1.25,life:.7,lands:{cast:1.03},
    pose(){},
    healed(board,f){for(let i=giving.length-1;i>=0;i--){const g=giving[i];if(g.done||f.side!==g.a.side)continue;board.battleLight?.sign(sweet,f,{life:1.3,follow:true,target:g.a,col:water})}},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.65)/.45);
      const open=Math.abs(after)<.12,at=giving.findIndex(g=>g.e===e);if(open&&at<0)giving.push({e,a:e.actor});else if(!open&&at>=0)giving.splice(at,1);
      C.copy(p).setY(.05);k.floor(C,1.05*size*ease(pre*1.6),0x2a93a8,.42*gone,6,seed);rings(k,C,1.15*size,(s*1.25)%1,3,.8*gone*ease(pre*2));
      const rise=ease(pre*1.2)*(1-ease((after-.05)/.5));if(rise>.02)for(let j=0;j<3;j++){const a0=s*4.2+j*TAU/3;k.curve((at,v)=>{const a=a0-v*2.2,r=(.98-.16*v+.35*clamp(after*2))*size;return at.set(p.x+cos(a)*r,.12+(.25+.95*(1-v))*rise*size,p.z+sin(a)*r)},(.17-.03*j)*size,[water,pale,deep][j],[.9,1.1,.8][j]*gone,k.lite?12:20,0,0,j===1?k.glow:k.smoke);
        const a=a0+.10,r=1.0*size;D.set(p.x+cos(a)*r,.16+1.2*rise*size,p.z+sin(a)*r);H.set(-sin(a),.1,cos(a));fish(D,H,.28*size*rise,j?0xd8e6e2:gold)}
      if(after<0||gone<=0)return;
      joint(e,'chest',D,1.1);const f=(1-clamp(after/.55))**1.3;k.gleam(D,.8*size,pale,.5*f);drops(k,D.clone(),after,seed,k.lite?12:22,1.45,1-ease((after-.5)/.35));k.lamp?.(D,water,f);
    }
  },
  hit:{T:.44,give:.6,life:.55, // a few scales and a splash
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.03*s*h.side);bend(o,TAIL,'y',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,scale,.045,5,1.2,3.2,{a:f});drops(k,e.p,t*.55,e.seed+4,7,.95,f)}
  },
  death:{ // the jar slips, he goes down after it, and the water he carried runs out over the floor
    T:2.1,gate:1.45,sink:1.6,drop:1.95,lands:1.20,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.1),{p,size,seed}=e,d=s-.95;if(d<0)return;const g=1-ease((d-.75)/.3),q=ease(d/.5);C.copy(p).setY(.05);k.floor(C,1.1*size*q,0x2a93a8,.45*g,6,seed);rings(k,C,1.35*size,d/.75,3,.9*g);C.copy(p).setY(.15);drops(k,C.clone(),d,seed,k.lite?9:16,1.15,g);shed(k,p,d-.25,seed+7,scale,.05,k.lite?4:7,1.1,3.6,{a:g})}
  }
};
export default {
  id:'kulullu',model:'models/kulullu.glb',sound:'sounds/kulullu.mp3',card:'art/kulullu-1.jpg',icon:'art/kulullu-spell.webp',focus:[50,26],stance:{size:[1.0,1.12,1.22],light:1.0},
  forms:[['The Man with the Jar',50,26],['The Fish-man',50,26],['The River’s Beard',50,26]],
  data:{name:'Kulullu',cost:3,realm:'babylon',kinds:['serpent'],role:'mystic',range:3,vellum:'mesopotamian',look:['#2f7f86','#86c8d2'],
    myth:'A man to the waist and a carp below it. In the Babylonian Epic of Creation the sea, Tiamat, makes eleven monsters for her war with the gods, and the fish-man is one of them. Later, small clay figures of him were buried under floors to protect the house.',
    ab:{name:'Sweet Water',type:'heal',n:2,p:120,txt:'Pours out a river: heals the two most hurt allies for {p}.'}},
  lore:['The householder','We found him under the doorstep when we redid the floor, a clay man the length of my hand, with scales. My mother said put him back. We put him back. The cellar has never flooded.'],
  spell:[water,null,null,.60],signature,
  sounds:{strike0:[.05,.6321],strike1:[.7721,.614],hit0:[1.4761,.2695],hit1:[1.8356,.2541],cast:[2.1797,2.1],death:[4.3697,2.1],lands:1.03}, // his own, from forge/voices/kulullu.py
};
