// Tepegoz, the one-eyed giant of the Book of Dede Korkut: son of a shepherd and a fairy. No arrow bit him, so the Oghuz bargained
// with him, two men and five hundred sheep a day, until Basat put out his eye.
import {Vector3} from 'three';
import {bump,swell,shiver} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,quill,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),ember=0xff9a44,blood=0xff5a34,dust=0x8a745c,rock=0x574a40,wool=0xc9b79a;
const SPINE=['spine_01','spine_02','spine_03'];
// His one eye, a little in front of the lid. Says how squarely it faces us: 0 when he has his back turned.
const at=new Vector3(),fore=new Vector3();
function eyeOf(k,e,out,by){
  const b=e.actor?.joints?.map.get('head');if(!b){out.copy(e.p).setY(e.p.y+1.1).addScaledVector(k.view,by);return 0}
  b.getWorldPosition(at);out.set(.02,.02,.24);b.localToWorld(out);b.localToWorld(fore.set(.02,.02,1.24)).sub(out).normalize();out.addScaledVector(k.view,by);return clamp(fore.dot(k.view)*3+.35)
}
const signature={
  col:ember,
  strike:{ // a fist like a boulder. The floor remembers it
    recover:.65,life:.65,
    pose(p,o,a){const s=a.n%2?1:-1,back=swell(p,0,.62,.76,1),go=swell(p,.78,1,1.12,1.95);o.y=.03*back-.03*go;o.z=.07*go;bend(o,SPINE,'y',.05*s*(back-go));o.turn('head','x',-.10*back+.12*go)},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.4,q=ease(t*7);
      for(let i=0;i<9;i++){const a=i*TAU/9+seed,r0=(.12+.30*q)*size,r1=r0+(.20+.12*k.rand(seed+i))*size*(1-t);k.dash(on(k,C,p,cos(a)*r0,sin(a)*r0),on(k,H,p,cos(a)*r1,sin(a)*r1),.075*size,i%3?ember:k.pearl,1.3*f)}
      k.gleam(p,.46*size,ember,f*.8);C.copy(e.p).setY(.12);k.cracks(C,t,seed,.72*size,ember,k.lite?3:5);k.haze(C,t,seed,.70*size,dust,.62,5);shed(k,e.p,t*.65,seed,rock,.075,7,1.6,4.6,{a:1-ease((t-.7)/.3)});
    }
  },
  cast:{ // Two a Day: both hands go in, one comes up full
    recover:1.15,after:1.0,life:.8,lands:{cast:.48},
    pose(p,o){const reach=swell(p,0,.7,1,1.25),eat=swell(p,1.2,1.5,1.7,2);o.z=.10*reach;o.turn('head','x',.10*reach-.16*eat+.06*sin(p*46)*eat)},
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((t-.84)/.16);
      const eye=H,seen=eyeOf(k,e,eye,.05*size);k.gleam(eye,.20*size,ember,ease(pre*1.4)*gone*1.1*seen);k.gleam(eye,.065*size,k.pearl,ease(pre*1.4)*gone*seen);
      if(after<0){ // the shadow of two hands closes on the one he has picked
        const c=ease(pre);C.copy(to);k.floor(C,(1.25-.45*c)*size,0x160c08,.85*c,8,seed,k.smoke);
        for(let h=-1;h<2;h+=2)for(let i=0;i<4;i++)k.curve((at,v)=>{const b=h*(PI*.5+(i-1.5)*.26)+PI*.5,r=(1.15-.62*c*v-.12*Math.abs(i-1.5))*size;return at.set(to.x+cos(b)*r*(1-.55*v),.09,to.z+sin(b)*r*(1-.55*v))},.075*size,ember,c*.75,7);
        return}
      const up=clamp((after-.10)/.42),mouth=new Vector3();eyeOf(k,e,mouth,.04*size);mouth.y-=.14*size;
      for(let i=0;i<(k.lite?7:14);i++){const j=seed+i*3.9,u=clamp(up*1.45-.45*k.rand(j));if(u<=0||u>=1)continue;C.lerpVectors(to,mouth,ease(u));C.y+=sin(u*PI)*.34*size;C.addScaledVector(k.right,(k.rand(j+1)-.5)*.42*sin(u*PI)*size);k.gleam(C,(.12-.05*u)*size,i%3?blood:ember,sin(u*PI)*1.2)}
      const bite=Math.max(swell(after,.42,.46,.50,.60),swell(after,.60,.64,.68,.78),swell(after,.76,.80,.84,.94));k.gleam(mouth,.24*size,blood,bite*.9);if(after>.44)k.sparks(mouth,(after-.44)*.8,seed,blood,.45,8);
    },
    mark(k,e,t){const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.2;C.copy(e.p).setY(.12);k.cracks(C,t,seed,.95*size,ember,k.lite?4:6);k.haze(C,t,seed,.95*size,dust,.72,7);
      for(let j=-1;j<2;j+=2)for(let i=0;i<4;i++){const x=(i-1.5)*.17,q=ease(t*8);quill(k,on(k,C,p,x*size,j*(.50-.30*q-.05*(i===0||i===3?1:0))*size),-j*PI*.5,(i===0||i===3?.34:.24)*size,.085*size,0xc4ae84,1-ease((t-.35)/.35),'fang',PI*.5)}
      k.gleam(p,.60*size,blood,f*.8);shed(k,e.p,t*.8,seed,rock,.085,9,1.9,4.6,{a:1-ease((t-.7)/.3)})}
  },
  hit:{T:.5,give:.4,life:.65, // no arrow bites him: they stick, or they snap
    pose(t,o,h){const s=bump(t)*h.power;bend(o,SPINE,'y',.05*s*h.side);o.turn('head','z',.12*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.55)/.45),s=t*.65;shed(k,e.p,s,e.seed,wool,.055,5,.9,1.1,{a:f});
      for(let i=0;i<3;i++){const j=e.seed+i*7.1,b=(k.rand(j)-.5)*2.2,y=(1.1+.8*k.rand(j+1))*s-4.4*s*s;on(k,C,e.p,b*s*1.5,.15+y);if(C.y>.08)quill(k,C,j+s*11,.26,.022,0x6b4a2e,f,'fang')}}
  },
  death:{ // the eye first. Then the hill comes down
    T:1.75,gate:1.15,sink:1.25,drop:1.9,lands:1.36,
    pose(q,o,F,t){o.turn('head','z',.05*shiver(clamp(t/.4),30)*F.side)},
    draw(k,e,t){const s=falling(e,t,1.75),{p,size,seed}=e;
      const out=1-ease((s-.10)/.7);if(out>0&&s<.9){const seen=eyeOf(k,e,H,.05*size);k.gleam(H,(.22+.12*sin(s*40)*out)*size,blood,out*1.3*seen);k.sparks(H,s*.8,seed,blood,.55,9)}
      const d=s-1.02;if(d<0)return;const f=1-ease((d-.45)/.28);C.copy(p).setY(.12);k.haze(C,clamp(d/.8),seed,1.35*size,dust,.85*f,k.lite?6:10);k.floor(p,(.4+1.0*ease(d/.4))*size,ember,(1-clamp(d/.6))*.5,7,d);if(d<.6)k.cracks(C,d/.6,seed,1.05*size,ember,k.lite?4:7);shed(k,p,d,seed,rock,.085,10,2.0,4.6,{a:f})}
  }
};
export default {
  id:'tepegoz',model:'models/tepegoz.glb',sound:'sounds/tepegoz.mp3',card:'art/tepegoz-1.jpg',icon:'art/tepegoz-spell.webp',focus:[52,16],stance:{light:1.55},
  data:{name:'Tepegöz',cost:4,realm:'headwaters',kinds:['beast'],role:'juggernaut',range:1,vellum:'',look:['#6b5a3c','#ff9a44'],hpMul:1.19,atkMul:1.1,
    myth:'The one-eyed giant of the Book of Dede Korkut, son of a shepherd and a fairy. No arrow could bite him, and he took two men and five hundred sheep a day, until Basat put out his eye.',
    ab:{name:'Two a Day',type:'devour',p:320,exec:.22,txt:'Grabs for {p}; a rival under 22% health is eaten.'}},
  lore:['Catering','Two men and five hundred sheep, daily, no substitutions. The Faculty asked whether he had considered lentils. He considered the Faculty. Future correspondence will be sent by a fast boy with a hot skewer.'],
  spell:[ember,null,null,.48],signature,
  sounds:{strike0:[.05,.4109],strike1:[.5509,.4118],hit0:[1.0527,.2971],hit1:[1.4398,.2999],cast:[1.8297,2.1],death:[4.0197,1.8859],lands:.48},
};
