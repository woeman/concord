// The Ginnaye, the kindly guardians of desert villages near Palmyra. A relief from Beth Phasiel, AD 191 (Damascus), shows them in
// one line in eastern dress, with spears and small round shields. Their name is related to the word jinn.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {lay} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),X=new Vector3(),Y=new Vector3(),Z=new Vector3(),sun=0xffc25a,bronze=0xd29a50,dust=0xcdb38a,wood=0x7a5636;
const SPINE=['spine_01','spine_03'];
// A spear pointing along `way`, tilted up by `up`: a long shaft with a leaf of bronze at the end of it. Its foot is at `at`.
function spear(at,way,up,len,wide){
  if(len<.05)return;X.set(cos(way)*cos(up),sin(up),sin(way)*cos(up));Z.set(-sin(way),0,cos(way));Y.crossVectors(Z,X);
  C.copy(at).addScaledVector(X,len*.36);lay('fang',C,X,Y,Z,len*.80,wide*.40,wood);C.copy(at).addScaledVector(X,len*.84);lay('fang',C,X,Y,Z,len*.32,wide*.82,bronze);
}
const signature={
  col:sun,
  strike:{ // the points go home together
    recover:.6,life:.55,lands:{attack:.52,attack2:.462,attack3:.552,attack4:.66},
    pose(){},
    mark(k,e,t){
      const {size,seed,p}=e,q=near(k,p),f=(1-t)**1.5,push=(e.blow||0)%4===1;
      if(push){k.floor(H.copy(p).setY(.08),(.25+.75*ease(t*2))*size,sun,.5*f,6,t);k.gleam(q,.46*size,sun,f*.8)}
      else for(let i=0;i<3;i++){const b=(i-1)*.42+(k.rand(seed+i)-.5)*.2;k.curve((at,v)=>{const r=(v-.65)*1.05*size*ease(t*8+.25);return on(k,at,q,cos(b)*r,sin(b)*r+(i-1)*.10*size)},.055*size,e.crit?k.pearl:sun,1.25*f,8)}
      k.gleam(q,.30*size,e.crit?0xfff0c8:sun,f*.7);k.sparks(q,t*.5,seed,sun,.8,k.lite?5:10);shed(k,p,t*.5,seed,dust,.04,k.lite?3:5,1.2,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Village Guard: the spears knock on the ground, the sun comes up behind them, and a hedge of points goes forward
    recover:1.0,after:1.0,life:.8,lands:{cast:1.0},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,to=e.to||p,pre=clamp(s/e.contact),after=s-e.contact,way=Math.atan2(to.z-p.z,to.x-p.x),knock=s-.46;
      if(knock>0&&knock<.45){H.copy(p).setY(.08);k.floor(H,(.5+1.0*ease(knock/.4))*size,sun,.55*(1-knock/.45),7,0);H.setY(.10);k.haze(H,knock/.45,seed,.9*size,dust,.5*(1-knock/.45),k.lite?3:6)}
      // long rays along the ground, from behind them out to the front
      const ray=ease(clamp((s-.4)/.45))*(1-ease(clamp((after-.35)/.4)));
      if(ray>.02)for(let i=0;i<(k.lite?5:9);i++){const b=way+(i/(k.lite?4:8)-.5)*2.1,r=(1.5+.25*k.rand(seed+i))*size*ray;k.curve((at,v)=>at.set(p.x+cos(b)*r*(.25+.75*v),.10,p.z+sin(b)*r*(.25+.75*v)),(i%2?.05:.09)*size,sun,.7*ray,6)}
      if(after<0)return;
      const gone=1-ease(clamp((after-.55)/.3)),n=k.lite?5:7;
      for(let i=0;i<n;i++){const c=i-(n-1)/2,w=ease(clamp(after*9-Math.abs(c)*.22)),x=.62*size,y=c*.27*size;H.set(p.x+cos(way)*x-sin(way)*y,.06,p.z+sin(way)*x+cos(way)*y);spear(H,way+c*.10,.42-.05*Math.abs(c),1.05*size*w*gone,.10*size)}
      if(after<.35)k.curve((at,v)=>{const b=way+(v-.5)*2.0,r=(.9+.7*ease(after*4))*size;return at.set(p.x+cos(b)*r,.40*size,p.z+sin(b)*r)},.20*size*(1-after/.35),sun,1.4*(1-after/.35),18);
      H.set(p.x+cos(way)*size,.10,p.z+sin(way)*size);k.haze(H,clamp(after/.8),seed+3,.95*size,dust,.55*gone,k.lite?4:7);if(after<.6)shed(k,H,after,seed,dust,.05,k.lite?5:9,1.7,4.8,{a:1-ease((after-.35)/.25)});
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.4;for(let i=0;i<4;i++){const b=(i-1.5)*.34;k.curve((at,v)=>{const r=(v-.6)*1.35*size*ease(t*8+.2);return on(k,at,p,cos(b)*r,sin(b)*r)},.07*size,i%2?k.pearl:sun,1.3*f,8)}k.gleam(p,.55*size,sun,f);k.sparks(p,t*.6,seed,sun,.9,k.lite?6:12)}
  },
  hit:{T:.42,give:.3,life:.5,
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.04*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);k.sparks(e.p,t*.4,e.seed,sun,.6,6);shed(k,e.p,t*.5,e.seed,dust,.04,4,1.2,4.6,{a:f});H.copy(e.p);k.haze(H,t,e.seed,.28*(e.size||1),dust,.3*f,2)}
  },
  death:{ // the line goes down, and the light behind it with it
    T:2.1,gate:1.5,sink:1.7,drop:1.8,lands:1.30,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.1),{p,size,seed}=e,d=s-1.24;if(d<0)return;const g=1-ease((d-.4)/.35);H.copy(p).setY(.12);k.haze(H,clamp(d/.8),seed,1.25*size,dust,.75*g,k.lite?5:8);shed(k,p,d,seed+9,dust,.05,k.lite?5:9,1.6,4.8,{a:g});H.setY(.08);if(d<.7)k.floor(H,(.5+1.0*ease(d/.6))*size,sun,.45*(1-d/.7),8,d*.4)}
  }
};
export default {
  id:'ginnaye',model:'models/ginnaye.glb',sound:'sounds/ginnaye.mp3',card:'art/ginnaye-1.jpg',icon:'art/ginnaye-spell.webp',focus:[50,30],stance:{size:[1.04,1.06,1.17],light:1.25},
  forms:[['A Spearman of the Ginnaye',50,30],['Three of the Ginnaye',50,30],['The Ginnaye, Five in Line',50,30]],
  data:{name:'The Ginnaye',cost:2,realm:'palmyra',kinds:['guardian'],role:'brawler',range:1,hpMul:.88,atkMul:.88,vellum:'',look:['#a9793f','#ffc25a'],
    myth:'Kindly spirits who guarded the desert villages around Palmyra. A relief carved in AD 191 shows them standing in a line with spears and round shields. Their name is related to the word jinn.',
    ab:{name:'Village Guard',type:'cleave',p:170,txt:'They strike together at all in front: the target and those beside it take {p}.'}},
  lore:['From a well-digger at Beth Phasiel','We set out bread for them on the wall at night. In the morning the bread is gone and so are the raiders. My daughter counted the footprints. She says there was one man when they came and five when they left.'],
  spell:[sun,null,null,1.0],signature,
  sounds:{feel:['pierce','flesh','light_','giant'],strike0:[0.05,0.4844],strike1:[0.6244,0.4657],hit0:[1.1801,0.2386],hit1:[1.5087,0.2435],cast:[1.8422,1.915],death:[3.8472,2.0995],lands:1.0},
};
