// The Incense Serpents. Herodotus (3.107) heard that small winged snakes of many colours guard the frankincense trees of Arabia, a great many round each tree,
// and that only the smoke of storax drives them off. It is a Greek report, not a Sabaean one. That they spit is Concord's invention.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),D=new Vector3(),venom=0xc4dc3c,amber=0xffa63c,pale=0xfff0b0,bark=0x5a4230,smoke=0x8c8792;
const NECK=['a_neck_1','a_neck_2'],TINT=[0xd08a2c,0x3f8a34,0xb8301f,0xe0b060];
// Venom landing: a crown of drops thrown up, a wet splash, and threads running down
function splash(k,p,size,seed,t,big=1){
  const f=(1-t)**1.3,q=ease(t*5),n=k.lite?6:11;
  for(let i=0;i<n;i++){const j=seed+i*3.9,b=i/n*TAU+k.rand(j)*.5,r=(.16+.30*q*(.7+.5*k.rand(j+1)))*size*big,s=t*.6;on(k,C,p,cos(b)*r,sin(b)*r*.8+.35*s-2.2*s*s);on(k,H,p,cos(b)*r*.62,sin(b)*r*.5+.35*s-2.2*s*s);k.dash(H,C,(.055+.03*k.rand(j+2))*size*big,i%3?venom:pale,1.2*f)}
  for(let i=0;i<(k.lite?2:4);i++){const x=(i-1.5)*.13*size*big,l=(.10+.42*t*(.6+.6*k.rand(seed+i)))*size;k.dash(on(k,C,p,x,.02),on(k,H,p,x,-l),.050*size,venom,f)}
  k.gleam(p,.44*size*big,venom,f*.8);k.gleam(p,.20*size*big,pale,(1-ease(t*4))*1.2);k.sparks(p,t*.5,seed,amber,.55*big,k.lite?3:6);
}
// One gob of it in flight, with its tail strung out behind
function gob(k,from,to,u,lift,r,seed,s){
  const at=(o,v)=>{o.lerpVectors(from,to,v);o.y+=lift*sin(v*PI);return o};
  k.curve((o,v)=>at(o,Math.max(0,u-.24*(1-v))),r*1.5,venom,1.0,8);at(C,u);k.gleam(C,r*2.6,venom,1.15);k.gleam(C,r*1.1,pale,1.2);
  for(let i=0;i<(k.lite?1:3);i++){const v=Math.max(0,u-.10-.09*i);at(D,v);D.y-=.10*(i+1)*k.rand(seed+i);k.gleam(D,r*.8,i%2?amber:venom,.8*(1-i*.2))}
}
const signature={
  col:venom,
  strike:{recover:.55,life:.55,pose(){},mark(k,e,t){const p=near(k,e.p);splash(k,p,e.size,e.seed,t,(e.blow||0)%4===3?1.25:e.crit?1.15:.9)}},
  cast:{ // Guard the Grove: every throat at once, at the one in front and the one beside
    recover:.95,after:.95,life:.6,lands:{cast:.83},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,fly=clamp((s-e.contact*.90)/(e.contact*.12));
      joint(e,'a_head',H,1.1);const from=k.a.copy(H);
      if(after<0){k.floor(p,.95*size*ease(pre*1.2),venom,.5*pre,8,-s*.7);
        for(let i=0;i<(k.lite?5:10);i++){const j=seed+i*4.3,u=(k.rand(j)+s*1.4)%1,b=k.rand(j+1)*TAU+u*3.4,r=(.75-.45*u)*size;C.set(p.x+cos(b)*r,.1+1.25*u*size,p.z+sin(b)*r);k.gleam(C,.065*size,i%3?amber:venom,sin(u*PI)*pre)} // the scent of the gum comes up round them
        k.gleam(from,.30*size*pre*pre,venom,pre)}
      const span=Math.hypot(to.x-p.x,to.z-p.z)||1,sx=-(to.z-p.z)/span,sz=(to.x-p.x)/span,n=k.lite?3:6;
      if(fly>0&&after<.12)for(let i=0;i<n;i++){const j=seed+i*5.1,u=clamp(fly*1.25-.05*i),wide=(i%2?1:0)*.95+(k.rand(j)-.5)*.35;if(u<=0||u>=1)continue;const q=k.b.set(to.x+sx*wide,.55*size,to.z+sz*wide);gob(k,from,q,u,(.35+.5*k.rand(j+1))*size,.10*size,j,s)}
      if(after>0){const g=1-ease((after-.45)/.45);for(let i=0;i<2;i++){C.set(to.x+sx*i*.95,.05,to.z+sz*i*.95);const r=(.35+.55*ease(after/.25))*size*(i?.8:1);k.floor(C,r,venom,.75*g,7,s*.3+i);k.haze(C,clamp(after/.95),seed+i*7,.7*size,venom,.40*g,k.lite?3:5);
        for(let b=0;b<(k.lite?2:4);b++){const j=seed+b*3.3+i*17,u=(k.rand(j)+after*1.8)%1;D.set(C.x+(k.rand(j+1)-.5)*r*1.3,.06+.35*u,C.z+(k.rand(j+2)-.5)*r*1.3);k.gleam(D,.06*size*(1-u*.4),b%2?pale:venom,(1-u)*g)}} // it goes on smoking where it fell
        k.lamp(C.copy(to).setY(.5),venom,.8*g)}
    },
    mark(k,e,t){splash(k,near(k,e.p),e.size,e.seed,t,1.45)}
  },
  hit:{T:.42,give:.35,life:.5,
    pose(t,o,h){bend(o,NECK,'z',.05*bump(t,.18)*h.power*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.5,e.seed,TINT[e.seed*7&3],.045,6,1.4,4.4,{a:f});shed(k,e.p,t*.5,e.seed+5,bark,.035,4,1.1,5,{a:f})}
  },
  death:{ // the necks go slack, and what they burned goes up without them
    T:1.95,gate:1.3,sink:1.45,drop:1.9,lands:1.22,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;
      if(s<.5)shed(k,p,s,seed,TINT[seed*5&3],.05,8,1.5,4.4,{a:1-ease(s/.5)});
      const d=s-1.0;if(d<0)return;const g=1-ease((d-.5)/.3);C.copy(p).setY(.12);k.haze(C,clamp(d/.8),seed,1.05*size,smoke,.8*g,k.lite?5:8);k.floor(C,(.4+.7*ease(d/.5))*size,amber,(1-clamp(d/.6))*.5,7,d);
      for(let i=0;i<(k.lite?1:3);i++){const up=ease(d/.8);k.curve((at,v)=>at.set(p.x+.14*size*sin(v*7+i*2+d*4)*v,.3+1.7*v*up*size,p.z+.14*size*cos(v*6+i*2+d*4)*v),.11*size,smoke,.55*g,10,0,0,k.smoke)}
    }
  }
};
export default {
  id:'incense',model:'models/incense.glb',sound:'sounds/incense.mp3',card:'art/incense-1.jpg',icon:'art/incense-spell.webp',focus:[55,30],stance:{size:[1.26,1.22,1.24],light:1.05},move:'ground', // they guard one tree, and it has roots: Agora would carry tree and altar through the air
  forms:[['A Snake on a Twig',60,35],['The Tree That Weeps',50,30],['The Altar Still Burning',50,30]],
  data:{name:'Incense Serpents',cost:1,realm:'sheba',kinds:['winged'],role:'hunter',range:3,vellum:'',look:['#c98a34','#c4dc3c'],
    myth:'Small winged snakes of many colours guard the frankincense trees of Arabia, a great many round every tree. So Herodotus was told, about 2,450 years ago. Those who sold the incense may have liked the story.',
    ab:{name:'Guard the Grove',type:'multi',n:2,p:120,txt:'Spits venom at the two nearest rivals: {p} damage each.'}},
  lore:['Notice to buyers','The price of frankincense has gone up again. This is because of the snakes. There are a great many snakes, they have wings, and no, you may not come and see them. Payment in silver.'],
  spell:[venom,null,null,.82],signature,
  sounds:{strike0:[0.05,0.5346],strike1:[0.6746,0.5653],hit0:[1.3299,0.216],hit1:[1.6358,0.2187],cast:[1.9446,1.7561],death:[3.7907,1.947],lands:0.82},
};
