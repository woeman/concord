// The double-headed eagle of the upper Tigris. It is carved on the Yedi Kardes tower in Diyarbakir, built by the Artuqids in 1208.
// It is an emblem, not a story: how it fights is Concord's invention. Two heads, so everything it does is done twice.
import {Vector3} from 'three';
import {bump,swell} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,falling,quill,clamp,ease} from './kit.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),Q=new Vector3(),amber=0xffb45c,silver=0xaebbc8,dark=0x3a2c26,steel=0x6c7988;
const wings=(o,up,back)=>{for(const [s,n] of [[1,'wing_L_01'],[-1,'wing_R_01']]){o.turn(n,'z',s*up);o.turn(n,'y',s*back)}};
const heads=(o,axis,one,two)=>{o.turn('neck_02',axis,one*.4);o.turn('head',axis,one*.6);o.turn('neck2_02',axis,two*.4);o.turn('neck2_03',axis,two*.6)};
// Feathers knocked loose: out in a burst, then rocking down. One in three is silver.
function moult(k,p,t,seed,n,reach,a){
  if(k.lite)n=Math.ceil(n*.6);const out=1-(1-t)**3;
  for(let i=0;i<n;i++){const j=seed+i*7.7,b=k.rand(j)*TAU,far=reach*(.35+.65*k.rand(j+1))*out,rock=sin(t*7+j);
    Q.set(p.x+cos(b)*far+rock*.07,Math.max(.1,p.y+(.18+.5*k.rand(j+2))*reach*out-(.55+.5*k.rand(j+3))*t*t),p.z+sin(b)*far);
    quill(k,Q,b+rock*.7,.20+.10*k.rand(j+4),.07,i%3?dark:silver,a*(1-t)**.6)}
}
const signature={
  col:amber,
  strike:{ // three talons, then a glint along each: silver on basalt
    recover:.5,life:.55,
    pose(p,o,a){const s=a.n%2?1:-1,back=swell(p,0,.6,.74,1),go=swell(p,.76,1,1.12,1.9);o.z=-.05*back+.10*go;o.rx=-.10*back+.12*go;wings(o,.28*back-.16*go,.12*back-.2*go);heads(o,'x',(s>0?.22:.06)*(go-back),(s>0?.06:.22)*(go-back))},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,s=e.blow%2?1:-1,q=ease(t*6),f=(1-t)**1.3;
      for(let i=-1;i<2;i++){const path=(at,v)=>{const u=v*q;return on(k,at,p,(s*(.34-.62*u)+i*.17+.09*sin(u*PI)*s)*size,(.40-.80*u-.05*i*i)*size)};
        k.curve(path,.085*size,0x241c1a,.85*f,9,0,0,k.smoke);k.curve(path,.050*size,i?amber:silver,1.25*f,9);
        path(C,.98);k.gleam(C,.10*size,silver,f*q)}
      k.gleam(p,.38*size,amber,f*.6);k.sparks(p,t*.5,seed,silver,.6,8);
    }
  },
  cast:{ // Both Ways: the heads part, and each throws its own fan of silver
    recover:.9,after:.55,life:.6,lands:{cast:.62},
    pose(p,o){const up=swell(p,0,.6,.80,1.02),down=swell(p,.86,1.04,1.25,1.9);wings(o,.42*up-.30*down,.18*up-.34*down);o.y=.06*up-.02*down;o.rx=-.10*up+.10*down;heads(o,'y',.30*down,-.30*down);heads(o,'x',-.12*up+.10*down,-.12*up+.10*down)},
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,fly=clamp((s-e.contact*.66)/(e.contact*.36)),gone=1-ease((s-e.contact)/.34),w=.5*size;
      const calls=ease(clamp((s-e.contact*.5)/.12))*(1-ease((s-e.contact-.05)/.3));
      for(let h=-1;h<2;h+=2){joint(e,h<0?'head':'neck2_03',H,.9);k.gleam(H,.20*size,amber,calls*.9);
        for(let r=0;r<2;r++)k.curve((at,v)=>{const b=v*TAU,q=(.16+.34*clamp(s*2.6-r*.35))*size;return on(k,at,H,cos(b)*q,sin(b)*q)},.020*size,r?silver:amber,calls*.55*(1-r*.3),16)}
      if(fly<=0||gone<=0)return;
      const span=Math.hypot(to.x-e.p.x,to.z-e.p.z)||1,sx=-(to.z-e.p.z)/span,sz=(to.x-e.p.x)/span,n=k.lite?4:7;
      for(let h=-1;h<2;h+=2)for(let i=0;i<n;i++){ // one fan to the one it faces, one a little wide of it
        const j=seed+i*3.7+h*11,f=clamp(fly*1.12-.10*k.rand(j)),wide=(h<0?.10:.95)*f,sp=(i-(n-1)/2)*.075;
        C.set(e.p.x+h*sx*w,e.p.y+.25*size,e.p.z+h*sz*w);C.lerp(H.set(to.x+h*sx*wide,to.y+sp*size,to.z+h*sz*wide),f);C.y+=.22*sin(f*PI)*size;
        const ang=Math.atan2(k.up.dot(Q.subVectors(H,e.p)),k.right.dot(Q));quill(k,C,ang+sp*1.5,.34*size,.085*size,i%2?silver:steel,gone,'feather',i*.9);
        k.gleam(C,.10*size,h<0?silver:amber,gone*.55);
      }
    },
    mark(k,e,t){ // the fan stands in what it hit, then drops
      const p=near(k,e.p),{size,seed}=e,f=1-ease((t-.45)/.55),q=ease(t*9);
      for(let i=0;i<5;i++){const a=PI*.5+(i-2)*.34,r=(.52-.26*q)*size;on(k,C,p,cos(a)*r,sin(a)*r-.10*size-.5*size*ease((t-.4)/.6));quill(k,C,a+(t>.4?(t-.4)*5*(i%2?1:-1):0),.36*size,.095*size,i%2?steel:silver,f,'feather',(i-2)*.35)}
      k.gleam(p,.55*size,amber,(1-t)**2*.9);k.sparks(p,t*.6,seed,silver,.8,12);k.floor(e.p,.7*size*q,amber,f*.4,7,t);
    }
  },
  hit:{T:.44,give:.85,life:.75,
    pose(t,o,h){const s=bump(t)*h.power;o.rx=-.06*s;heads(o,'z',.26*s*h.side,.16*s*h.side);o.turn(h.side>0?'wing_L_01':'wing_R_01','z',.45*s*h.side)},
    draw(k,e,t){moult(k,e.p,t,e.seed,6,.55,.95)}
  },
  death:{ // one head goes quiet first. The other looks at it.
    T:1.55,gate:.95,sink:1.05,lands:1.15,
    pose(q,o,F,t){const s=swell(t,0,.1,.2,.4);wings(o,.35*s,.1*s);heads(o,'y',.35*swell(t,.25,.42,.6,.8),0)},
    draw(k,e,t){const s=falling(e,t,1.55),{p,size,seed}=e,f=1-ease((s-1.2)/.3);
      moult(k,p,clamp(s/1.5),seed,k.lite?8:14,.95*size,f);const r=ease((s-.45)/.5);k.floor(p,1.0*size*r,silver,swell(s,.45,.7,1,1.45)*.55,4,s*.4);
      for(let h=-1;h<2;h+=2){const u=clamp((s-(h<0?.35:.72))/.75);if(u<=0||u>=1)continue;on(k,C,p,h*(.14+.34*u)*size,(.40+.85*u)*size);k.gleam(C,.17*size,h<0?amber:silver,sin(u*PI)*1.1)}}
  }
};
export default {
  id:'twineagle',model:'models/twineagle.glb',sound:'sounds/twineagle.mp3',card:'art/twineagle-1.jpg',icon:'art/twineagle-spell.webp',focus:[46,16],stance:{size:.86,light:2.1},
  data:{name:'Double-headed Eagle',cost:2,realm:'headwaters',kinds:['winged'],role:'hunter',range:1,vellum:'',look:['#4a3a34','#e6edf5'],hpMul:1.25,atkMul:1.1,
    myth:'Carved on the black walls of Diyarbakır in 1208, high on the Tigris, by the Artuqid builders of the Yedi Kardeş tower. The old stone gives it no story. How it fights here is our own.',
    ab:{name:'Both Ways',type:'multi',n:2,p:180,txt:'Each head picks a rival: the two nearest take {p} each.'}},
  lore:['Governance review','One bird, two heads, no chair. It watches both ends of the river, and neither head can be told that it is the other’s idea. The Faculty has the same structure and has never once left the wall.'],
  spell:[amber,null,null,.58],signature,
  sounds:{strike0:[.05,.4228],strike1:[.5628,.4586],hit0:[1.1114,.2392],hit1:[1.4406,.2676],cast:[1.7982,1.479],death:[3.3672,1.8272],lands:.58},
};
