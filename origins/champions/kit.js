// Small tools shared by the headwaters champions' moves. See Agora's js/signatures.js for how a move works, and
// js/nocturne-effects.js for the brushes (k): glow is light, smoke is solid.
import {Vector3} from 'three';
import {clamp,ease} from '../../../Agora/bestiary/js/signatures/moves.js';
const {sin,cos,abs,exp,PI}=Math;export const TAU=2*PI;
const ax=new Vector3(),ay=new Vector3(),d=new Vector3(),N=new Vector3(),W=new Vector3(),W2=new Vector3(),A=new Vector3(),B=new Vector3();
export const on=(k,out,p,x,y)=>out.copy(p).addScaledVector(k.right,x).addScaledVector(k.up,y);          // beside p, on the plane that faces the camera
export const near=(k,p,by=.36)=>N.copy(p).addScaledVector(k.view,by);                                   // a little nearer, so a large attacker does not hide its own mark
export const joint=(e,name,out,up=.5)=>{const b=e.actor?.joints?.map.get(name);return b?b.getWorldPosition(out):out.copy(e.p).setY(e.p.y+up)};
export const bend=(o,names,axis,n)=>{if(n)for(const name of names)o.turn(name,axis,n)};
export const falling=(e,t,T)=>e.falling?.t??t*T;                                                         // seconds into a death, on the body's own clock
// Solid scraps knocked loose: fur, chips, wool. They tumble, drop at `drop` (a chip 4.6, a rag 1.2) and lie where they land.
export function shed(k,p,s,seed,col,r,n,power,drop,{az=0,push=0,a=1,brush=8}={}){
  if(s<0||a<=0)return;if(k.lite)n=Math.ceil(n*.6);const drag=(1-exp(-2.6*s))/2.6;
  for(let i=0;i<n;i++){
    const j=seed+i*7.7,b=k.rand(j)*TAU,v=(.5+1.3*k.rand(j+1))*power,m=r*(.55+.8*k.rand(j+2)),y=p.y+(.2+1.1*k.rand(j+3))*power*drag*1.2-drop*s*s,down=y<.07;
    d.set(p.x+(cos(b)*v+cos(az)*push)*drag+cos(b)*.08,down?.07:y,p.z+(sin(b)*v+sin(az)*push)*drag+sin(b)*.08);
    const spin=down?j:j+s*(9+5*k.rand(j+4));
    ax.copy(k.right).multiplyScalar(cos(spin*.6)).addScaledVector(k.up,sin(spin*.6));ay.copy(k.up).multiplyScalar(cos(spin*.6)).addScaledVector(k.right,-sin(spin*.6));
    k.smoke.tile(d,ax,ay,m*1.15,m*(.16+.36*abs(sin(spin))),col,a,brush,j);
  }
}
// A six-sided post of basalt standing at x,z: two dark faces, one that takes the light, and a flat cap.
export function post(k,x,z,h,r,a,cap=0x8fa3ad,lit=0x55646e){
  if(h<.03||a<.02)return;
  for(let i=-1;i<2;i++){
    A.set(x,.06,z).addScaledVector(k.right,i*r*.62);B.copy(A).setY(h);W.copy(k.right).multiplyScalar(r*(i?.34:.36));
    k.smoke.strip(A,W,B,W,i<0?0x1a2228:i?0x2a353d:lit,a,a,9,0,0,0);
  }
  d.set(x,h,z);ax.set(1,0,0);ay.set(0,0,1);k.smoke.tile(d,ax,ay,r*1.16,r*1.0,cap,a,8,x*7);
}
// A quill or shard from `at`, `len` long, pointing `angle` on the plane that faces us.
export function quill(k,at,angle,len,width,col,a){
  ax.copy(k.right).multiplyScalar(cos(angle)).addScaledVector(k.up,sin(angle));A.copy(at).addScaledVector(ax,-len*.5);B.copy(at).addScaledVector(ax,len*.5);
  W.crossVectors(ax,k.view).normalize().multiplyScalar(width);W2.copy(W).multiplyScalar(.12);k.smoke.strip(A,W2,at,W,col,a,a,9,0,0,0);k.smoke.strip(at,W,B,W2,col,a,a,9,0,0,0);
}
// Snow or spray drifting through a round space: `t` seconds, `a` how much.
export function drift(k,p,t,seed,r,h,n,col,a,wind=.8){
  if(a<.02)return;if(k.lite)n=Math.ceil(n*.5);
  for(let i=0;i<n;i++){const j=seed+i*5.3,u=(k.rand(j)+t*(.35+.4*k.rand(j+1)))%1,b=k.rand(j+2)*TAU+t*wind*2;d.set(p.x+cos(b)*r*(.3+.7*k.rand(j+3)),.08+h*(1-u),p.z+sin(b)*r*(.3+.7*k.rand(j+3)));k.gleam(d,.045+.04*k.rand(j+4),col,a*sin(u*PI))}
}
export {clamp,ease};
