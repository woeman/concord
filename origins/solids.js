// Real, lit pieces for the headwaters champions' moves: posts of basalt, teeth, feathers and chips of rock. Agora's own brushes
// draw light and smoke very well, but have nothing plain and solid. One mesh a shape, and nothing is drawn when none is in use.
import * as T from 'three';
const LIMIT=96,M=new T.Matrix4(),P=new T.Vector3(),Q=new T.Quaternion(),S=new T.Vector3(),K=new T.Color(),B=new T.Matrix4();
let stage=null,sets=null;
// Rock grain, drawn once: faint cracks across a post and pale flecks.
function grain(){
  const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');let s=7;const r=()=>(s=s*16807%2147483647)/2147483647;
  x.fillStyle='#b4b4b4';x.fillRect(0,0,256,256);
  for(let i=0;i<5200;i++){const v=90+r()*150|0;x.fillStyle=`rgba(${v},${v},${v},.35)`;x.fillRect(r()*256,r()*256,1+r()*2,1+r()*3)}
  for(let i=0;i<9;i++){let y=r()*256;x.strokeStyle='rgba(30,30,30,.65)';x.lineWidth=.8+r()*1.4;x.beginPath();x.moveTo(0,y);for(let u=0;u<=256;u+=16)x.lineTo(u,y+=(r()-.5)*7);x.stroke()}
  const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;return t;
}
// Six sides, a worn edge, and a cap that is a little hollow, as at Van and Kars.
function column(){const g=new T.LatheGeometry([[1.03,0],[1,.05],[.98,.93],[.93,.965],[.84,.985],[.5,.975],[0,.968]].map(v=>new T.Vector2(...v)),6).toNonIndexed();g.computeVertexNormals();return g}
function chip(){const g=new T.IcosahedronGeometry(1,0).toNonIndexed(),p=g.attributes.position,seen=new Map();let n=3;
  for(let i=0;i<p.count;i++){const k=[p.getX(i),p.getY(i),p.getZ(i)].map(v=>v.toFixed(2)).join();if(!seen.has(k))seen.set(k,.62+.5*((n=n*16807%2147483647)/2147483647));const m=seen.get(k);p.setXYZ(i,p.getX(i)*m,p.getY(i)*m*.7,p.getZ(i)*m*.85)}g.computeVertexNormals();return g}
// Along +x, one unit long. A tooth bends; a feather has a stem down the middle and a vane that lifts to each side of it.
function fang(){const g=new T.ConeGeometry(.5,1,12,8),p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)+.5;p.setX(i,p.getX(i)+.95*y*y)}g.rotateZ(-Math.PI/2);g.computeVertexNormals();return g}
function feather(){const pos=[],col=[],ids=[],N=14,W=[-1,-.55,0,.55,1];
  for(let i=0;i<=N;i++){const u=i/N,w=.5*Math.sin(Math.PI*Math.min(1,u*1.12+.02)**.62)*(u<.14?u/.14*.6:1)*(1-u**7);for(const v of W){pos.push(u-.5-.10*Math.abs(v)*w*2,v*Math.max(w,.012),.16*Math.abs(v)*w+.10*u*u);const s=v===0?1.25:.72+.28*((i%2)?1:.72)+(u>.78?-.34:0);col.push(s,s,s)}}
  for(let i=0;i<N;i++)for(let j=0;j<4;j++){const a=i*5+j;ids.push(a,a+5,a+1,a+1,a+5,a+6)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(col,3));g.setIndex(ids);g.computeVertexNormals();return g}
// One great rib, standing along +x from its knob at nought, bowed outward and curling in toward +y at the tip. One unit tall.
function rib(){const pos=[],col=[],ids=[],N=20,M=8,at=u=>[1.02*Math.sin(u*1.62)*.99,.62*u**2.6-.30*Math.sin(Math.PI*Math.min(1,u*1.06))*(1-.35*u)];
  for(let i=0;i<=N;i++){const u=i/N,[x,y]=at(u),[a,b]=at(Math.min(1,u+.02)),[c,d]=at(Math.max(0,u-.02)),l=Math.hypot(a-c,b-d),tx=(a-c)/l,ty=(b-d)/l,r=(.052+.034*Math.exp(-(((u-.03)/.05)**2)))*(1-.72*u**2.4);
    for(let j=0;j<=M;j++){const w=j/M*Math.PI*2,p=Math.cos(w)*r*.72,q=Math.sin(w)*r*1.25;pos.push(x-ty*p,y+tx*p,q);const k=(.62+.38*u)*(.86+.14*Math.cos(w*2))*(.94+.06*Math.sin(u*37));col.push(k*1.05,k,k*.92)}}
  for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=i*(M+1)+j;ids.push(a,a+1,a+M+1,a+1,a+M+2,a+M+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(col,3));g.setIndex(ids);g.computeVertexNormals();return g}
