// The Worm of Haftvad. In the Shahnameh a girl of Kojaran, on the Persian Gulf, finds a worm in her apple and keeps it in her spindle case; it brings her luck, her
// family grows rich, and the worm grows with them until it is as big as an elephant and has a fort of its own. The fort on its back is Concord's.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),D=new Vector3(),silk=0xfff0cf,red=0xd8322a,juice=0xffc070,flesh=0xcfa878,dust=0x8a7458;
const NECK=['neck_2','neck_4'],BITS=[0xcfa878,0xb8834a,0xe6cf9e];
// Two hooks that close from either side, and the wet that flies when they meet
function hooks(k,p,size,turn,t,col){
  const shut=ease(t*7),f=1-ease((t-.38)/.62);
  for(const m of [-1,1])for(const [w,c,a] of [[.17,col,.9],[.075,silk,1.3]])k.curve((at,v)=>{const b=-1.25+2.5*v,r=.44*size,x=m*(cos(b)*r*.72+(.34-.40*shut)*size),y=sin(b)*r;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},w*size,c,a*f*shut,10);
  for(let i=0;i<(k.lite?4:8);i++){const j=turn*9+i*4.1,b=i/8*TAU+k.rand(j),r=(.10+.55*ease(t*2.2)*(.5+.6*k.rand(j+1)))*size,y=-1.1*t*t;on(k,C,p,cos(b)*r,sin(b)*r+y);on(k,H,p,cos(b)*r*.72,sin(b)*r*.72+y);k.dash(H,C,.055*size,i%3?juice:col,1.2*f)}
}
// PRIVATE V1 · soft-bodied, weighty tunnelling rhythm, anchored to existing
// signature contact. Lower the animal, not its podium or bars.
function tunnel(p,o,full){
  const win=(a,b,c,d)=>ease(clamp((p-a)/(b-a)))*(1-ease(clamp((p-c)/(d-c))));
  const down=win(.08,.38,.54,.91), up=win(.62,.98,1.05,1.65);
  const step=win(.30,.99,1.12,1.88),back=win(.04,.21,.32,.58);
  // The fort is a real third-star silhouette: keep the top legible above stones.
  const rank=o.f?.star||1,depth=rank===3?.40:rank===2?.61:.53;
  const scale=full?1:.48;
  o.y+=scale*(-depth*down+.12*up);
  o.z+=scale*(.28*step-.07*back);
  o.rx+=scale*(.16*down-.06*up);
  for(const [i,w] of [[1,.10],[2,.13],[3,.10],[4,.055]])
    o.turn('neck_'+i,'x',scale*(w*down-w*.68*up));
  o.turn('head','x',scale*(.08*down-.08*up));
  o.turn('jaw','x',scale*.08*up);
}
const signature={
  col:juice,
  strike:{ // two bites, a sweep of the horns, and all of its weight
    recover:.55,life:.55,lands:{attack:.55,attack2:.55,attack3:.54,attack4:.71},
    pose(p,o,a){if((a.n||0)%4===0)tunnel(p,o,false);},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,c=e.crit?red:juice;
      if(n===2)for(const [w,q,a] of [[.20,flesh,.9],[.06,silk,1.2]])k.curve((at,v)=>{const b=-2.5+2.2*v*ease(t*6);return on(k,at,p,cos(b)*.62*size,-sin(b)*.30*size-.05)},w*size,q,a*f,12);
      else hooks(k,p,size*(n===3?1.25:1),[.15,-.15,0,.0][n],t,c);
      if(n===3){C.copy(e.p).setY(.05);k.floor(C,(.4+.9*ease(t*2))*size,flesh,f*.7,7,t);k.haze(C,t,seed,.9*size,dust,.6*f,k.lite?4:7)}
      k.gleam(p,.34*size,c,f*.7);shed(k,e.p,t*.5,seed,BITS[n%3],.045,5,1.2,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Bigger Every Day: one great bite, three gulps on the way down, and the silk it spins of what it ate
    recover:1.05,after:1.2,life:.7,lands:{cast:.82},
    pose(p,o,a){tunnel(p,o,true);},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.84)/.16);
      joint(e,'head',H,1.);D.copy(to).setY(.6*size);
      if(after<0){k.gleam(H,.30*size*pre,juice,pre*.7);k.floor(p,.9*size*ease(pre*1.2),silk,.40*pre,7,s*.5);
        const burrow=ease(clamp((pre-.12)/.22))*(1-ease(clamp((pre-.56)/.35)));
        if(burrow>.02){C.copy(p).setY(.06);k.haze(C,clamp(pre),seed,.48*size,0x8d7155,.36*burrow,k.lite?2:4)}
        for(let i=0;i<(k.lite?3:7);i++){const j=seed+i*4.7,u=(k.rand(j)+s*1.5)%1;C.lerpVectors(D,H,u*.75);C.x+=(k.rand(j+1)-.5)*.6*size*(1-u);C.y+=(k.rand(j+2)-.3)*.7*size*(1-u);k.gleam(C,.075*size,i%2?juice:silk,sin(u*PI)*pre)} // it breathes them in first
        return}
      if(after<.32){const f=1-ease(after/.32);k.gleam(D,.9*size,juice,f);k.sparks(D,after*1.3,seed,silk,1.,k.lite?6:11);k.floor(C.copy(to).setY(.05),(.4+.9*ease(after/.3))*size,juice,f*.8,7,s)}
      for(let i=0;i<3;i++){ // each mouthful, from them to the mouth and down
        const u=clamp((after-.04-.20*i)/.42);if(u<=0||u>=1)continue;joint(e,'neck_2',C,.6);const q=u<.55?u/.55:(u-.55)/.45,at=k.a;
        if(u<.55){at.lerpVectors(D,H,ease(q));at.y+=.35*size*sin(q*PI)}else at.lerpVectors(H,C,ease(q));
        k.gleam(at,(.34-.10*(u>.55?q:0))*size,i%2?juice:red,1.15*sin(clamp(u*1.1)*PI*.92+.1));k.gleam(at,.14*size,silk,1.2*(1-u*.4))}
      const grow=ease(clamp((after-.42)/.5));if(grow>0){ // threads thrown round it, wider at every turn, and a ring on the floor that is larger than it was
        for(let i=0;i<(k.lite?2:4);i++){const h=.25+.42*i,r=(.55+.35*grow-.06*i)*size,a0=seed+i*1.9+s*3.4;k.curve((o,v)=>{const b=a0+v*TAU*.8;return o.set(p.x+cos(b)*r,(h+.12*sin(b*2+i))*size,p.z+sin(b)*r)},.055*size,silk,1.0*gone*sin(Math.min(1,grow*1.2)*PI*.55),k.lite?12:18)}
        for(let i=0;i<3;i++){const g=clamp((after-.42-.16*i)/.42);if(g>0&&g<1)k.floor(p,(.45+(.55+.18*i)*ease(g))*size,i===2?juice:silk,(1-g)*.8,7,i)}
        k.lamp(C.copy(p).setY(1.),juice,.8*gone*grow)}
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;hooks(k,p,1.45*size,0,t,red);k.gleam(p,.6*size,juice,(1-t)**1.4);k.sparks(p,t*.6,seed,juice,1.,k.lite?6:10)}
  },
  hit:{T:.42,give:.4,life:.5, // soft: it wobbles, and spits
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,NECK,'z',.05*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.5,e.seed,BITS[e.seed*7&1],.045,5,1.3,4.6,{a:f});for(let i=0;i<(k.lite?2:5);i++){const j=e.seed+i*3.7,b=k.rand(j)*TAU,s=t*.5,v=.8+k.rand(j+1);C.set(e.p.x+cos(b)*v*s,e.p.y+1.5*s-4.7*s*s,e.p.z+sin(b)*v*s);k.gleam(C,.06*e.size,juice,.9*f)}}
  },
  death:{ // it goes down like a sack of grain, and the luck it brought unwinds off it
    T:1.95,gate:1.3,sink:1.45,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.95),{p,size,seed}=e;
      if(s<.5)shed(k,p,s,seed,flesh,.05,7,1.4,4.6,{a:1-ease(s/.5)});
      const d=s-1.22;if(d<0)return;const g=1-ease((d-.38)/.26);C.copy(p).setY(.1);k.haze(C,clamp(d/.7),seed,1.25*size,dust,.8*g,k.lite?5:8);k.floor(C,(.4+1.0*ease(d/.5))*size,silk,(1-clamp(d/.6))*.6,7,d);
      for(let i=0;i<(k.lite?2:4);i++){const up=ease(d/.62),a=seed+i*1.57;k.curve((at,v)=>{const b=a+v*4.2+d*2.2,r=(.35+.5*v*up)*size;return at.set(p.x+cos(b)*r,.15+1.9*v*up*size,p.z+sin(b)*r)},.05*size,silk,.9*g,k.lite?9:14)}}
  }
};
export default {
  id:'haftvad',model:'models/haftvad.glb',sound:'sounds/haftvad.mp3',card:'art/haftvad-1.jpg',icon:'art/haftvad-spell.webp',focus:[55,30],stance:{size:[1.22,1.10,1.26],light:.95},
  forms:[['The Worm in the Apple',50,35],['Wound in Its Own Silk',50,30],['The Fort on Its Back',45,30]],
  data:{name:'Worm of Haftvad',cost:1,realm:'persia',kinds:['serpent'],role:'devourer',range:1,hpMul:1.1,atkMul:1.1,vellum:'',look:['#d8bb8a','#d8322a'],
    myth:'A girl found a worm in her apple and kept it for luck. It grew as big as an elephant, with horns and a mane, and made her whole city rich. Ferdowsi tells it in the Shahnameh, finished about 1010.',
    ab:{name:'Bigger Every Day',type:'drain',p:120,txt:'Takes one great bite of its target: {p} damage, and it heals as much.'}},
  lore:['Household accounts','Income, all of it: the worm. Outgoings, all of it: the worm. It had a bowl of rice this morning, and then the bowl. We are very rich. Nobody has been able to leave the house since Tuesday.'],
  spell:[juice,null,null,.82],signature,
  sounds:{strike0:[0.05,0.6847],strike1:[0.8247,0.7173],hit0:[1.632,0.2628],hit1:[1.9848,0.2697],cast:[2.3445,2.0496],death:[4.4841,2.0184],lands:0.82},
};
