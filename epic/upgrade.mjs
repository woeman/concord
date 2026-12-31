// Private presentation-only signature replacements. The approved native
// signature engine still owns contact, scheduling, marks, pose restoration,
// simulation and combat results. Only drawing and additive poses differ.
import * as T from 'three';
import {signatures} from '../../Agora/bestiary/js/signatures.js';
import {bring,toss,lay} from '../origins/solids.js';
import {near,shed} from '../origins/champions/kit.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),p=V(),q=V(),d=V(),axis=V(),sideAxis=V(),up=V(0,1,0);
const TAU=Math.PI*2,clamp=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=clamp(x);return x*x*(3-2*x)};
const pulse=(t,a,b,c)=>sm((t-a)/(b-a))*(1-sm((t-b)/(c-b)));
const lim=x=>Math.max(-3.45,Math.min(3.45,x));
const ash=0x514841,stone=0x5d5146,fresh=0xa18b6d,copper=0xaa5e32,heat=0xe5a264,coal=0x71352b,ochre=0xb98b59,bronze=0xc38c4b;
const PAIR=[['leg_FL_1','leg_FL_2'],['leg_FR_1','leg_FR_2'],['leg_HL_1','leg_HL_2'],['leg_HR_1','leg_HR_2']];
const eggKind='concord-epic-myrrh-egg',basaltKind='concord-epic-basalt';
function egg(){
 const profile=[[-.73,0],[-.68,.10],[-.56,.26],[-.35,.40],[-.12,.45],[.16,.42],[.39,.31],[.60,.19],[.71,.075],[.74,0]].map(([y,x])=>new T.Vector2(x,y));
 const g=new T.LatheGeometry(profile,28),a=g.attributes.position,cols=[];
 for(let i=0;i<a.count;i++){
  const x=a.getX(i),y=a.getY(i),z=a.getZ(i),phi=Math.atan2(z,x),r=1+.023*Math.sin(phi*9+y*11)+.014*Math.sin(phi*17-y*21);
  a.setXYZ(i,x*r,y,z*r);
  const seams=Math.max(0,Math.sin(phi*8+.4*Math.sin(y*7))),warm=.88+.15*Math.sin(y*10+phi*3);
  const line=Math.pow(seams,18)*.16;
  const mote=.80+.14*Math.sin(phi*17+y*31)+.08*Math.cos(phi*23-y*37);
  cols.push((.92+line)*warm*mote,(.81+line*.7)*warm*mote,(.63+line*.4)*warm*mote);
 }
 g.setAttribute('color',new T.Float32BufferAttribute(cols,3));g.computeVertexNormals();
 const c=document.createElement('canvas');c.width=c.height=128;const ctx=c.getContext('2d');ctx.fillStyle='#a6a6a6';ctx.fillRect(0,0,128,128);let seed=1927;
 for(let i=0;i<2400;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;const x=seed%128;seed=(Math.imul(seed,1664525)+1013904223)>>>0;const y=seed%128,v=85+seed%100;ctx.fillStyle='rgba('+v+','+v+','+v+',.38)';ctx.fillRect(x,y,1+i%2,1);}
 for(let i=0;i<9;i++){ctx.strokeStyle='rgba(45,45,45,.65)';ctx.lineWidth=.7;ctx.beginPath();let y=i*14+4;ctx.moveTo(0,y);for(let x=8;x<=128;x+=8){y+=Math.sin(i*4+x*.13)*3;ctx.lineTo(x,y)}ctx.stroke();}
 const bump=new T.CanvasTexture(c);bump.wrapS=bump.wrapT=T.RepeatWrapping;
 return [g,new T.MeshStandardMaterial({color:0xc59d67,roughness:.97,metalness:0,vertexColors:true,bumpMap:bump,bumpScale:.19})];
}
function basaltRock(){
 // Original stratified boulder: several scales of sculpted irregular
 // silhouette, earth/iron speckling and dark worn mineral seams.
 const g=new T.IcosahedronGeometry(1,3),a=g.attributes.position,cols=[];
 for(let i=0;i<a.count;i++){
  const x=a.getX(i),y=a.getY(i),z=a.getZ(i),r=1+.14*Math.sin(x*4.2+z*3.7)+.11*Math.cos(y*6.2-x*2.8)+.055*Math.sin(x*17+y*14+z*19);
  const seam=Math.pow(.5+.5*Math.sin(y*12+x*2.3+.8*Math.sin(z*7)),13);
  const n=.75+.15*Math.sin(x*24+y*17-z*13)+.09*Math.cos(z*31+x*11);
  a.setXYZ(i,x*r*(1-.04*y),y*r*.76,z*r*.91);
  cols.push(n*(.91-.24*seam),n*(.84-.19*seam),n*(.76-.16*seam));
 }
 g.setAttribute('color',new T.Float32BufferAttribute(cols,3));g.computeVertexNormals();
 const c=document.createElement('canvas');c.width=c.height=128;const ctx=c.getContext('2d'),data=ctx.createImageData(128,128);let seed=1321;
 for(let i=0;i<128*128;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;const x=i%128,y=(i/128)|0,grain=80+Math.floor((seed/4294967296)*75)+20*Math.sin(x*.13+y*.22);data.data[i*4]=data.data[i*4+1]=data.data[i*4+2]=grain;data.data[i*4+3]=255;}ctx.putImageData(data,0,0);
 const bump=new T.CanvasTexture(c);bump.wrapS=bump.wrapT=T.RepeatWrapping;
 return [g,new T.MeshStandardMaterial({color:0xffffff,roughness:.96,metalness:.015,vertexColors:true,bumpMap:bump,bumpScale:.17})];
}
function basaltPose(t,o,cast){
 // The real full-mana fixture starts a normal strike at 0.45 s, before
 // the cast's .80 s impact. Never hold or delay that native animation:
 // fit its sculptural throwing posture into the existing early release.
 const rise=cast?Math.max(pulse(t,.025,.19,.45),.55*pulse(t,.30,.56,.92)):pulse(t,.10,.48,1.04),
 weight=cast?Math.max(.86*pulse(t,.19,.43,.72),pulse(t,.68,1,1.51)):pulse(t,.56,1,1.51),
 settle=cast?Math.max(.65*pulse(t,.38,.55,.86),pulse(t,.89,1.11,1.78)):pulse(t,.89,1.11,1.78);
 o.y+=.08*rise-.085*weight;o.rx-=.155*rise;o.rx+=.235*weight;o.z+=.115*weight;
 o.turn('spine_01','x',-.14*rise+.135*weight);o.turn('spine_02','x',-.115*rise+.17*weight);o.turn('head','x',.10*rise-.13*weight);
 for(const [a,b] of PAIR){const front=a.includes('_F');o.turn(a,'x',(front?-.17:.095)*rise+(front?.19:-.065)*weight);o.turn(b,'x',(front?.165:-.09)*rise-(front?.15:-.08)*weight);}
 o.rz+=.015*settle;
}
function phoenixPose(t,o,cast){
 const f=o.f,star=f?.star||1,swoop=cast?Math.max(.80*pulse(t,.12,.38,.72),pulse(t,.65,1,1.60)):pulse(t,.27,1,1.60),
 gather=cast?Math.max(pulse(t,.02,.15,.42),.65*pulse(t,.42,.58,.82)):pulse(t,.04,.28,.73),
 flare=cast?Math.max(.68*pulse(t,.28,.46,.70),pulse(t,.78,1.15,1.82)):pulse(t,.78,1.15,1.82);
 // The actual rank-2 model has a fixed nest. Never levitate it or pull
 // a skinned root off the tile. No overwrite of the V7 contact corridor.
 const moving=star!==2&&f?.concordDuel;
 if(moving){const floor=Math.max(0,((f.concordDuel.position?.y??.50)-.22)/(f.size||1));o.y+=.12*gather-Math.min(.18,floor)*swoop;o.z+=.17*swoop;}
 o.rx+=-.115*gather+.18*swoop;o.rz+=(f?.side==='A'?1:-1)*.085*swoop;
 o.turn('chest','x',-.12*gather+.10*swoop);o.turn('neck_1','x',.10*gather-.12*swoop);o.turn('head','x',-.10*swoop);
 for(const [s,k] of [['L',1],['R',-1]]){
  o.turn('wing_'+s+'_1','z',k*(.16*gather-.15*swoop+.10*flare));
  o.turn('wing_'+s+'_2','y',k*(-.10*gather+.11*swoop));
  o.turn('tail_'+s,'y',k*.08*flare);
 }
 o.turn('tail_1','x',-.075*swoop);o.turn('tail_2','x',.11*flare);
}
const spreadImpact=t=>1-Math.exp(-3.3*Math.max(0,t));
function groundCrack(k,at,r,t,seed){
 p.copy(at).setY(.078);
 k.floor(p,r,0x2a241f,.78*(1-sm(t)),8,0,k.smoke);
 if(t<.78)k.cracks(p,t/.78,seed,r,heat,k.lite?4:6);
}
function basaltStruck(k,e,t){
 const s=t*e.life,r=Math.min(1.25,(e.size||1)*.62),f=1-sm(t);
 p.copy(e.p).setY(.06);groundCrack(k,p,r,t,e.seed);
 if(t<.65)k.haze(p,clamp(t/.65),e.seed,r*.85,ash,.62*f,k.lite?3:5);
 shed(k,p,s,e.seed,fresh,.07,k.lite?4:6,1.25,4.8,{a:f});
 if(t<.24)k.lamp(p,heat,.85*(1-t/.24));
}
function summit(k,e,t){
 const s=t*e.life,h=e.contact,at=e.to||e.p,size=Math.min(1.40,e.size||1),pre=clamp(s/h),delta=s-h,seed=e.seed;
 if(delta<0){
  // Gather around its forelegs. One large stone separates and descends
  // toward the real primary target only in the original cast window.
  const g=sm(pre/.55),n=k.lite?5:8;
  p.copy(e.p).setY(.07);k.floor(p,.95*size,0x30251f,.84*g,8,0,k.smoke);
  for(let i=0;i<n;i++){
    const a=seed+i/n*TAU+pre*.9,rad=(.58+.22*k.rand(seed+i+9))*size,u=sm((pre-.07-.03*i)/.52);
    if(u<.012)continue;
    q.set(lim(e.p.x+Math.cos(a)*rad),.04+u*(.58+.95*k.rand(seed+i+14))*size,lim(e.p.z+Math.sin(a)*rad));
    toss('chip',q,(.13+.105*k.rand(seed+i+19))*size*u,seed+i+pre*1.8,a,pre*.4,i%3?stone:fresh);
  }
  if(pre>.18){
   // A single massive hammerstone. Weight is the accelerating fall,
   // not an artificial delay in attack or a second damage event.
   const u=clamp((pre-.18)/.82),travel=sm(u);
   q.lerpVectors(e.p,at,travel);
   q.y=.30+1.23*size*Math.sin(Math.PI*Math.min(1,u*.92+.08))+.10*size*(1-u);
   q.x=lim(q.x);q.z=lim(q.z);
   const r=(.23+.23*sm(u/.28))*size;
   toss(basaltKind,q,r,seed+.72*u,seed*1.7+.38*u,seed*.7,0xc0ab8f);
   // A smaller fractured face reads as layered rock, not a glowing orb.
   p.copy(q).addScaledVector(k.right,-r*.15).addScaledVector(k.up,r*.19);
   toss(basaltKind,p,r*.43,seed*.84+.4*u,seed+.1,seed*.6,0xb5a088);
   const a=.35*(1-u)+.15;
   k.haze(q,pre*.65,seed+29,.72*size,fresh,a,k.lite?2:4);
   p.copy(at).setY(.068);k.floor(p,.92*size,0x322721,.63*sm(u/.5),8,0,k.smoke);
  }
  return;
 }
 // One large visible impact, warm crack at the true primary target.
 const t0=clamp(delta/.75),fade=1-sm((delta-.27)/.66),pop=1-sm(delta/.24);
 p.copy(at).setY(.08);groundCrack(k,p,1.42*size,t0,seed+51);
 if(delta<.13){q.copy(p);q.y=.22*size;toss(basaltKind,q,.43*size*(1-sm(delta/.13)),seed,seed*.6,.3,0xc0ab8f);}
 for(let i=0;i<(k.lite?6:9);i++){
  const a=TAU*(i+.16*k.rand(seed+i+71))/(k.lite?6:9),v=.78+.43*k.rand(seed+i+31),h=(.45+.65*k.rand(seed+i+13))*size;
  const dist=size*(.18+v*(1-Math.exp(-3*delta))),y=.08+h*Math.sin(Math.PI*clamp(delta/.57))*(1-.25*t0);
  q.set(lim(at.x+Math.cos(a)*dist),Math.max(.06,y),lim(at.z+Math.sin(a)*dist));
  toss(basaltKind,q,(.07+.11*k.rand(seed+i+17))*size*fade,seed+i+delta*2.1,a+delta*.9,seed*.35,i%2?0xb6a28a:0xc4b39c);
 }
 // A low expanding rolling dust curtain, physically tied to the impact.
 for(let i=0;i<(k.lite?4:6);i++){const a=seed+i*TAU/(k.lite?4:6),r=(.18+1.15*spreadImpact(delta))*size;
  q.set(lim(at.x+Math.cos(a)*r),.12+.25*size*sm(delta/.55),lim(at.z+Math.sin(a)*r));const m=(.24+.35*sm(delta/.55))*size;
  k.smoke.tile(q,k.right,k.up,m,m*.65,0x9a856e,.74*fade*sm(delta/.12),2,seed+i*2+delta);
 }
 p.copy(at).setY(.18);k.haze(p,clamp(delta/.85),seed+10,1.60*size,ash,.83*fade,k.lite?5:8);
 p.copy(at).setY(.08);k.haze(p,clamp(delta/.62),seed+37,1.15*size,fresh,.85*fade,k.lite?3:6);
 if(pop>0){k.lamp(p,heat,1.6*pop);k.gleam(p,.60*size,heat,.40*pop);}
}
function windBrush(k,at,r,h,dir,side,phase,fade,seed){
 // Elongated, wind-bent tongues: smoke behind copper-lit flame, no disc
 // or circular spell border. The shape blooms to one physical fan.
 const len=r*(.80+.20*side),ang=dir+side*.87;
 const x=Math.cos(ang),z=Math.sin(ang);
 const path=(out,u)=>{
   const v=u*u;
   out.set(lim(at.x+x*len*u+Math.sin(u*Math.PI)*h*.13*side),.07+h*Math.sin(Math.PI*u)*(.55+.45*phase),lim(at.z+z*len*u+.09*Math.sin(u*6+seed)*phase));
   return out;
 };
 k.curve(path,.23*h,ash,.80*fade,13,0,phase,k.smoke);
 k.curve(path,.17*h,copper,.87*fade,13,9,phase,k.smoke);
 k.curve(path,.052*h,heat,.36*fade,12,9,phase,k.glow);
}
function phoenixStruck(k,e,t){
 const size=Math.min(1.4,e.size||1),s=t*e.life,fade=1-sm(t),at=e.p,angle=e.heading||e.seed;
 p.copy(at).setY(.10);
 k.haze(p,clamp(t),e.seed,.75*size,ash,.52*fade,k.lite?2:4);
 windBrush(k,p,.72*size,.45*size,angle,-1,sm(t),fade,e.seed);
 if(t<.20){k.lamp(p,heat,.65*(1-t/.20));k.gleam(near(k,p),.36*size,heat,.33*(1-t/.20));}
}
function myrrhFlight(k,e,t){
 const s=t*e.life,h=e.contact,size=Math.min(1.38,e.size||1),at=e.to||e.p,pre=clamp(s/h),delta=s-h,seed=e.seed;
 // The moving actual source and target keep the material anchored to
 // native presentation. In V7, the body settles after the actual flight.
 d.copy(at).sub(e.p).setY(0);const dir=Math.atan2(d.z,d.x),x=Math.cos(dir),z=Math.sin(dir);
 if(delta<0){
  const u=clamp((pre-.16)/.84),go=sm(u),lift=1.45*size*Math.sin(Math.PI*u);
  q.lerpVectors(e.p,at,go);q.y=.30+.65*size*(1-u)+lift;q.x=lim(q.x);q.z=lim(q.z);
  if(pre>.16){
   const r=.31*size*sm(u/.23);
   if(r>.02){
    toss(eggKind,q,r,0,.23+u*.85,dir,0xe7c28c);
    k.lamp(q,heat,.74*sm(u/.2));k.gleam(q,.48*size,heat,.29*sm(u/.4));
    // The tail wake is a swept sheet of material, not a neon trail. The
    // same primitive brushes already used by the original signatures.
    const n=k.lite?4:7;
    for(let i=1;i<=n;i++){
     const v=clamp(u-i*.042),f=sm((u-i*.042)/.11)*(1-i/(n+1));
     p.lerpVectors(e.p,at,sm(v));p.y=.30+.65*size*(1-v)+1.45*size*Math.sin(Math.PI*v);p.x=lim(p.x);p.z=lim(p.z);
     k.haze(p,.35+i*.07,seed+i*4,.37*size,ash,.55*f,2);
     axis.set(x,.21,z).normalize();sideAxis.crossVectors(up,axis).normalize();
     lay('feather',p,axis,up,sideAxis,.25*size*f,.11*size*f,i%2?copper:bronze);
    }
   }
  }
  p.copy(at).setY(.07);k.floor(p,.72*size,0x2e241d,.68*sm(pre),8,0,k.smoke);
  return;
 }
 const elapsed=clamp(delta/.98),fade=1-sm((delta-.33)/.92),spread=sm(delta/.32),pop=1-sm(delta/.30);
 p.copy(at).setY(.08);k.floor(p,(.55+.80*spread)*size,0x302317,.88*fade,8,0,k.smoke);
 if(delta<.72)k.cracks(p,delta/.72,seed+17,1.22*size,copper,k.lite?4:6);
 // The heavy myrrh shell breaks once at existing impact, fragments fall
 // out of the two fan-shaped, spreading currents.
 for(let i=0;i<(k.lite?5:9);i++){
  const a=dir+(i-(k.lite?2:4))*.54+seed*.03,len=size*(.18+(1-Math.exp(-2.9*delta))*(.58+.38*k.rand(seed+i)));
  q.set(lim(at.x+Math.cos(a)*len),Math.max(.055,.08+(.50+.6*k.rand(seed+7+i))*Math.sin(Math.PI*clamp(delta/.55))*size),lim(at.z+Math.sin(a)*len));
  toss('chip',q,(.07+.08*k.rand(seed+i+11))*size*fade,seed+i+delta*2.3,a,delta*.8,ochre);
 }
 for(const sign of [-1,1]){
  p.copy(at).setY(.08);windBrush(k,p,(.55+1.12*spread)*size,(.44+.70*spread)*size,dir,sign,spread,fade,seed);
 }
 p.copy(at).setY(.16);k.haze(p,clamp(delta/.95),seed+31,1.52*size,ash,.75*fade,k.lite?5:8);k.haze(p,clamp(delta/.66),seed+6,.90*size,ochre,.65*fade,k.lite?3:5);
 if(pop>0){k.lamp(p,heat,1.65*pop);k.gleam(p,.65*size,heat,.52*pop);}
 // Real ember-feather pieces peel off the single sweep; matte bronzed,
 // no confetti and no generic circular projectile.
 const n=k.lite?4:7;
 for(let i=0;i<n;i++){const a=dir+(i-n/2)*.36,rad=size*(.23+.96*spread),u=sm(delta/.29);
  q.set(lim(at.x+Math.cos(a)*rad),.09+(.52+.35*k.rand(seed+i+55))*Math.sin(Math.PI*clamp(delta/.8))*size,lim(at.z+Math.sin(a)*rad));
  axis.set(Math.cos(a),.15,Math.sin(a)).normalize();sideAxis.crossVectors(up,axis).normalize();
  if(fade>.05)lay('feather',q,axis,up,sideAxis,.26*size*fade*u,.12*size*fade,i%2?copper:bronze);
 }
}
function phoenixCastMark(k,e,t){
 // Primary fan already drawn once by cast.draw. Each actual damaged
 // target receives only local ash/embers, not a duplicate whole blast.
 const size=Math.min(1.32,e.size||1),fade=1-sm(t);
 p.copy(e.p).setY(.10);k.haze(p,sm(t),e.seed,.64*size,ash,.52*fade,k.lite?2:4);
 if(t<.20){k.gleam(near(k,p),.30*size,heat,.32*(1-t/.20));k.lamp(p,heat,.62*(1-t/.20));}
}
let installed=false;
export function installEpic(){
 if(installed)return;installed=true;
 // An existing session restores only its original shop roster. Either
 // specialised signature can be absent; never break a perfectly valid save.
 const a=signatures.asag,b=signatures.phoenix;
 // Do not modify recover, life, lands, after, death, hit, ability data,
 // or cast ownership. Existing native timing and effect registration.
 if(a)signatures.asag={...a,strike:{...a.strike,pose:(t,o,x)=>basaltPose(t,o,false),mark:basaltStruck},cast:{...a.cast,pose:(t,o,x)=>basaltPose(t,o,true),draw:summit,mark:basaltStruck}};
 if(b)signatures.phoenix={...b,strike:{...b.strike,pose:(t,o,x)=>phoenixPose(t,o,false),mark:phoenixStruck},cast:{...b.cast,pose:(t,o,x)=>phoenixPose(t,o,true),draw:myrrhFlight,mark:phoenixCastMark}};
 if(b)bring(eggKind,egg);if(a)bring(basaltKind,basaltRock);
}
