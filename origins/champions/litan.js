// Litan, the twisting serpent with seven heads. He is named in the Baal Cycle, the clay tablets of Ugarit on the coast of today's Syria, written down in the 1200s BC:
// the storm god Baal struck him dead. The tablets are Canaanite, some centuries older than the Phoenician cities. The Leviathan of the Bible is his later cousin.
// The tablets give him seven heads and no more than that: the buds, the shells, the wave crests and the broken ship are Concord's.
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),D=new Vector3(),K=new Vector3(),sea=0x2fd6c8,deep=0x1476a0,foam=0xeafff8,salt=0xfff0d8,blood=0xff5a3c,spray=0x9fd8d8;
const BITS=[0xb08a5c,0xd8d2c4,0x3a8f8a];
// A pair of jaws that close from above and below, and the water they burst
function jaws(k,p,size,turn,t,col){
  const shut=ease(t*7.5),f=1-ease((t-.38)/.62),ct=cos(turn),st=sin(turn);
  for(const m of [-1,1]){
    for(const [w,c,a] of [[.17,col,.8],[.06,foam,1.3]])k.curve((at,v)=>{const b=(v-.5)*2.5,x=sin(b)*.50*size,y=m*(cos(b)*.30+.34*(1-shut)-.10)*size;return on(k,at,p,x*ct-y*st,x*st+y*ct)},w*size*(1-.3*t),c,a*f,10);
    for(let i=0;i<(k.lite?2:4);i++){const b=(i/3-.5)*1.7,x=sin(b)*.44*size,y=m*(cos(b)*.27+.34*(1-shut)-.10)*size,l=m*.20*size;on(k,C,p,x*ct-y*st,x*st+y*ct);on(k,H,p,x*ct-(y-l)*st,x*st+(y-l)*ct);k.dash(C,H,.075*size,foam,1.3*f)}
  }
  for(let i=0;i<(k.lite?4:9);i++){const j=turn*9+i*4.1,b=i/9*TAU+k.rand(j),r=(.14+.70*ease(t*2.)*(.5+.6*k.rand(j+1)))*size,y=.25*t-1.1*t*t;on(k,C,p,cos(b)*r,sin(b)*r+y);k.gleam(C,.075*size*(1-t*.6),i%3?sea:foam,1.1*f)}
}
const signature={
  col:sea,
  strike:{ // four ways of biting: one head, those on the left, those on the right, and all of them
    recover:.55,life:.5,lands:{attack:.52,attack2:.54,attack3:.56,attack4:.63},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,c=e.crit?blood:sea;
      jaws(k,p,size*(n===3?1.25:1),[.15,-.55,.55,0][n],t,c);
      if(n===3){C.copy(e.p).setY(.05);k.floor(C,(.4+.9*ease(t*2))*size,sea,f*.75,6,t);k.haze(C,t,seed,.8*size,spray,.5*f,k.lite?3:6)}
      k.gleam(p,.32*size,c,f*.8);shed(k,e.p,t*.5,seed,BITS[n%3],.035,4,1.2,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Seven Heads: the sea rises round him, and wave after wave of biting heads comes down on the nearest rivals
    recover:.95,after:1.1,life:.8,lands:{cast:.90},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p,to}=e,pre=clamp(s/e.contact),after=s-e.contact;
      joint(e,'jaw',H,1.);D.set(to.x-p.x,0,to.z-p.z).normalize();K.set(-D.z,0,D.x);
      if(after<0){k.gleam(H,.36*size*pre,sea,pre*.8);k.floor(p,(.6+.7*ease(pre))*size,deep,.6*pre,6,s*.6);k.floor(p,(.4+.45*ease(pre))*size,sea,.5*pre,6,-s*.9);
        for(let i=0;i<(k.lite?4:9);i++){const j=seed+i*4.7,u=(k.rand(j)+s*1.1)%1,b=k.rand(j+1)*TAU,r=(.55+.35*k.rand(j+2))*size;C.set(p.x+cos(b+u*2.4)*r,(.05+1.5*u)*size,p.z+sin(b+u*2.4)*r);k.gleam(C,.075*size,i%3?sea:foam,sin(u*PI)*pre)}
        return}
      const reach=Math.max(1.,Math.hypot(to.x-p.x,to.z-p.z)); // three breakers, one behind the other, that stand up, lean and fall
      for(let w=0;w<3;w++){const a=after-w*.15;if(a<0||a>.42)continue;const q=ease(a/.30),f=sin(clamp(a/.42)*PI)**.6,d=reach*(.35+.75*q),h=(.75*sin(clamp(a/.36)*PI)+.10)*size;
        for(const [wd,c,al,dy] of [[.40,deep,.6,-.16],[.24,sea,.9,-.03],[.08,foam,1.5,.06]])k.curve((o,v)=>{const x=(v-.5)*2.1*size,cv=d-Math.abs(v-.5)**2*1.1;return o.set(p.x+D.x*cv+K.x*x,.08+h*(.55+.45*sin(v*PI))+dy*size,p.z+D.z*cv+K.z*x)},wd*size,c,al*f,k.lite?10:18);
        k.haze(C.set(p.x+D.x*d,.2,p.z+D.z*d),a/.42,seed+w,.7*size,spray,.45*f,k.lite?2:5)}
      if(after<.5)k.lamp(C.copy(to).setY(.8),sea,1.*(1-ease(after/.5)));
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e;for(let i=0;i<3;i++){const u=clamp((t-i*.13)/(1-.13*i));if(u>0)jaws(k,p,(1.3-.15*i)*size,[.15,-.75,.75][i],u,i?deep:sea)}
      k.gleam(p,.55*size,foam,(1-t)**1.5*.8);C.copy(e.p).setY(.05);k.floor(C,(.3+.8*ease(t))*size,sea,.6*(1-t),6,t)}
  },
  hit:{T:.42,give:.4,life:.5, // scale and salt fly, and spray
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,['head'],'z',.10*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.5,e.seed,BITS[e.seed*7%3|0],.04,5,1.3,4.6,{a:f});k.haze(e.p,t,e.seed,.45*e.size,spray,.35*f,k.lite?2:4)}
  },
  death:{ // the heads go down over his own coils, and the sea runs out of him
    T:2.15,gate:1.35,sink:1.5,drop:1.9,lands:1.30,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.15),{p,size,seed}=e;
      const d=s-1.28;if(d<0)return;const g=1-ease((d-.42)/.35);C.copy(p).setY(.06);k.floor(C,(.5+1.5*ease(d/.6))*size,deep,(1-clamp(d/.8))*.8,6,d*.3);k.floor(C,(.4+1.1*ease(d/.45))*size,foam,(1-clamp(d/.5))*.6,6,-d*.3);k.haze(C,clamp(d/.7),seed,1.3*size,spray,.6*g,k.lite?4:8);
      for(let i=0;i<(k.lite?3:8);i++){const j=seed+i*3.1,b=k.rand(j)*TAU,r=(.4+.7*k.rand(j+1)+.4*d)*size,y=(.1+1.5*d*(.6+k.rand(j+2))-2.2*d*d)*size;C.set(p.x+cos(b)*r,Math.max(y,.05),p.z+sin(b)*r);k.gleam(C,.07*size,i%3?sea:foam,g)}}
  }
};
export default {
  id:'litan',model:'models/litan.glb',sound:'sounds/litan.mp3',card:'art/litan-1.jpg',icon:'art/litan-spell.webp',focus:[50,30],stance:{size:[1.26,1.24,1.34],light:1.05},
  forms:[['One Head and Three to Come',50,35],['Four Heads, Salt and Shell',50,30],['Seven Heads and a Drowned Ship',50,28]],
  data:{name:'Litan',cost:5,realm:'phoenicia',kinds:['serpent'],role:'devourer',range:1,vellum:'',look:['#1f8f8c','#dff7ee'],
    myth:'The twisting serpent with seven heads. Clay tablets from Ugarit, on the coast of today\'s Syria, tell how the storm god Baal struck him down. They are more than 3,200 years old, older than the Phoenicians.',
    ab:{name:'Seven Heads',type:'hydra',n:2,p:200,txt:'Bites the {n} nearest rivals for {p} damage each. Every time he uses it, one more head wakes and bites one more rival.'}},
  lore:['Harbour ledger, a wet page','Ship lost, one. Crew, all. The one who swam back counted four heads the first night, five the second, and would not go down to the water a third time.'],
  spell:[sea,null,null,.90],signature,
  sounds:{strike0:[0.05,0.6527],strike1:[0.7927,0.6776],hit0:[1.5603,0.3078],hit1:[1.9581,0.3018],cast:[2.3498,2.0903],death:[4.5302,2.1],lands:0.9},
};
