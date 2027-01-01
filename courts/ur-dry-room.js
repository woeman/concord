// Ur's physical dry gate doesn't need a projected image, depth relief, or
// their GPU uploads. This small set keeps the pinned native camera calibration,
// flame and dust code/appearance and tile restoration lifecycle. Original
// filmSet remains the fallback on load failure and the complete wet shrine.
// Derived from Agora saga/film.js and Concord motion-film.js at pinned commits
// (see reproducible build_dry_room.py). No alteration of those shared modules.
import * as T from 'three';
import {graphics} from '../../Agora/bestiary/js/display.js';
const FOV=Math.tan(19*Math.PI/180);
const FLAME_VERTEX = `attribute vec4 place; varying vec2 q; varying float seed;
  void main(){ q=position.xy; seed=place.x*3.1+place.z*1.7; vec4 v=viewMatrix*modelMatrix*vec4(place.xyz,1.);
    v.xy+=vec2(position.x*.62,position.y+.42)*place.w; v.z+=.12; gl_Position=projectionMatrix*v; }`;
const FLAME_FRAGMENT = `uniform float hour; varying vec2 q; varying float seed;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){
    float y=q.y+.5, t=hour*1.18+seed;
    float drift=(n(vec2(seed+.12,y*2.8-t*1.09))-.5)*.43*y*y+(n(vec2(seed+8.3,y*5.9-t*1.8))-.5)*.18*y;
    float x=(q.x+drift)*2.;
    float width=.60*pow(max(0.,1.-y),.78)*smoothstep(-.082,.16,y);
    float body=1.-smoothstep(width*.19,width+.045,abs(x));
    float lick=n(vec2(x*2.4+seed,y*3.8-t*1.8))*.72+n(vec2(x*6.4,y*8.-t*2.4))*.28;
    float a=body*smoothstep(y*1.02-.12,y*1.02+.34,lick+.22*(1.-y));
    float heat=clamp(a*1.35-y*.55,0.,1.);
    vec3 c=mix(vec3(.46,.092,.018),vec3(.88,.31,.075),smoothstep(.05,.45,heat)); c=mix(c,vec3(1.,.78,.40),smoothstep(.45,.95,heat));
    gl_FragColor=vec4(c*a*.95,a*.58);
    #include <colorspace_fragment>
  }`;
const MOTE_VERTEX = `attribute vec4 place; uniform float hour,tall; uniform vec3 low,size; varying float glow;
  void main(){ vec3 p=low+mod(place.xyz*size+vec3(.018*hour+.062*sin(hour*.13+place.w*40.),-.017*hour*(.25+place.w),.045*cos(hour*.15+place.w*60.)),size);
    vec4 v=viewMatrix*vec4(p,1.); gl_Position=projectionMatrix*v; gl_PointSize=clamp((.011+.017*place.w)*projectionMatrix[1][1]*tall*.5/-v.z,1.,3.);
    vec3 q=(p-low)/size; vec3 e=smoothstep(0.,.18,q)*smoothstep(1.,.82,q); glow=e.x*e.y*e.z*(.62+.38*(.5+.5*sin(hour*.24+place.w*90.))); }`;
const MOTE_FRAGMENT = `uniform vec3 tone; varying float glow; void main(){ float d=length(gl_PointCoord-.5); gl_FragColor=vec4(tone*glow*.53*(1.-smoothstep(.08,.5,d)),1.); }`;
export function physicalDryGate(set) {
  let meta=null;
  async function prepare(base){
    const response=await fetch(base+`saga/film/${set.id}.json`);
    if(!response.ok)throw Error('Ur camera calibration '+response.status);
    const next=await response.json();
    for(const key of ['desk','phone']){
      const m=next[key];
      if(!m||!Array.isArray(m.look)||m.look.length!==3||
         ![...m.look,m.pitch,m.radius,m.tx,m.ty].every(Number.isFinite)||
         m.radius<=0||m.tx<=0||m.ty<=0)throw Error('Ur camera calibration invalid');
    }
    meta=next;return meta;
  }
  // Identical math to native filmSet.cameraPose. Only its calibration JSON
  // is fetched; the dry camera projection is never displayed.
  function cameraPose(C){
    const m=meta[C.aspect>=1?'desk':'phone'],{look,pitch,radius}=m;
    const home=[look[0],look[1]+radius*Math.sin(pitch),look[2]+radius*Math.cos(pitch)];
    C.zoom=FOV/Math.min(m.ty,m.tx/C.aspect)*(C.aspect>=1?set.close||1:1);
    C.updateProjectionMatrix();return {look,home};
  }
  function makeArena(board){
    const R=board.R,root=new T.Group(),hour={value:0};root.name=set.name;
    let flames=null,motes=null;
    if(set.fires?.length){
      const g=new T.InstancedBufferGeometry(),card=new T.PlaneGeometry(1,1);
      g.index=card.index;g.setAttribute('position',card.attributes.position);
      g.setAttribute('place',new T.InstancedBufferAttribute(new Float32Array(set.fires.flat()),4));
      g.instanceCount=set.fires.length;
      flames=new T.Mesh(g,new T.ShaderMaterial({name:'saga-flame',vertexShader:FLAME_VERTEX,fragmentShader:FLAME_FRAGMENT,
        uniforms:{hour},transparent:true,depthWrite:false,toneMapped:false,
        blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor}));
      flames.frustumCulled=false;flames.renderOrder=1;root.add(flames);
    }
    if(set.motes&&!board.still){
      const {n,low,size,tone}=set.motes,g=new T.BufferGeometry(),count=graphics().lite?n>>1:n;let seed=7;
      const roll=()=>(seed=(seed*16807)%2147483647)/2147483647;
      g.setAttribute('position',new T.BufferAttribute(new Float32Array(count*3),3));
      g.setAttribute('place',new T.BufferAttribute(Float32Array.from({length:count*4},roll),4));
      motes=new T.Points(g,new T.ShaderMaterial({name:'saga-dust',vertexShader:MOTE_VERTEX,fragmentShader:MOTE_FRAGMENT,
        transparent:true,depthWrite:false,toneMapped:false,blending:T.AdditiveBlending,
        uniforms:{hour,tall:{value:800},low:{value:new T.Vector3(...low)},size:{value:new T.Vector3(...size)},tone:{value:new T.Color(tone)}}}));
      motes.frustumCulled=false;motes.renderOrder=2;root.add(motes);
    }
    const hiding=board.S.children.filter(x=>x===board.midline||x===board.disc||x===board.dais||x.material===board.floorTrim);
    const seen=hiding.map(x=>x.visible),tileState=board.tiles.map(t=>[t.material.transparent,t.material.depthWrite,t.material.opacity,t.material.visible]);
    return {film:false,A:set.A,root,nocturne:true,veil(){},
      update(t){hour.value=t;if(motes)motes.material.uniforms.tall.value=R.domElement.height;},
      dispose(){
        hiding.forEach((x,i)=>{x.visible=seen[i]});
        board.tiles.forEach((t,i)=>{const m=t.material;[m.transparent,m.depthWrite,m.opacity,m.visible]=tileState[i];m.needsUpdate=true});
        for(const m of [flames,motes])if(m){m.geometry.dispose();m.material.dispose();}
        root.clear();
      }
    };
  }
  return {prepare,cameraPose,makeArena};
}
