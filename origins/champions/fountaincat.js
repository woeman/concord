// The Fountain Leopard: spotted big cats carved at Qasr al-Abd, Iraq al-Amir, between about 200 and 175 BC, to pour water from their mouths.
// The palace belonged to the Tobiads, a Jewish family, long after Moab. No story of the cats is known, so none is told here: that one of
// them comes out of its own water is Concord's invention. Waiting to be judged (Dec 2026).
import {Vector3} from 'three';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,shed,drift,clamp,ease} from './kit.js';
const {sin,cos,PI,abs}=Math,C=new Vector3(),H=new Vector3(),M=new Vector3(),water=0x7fc4cf,pale=0xe4fbff,deep=0x23606c,rose=0xd9a08c,gold=0xffc46a;
const SPINE=['spine_01','spine_02','chest'],TAIL=['tail_2','tail_3','tail_4','tail_5'];
const drops=(k,p,s,seed,n,power,a)=>{for(let i=0;i<(k.lite?Math.ceil(n*.6):n);i++){const j=seed+i*5.3,b=k.rand(j)*TAU,v=(.4+1.1*k.rand(j+1))*power,r=(1.2+1.7*k.rand(j+2))*power,y=p.y+r*s-4.9*s*s;if(y<.07)continue;
  C.set(p.x+cos(b)*v*s,y,p.z+sin(b)*v*s);const z=s+.035;H.set(p.x+cos(b)*v*z,p.y+r*z-4.9*z*z,p.z+sin(b)*v*z);k.dash(C,H,.045,i%3?water:pale,1.2*a)}};
// Rings going out over still water, n of them, u from 0 to 1
function rings(k,p,r,u,n,a){for(let i=0;i<n;i++){const q=clamp(u*1.35-i*.16);if(q<=0||q>=1)continue;k.curve((at,v)=>{const b=v*TAU,w=r*ease(q)*(1+.02*sin(b*5+i*2));return at.set(p.x+cos(b)*w,.075,p.z+sin(b)*w)},.040*(1-q)+.015,i%2?water:pale,a*(1-q),k.lite?22:38)}}
// Four claws drawn down through p, each a line of thrown water with a bright edge
function claws(k,p,size,turn,t,col){const q=ease(t*7),f=(1-t)**1.4;for(let i=0;i<4;i++){const o=(i-1.5)*.17,L=(.50-.07*abs(i-1.5))*size;
  const at=(v,out)=>{const y=(1-2*v*q)*L,x=o*size+.13*size*(1-(y/L)**2);return on(k,out,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))};
  k.curve((A,v)=>at(v,A),.13*size*(1-.4*t),deep,.85*f,11,0,0,k.smoke);k.curve((A,v)=>at(v,A),.05*size,col||pale,1.35*f,11)}}

