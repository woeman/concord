// Concord linked Agora only: two restrained death treatments and flat battle markers.
// This module changes presentation at Board.stage()/hellFx() only, never game rules,
// the live figures' transforms, the pickable tiles, or the original death clock.
// Nocturne's generic fall is drawn by battleLight.add(), not classic hellFx().
import * as T from 'three';
import { Board } from '../../Agora/bestiary/js/board.js';

const installed=Symbol.for('concord.living-battlefields-v1');
const originalTrim=new WeakMap(), recentDeath=new WeakMap(), nightState=new WeakMap(), hookedLights=new WeakSet();
const inConcord=()=>globalThis.CONCORD?.game==='agora';
const enabled=b=>inConcord() && b.livingBattlefields!==false; // test fixture may compare the unmodified native render
const clamp=x=>Math.max(0,Math.min(1,x));
const hash=s=>{let n=2166136261;for(const c of String(s)){n=Math.imul(n^c.charCodeAt(0),16777619)}return n>>>0};
function rand(seed){let state=seed||1;return()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296;};}

// The native plinths are instanced, not the seven handles on each figure.
// Keep formation unchanged; while fighting, hide raised sections and rank settings.
// The native team ring already lies at y=.046 and costs nothing extra to draw.
// Move the engraved top down to the same level and quiet its palette. No pickable
// mesh, rig, body, health bar, slot or root is moved.
function floorDress(b) {
  const group=b.plinths?.group;if(!group)return;
  const active=!!(enabled(b)&&b.battle);
  let saved=originalTrim.get(b);
  if(!saved || saved.group!==group){
    saved={group,parts:group.children.map(m=>({m,y:m.position.y,opacity:m.material?.opacity})),rank:null};
    originalTrim.set(b,saved);
  }
  for(const part of saved.parts){
    const {m,y,opacity}=part;
    const kind=m.name.replace(/^Plinths /,'');
    const flat=active&&(kind==='ring'||kind==='carve');
    // gather() has already set per-piece visibility for the current population.
    if(active&&!flat)m.visible=false;
    const targetY=active&&kind==='carve'?y-.0525:y;
    if(m.position.y!==targetY){m.position.y=targetY;m.updateMatrixWorld(true);}
    if(m.material && opacity!==undefined) m.material.opacity=active?(kind==='ring'?opacity*.58:kind==='carve'?opacity*.32:opacity):opacity;
  }
  const rank=b.rankTrim?.group;
  if(saved.rank && saved.rank.group!==rank){
    saved.rank.group.visible=saved.rank.visible;
    saved.rank=null;
  }
  if(active&&rank){if(!saved.rank)saved.rank={group:rank,visible:rank.visible};rank.visible=false;}
  else if(saved.rank){saved.rank.group.visible=saved.rank.visible;saved.rank=null;}
}

const floorVertex=`
 varying vec2 vUv;
 void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}
`;
const floorFragment=`
 varying vec2 vUv;
 uniform float progress,seed,desert,still;
 uniform vec3 clay,shadow,sand;
 float hash2(vec2 p){return fract(sin(dot(p,vec2(129.7,312.4))+seed)*43758.5453);}
 float n2(vec2 p){vec2 i=floor(p), f=fract(p);f=f*f*(3.-2.*f);
  return mix(mix(hash2(i),hash2(i+vec2(1.,0.)),f.x),mix(hash2(i+vec2(0.,1.)),hash2(i+vec2(1.,1.)),f.x),f.y);}
 void main(){
  vec2 p=(vUv-.5)*2.;
  float q=progress;
  float o=smoothstep(0.,.10,q)*(1.-smoothstep(.78,1.,q));
  float edge=1.-smoothstep(.82,1.05,length(p));
  float coarse=n2(p*8.5),detail=n2(p*26.5);
  if(desert<.5){
    // A dark, uneven earthen split rather than a burning ring; narrow secondary
    // fractures feather out into the stone. Nothing in this shader is a hole collider.
    float center=.11*sin(p.x*8.4+seed*.03)+.055*sin(p.x*19.+seed*.06);
    float along=1.-smoothstep(.60,.94,abs(p.x));
    float dist=abs(p.y-center);
    float width=(still>.5?.23:(.025+.29*o))*sqrt(max(0.,along))*(.70+.42*coarse);
    float cut=1.-smoothstep(width,width+.027,dist);
    cut*=along;
    float rim=(1.-smoothstep(width+.003,width+.062,dist))*(1.-cut)*along;
    float branch=(1.-smoothstep(.009,.023,abs(p.y-(.48+.27*sin(p.x*7.+seed*.04))*p.x)))*smoothstep(.16,.3,abs(p.x))*(1.-smoothstep(.50,.90,abs(p.x)));
    float branch2=(1.-smoothstep(.008,.022,abs(p.y+(.43+.18*sin(p.x*8.2))*(p.x+.12))))*smoothstep(.1,.26,abs(p.x))*(1.-smoothstep(.48,.88,abs(p.x)));
    float wash=(1.-smoothstep(.18,.54,dist))*.28*along*(.55+.45*coarse);
    float a=clamp((.98*cut+.61*rim+.61*max(branch,branch2)+wash)*o*edge,0.,.92);
    vec3 c=mix(shadow,clay,clamp(rim*.72+detail*.11*(1.-cut),0.,1.));
    gl_FragColor=vec4(c,a);
  }else{
    // Wind-smoothed ochre footprint. Sand gathers in shallow streaks and fades.
    float drift=still>.5?0.:q*.38;
    float l=length(vec2((p.x-drift)*.77,p.y*(1.57+.27*detail)));
    float wear=1.-smoothstep(.05,.88,l);
    float lines=pow(.5+.5*sin(p.y*28.+(coarse-.5)*6.-p.x*1.3),3.);
    float a=wear*(.28+.18*coarse+.11*lines)*o*edge;
    gl_FragColor=vec4(mix(clay,sand,.42+.27*detail),a);
  }
  #include <colorspace_fragment>
 }`;
