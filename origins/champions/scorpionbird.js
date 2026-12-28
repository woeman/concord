// The Scorpion Bird-man stood at a gate of the palace of Kapara at Tell Halaf, in northern Syria: a bearded man's head on a bird, with a scorpion's tail.
// A bomb set his museum in Berlin alight in 1943, cold water burst the hot stone, and the rubble lay in a cellar for half a century before the statues were fitted together again from about 27,000 pieces. Nobody knows his name or his story.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,near,bend,falling,shed,clamp,ease} from './kit.js';
import {stand,toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),D=new Vector3(),stone=0x6a686c,pale=0xa9a49a,gold=0xffb23c,hot=0xffe7a6,venom=0xc8d24a,SHARD=[0x5b5a60,0x77747a,0x4c4b50];
const SPINE=['spine','chest','neck_1'];
// The path of a sting: over the top and down, drawn as a thick hot line that dies from its tail
function arc(k,from,to,h,u,f,w,seg){if(f<=0||u<=0)return;const at=(q,v)=>{const x=v*u;return q.lerpVectors(from,to,x).setY(from.y+(to.y-from.y)*x+h*4*x*(1-x))};k.curve(at,w,gold,f,seg);k.curve(at,w*.36,hot,1.3*f,seg)}
// Blocks of basalt that come up round a place and lean together: a gate, shut
function shut(k,p,s,size,seed,f,n){for(let i=0;i<n;i++){const j=seed+i*4.7,b=i/n*TAU+.3,q=ease(clamp(s*7-i*.18)),r=(.62-.13*q)*size,h=(.52+.30*k.rand(j))*size*q*f;if(h<.03)continue;C.set(p.x+cos(b)*r,.02,p.z+sin(b)*r);stand('column',C.x,C.y,C.z,(.12+.05*k.rand(j+1))*size,h,b,-.20*q,SHARD[i%3]);C.y=h+.04;k.gleam(C,.11*size,gold,.55*f*q)}}
const signature={
  col:gold,
  strike:{ // the tail comes over his shoulder; or a stone wing; or both feet
    recover:.62,life:.55,lands:{attack:.44,attack2:.44,attack3:.40,attack4:.62},
    pose(){},
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,s=t*.55;
      if(n<2){D.copy(p).addScaledVector(k.right,(n?-.5:.5)*size).addScaledVector(k.up,.75*size);arc(k,D,p,.28*size,ease(t*6),f,.10*size,k.lite?6:10);k.gleam(p,.40*size,e.crit?hot:gold,f);k.haze(p,t,seed,.34*size,venom,.5*f,k.lite?2:4)}
      else k.gleam(p,.46*size,pale,.8*f);
      k.sparks(p,s,seed,gold,.8,k.lite?4:8);shed(k,e.p,s,seed,SHARD[n%3],.05,k.lite?4:7,1.5,4.8,{a:1-ease((t-.6)/.4)})}
  },
  cast:{ // Gate Sting: the ground breaks from him to them, and a gate of basalt shuts on each
    recover:1.0,after:1.35,life:.95,lands:{cast:.99},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,p,to,seed}=e,u=clamp(s/e.contact),after=s-e.contact;
      if(after<0){C.copy(p).setY(p.y+.9*size);k.gleam(C,(.2+.5*u)*size,gold,.7*u*u);C.copy(p).setY(.05);k.floor(C,(1.3-.5*u)*size,gold,.55*ease(u*1.4),7,s);
        for(let i=0;i<(k.lite?3:6);i++){const j=seed+i*3.3,a=TAU*k.rand(j)+s*1.2,r=(.5+.4*k.rand(j+1))*size;toss('chip',D.set(p.x+cos(a)*r,.1+u*(.5+1.2*k.rand(j+2))*size,p.z+sin(a)*r),.05*size*ease(u*4),s*3+j,s*2,j,SHARD[i%3])}return}
      const f=1-ease((after-.75)/.55);C.copy(p).setY(.06);D.copy(to).setY(.06);
      for(let i=0;i<(k.lite?1:3);i++){const q=ease(clamp(after*6-i*.25)),z=(i-1)*.12*size;k.curve((o,v)=>{const x=v*q,w=sin(x*13+i*2+seed)*.10*size*sin(PI*x)+z*sin(PI*x);o.lerpVectors(C,D,x);o.x-=(D.z-C.z)*w*.5;o.z+=(D.x-C.x)*w*.5;return o},(i===1||k.lite?.085:.045)*size,i===1?hot:gold,1.0*f,k.lite?9:14)}
      if(after<.9)k.cracks(C,after/.9,seed,1.1*size,gold,k.lite?4:7);k.haze(C.setY(.15),clamp(after/1.1),seed,.9*size,0x8d8880,.5*f,k.lite?3:6)
    },
    mark(k,e,t){const {size,seed}=e,s=t*.95,f=1-ease((t-.72)/.28),p=near(k,e.p);C.copy(e.p).setY(0);shut(k,D.copy(C),s,size,seed,f,k.lite?4:6);
      const h=(1-t)**1.5;D.copy(p).addScaledVector(k.up,1.5*size);arc(k,D,p,.2*size,ease(t*8),h,.13*size,k.lite?6:10);k.gleam(p,.6*size,gold,h);C.copy(e.p).setY(.05);k.floor(C,.8*size,venom,.65*f,7,s);k.haze(p,t,seed,.5*size,venom,.55*f,k.lite?3:5);shed(k,e.p,s,seed,SHARD[0],.06,k.lite?4:8,1.4,4.8,{a:f})}
  },
  hit:{T:.42,give:.3,life:.55, // chips of basalt, and the light behind them
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.025*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,SHARD[1],.05,k.lite?4:8,1.4,4.8,{a:f});k.sparks(e.p,t*.45,e.seed,gold,.6,5)}
  },
  death:{ // he falls as he fell in Berlin: he comes apart
    T:2.0,gate:1.35,sink:1.5,drop:1.9,lands:1.24,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<.7)shed(k,p,s,seed,SHARD[2],.05,k.lite?4:8,1.4,4.8,{a:1-ease(s/.7)});const d=s-1.22;if(d<0)return;const g=1-ease((d-.5)/.35);
      shed(k,C.copy(p).setY(.25*size),d,seed+9,SHARD[0],.085*size,k.lite?8:16,2.0,4.8,{a:g});shed(k,C,d,seed+40,SHARD[1],.05*size,k.lite?5:12,2.6,4.8,{a:g});C.setY(.08);if(d<.6)k.cracks(C,d/.6,seed,1.2*size,gold,k.lite?4:7);k.gleam(C,.9*size,gold,.7*(1-ease(d/.5)));k.haze(C.setY(.2),clamp(d/.9),seed,1.2*size,0x8d8880,.7*g,k.lite?4:8)}
  }
};
export default {
  id:'scorpionbird',model:'models/scorpionbird.glb',sound:'sounds/scorpionbird.mp3',card:'art/scorpionbird-1.jpg',icon:'art/scorpionbird-spell.webp',focus:[50,26],stance:{size:[1.40,1.62,2.25],light:1.35},
  move:'ground', // he guards a gate: he never leaves the ground for long
  // each star is a figure of its own (forms.js)
  forms:[['The Scorpion Bird-man, Broken',50,26],['The Scorpion Bird-man at the Gate',50,26],['The Scorpion Bird-man, Pieced Together',50,28]],
  data:{name:'The Scorpion Bird-man',cost:3,realm:'palmyra',kinds:['serpent'],role:'trapper',range:1,vellum:'',look:['#4c4b50','#ffb23c'],
    myth:'He guarded a palace gate at Tell Halaf in northern Syria, about 900 BC: a bearded man with the body of a bird and the tail of a scorpion. His story is lost. In 1943 his museum in Berlin was bombed, and he burst into pieces. It took years to fit him together again.',
    ab:{name:'Gate Sting',type:'web',p:145,stun:1.2,txt:'Stings its target and one rival beside it: {p} poison damage, and a gate of basalt holds them both for 1.2 seconds.'}},
  lore:['Condition report','Item received in very many pieces, all of them black. No picture on the box. Assembly took nine years. Pieces left over: some. The item has asked that nobody say the word fragile.'],
  spell:[gold,null,null,.99],signature,
  sounds:{strike0:[0.05,0.3937],strike1:[0.5337,0.3703],hit0:[0.9941,0.1633],hit1:[1.2473,0.143],cast:[1.4803,1.9873],death:[3.5576,2.1],lands:.99},
};
