// Concord's own visual brush for counsel. Native wand scheduling, target
// selection, durations, celebrations and simulation are unchanged.
import * as T from 'three';
import {COLOURS,PLAIN,LEAVES,LANDS,LIFE,SPELLS,drawFizzle} from '../../Agora/bestiary/js/spells.js?own';
export {COLOURS,PLAIN,LEAVES,LANDS,LIFE,SPELLS,drawFizzle};
const V=T.Vector3, TAU=2*Math.PI,{sin,cos,PI}=Math;
const p=new V(),q=new V(),from=new V(),to=new V(),side=new V();
const at={mid:new V(),foot:new V(),head:new V(),size:1};
const flow=(b,u)=>b.ease(u);
const count=(b,n)=>b.lite?Math.ceil(n/2):n;
function arc(o,u){
  o.lerpVectors(from,to,u);
  o.y+=sin(u*PI)*(.55+.13*from.distanceTo(to));
  return o;
}
function gather(b,c,tip,k,s){
  const a=flow(b,k),r=.64*(1-a)+.11;
  // Three silk filaments tighten around the wand, instead of a circular icon.
  for(let i=0;i<count(b,4);i++){
    const g=i*TAU/4+k*3.6+s;
    b.curve((o,u)=>o.copy(tip).addScaledVector(b.right,r*(1-u)*cos(g+u*1.6)).addScaledVector(b.up,r*(1-u)*sin(g+u*1.6)),
      .068,i%2?c[2]:c[0],.76*a,7,6,k+i);
  }
  b.gleam(tip,.28+.36*a*a,c[0],.67*a);
  b.gleam(tip,.09+.10*a,c[1],.89*a);
  b.lamp(tip,c[0],.32*a);
}
function fly(b,c,u,t,s){
  const tail=Math.max(0,u-.48),grow=Math.min(1,u*4);
  side.subVectors(to,from).cross(b.Y).normalize();
  // Twisted strands, an illuminated grain of colour and smoke behind it.
  for(let j=0;j<count(b,3);j++){
    b.curve((o,v)=>{
      const z=tail+(u-tail)*v;arc(o,z);
      const g=z*19+j*TAU/3,far=.17*sin(v*PI);
      o.addScaledVector(side,far*cos(g));o.y+=far*sin(g);
    },.063*grow,j%2?c[2]:c[0],.75*grow,10,6,t+j);
  }
  b.curve((o,v)=>arc(o,tail+(u-tail)*v),.155*grow,c[0],.29*grow,9,6,t);
  b.curve((o,v)=>arc(o,tail+(u-tail)*v),.045*grow,c[1],.86*grow,10);
  for(let i=0;i<count(b,5);i++){
    const v=tail+(u-tail)*i/5;
    arc(p,v);const r=.18+.14*(1-i/5);
    b.smoke.tile(p,b.right,b.up,r,r*.72,0x48454d,.20*grow,2,s+i+t);
  }
  arc(p,u);b.gleam(p,.54*grow,c[0],.79);b.gleam(p,.17*grow,c[1],.9);
  b.lamp(p,c[0],.50);
}
function filament(b,centre,S,i,n,t,colour,a,shape){
  const phase=i*TAU/n;
  b.curve((o,u)=>{
    const f=sin(u*PI),g=phase+shape*u+t*.6;
    const r=S*(.92-.48*u+.10*sin(6*u+phase));
    o.set(centre.x+r*cos(g),centre.y+S*(.08+2.05*u),centre.z+r*sin(g));
    o.addScaledVector(b.right,.09*S*f*sin(u*8+t));
  },.091*S,colour,a,12,6,t+i*.4);
}
function orbit(b,c,pl,k,a,t,s,kind){
  const S=pl.size,foot=pl.foot,head=pl.head,entry=flow(b,k*3);
  if(kind==='ibnsina'){
    // A second luminous outline rises away from the body: a weightless,
    // abstract frame rather than a stick figure or a bright emblem.
    const centre=q.copy(head).setY(head.y+.62*S*entry);
    for(let j=0;j<count(b,4);j++){
      const g=j*TAU/4+t*.20;
      b.curve((o,u)=>{
        const h=sin(u*PI);
        o.copy(centre).addScaledVector(b.right,.88*S*h*cos(g+u*PI))
          .addScaledVector(b.view,.53*S*h*sin(g+u*PI)).addScaledVector(b.up,S*(u-.5)*2.05);
      },.092*S,j%2?c[1]:c[0],.85*a*entry,14,6,t+j);
    }
    b.gleam(centre,.80*S,c[0],.36*a);
    b.gleam(centre,.19*S,c[2],.84*a);
    for(let i=0;i<count(b,4);i++)filament(b,foot,S,i,4,t,c[i%2?0:2],.52*a,2.2);
  }else if(kind==='alfarabi'){
    // Five counterpoint strings: each voice unfurls in sequence, with its
    // own colour and height. Their cadence is visible without textual notes.
    for(let i=0;i<count(b,5);i++){
      const delay=flow(b,k*4-i*.22),height=(i-2)*.32*S,phase=i*TAU/5+t*.65;
      b.curve((o,u)=>{
        const g=phase+(u*1.8-.4)*PI,rad=(.94+.14*sin(9*u+t*3+i))*S;
        o.set(foot.x+rad*cos(g),foot.y+.80*S+height +.30*S*sin(7*u+i+t*2),foot.z+rad*sin(g));
      },.108*S,i%3===0?c[2]:c[i%2],.89*a*delay,16,6,t+i);
    }
    for(let i=0;i<count(b,4);i++)filament(b,foot,S,i,4,t,c[i%2?2:0],.42*a,4.0);
    b.gleam(pl.mid,.66*S,c[0],.28*a);
  }else{
    // Al-Ghazali: warm, copper and cold, pearl threads meet without ever
    // merging into one flash: paired but distinct phenomena.
    for(let j=0;j<count(b,6);j++){
      const cold=j%2===0;
      filament(b,foot,S*(cold?.78:1.15),j,6,t,c[cold?2:0],.84*a,cold?-4:4);
    }
    for(let j=0;j<count(b,6);j++){
      const g=j*TAU/6+t*.5;
      p.copy(head).addScaledVector(b.right,.43*S*cos(g)).addScaledVector(b.up,.3*S*sin(g));
      b.smoke.tile(p,b.right,b.up,.62*S,.52*S,0x453530,.21*a,2,s+j+t);
    }
    b.gleam(pl.mid,.66*S,c[2],.36*a);
  }
}
// A small, script-free engraved geometric seal grows at impact, with broken
// petals instead of a generic bright halo. It stays below the figure.
function seal(b,c,point,S,k,a,t){
  const r=(.55+.45*flow(b,k*2.5))*S;
  for(let j=0;j<count(b,6);j++){
    const g=j*TAU/6+t*.19,turn=.42;
    b.curve((o,u)=>{
      const q=g+turn*(u-.5),rad=r*(.95+.09*sin(u*PI));
      o.set(point.x+rad*cos(q),point.y+.07,point.z+rad*sin(q));
    },.048*S,j%2?c[2]:c[0],.62*a,5);
  }
}
function open(b,e,t,life,point,size,ground=0){
  const k=b.clamp(t/life),a=flow(b,k*7)*(1-flow(b,(k-.65)/.35));
  at.size=Math.min(1.25,Math.max(.60,size));
  at.mid.copy(point);at.foot.copy(point).setY(ground??0);at.head.copy(point);at.head.y+=.72*at.size;
  const c=e.actor.colours,S=at.size,burst=(1-flow(b,k*4));
  if(burst>0){
    b.gleam(point,.91*S,c[0],.65*burst);
    b.gleam(point,.29*S,c[1],.85*burst);
    b.lamp(point,c[0],.64*burst);
  }
  seal(b,c,at.foot,S,k,a,t);
  if(k<.60)b.haze(at.foot,k/.60,e.seed,.84*S,0x4f494d,.32,5);
  const id=e.actor.id;
  if(['ibnsina','alfarabi','alghazali'].includes(id))orbit(b,c,at,k,a,t,e.seed,id);
  else (SPELLS[id]||SPELLS.plain)(b,c,at,k,a*.74,t,e.seed);
}
export function drawCast(b,e){
  const me=e.actor,c=me.colours,age=e.age;
  if(age<LEAVES){gather(b,c,me.tip,age/LEAVES,e.seed);e.from.copy(me.tip);return;}
  if(age<LEAVES+.1)e.from.copy(me.tip);
  from.copy(e.from);to.copy(e.to);
  if(age<LANDS){const u=(age-LEAVES)/(LANDS-LEAVES);fly(b,c,u*u*(1.6-.6*u),age,e.seed);return;}
  open(b,e,age-LANDS,LIFE-LANDS,e.to,e.target.size||1,e.target.air?0:null);
}
export function drawFlourish(b,e){
  const me=e.actor;
  to.copy(me.seat);to.y+=.8+.25*b.ease(e.age*2);
  b.gleam(me.tip,.18,me.colours[0],.7*(1-e.age/e.life));
  open(b,e,e.age,e.life,to,.8,me.seat.y);
}