const moteVertex=`
 uniform float progress,viewport,desert;
 attribute vec3 aVelocity;
 attribute float aSize,aPhase;
 varying float vAlpha,vPhase;
 void main(){
  float t=clamp((progress-aPhase*.19)/(1.-aPhase*.19),0.,1.);
  vec3 p=position+aVelocity*t*(1.15-.15*t);
  p.y-=t*t*(desert>.5?.15:.09);
  float born=smoothstep(0.,.16,t), gone=1.-smoothstep(.42,1.,t);
  vAlpha=born*gone;vPhase=aPhase;
  vec4 mv=modelViewMatrix*vec4(p,1.);
  gl_Position=projectionMatrix*mv;
  float perspective=projectionMatrix[2][3]==-1.?max(.1,-mv.z):1.;
  gl_PointSize=clamp(aSize*projectionMatrix[1][1]*viewport*.5/perspective*(1.+t*.72),1.,18.);
 }`;
const moteFragment=`
 uniform vec3 colourSoft,colourDark;
 uniform float desert;
 varying float vAlpha,vPhase;
 void main(){
  vec2 p=gl_PointCoord-.5;
  float r=length(vec2(p.x*.9,p.y*1.12))*2.;
  if(r>1.)discard;
  float grain=.72+.16*sin(p.x*21.+vPhase*13.)+.12*cos(p.y*31.+p.x*9.);
  float alpha=pow(max(0.,1.-r*r),2.1)*grain*vAlpha*(desert>.5?.57:.48);
  if(alpha<.009)discard;
  gl_FragColor=vec4(mix(colourDark,colourSoft,vPhase*.68+.13),alpha);
  #include <colorspace_fragment>
 }`;
