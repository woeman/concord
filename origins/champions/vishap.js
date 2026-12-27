// Vishap, the water dragon of the highland springs. Armenian folklore; the carved vishapakar, dragon stones, stand by springs in the
// highlands. The flood along a row is Concord's invention.
import {Vector3} from 'three';
import {bump,swell} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,joint,bend,falling,drift,clamp,ease} from './kit.js';
const {sin,cos,PI,abs}=Math,C=new Vector3(),H=new Vector3(),spring=0x66e6ec,deep=0x0f4a5c,mid=0x2b93a8,foam=0xe9ffff;
const NECK=['neck_01','neck_02','neck_03','neck_04'],BODY=['spine_01','spine_02','spine_03','spine_04'],WHISK=['whisk_L_01','whisk_L_02','whisk_R_01','whisk_R_02'],TAIL=['tail_12','tail_14','tail_16','tail_18'];
const drops=(k,p,s,seed,n,power,a)=>{for(let i=0;i<(k.lite?Math.ceil(n*.6):n);i++){const j=seed+i*5.3,b=k.rand(j)*TAU,v=(.4+1.1*k.rand(j+1))*power,r=(1.2+1.6*k.rand(j+2))*power,y=p.y+r*s-4.9*s*s;if(y<.08)continue;
  C.set(p.x+cos(b)*v*s,y,p.z+sin(b)*v*s);const z=s+.035;H.set(p.x+cos(b)*v*z,p.y+r*z-4.9*z*z,p.z+sin(b)*v*z);k.dash(C,H,.05,i%3?spring:foam,1.3*a)}};