const signature={
  col:water,
  strike:{ // a paw, the other, his teeth, and both forepaws from above: the clip does the moving
    recover:.55,life:.55,lands:{attack:.43,attack2:.43,attack3:.46,attack4:.675},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,n=(e.blow||0)%4,f=(1-t)**1.4,col=e.crit?gold:0;
      if(n===2)for(const m of [-1,1])for(let i=0;i<3;i++){const s=1-ease(t*9),x=(i-1)*.20*size,y=m*(.10+.34*s-.05*abs(i-1))*size;k.curve((at,v)=>on(k,at,p,x*(1-.2*v),y+m*(.20-.30*v)*size),(.10-.03*(i===1))*size,i===1?col||water:col||pale,1.2*f,7)}
      else if(n===3)for(const m of [-1,1]){on(k,M,p,m*.24*size,0);claws(k,M,1.0*size,m*.16,t,col)}
      else claws(k,p,1.15*size,n?-.62:.62,t,col);
      drops(k,e.p,t*.55,seed,n===3?14:9,1.0,1-ease((t-.6)/.4));k.gleam(p,.34*size,col||water,f*.65);if(n===3){C.copy(e.p).setY(.06);rings(k,C,.9*size,t,3,.8)}
    }
  },
  cast:{ // From Still Water: a pool opens under him and goes quiet, another opens under his prey, and he comes up out of that one
    recover:1.0,after:1.4,life:.75,lands:{cast:1.07},
    pose(){},
    draw(k,e,t){
      // Presentational only: hold the spring at the launch anchor, rather than letting it follow the mesh.
      const source=e.from||e.p,s=t*e.life,pre=clamp(s/e.contact),after=s-e.contact;
      const target=after>=0?(e.waterLanding??=e.to.clone()):e.to; // freeze the wet footprint on arrival, too
      const R=.88*Math.min(1.28,e.size),wet=0x244852,lapis=0x456f78,foam=0xbac8be,bronze=0xa98c65;
      const drying=(1-ease((after+.02)/.48)),opening=ease(pre/.4);
      k.floor(source,R*opening,wet,.62*drying,8,e.seed,k.smoke);
      k.floor(source,R*(.45+.48*opening),lapis,.43*drying,7,e.seed,k.smoke);
      if(after<0){
        // Water emerges from the mouth, not an arbitrary screen-space glow.
        const mouth=e.actor?.mouthB||e.actor?.headB||e.actor?.body?.getObjectByName('jaw');
        const jaw=mouth?mouth.getWorldPosition(C):C.copy(e.p).addScaledVector(k.up,.12);
        const q=clamp((pre-.08)/.62),fade=sin(PI*q);
        if(fade>.01){
          for(let i=0;i<(k.lite?3:5);i++){
            const j=e.seed+7*i,u=(q*1.5+i*.23)%1;
            H.copy(jaw);H.y=Math.max(.085,jaw.y-.52*u*u);H.x+=.075*(k.rand(j)-.5)*u;H.z+=.075*(k.rand(j+1)-.5)*u;
            const m=.019+.013*k.rand(j+2);k.smoke.tile(H,k.right,k.up,m,m*1.7,i%3?lapis:foam,fade*(1-u)*.80,8,j);
          }
        }
        // One tapered water mantle, swept along the actual source-to-target trajectory.
        const go=ease(clamp((pre-.55)/.45)),tail=Math.max(0,go-.55);
        if(go>.025&&target.distanceToSquared(source)>.01){
          const path=(at,v)=>{const u=tail+(go-tail)*v;at.lerpVectors(source,target,u);at.y=.12+.52*R*sin(PI*u);return at};
          const f=sin(PI*clamp((pre-.51)/.55));
          k.curve(path,.17*R,lapis,.84*f,22,5,e.seed,k.smoke);
          k.curve((at,v)=>{path(at,v);at.y+=.058*R;return at},.039*R,foam,.57*f,20,0,e.seed,k.smoke);
          for(let i=0;i<(k.lite?5:9);i++){
            let j=e.seed+9*i,u=tail+(go-tail)*k.rand(j);H.lerpVectors(source,target,u);
            H.y=Math.max(.08,.12+.52*R*sin(PI*u)-.18*k.rand(j+1));H.x+=(k.rand(j+2)-.5)*.20*R;H.z+=(k.rand(j+3)-.5)*.20*R;
            const m=.021+.017*k.rand(j+4);k.smoke.tile(H,k.right,k.up,m,m*1.08,i%4?foam:bronze,.70*f,8,j);
          }
        }
        return;
      }
      // Arrival is an irregular wet sheen; the one actual contact splash lives in mark.
      const erode=1-ease(after/1.35);
      k.floor(target,R*(.65+.35*ease(after/.40)),wet,.58*erode,8,e.seed+2,k.smoke);
      if(after>.13)k.floor(target,R*(.78+.40*ease(after/.8)),lapis,.24*erode,7,e.seed+3,k.smoke);
    },
    mark(k,e,t){
      // One weighted splash on the confirmed hit point. No second crown, lamp or glowing claws.
      const origin=e.from||e.p,s=t*e.life,R=.85*Math.min(1.28,e.size),wet=0x244852,lapis=0x476d77,foam=0xc6cfc4,bronze=0xa98c65;
      const decay=1-ease((t-.12)/.88),rise=sin(PI*clamp(s/.42));
      k.floor(origin,R*(.42+.70*ease(t)),wet,.48*decay,8,e.seed,k.smoke);
      if(rise>.012)for(let i=0;i<3;i++){
        const theta=i*TAU/3+.38*k.rand(e.seed+i),height=(.48+.25*k.rand(e.seed+i+4))*R;
        const path=(at,v)=>{const b=theta+(v-.5)*.85,r=R*(.16+.75*ease(t)+.20*sin(v*PI));return at.set(origin.x+cos(b)*r,.09+rise*height*sin(PI*v),origin.z+sin(b)*r)};
        k.curve(path,.14*R,lapis,.91*rise*decay,14,5,e.seed+i,k.smoke);
        k.curve((at,v)=>{path(at,v);at.y+=.064*R;return at},.035*R,foam,.89*rise*decay,12,0,e.seed+i,k.smoke);
      }
      for(let i=0;i<(k.lite?8:14);i++){
        const j=e.seed+i*13.7,z=s-.045*k.rand(j+1);if(z<0)continue;
        const b=TAU*k.rand(j),vx=(.65+1.5*k.rand(j+2))*R,vy=(1.15+2.12*k.rand(j+3))*R,drag=(1-Math.exp(-1.7*z))/1.7;
        const y=.12+vy*z-4.9*z*z;if(y<.086)continue;
        C.set(origin.x+cos(b)*vx*drag,y,origin.z+sin(b)*vx*drag);
        const m=(.023+.026*k.rand(j+4))*R;
        k.smoke.tile(C,k.right,k.up,m,m*(1.0+.75*rise),i%6===0?bronze:i%3===0?lapis:foam,decay*.86,8,j);
      }
    }
  },
  hit:{T:.42,give:.4,life:.55, // chips of pink stone and a splash
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'y',.035*s*h.side);bend(o,TAIL,'y',.08*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,rose,.045,5,1.3,4.6,{a:f});drops(k,e.p,t*.55,e.seed+4,7,.95,f)}
  },
  death:{ // the water stops, he lies down, and what was left in him runs out over the floor
    T:2.0,gate:1.4,sink:1.6,drop:1.9,lands:1.40,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.0),{p,size,seed}=e;if(s<.55)drops(k,p,s,seed,8,1.1,1-ease(s/.55));const d=s-1.40;if(d<0)return;const g=1-ease((d-.32)/.26),q=ease(d/.4);C.copy(p).setY(.05);k.floor(C,1.05*size*q,0x1d87a3,.45*g,6,seed);rings(k,C,1.3*size,d/.55,3,.9*g);shed(k,p,d,seed+7,rose,.05,k.lite?4:7,1.2,4.8,{a:g})}
  }
};
export default {
  id:'fountaincat',model:'models/fountaincat.glb',sound:'sounds/fountaincat.mp3',card:'art/fountaincat-1.jpg',icon:'art/fountaincat-spell.webp',focus:[50,24],stance:{size:[1.0,1.16,1.32],light:1.0},
  forms:[['The Dry Fountain',50,24],['The Fountain Leopard',50,24],['The Palace Cat',50,24]],
  data:{name:'Fountain Leopard',cost:2,realm:'moab',kinds:['trickster'],role:'assassin',range:1,mana:80,hpMul:.86,atkMul:.86,vellum:'',look:['#c98a76','#7fc4cf'],
    myth:'Spotted big cats were carved at Qasr al-Abd, in Jordan, about 200 to 175 BC, to pour water from their mouths. The palace was built by the Tobiads, a Jewish family, long after the kingdom of Moab. What the cats meant to them is not recorded.',
    ab:{name:'From Still Water',type:'leap',p:170,stun:.4,txt:'Springs out of still water at the furthest rival: {p} damage and a short stun.'}},
  lore:['Plumbing','The palace has reported a fault. The left-hand fountain is running well, but in the wrong room. The engineer followed the wet pawprints as far as the kitchens. He advises that nobody turn it off.'],
  spell:[water,null,null,.62],signature,
  sounds:{strike0:[.05,.5083],strike1:[.6483,.519],hit0:[1.2573,.3009],hit1:[1.6482,.2745],cast:[2.0127,2.0967],death:[4.1994,2.1],lands:1.07}, // his own, from forge/voices/fountaincat.py
};