// The gatepost of the seals: a bundle of reeds, bound five times, and the ring that stands on it.
function reeds(){const R=[],rows=60;for(let i=0;i<=rows;i++){const u=i/rows,b=[.06,.24,.45,.66,.87].some(v=>Math.abs(u-v)<.022);R.push([b?1.20:1-.10*Math.sin(((u*4.8)%1)*Math.PI)*-1-.08,u])}R.push([0,1]);
  const g=new T.LatheGeometry(R.map(v=>new T.Vector2(...v)),48),p=g.attributes.position,c=[];
  for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),y=p.getY(i),b=[.06,.24,.45,.66,.87].some(v=>Math.abs(y-v)<.022),w=b?1:1+.10*Math.abs(Math.cos(Math.atan2(z,x)*6))-.05;p.setX(i,x*w);p.setZ(i,z*w);const s=b?.50:.62+.5*Math.abs(Math.cos(Math.atan2(z,x)*6));c.push(s*(b?1.5:1),s*(b?.9:1),s*(b?.4:1))}
  g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.computeVertexNormals();return g}
function hoop(){const g=new T.TorusGeometry(1,.27,14,40);g.rotateY(Math.PI/2);g.translate(0,1,0);return g}
// A root torn up out of the floor: five strands wound round each other, thick at the foot, bent over toward +x at the tip. One unit tall.
function root(){const pos=[],col=[],uv=[],ids=[],N=16,M=7,path=u=>{const a=1.75*u*u;return [.56*u*u*u,u-.30*u*u*u*u,a]};
  for(let k=0;k<5;k++){const a0=k/5*Math.PI*2,at=pos.length/3,end=k?.72+.055*k:1;
    for(let i=0;i<=N;i++){const u=i/N*end,[cx,cy,t]=path(u),taper=(1-(i/N)**1.6*.94),off=k?.070*(1-.5*u)*(1+.9*(1-u)**7):0,w=a0+u*6.5+Math.sin(u*9+k*2)*.25,r=(k?.040:.052)*taper*(1+.20*Math.sin(u*31+k*1.7))*(1+.35*(1-u)**8),ox=Math.cos(w)*off,oz=Math.sin(w)*off,c=Math.cos(t),s=Math.sin(t);
      for(let j=0;j<=M;j++){const b=j/M*Math.PI*2,x=ox+Math.cos(b)*r,z=oz+Math.sin(b)*r;pos.push(cx+x*c,cy-x*s,z);uv.push(u*2.2+k*.3,j/M*.6);const g=(.62+.38*Math.cos(b-w))*(.80+.28*Math.sin(j*2.4+k*3+Math.sin(u*14+j)))*(.55+.6*u);col.push(g*1.12,g,g*.86)}}
    for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=at+i*(M+1)+j;ids.push(a,a+M+1,a+1,a+1,a+M+1,a+M+2)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(col,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ids);g.computeVertexNormals();return g}
// One leaf of a stone door, hung on the line x=0: a slab with a raised frame and a bar across it. One unit wide and one tall.
function door(){const pos=[],nor=[],uv=[],col=[];
  for(const [x,y,w,h,d,c] of [[.5,.5,1,1,.10,.72],[.07,.5,.14,1,.17,1],[.93,.5,.14,1,.17,1],[.5,.045,.74,.09,.17,1],[.5,.955,.74,.09,.17,1],[.5,.52,.74,.07,.16,.94]]){const g=new T.BoxGeometry(w,h,d).toNonIndexed(),q=g.attributes;for(let i=0;i<q.position.count;i++){const a=q.position.getX(i)+x,b=q.position.getY(i)+y;pos.push(a,b,q.position.getZ(i));nor.push(q.normal.getX(i),q.normal.getY(i),q.normal.getZ(i));uv.push(a*.8,b*1.3);col.push(c,c,c)}}
  const g=new T.BufferGeometry();for(const [n,a,k] of [['position',pos,3],['normal',nor,3],['uv',uv,2],['color',col,3]])g.setAttribute(n,new T.Float32BufferAttribute(a,k));return g}
// A whole mountain torn up by the roots: ridges running down from one sharp peak, snow above, grass at the rim, bare rock tapering beneath. The rim is one unit across the middle, the foot at y = -.62.
function crag(){const pos=[],col=[],uv=[],ids=[],A=44,R=11,D=6,wob=t=>1+.07*Math.sin(t*3+1)+.06*Math.sin(t*7+2)+.03*Math.sin(t*13),P=[[0,.02,1.18,.62],[-.48,-.04,.62,.42],[.50,.02,.56,.40],[.18,.34,.40,.34],[-.2,.36,.34,.3],[.12,-.42,.66,.44],[-.34,-.4,.5,.36]],
  up=(x,z)=>P.reduce((h,[a,b,H,w],k)=>{const d=Math.hypot(x-a,z-b),t=Math.atan2(z-b,x-a);return Math.max(h,H*(1-d/(w*(1+.22*Math.cos(t*5+k*1.7+4*d)+.1*Math.cos(t*11+k)))))},.02+.02*Math.sin(x*9+z*7));
  const put=(x,y,z,c)=>{pos.push(x,y,z);uv.push(x*1.4+y*.6,z*1.4+y*.8);col.push(...c)},rock=k=>[.19*k,.165*k,.14*k];
  for(let i=0;i<=R;i++)for(let j=0;j<=A;j++){const t=j/A*Math.PI*2,r=i/R*wob(t),x=Math.cos(t)*r,z=Math.sin(t)*r,y=up(x,z),n=.5+.5*Math.sin(x*17+z*23)*Math.cos(z*19-x*5),s=Math.min(1,Math.max(0,(y-.42+.16*n)/.16)),g=Math.min(1,Math.max(0,(.17-y+.06*n)/.08)),k=.85+.35*n,c=rock(k).map((v,q)=>{v+=([1.35,1.4,1.5][q]-v)*s;return v+([.10,.17,.045][q]*(.8+.5*n)-v)*g});put(x,y,z,c)}
  for(let i=0;i<=D;i++)for(let j=0;j<=A;j++){const u=i/D,t=j/A*Math.PI*2,f=Math.abs(Math.sin(t*8.5+Math.sin(t*3))),r=wob(t)*(1-.74*u**1.5)*(1-(i?.10*f:0)),k=(.55+.55*f)*(1-.45*u);put(Math.cos(t)*r,(i?-.02:.02)-.60*u-.05*f*u*(1-u),Math.sin(t)*r,rock(k))}
  for(let i=0;i<R+D+1;i++)if(i!==R)for(let j=0;j<A;j++){const a=i*(A+1)+j;ids.push(a,a+1,a+A+1,a+1,a+A+2,a+A+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setAttribute('color',new T.Float32BufferAttribute(col,3));g.setIndex(ids);const q=g.toNonIndexed();q.computeVertexNormals();return q}
function build(){
  const map=grain(),mat=o=>new T.MeshStandardMaterial({color:0xffffff,...o});
  const all={column:[column(),mat({map,bumpMap:map,bumpScale:1.2,roughness:.82,flatShading:true})],chip:[chip(),mat({map,roughness:.9,flatShading:true})],
    fang:[fang(),mat({roughness:.38})],rib:[rib(),mat({roughness:.36,metalness:.35,side:T.DoubleSide,vertexColors:true})],feather:[feather(),mat({roughness:.5,metalness:.15,side:T.DoubleSide,vertexColors:true})],
    crag:[crag(),mat({map,bumpMap:map,bumpScale:1.5,roughness:.93,vertexColors:true})],
    root:[root(),mat({map,bumpMap:map,bumpScale:2.5,roughness:.92,vertexColors:true})],
    door:[door(),mat({map,bumpMap:map,bumpScale:2,roughness:.9,vertexColors:true})],
    reeds:[reeds(),mat({roughness:.7,vertexColors:true})],hoop:[hoop(),mat({roughness:.34,metalness:.75})]};
  const out={};for(const [k,[g,m]] of Object.entries(all))out[k]=many(k,g,m);
  return out;
}
function many(k,g,m){const i=new T.InstancedMesh(g,m,LIMIT);i.setColorAt(0,K.set(0xffffff));i.count=0;i.visible=false;i.frustumCulled=false;i.castShadow=k==='column'||k==='reeds'||k==='root'||k==='door'||k==='crag';i.instanceMatrix.setUsage(T.DynamicDrawUsage);i.name='Headwaters · '+k;return i}
// A champion may bring a piece of its own: `make` gives its shape and its surface, and is only asked the first time a move needs it.
const late=new Map();export const bring=(kind,make)=>late.set(kind,make);
// Called before every frame of the board: last frame's pieces are put away. They are only made once a move asks for one.
export function begin(scene){stage=scene;if(sets)for(const m of Object.values(sets)){m.count=0;m.visible=false;if(m.parent!==scene)scene.add(m)}}
function put(kind,color){
  if(!stage)return;if(!sets){sets=build();for(const m of Object.values(sets))stage.add(m)}
  if(!sets[kind])stage.add(sets[kind]=many(kind,...late.get(kind)()));
  const m=sets[kind],i=m.count;if(i>=LIMIT)return;m.setMatrixAt(i,M);m.setColorAt(i,K.set(color));m.count=i+1;m.visible=true;m.instanceMatrix.needsUpdate=m.instanceColor.needsUpdate=true;
}
export function stand(kind,x,y,z,r,h,turn,lean,color){P.set(x,y,z);Q.setFromEuler(E.set(lean*Math.cos(turn*3),turn,lean*Math.sin(turn*3)));M.compose(P,Q,S.set(r,h,r));put(kind,color)}
const E=new T.Euler();
export function lay(kind,at,x,y,z,len,width,color){B.makeBasis(x,y,z);M.copy(B).scale(S.set(len,width,width)).setPosition(at);put(kind,color)}
// A root at x,z, h tall and w as thick as it is tall, bent over toward the angle `way`.
export function sprout(x,z,h,w,way,tip,color){P.set(x,-.03,z);Q.setFromEuler(E.set(0,-way,-tip,'YXZ'));E.order='XYZ';M.compose(P,Q,S.set(h*(.7+.3*w),h,h*w));put('root',color)}
export function toss(kind,at,r,a,b,c,color){Q.setFromEuler(E.set(a,b,c));M.compose(at,Q,S.setScalar(r));put(kind,color)}