const signature={
  col:spring,
  strike:{ // the jaws, and a cold wave behind them
    recover:.55,life:.6,
    pose(p,o,a){const s=a.n%2?1:-1,back=swell(p,0,.6,.74,1),go=swell(p,.76,1,1.12,1.95);bend(o,NECK,'x',-.05*back+.06*go);bend(o,NECK,'y',.05*s*(back-go));bend(o,WHISK,'x',.14*back-.18*go);bend(o,TAIL,'y',.08*s*(back-go));o.z=.08*go},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,q=ease(t*7),f=(1-t)**1.3;
      for(let j=-1;j<2;j+=2)for(let i=0;i<5;i++){const x=(i-2)*.13,l=(i===1||i===3?.24:.15);k.curve((at,v)=>on(k,at,p,(x*(1-.12*v)+.02*j)*size,j*(.42-.30*q-l*v+.05*abs(i-2))*size),.060*size,foam,1.2*f,5)}
      const w=ease((t-.05)*3);k.curve((at,v)=>{const u=2*v-1;return on(k,at,p,u*.62*size*w,(-.24+.42*w*(1-u*u)*(1-.7*t))*size)},.20*size,spring,f*.85,12,5,t);
      drops(k,p,t*.6,seed,9,1,f);k.gleam(p,.40*size,spring,f*.55);k.floor(e.p,(.3+.5*w)*size,spring,f*.7,7,t);
    }
  },
  cast:{ // Flood at the Source: the spring under the board opens, and runs the whole length of the row
    recover:1.05,after:.95,life:.7,lands:{cast:.70},
    pose(p,o){const drink=swell(p,0,.55,.78,1.02),pour=swell(p,.86,1.05,1.4,2);bend(o,NECK,'x',-.07*drink+.05*pour);bend(o,BODY,'x',-.04*drink+.03*pour);bend(o,WHISK,'x',.16*drink-.22*pour);bend(o,TAIL,'z',.05*pour);o.y=.03*drink},
    draw(k,e,t){
      const s=t*e.life,{to,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-.55)/.4);
      joint(e,'head',H,.9);
      k.floor(e.p,.95*size*ease(pre*1.3),spring,.55*(1-ease(after/.5)),7,s*.8);k.gleam(H,.30*size*pre,spring,pre*(1-ease(after/.25))*1.1);
      if(after<0){for(let i=0;i<(k.lite?6:12);i++){const j=seed+i*4.1,u=(k.rand(j)+s*1.9)%1,b=k.rand(j+1)*TAU+u*2.4,r=(1-u)*.85*size;C.set(e.p.x+cos(b)*r,.1+(H.y-.1)*u*u,e.p.z+sin(b)*r).lerp(H,u*u*u);k.gleam(C,.085*size,i%3?spring:foam,sin(u*PI)*pre)}} // water climbs to her out of the floor
      const start=clamp((s-e.contact*.72)/(e.contact*.28));
      if(start>0&&after<0)k.curve((at,v)=>{const u=v*start;at.lerpVectors(H,to,u);at.y+=.18*sin(u*PI)*size;return at},.17*size,spring,start,14,5,s*2); // she lets it go
      if(after<0||gone<=0)return;
      const run=ease(after/.42)*3.7,high=(1-.55*ease((after-.15)/.6))*ease(after/.10);          // two fronts, left and right along the row
      for(let side=-1;side<2;side+=2){
        const X=to.x+side*run,back=Math.min(run,1.5);
        for(let l=0;l<3;l++){const z=to.z+(l-1)*.24,h=(.95-.18*l)*high*size;
          k.curve((at,v)=>{const u=v,curl=u>.72?(u-.72)*1.3:0;return at.set(X-side*(back*(1-u)-.06*l+curl*.0),.08+h*(u<.80?ease(u/.80)**2:1-.9*(u-.80))+.05*sin(u*13-s*16+l),z+.05*sin(u*9+l+s*7))},(.30-.05*l)*size,l?(l>1?foam:spring):mid,gone*(l?.72:.95),14,5,s*1.6+l,l?k.glow:k.smoke)}
        for(let i=0;i<(k.lite?3:6);i++){const j=seed+i*3.3+side,u=(k.rand(j)+s*2.3)%1;C.set(X+side*(.1+.2*u),.3+high*(.5+.5*k.rand(j+1))-.5*u*u,to.z+(k.rand(j+2)-.5)*.8);k.gleam(C,.075,foam,(1-u)*gone)}
      }
      for(let i=-3;i<=3;i++){const x=i*1.05;if(abs(x-to.x)>run)continue;C.set(x,.1,to.z);k.floor(C,.72,deep,.55*gone,8,i+s*.2,k.smoke);k.floor(C,.66,spring,.42*gone,7,s+i)}
      k.lamp(C.copy(to).setY(.5),spring,gone*1.1);
    },
    mark(k,e,t){const {p,size,seed}=e,f=(1-t)**1.2,up=ease(t*5)*(1-ease((t-.4)/.6));
      for(let i=0;i<2;i++)k.curve((at,v)=>{const b=v*TAU+seed+i,r=(.50-.10*i)*size;return at.set(p.x+cos(b)*r,.12+(.55+.12*sin(b*3+t*9))*up*size,p.z+sin(b)*r)},(.30-.1*i)*size,i?foam:spring,f*.9,16,5,t*2+i);
      drops(k,p,t*.7,seed,k.lite?8:16,1.25,f)}
  },
  hit:{T:.46,give:.75,life:.6,
    pose(t,o,h){const s=bump(t)*h.power;bend(o,NECK,'z',.06*s*h.side);bend(o,NECK,'x',-.04*s);bend(o,WHISK,'z',.2*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.5)/.5);drops(k,e.p,t*.6,e.seed,9,.95,f);k.floor(e.p,(.25+.5*ease(t*1.4))*(e.size||1),spring,(1-t)*.6,7,t)}
  },
  death:{ // she goes back into the water she came from
    T:1.6,gate:1.0,sink:1.05,drop:1.6,lands:1.2,
    pose(q,o,F,t){const s=swell(t,0,.1,.2,.45);bend(o,NECK,'x',-.05*s);bend(o,WHISK,'x',.25*ease(t/.6))},
    draw(k,e,t){const s=falling(e,t,1.6),{p,size,seed}=e,run=ease((s-.35)/.75),a=ease((s-.3)/.2)*(1-ease((s-1.22)/.34));if(a<=0)return;
      k.floor(p,(.35+.95*run)*size,deep,a*.9,8,seed,k.smoke);for(let i=0;i<3;i++)k.floor(p,(.2+(1.05-.25*i)*((run+i*.33)%1))*size,i?spring:foam,a*.6*(1-((run+i*.33)%1)),7,s+i);
      for(let i=0;i<2;i++)k.curve((at,v)=>{const b=v*TAU+seed+i,r=(.3+.75*run-i*.16)*size;return at.set(p.x+cos(b)*r,.1+(.30*(1-run)+.05*sin(b*5+s*8))*size,p.z+sin(b)*r)},(.24*(1-.6*run)+.04)*size,i?foam:spring,a*.8,16,5,s+i*.5);
      const d=s-.62;if(d>0)drops(k,C.copy(p).setY(.15).clone(),d,seed,k.lite?8:14,1.15,a);drift(k,p,s*.6,seed,.7*size,.9*size,8,foam,a*.6,.4)}
  }
};
export default {
  id:'vishap',model:'models/vishap.glb',sound:'sounds/vishap.mp3',card:'art/vishap-1.jpg',icon:'art/vishap-spell.webp',focus:[34,30],stance:{size:1.35,z:-.46,light:1.15},
  data:{name:'Vishap',cost:3,realm:'headwaters',kinds:['serpent'],role:'sorcerer',range:2,vellum:'',look:['#2b93a8','#e9ffff'],dragonkin:true,
    myth:'The dragon that lives in the mountain springs of Armenian folklore and holds the water back. Tall stones carved for her kind still stand beside high springs.',
    ab:{name:'Flood at the Source',type:'row',p:135,stun:.6,txt:'Lets go of the spring down its target’s row: {p} damage and a short stun to each.'}},
  lore:['Water rights','The applicant has lived in the spring since before the valley, and holds the only key. The village downstream has asked her to share. She has offered them all of it at once. The Faculty has moved its field camp uphill.'],
  spell:[spring,null,null,.60],signature,
  sounds:{strike0:[.05,.5285],strike1:[.6685,.524],hit0:[1.2826,.2798],hit1:[1.6524,.2979],cast:[2.0403,2.0987],death:[4.229,2.1],lands:.60},
};
