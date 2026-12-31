import * as T from 'three';
import {landedPairs,supported,duelPair,activeFigure} from './events.mjs';
// Native melee animation and contact timing remain authoritative. The
// optional layer owns only its transient geometry and visual posture.
const clamp=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=clamp(x);return x*x*(3-2*x)};
const recent = new WeakMap(), poses=new WeakMap(), V=()=>new T.Vector3();
const alive=activeFigure;
const marker=(f,h=.48)=>f.body.getWorldPosition(V()).add(V().set(0,h*(f.size||1),0));
function tailSocket(f){
 const list=[];f.body.traverse(o=>{if(o.isBone&&/tail|sting|barb/i.test(o.name))list.push(o)});
 return list.sort((a,b)=>{const rank=x=>/tip|end|barb/i.test(x.name)?120:/sting/i.test(x.name)?110:+(x.name.match(/\d+/)?.[0]||0);return rank(b)-rank(a)})[0];
}
function vane(){
 // Three soft-edge wind-carved ribbons in a single draw.
 const pts=[],uv=[],idx=[],segments=20;
 for(let j=0;j<3;j++)for(let i=0;i<=segments;i++){
   const p=i/segments,a=(p-.5)*1.96,r=(1-j*.16),x=Math.sin(a)*r,y=(Math.cos(a)-1)*.19;
   for(let q=0;q<2;q++){pts.push(x,.035+y*.17,-j*.22+Math.cos(a)*r*.33+q*.20);uv.push(p,q);}
   if(i){const k=2*(j*(segments+1)+i);idx.push(k-2,k-1,k,k-1,k+1,k);}
 }
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pts,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);
 const vertex='varying vec2 uvv;void main(){uvv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
 const fragment='varying vec2 uvv;uniform vec3 tint;uniform float opacity;void main(){float a=sin(3.14159*uvv.x)*sin(3.14159*uvv.y);float dust=.69+.22*sin(77.*uvv.x+16.*uvv.y)+.09*sin(123.*uvv.x+9.*uvv.y);gl_FragColor=vec4(tint*(.85+.15*sin(3.14159*uvv.y)),opacity*pow(max(0.,a),.8)*dust);}';
 const m=new T.Mesh(g,new T.ShaderMaterial({uniforms:{opacity:{value:0},tint:{value:new T.Color(0xd3b17b)}},vertexShader:vertex,fragmentShader:fragment,side:T.DoubleSide,transparent:true,depthWrite:false}));
 m.name='Air pressure ribbon';m.frustumCulled=false;
 // A sparse sheet of dusty air at the feathered leading edge, not sparkles
 // or glowing dots. Camera-facing soft grains, two draw calls total.
 const dustPos=[],dustSize=[];
 for(let i=0;i<38;i++){
   const a=((i*.61803398875)%1-.5)*1.94,r=.64+.40*((i*.73205080757)%1);
   dustPos.push(Math.sin(a)*r,.025+((i*.41421356237)%1)*.17,Math.cos(a)*r*.30-((i*.754877666)%1)*.36);
   dustSize.push(2.7+3.4*((i*.381966011)%1));
 }
 const pg=new T.BufferGeometry();pg.setAttribute('position',new T.Float32BufferAttribute(dustPos,3));pg.setAttribute('dustSize',new T.Float32BufferAttribute(dustSize,1));
 const pm=new T.ShaderMaterial({uniforms:{opacity:{value:0}},transparent:true,depthWrite:false,vertexShader:'attribute float dustSize;void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=dustSize;}',fragmentShader:'uniform float opacity;void main(){vec2 p=gl_PointCoord-.5;float a=max(0.,1.-length(p)*2.);gl_FragColor=vec4(.81,.69,.49,a*a*opacity);}'});
 const dust=new T.Points(pg,pm);dust.name='Fine windblown dust';dust.frustumCulled=false;
 const group=new T.Group();group.name='Wingbeat · windblown ochre';group.add(m,dust);group.groundRibbon=m;group.groundDust=dust;return group;
}
function spine(){
 const geo=new T.LatheGeometry([new T.Vector2(0,-.18),new T.Vector2(.02,-.13),new T.Vector2(.026,-.035),new T.Vector2(.015,.07),new T.Vector2(0,.17)],9);
 const mat=new T.MeshStandardMaterial({color:0xd6b38f,roughness:.73,metalness:.07,transparent:true,depthWrite:true});
 const m=new T.Mesh(geo,mat);m.name='Tail barb · warm ivory';return m;
}
function startCue(board,a,b,lag,delayedCallback){
 let state=recent.get(board);if(!state||state.battle!==board.battle)recent.set(board,state={battle:board.battle,list:new Map()});
 const key=a.key+'>'+b.key;
 const old=state.list.get(key);
 if(old&&!old.finished){
   // Native delayed awaitFliers callback is not a second hit.
   // The barb has already been aimed into the native descent. Never
   // re-time it after launching, which previously repeated the trail.
   return;
 }
 if(state.list.size>1)return;
 const wing=a.cid==='lamassu',from=marker(a),to=marker(b);
 const socket=wing?null:tailSocket(a);
 if(!wing&&!socket){board.groundingTrace?.({kind:'unsupported',actor:a.cid,target:b.cid,reason:'No tail rig socket'});return;}
 if(socket)socket.getWorldPosition(from);
 const m=wing?vane():spine(),s={key,a,b,battle:board.battle,wing,from,to,m,socket,t:0,contact:lag,finished:false};
 m.visible=false;state.list.set(key,s);board.S.add(m);
 board.groundingTrace?.({kind:'cue',actor:a.cid,target:b.cid,socket:socket?.name||null,lag,clash:!!a.air?.strike?.meet});
 board.fx.push({kind:'gen',m,t:0,life:1.35,upd(fx,k,dt){
   s.t+=dt;
   if(s.finished||board.battle!==s.battle||board.figs.get(a.key)!==a||board.figs.get(b.key)!==b||a.dead){m.visible=false;state.list.delete(key);return;}
   const arrival=Math.max(.1,s.contact),span=Math.min(.28,arrival*.72),begin=Math.max(0,arrival-span),p=clamp((s.t-begin)/span);
   if(s.t>arrival+.34){m.visible=false;s.finished=true;state.list.delete(key);return;}
   if(s.t>arrival+.085){m.visible=false;return;}
   if(s.t<begin){m.visible=false;return;}
   m.visible=true;
   if(p<.12){if(s.socket)s.socket.getWorldPosition(s.from);else s.from.copy(marker(a,.56));}
   s.to.copy(marker(b,.5));
   const d=s.to.clone().sub(s.from),at=s.from.clone().lerp(s.to,sm(p));
   if(wing){
     m.position.copy(at);m.position.y+=.1*Math.sin(p*Math.PI);
     m.quaternion.setFromUnitVectors(V().set(0,0,1),d.setY(0).normalize());
     m.scale.setScalar((a.size||1)*(.58+.62*p));
     const strength=.84*Math.sin(Math.PI*Math.min(1,p+.08))*(1-.36*p);
     m.groundRibbon.material.uniforms.opacity.value=strength;
     m.groundDust.material.uniforms.opacity.value=Math.min(.9,strength*1.22);
   }else{
     m.position.copy(at);m.position.y+=.10*Math.sin(p*Math.PI);
     m.quaternion.setFromUnitVectors(V().set(0,1,0),d.normalize());
     m.scale.setScalar(.82+.13*Math.sin(p*Math.PI));m.material.opacity=1-sm((s.t-arrival)/.08);
   }
 }});
}
export function before(board,list,isFlier){
 const active=duelPair(board.figs.values());
 if(!board.battle||board.still||!active)return [];
 return landedPairs(list,id=>board.byUid(id),(a,b,e)=>active.includes(a)&&active.includes(b)&&a.side!==b.side&&supported.has(a.cid)&&isFlier(b));
}
export function after(board,pairs){
 for(const {a,b,e} of pairs){
  const active=a.ossuaryStrike?.action;
  const ossuaryLag=active?.isRunning()?Math.max(0,(.595*active.getClip().duration-active.time)/active.getEffectiveTimeScale()):null;
  const volley=a.performance?.ossuary&&a.active===a.acts?.cast&&a.active?.isRunning()?Math.max(0,(.747*a.active.getClip().duration-a.active.time)/a.active.getEffectiveTimeScale()):null;
  const nativeLag=a.air?.strike?.target===b?a.air.strike.delay:volley??ossuaryLag??(a.lungeT>0?.4*a.lungeT:.225);
  const delayed=a.cid==='manticore'&&!e.landed&&b.air?.approach>0&&!(a.lunge>0)&&!a.ossuaryStrike;
  // The barb is the visual cause of the existing descent, then the
  // actual authored melee strike follows. Native scheduler is untouched.
  if(volley!==null)continue; // existing cast owns its own tail and spine.
  if(e.landed&&a.cid==='manticore')continue; // original raw batch already cued.
  const lag=delayed?.34:nativeLag;
  if(!(lag>.08))continue;
  startCue(board,a,b,lag,e.landed===true);
 }
}
// Do not compete with the matched private Huma/Peri contact solver.
// This modest, reversible bank is not a simulated stun or forced movement.
export function restore(board){
 for(const p of poses.get(board)||[]){if(p.z!==undefined)p.node.rotation.z=p.z;if(p.x!==undefined)p.node.rotation.x=p.x;if(p.y!==undefined)p.node.position.y=p.y;}
 poses.delete(board);
}
export function poseBank(board){
 restore(board);
 const state=recent.get(board);if(!state||state.battle!==board.battle)return;
 const adjusted=[];
 for(const s of state.list.values()){
   const f=s.b;
   if(!s.wing&&s.socket&&!s.finished&&alive(s.a)&&s.a.active!==s.a.acts?.cast){
     const t=s.t-(s.contact-Math.min(.28,s.contact*.72));
     const flick=sm((t+.12)/.12)*(1-sm(t/.16));
     if(flick>.002){const node=s.socket;adjusted.push({node,x:node.rotation.x});node.rotation.x+=.14*flick;}
   }
   if(!alive(f)||!f.air||f.concordDuel||s.finished||f.air.strike?.special)continue;
   const contact=s.contact,k=sm((s.t-(contact-.24))/.24)*(1-sm((s.t-contact)/.30));
   if(k<.002)continue;
   const side=f.side==='A'?1:-1,node=f.body;
   adjusted.push({node,z:node.rotation.z});node.rotation.z+=side*.16*k;board.groundingPoseTrace?.({actor:s.a.cid,target:f.cid,bank:side*.16*k,descent:0});
   // Lamassu-vs-flier is an actual authored aerial clash in the current
   // simulation, so never fake a new stun or break the native pass. Lower
   // the *pair* together at contact and ease back onto the existing arc.
   // No positional change to the underlying native actor or target.
   if(s.wing&&s.a.air&&!s.a.concordDuel&&alive(s.a)){
     const lo=Math.min(marker(f,0).y,marker(s.a,0).y);
     const descent=k*Math.max(0,Math.min(.64,lo-.28));board.groundingPoseTrace?.({actor:s.a.cid,target:f.cid,bank:side*.16*k,descent});
     for(const ob of [node,s.a.body,s.m]){
       adjusted.push({node:ob,y:ob.position.y});ob.position.y-=descent;
     }
   }
 }
 if(adjusted.length)poses.set(board,adjusted);
}