function ground(radius,seed,desert,still) {
  const g=new T.PlaneGeometry(radius*3.60,radius*3.60);
  g.rotateX(-Math.PI/2);
  const m=new T.ShaderMaterial({name:desert?'Concord Hegra drift':'Concord Ur earthen fissure',
    uniforms:{progress:{value:0},seed:{value:seed%733},desert:{value:desert?1:0},still:{value:still?1:0},
      clay:{value:new T.Color(desert?0x875b36:0x9e6c48)},shadow:{value:new T.Color(0x120e0c)},sand:{value:new T.Color(0xdebf8c)}},
    vertexShader:floorVertex,fragmentShader:floorFragment,transparent:true,depthWrite:false,toneMapped:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-3});
  m.forceSinglePass=true;
  const mesh=new T.Mesh(g,m);mesh.name=m.name;mesh.raycast=()=>{};mesh.renderOrder=2;return mesh;
}
function motes(b,radius,seed,desert) {
  const random=rand(seed),n=b.lite?(desert?28:18):(desert?42:26);
  const pos=new Float32Array(n*3),velocity=new Float32Array(n*3),size=new Float32Array(n),phase=new Float32Array(n);
  for(let i=0;i<n;i++){
    const a=random()*Math.PI*2,r=Math.sqrt(random())*radius*.62;
    pos.set([Math.cos(a)*r,.035+random()*.13,Math.sin(a)*r],i*3);
    if(desert)velocity.set([radius*(1.45+random()*1.75),.16+random()*.43,(random()-.5)*radius*.80],i*3);
    else velocity.set([Math.cos(a)*radius*(.35+random()*.45),.18+random()*.58,Math.sin(a)*radius*(.35+random()*.39)],i*3);
    size[i]=desert?.13+random()*.20:.048+random()*.10;phase[i]=random();
  }
  const g=new T.BufferGeometry();
  for(const [k,v,s] of [['position',pos,3],['aVelocity',velocity,3],['aSize',size,1],['aPhase',phase,1]])g.setAttribute(k,new T.BufferAttribute(v,s));
  const m=new T.ShaderMaterial({name:desert?'Concord Hegra windblown silt':'Concord Ur ashes',vertexShader:moteVertex,fragmentShader:moteFragment,transparent:true,depthWrite:false,toneMapped:false,
    uniforms:{progress:{value:0},viewport:{value:b.R.domElement.height},desert:{value:desert?1:0},colourDark:{value:new T.Color(desert?0x92734f:0x67503b)},colourSoft:{value:new T.Color(desert?0xd6bd91:0xc0a075)}}});
  const pts=new T.Points(g,m);pts.name=m.name;pts.frustumCulled=false;pts.raycast=()=>{};pts.renderOrder=3;return pts;
}
export function treatment(b) {
  // Match the native court actually drawn; if a court cannot be loaded, fall
  // back to Agora's original death effect. No session or saved-map guess.
  const root=b.arena?.root,name=root?.name;
  const drowned=root?.children?.some(c=>c.name==='Ur, under the flood');
  return name==='Ur'&&!drowned?'ur':name==='Hegra'?'hegra':null;
}
export function livingDeath(b,f,style,life=1.3,point=f.g.position,channel='classic') {
  const desert=style==='hegra',seed=hash(f.key),r=.5*Math.max(.8,Math.min(1.4,f.size||1)),arena=b.arena;
  const g=new T.Group();g.name=desert?'Concord Hegra wind and dust':'Concord Ur return to earth';
  g.position.copy(point).setY(.105);g.rotation.y=desert?.38:((seed%180)/180-.5)*1.5;
  const sheet=ground(r,seed,desert,b.still),grains=b.still?null:motes(b,r,seed,desert);
  g.add(sheet);if(grains)g.add(grains);
  const previous=recentDeath.get(f);
  if(previous)previous.visible=false;
  recentDeath.set(f,g);
  // Use the original classic (1.3s) or nocturne (1.16s) generic effect lifetime.
  // The same 'gen'
  // dispatch and release path clean materials/geometries at round reset or end.
  b.S.add(g);b.fx.push({m:g,t:0,life,kind:'gen',concordDeath:{cid:f.cid,uid:f.unit?.uid,channel,style},upd(x,k){
    if(!f.dead || b.arena!==arena || recentDeath.get(f)!==g){g.visible=false;return;}
    sheet.material.uniforms.progress.value=clamp(k);
    if(grains){grains.material.uniforms.progress.value=clamp(k);grains.material.uniforms.viewport.value=b.R.domElement.height;}
  }});
}
// A linked painted court uses playNocturne(), whose generic death draws
// battleLight.add('impact','fall',point,life,...) immediately AFTER its
// actual onContact(die) and after marking that exact figure dead. Bind this
// pair, not a nearest-unit heuristic. Signature-specific death animations keep
// their own sign()/body pose; their later gate(f,life) is directly correlated.
function prepareNight(b) {
  if(!inConcord() || !b.arena?.nocturne)return;
  let state=nightState.get(b);
  if(!state){state={contact:null,death:null};nightState.set(b,state);}
  function hookLight(){
    const fx=b.battleLight;
    if(!fx||hookedLights.has(fx))return;
    const add=fx.add;
    fx.add=function(layer,kind,point,life,...rest){
      const f=state.death,style=layer==='impact'&&kind==='fall'&&enabled(b)&&b.battle&&f?.dead&&treatment(b);
      if(style){
        state.death=null;
        return livingDeath(b,f,style,life,point,'generic');
      }
      return add.call(this,layer,kind,point,life,...rest);
    };
    const gate=fx.gate;
    if(gate)fx.gate=function(f,life){
      const style=enabled(b)&&b.battle&&f?.dead&&treatment(b);
      if(style)return livingDeath(b,f,style,life,f.g.position,'signature');
      return gate.call(this,f,life);
    };
    hookedLights.add(fx);
  }
  if(b.onContact!==state.contact){
    const contact=b.onContact;
    state.contact=function(event,...args){
      // Recheck here because native events() can create battleLight just
      // before calling playNocturne, including the very first combat batch.
      hookLight();
      state.death=event?.t==='die'?b.byUid(event.u):null;
      return contact?.call(this,event,...args);
    };
    b.onContact=state.contact;
  }
  hookLight();
}
export function installLivingBattlefields(proto=Board.prototype) {
  if(proto[installed])return;
  const stage=proto.stage,death=proto.hellFx,events=proto.events;
  Object.defineProperty(proto,installed,{value:true});
  proto.stage=function(...args){
    const out=stage.apply(this,args);
    if(!this.understudy && this.figs && inConcord())floorDress(this);
    return out;
  };
  proto.events=function(list){
    prepareNight(this);
    return events.call(this,list);
  };
  proto.hellFx=function(f){
    const style=enabled(this)&&this.battle&&f?.dead&&treatment(this);
    if(style)return livingDeath(this,f,style);
    return death.call(this,f);
  };
}
if(inConcord())installLivingBattlefields();
