// Ur in the round. The physical geometry is rebuilt from Concord's original
// Blender quay construction (courts/build/ur.py), with actual rear landing,
// side and rear temple brickwork, palms and floodplain. No projected picture,
// camera-dependent UV, screen vignette, or new renderer.
// Meshes are quantized, compressed and grouped by material; repeated authored
// palms/reeds/jars retain GPU instances. Scene entropy is deterministic.
import * as T from 'three';
import { makeUrEnvironment } from './ur-environment.js';
import {prepareUrBakedMaterials,usesUrBakedMaterial,makeUrBakedMaterial} from './ur-baked-materials.js';
import { createUrSpatial } from './ur-spatial.js';
const URL_ = new URL('./ur-world.bin', import.meta.url);
export async function prepareUrWorld() {
  const packet=fetch(URL_).then(async response=>{
    if(!response.ok)throw Error('Ur world '+response.status);
    // Inflate as bytes arrive, concurrently with decoding baked material maps,
    // and avoid retaining a second compressed ArrayBuffer plus Blob.
    const input=response.body||new Blob([await response.arrayBuffer()]).stream();
    return await new Response(input.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  });
  const [data,materialMaps]=await Promise.all([packet,prepareUrBakedMaterials()]);
  const length=new DataView(data).getUint32(0,true);
  const table=JSON.parse(new TextDecoder().decode(new Uint8Array(data,4,length)));
  if(table.format!=='UR360-1')throw Error('Unknown Ur world format');
  return {data,table,start:(4+length+3)&~3,materialMaps};
}
const N = `
float urhash(vec2 x){return fract(sin(dot(x,vec2(127.1,311.7)))*43758.5453);}
float urnoise(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(urhash(i),urhash(i+vec2(1,0)),f.x),mix(urhash(i+vec2(0,1)),urhash(i+vec2(1,1)),f.x),f.y);}
`;
// Small repeatable scalar value-noise grid. Use hardware interpolation with
// the original cubic interpolation curve rather than four trig hashes per
// grain sample. Board/mosaic and precious metal still use original shader.
const GRID=256;
function grainTexture(){
  const raw=new Uint8Array(GRID*GRID);
  for(let y=0;y<GRID;y++)for(let x=0;x<GRID;x++){
    const k=Math.sin(x*127.1+y*311.7)*43758.5453;
    raw[y*GRID+x]=Math.round((k-Math.floor(k))*255);
  }
  const t=new T.DataTexture(raw,GRID,GRID,T.RedFormat);
  t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=t.magFilter=T.LinearFilter;
  t.generateMipmaps=false;t.needsUpdate=true;t.name='Ur low-cost stone/wood value noise';
  return t;
}
const N_GRID=`
uniform sampler2D urNoiseGrid;
float urhash(vec2 x){return texture2D(urNoiseGrid,(floor(x)+.5)/256.).r;}
float urnoise(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return texture2D(urNoiseGrid,(i+f+.5)/256.).r;}
`;
function material(name,wet,materialMaps,grainMap) {
  if(materialMaps&&usesUrBakedMaterial(name))return makeUrBakedMaterial(name,wet,materialMaps);
  const cheap=/^(clay|silt|mat|pitch|bundle|bark|house|windows|lit|dark|coal)$/.test(name);
  const green=/frond|reed|bark/.test(name), metal=/gold|copper|precious/.test(name),
    glazed=/blue|lapis|shell/.test(name), brick=/brick|blue/.test(name), emissive=/^lit$|^coal$/.test(name);
  const slab=name==='pale'||name==='paved', quay=name==='paving-flat', stone=slab||quay||brick||/dry|trim|damp/.test(name);
  // Actual planar slab tops have flat face normals. Smooth interpolation
  // around every block's eight corners had accidentally painted alternating
  // blue/orange gradients across the flat playing surface.
  const mat=new T.MeshStandardMaterial({name:'Ur '+name,vertexColors:true,color:slab||quay?0xf4ead9:0xffffff,roughness:metal?.57:glazed?.62:.94,
    flatShading:slab,metalness:metal?.36:glazed?.10:0,side:green?T.DoubleSide:T.FrontSide});
  if(emissive){mat.emissive.set(0xff8c37);mat.emissiveIntensity=.55;}
  mat.customProgramCacheKey=()=>`ur360-refined-sun-${cheap?1:0}-${brick?1:0}-${green?1:0}-${name==='bark'?1:0}-${stone?1:0}-${slab?1:0}-${quay?1:0}`;
  mat.onBeforeCompile = shader => {
    shader.uniforms.urWet=wet;if(cheap)shader.uniforms.urNoiseGrid={value:grainMap};
    shader.vertexShader='varying vec3 urP; varying float urShadow; attribute float urSunOcclusion;\n'+shader.vertexShader;
    shader.vertexShader=shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
      vec4 urW=vec4(transformed,1.);
      #ifdef USE_INSTANCING
      urW=instanceMatrix*urW;
      #endif
      urP=(modelMatrix*urW).xyz; urShadow=urSunOcclusion;`);
    shader.fragmentShader='varying vec3 urP; varying float urShadow; uniform float urWet;\n'+(cheap?N_GRID:N)+'\n'+shader.fragmentShader;
    shader.fragmentShader=shader.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
      vec3 un=normalize(cross(dFdx(urP),dFdy(urP)));
      vec2 uvp=abs(un.y)>.6?urP.xz:(abs(un.x)>abs(un.z)?urP.zy:urP.xy);
      float moss=urnoise(uvp*.59)*.64+urnoise(uvp*4.1)*.36;
      float grain=urnoise(uvp*39.);
      // Restrained mineral stains rather than conspicuous baked gradients.
      diffuseColor.rgb*=${slab||quay?'mix(.89,1.065,moss)*mix(.965,1.035,grain)':'mix(.79,1.15,moss)*mix(.93,1.07,grain)'};
      ${stone?`
        float mineral=urnoise(uvp*11.5);
        diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.95,.90,.81),smoothstep(.52,.84,mineral)*.28);
      `:''}
      ${quay?`
        // Half-metre worn, staggered quay paving on an actual sloping
        // surface. Irregular world-space mortar, stains and worn stone faces
        // replace the previous hundreds of tiny rounded blocks.
        vec2 stoneP=vec2(urP.x,-urP.z);
        float rowQ=floor((stoneP.y-.02)*2.);
        vec2 cellQ=vec2(stoneP.x*2.+.5-.5*mod(rowQ,2.),(stoneP.y-.02)*2.);
        vec2 keyedQ=floor(cellQ);
        vec2 warpQ=vec2(urnoise(stoneP*8.7),urnoise(stoneP*8.7+vec2(13.1,8.3)))-.5;
        vec2 fracQ=fract(cellQ+warpQ*.038);
        vec2 edgeQ=min(fracQ,1.-fracQ);
        float rimQ=min(edgeQ.x,edgeQ.y);
        float aaQ=max(.004,max(fwidth(cellQ.x),fwidth(cellQ.y))*.47);
        float quayMortar=1.-smoothstep(.010-aaQ,.041+aaQ,rimQ);
        float blockQ=urhash(keyedQ);
        float stoneToneQ=urnoise(stoneP*2.6+keyedQ*.44);
        float wornQ=smoothstep(.25,.70,urnoise(stoneP*3.7+10.));
        diffuseColor.rgb*=mix(.87,1.09,blockQ)*mix(.91,1.05,stoneToneQ)*mix(.96,1.035,wornQ);
        diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.50,.48,.45),quayMortar*.88);
      `:''}
      ${brick?`
        // The side and back walls have the same masonry courses as the
        // original photographed front. Joint width is anti-aliased in 3D.
        if(abs(un.y)<.68){
          float row=floor(uvp.y/.13);
          vec2 q=vec2(uvp.x/.44 + .5*mod(row,2.),uvp.y/.13);
          vec2 f=abs(fract(q)-.5);
          vec2 w=max(fwidth(q),vec2(.012));
          float joint=max(smoothstep(.455-w.x,.49+w.x,f.x),smoothstep(.44-w.y,.49+w.y,f.y));
          float same=urhash(floor(q));
          float chipped=smoothstep(.35,.72,urnoise(uvp*14.));
          diffuseColor.rgb*=mix(.84,1.15,same)*mix(1.,.52,joint*(.69+.25*chipped));
          // Local weather at the street and wall bases, not screen darkness.
          float damp=(1.-smoothstep(.04,1.05,urP.y))*mix(.60,1.,moss);
          diffuseColor.rgb*=mix(1.,.79,damp*.60);
        }` : ''}
      ${name==='bark'?`float band=abs(sin(urP.y*36.+urnoise(urP.xz*13.)*1.6));diffuseColor.rgb*=mix(.66,1.18,smoothstep(.06,.6,band));`:''}
    `);
    // Distant static sunlight visibility comes from actual geometry rays.
    // The original live shadow map covers +/-8 units around the play board;
    // beyond it this baked scalar restores facade self-shadow and nearby
    // physical objects' cast shadows. In the submerged palette it is ignored.
    shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
      float urSunFactor=1.-.88*urShadow*(1.-urWet);
      reflectedLight.directDiffuse*=urSunFactor;reflectedLight.directSpecular*=urSunFactor;
    `);
    if(stone)shader.fragmentShader=shader.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
      // A small, world-space height perturbation on genuine geometric stone.
      // Fade when the stone grain is sub-pixel; never a camera vignette.
      float urGrainFade=1.-smoothstep(14.,46.,length(vViewPosition));
      float urRelief=(.0025*grain+.007*urnoise(uvp*7.6)${quay?'- .014*quayMortar':''})*urGrainFade;
      vec3 urDx=dFdx(-vViewPosition),urDy=dFdy(-vViewPosition);
      vec3 urR1=cross(urDy,normal),urR2=cross(normal,urDx);
      float urDet=dot(urDx,urR1)*faceDirection;
      vec3 urGrad=sign(urDet)*(urR1*dFdx(urRelief)+urR2*dFdy(urRelief));
      if(abs(urDet)>.0000001)normal=normalize(abs(urDet)*normal-urGrad);
    `);
  };
  return mat;
}
export function makeUrWorld(packet,board) {
  const {data,table,start,materialMaps}=packet, root=new T.Group(); root.name='Ur: complete physical court'; root.userData.fullOrbit=true;
  const mats=new Map(), geometry=[], materialArray=[], instanceMeshes=[], vegetation=[], staticCuts=[], hour={value:0}, wet={value:0};
  const spatial=createUrSpatial(root,board,geometry,instanceMeshes);
  const grainMap=grainTexture();
  const environment=makeUrEnvironment(root,hour,wet);
  let triangles=0, uniqueVertices=0;
  for(const m of table.meshes){
    const at=m.offsets, n=m.v, lo=m.lo, span=m.range;
    const src=new Uint16Array(data,start+at.p,n*3),pos=new Float32Array(n*3);
    for(let i=0;i<src.length;i++)pos[i]=lo[i%3]+span[i%3]*(src[i]/65535);
    const geo=new T.BufferGeometry();
    geo.setAttribute('position',new T.BufferAttribute(pos,3));
    geo.setAttribute('normal',new T.BufferAttribute(new Int8Array(data,start+at.n,n*3),3,true));
    geo.setAttribute('color',new T.BufferAttribute(new Uint8Array(data,start+at.c,n*3),3,true));
    geo.setAttribute('urSunOcclusion',new T.BufferAttribute(at.s==null?new Uint8Array(n):new Uint8Array(data,start+at.s,n),1,true));
    geo.setIndex(new T.BufferAttribute(m.wide?new Uint32Array(data,start+at.i,m.i):new Uint16Array(data,start+at.i,m.i),1));
    geo.computeBoundingSphere();
    if(m.instances&&/^(reed|frond)$/.test(m.mat)){
      const mx=new Float32Array(data,start+at.m,m.instances*16),v=environment.vegetation(m,geo,mx);
      if(v){triangles+=v.max;uniqueVertices+=v.vertices;geo.dispose();continue;}
    }
    let mat=mats.get(m.mat);if(!mat){mat=material(m.mat,wet,materialMaps,grainMap); mats.set(m.mat,mat);}
    let mesh;
    if(m.instances){
      const count=m.instances, mx=new Float32Array(data,start+at.m,count*16), matrix=new T.Matrix4();
      mesh=new T.InstancedMesh(geo,mat,count);
      // Reeds and palms have the same authored silhouette from every angle.
      // Their original all-world instance bounds span the entire landscape,
      // so the renderer could not discard the off-screen individual plants.
      // Keep one draw per material; compact just the actually in-view matrix
      // set after native camera aim. No reduced geometry or distance popping.
      const cull=/reed|frond/.test(m.mat), bounds=[];
      for(let i=0;i<count;i++){
        matrix.fromArray(mx,16*i);mesh.setMatrixAt(i,matrix);
        if(cull){const sphere=geo.boundingSphere.clone().applyMatrix4(matrix);sphere.radius+=.20;bounds.push(sphere);}
      }
      mesh.instanceMatrix.needsUpdate=true;mesh.computeBoundingSphere();instanceMeshes.push(mesh);
      if(cull){
        mesh.frustumCulled=false;mesh.instanceMatrix.setUsage(T.DynamicDrawUsage);
        // Lower only distant foliage whose narrow individual leaves project
        // below two pixels. Preserve every palm's original curved midrib
        // and alternating paired leaflets, all reed positions and every
        // near leaf. No billboard, draw distance cutoff or missing tree.
        const raw=geo.index.array, lowIndices=[], palm=m.mat==='frond', valid=palm?m.v===5500:m.v===512;
        if(valid)for(let i=0;i<raw.length;i+=3){
          const v=raw[i], local=v%250;
          const keep=palm?(local<100 || Math.floor((local-100)/10)%2===0):Math.floor(v/8)%2===0;
          if(keep)lowIndices.push(raw[i],raw[i+1],raw[i+2]);
        }
        let lowMesh=null;
        if(lowIndices.length&&lowIndices.length<raw.length){
          const lowGeo=new T.BufferGeometry();for(const [key,value] of Object.entries(geo.attributes))lowGeo.setAttribute(key,value);
          lowGeo.setIndex(new T.BufferAttribute(Uint16Array.from(lowIndices),1));lowGeo.boundingSphere=geo.boundingSphere.clone();
          lowMesh=new T.InstancedMesh(lowGeo,mat,count);lowMesh.frustumCulled=false;lowMesh.instanceMatrix.setUsage(T.DynamicDrawUsage);lowMesh.visible=false;lowMesh.count=0;lowMesh.castShadow=false;lowMesh.receiveShadow=true;lowMesh.name='Ur distant '+m.mat;lowMesh.userData.visualOnly=true;
          geometry.push(lowGeo);instanceMeshes.push(lowMesh);root.add(lowMesh);
        }
        vegetation.push({mesh,lowMesh,bounds,mx,previous:null,lowPrevious:null,triangles:m.i/3,lowTriangles:lowIndices.length/3,far:palm?46:30});
      }
    }else mesh=new T.Mesh(geo,mat);
    mesh.name='Ur geometry '+m.mat;
    mesh.receiveShadow=true;
    mesh.castShadow=!/reed|frond|bark|silt|mat|paved|paving|pitch|bundle/.test(m.mat);
    mesh.userData.visualOnly=true; root.add(mesh);geometry.push(geo);
    // Exact spatial draw ranges and independently compacted native prop/shadow sets.
    // The world packet and protected board/mosaic source arrays are untouched.
    spatial.register(m,mesh,geo,pos,packet);
    triangles+=m.i/3*Math.max(1,m.instances);uniqueVertices+=n;
  }
  materialArray.push(...mats.values());
  environment.finish();
  // Scene's original render uses one native board context, with the original
  // battle arena furniture/overlay and pick rays left entirely untouched.
  root.userData.stats={meshes:table.meshes.length,triangles,uniqueVertices};
  const frustum=new T.Frustum(), vp=new T.Matrix4();
  function prepare(C){
    C.updateMatrixWorld();vp.multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse);frustum.setFromProjectionMatrix(vp);
    let count=0,drawn=0,lowCount=0,cutTriangles=0;
    const changed=(previous,next)=>!previous||next.length!==previous.length||next.some((x,i)=>x!==previous[i]);
    function matrixSet(v,mesh,next,previous){
      if(!changed(previous,next))return previous;
      const buffer=mesh.instanceMatrix.array;
      for(let i=0;i<next.length;i++){const o=16*next[i];buffer.set(v.mx.subarray(o,o+16),16*i);}
      mesh.count=next.length;mesh.visible=!!next.length;mesh.instanceMatrix.needsUpdate=true;return next;
    }
    for(const v of vegetation){
      const next=[],far=[];for(let i=0;i<v.bounds.length;i++)if(frustum.intersectsSphere(v.bounds[i])){
        const d=v.bounds[i].center.distanceTo(C.position)-v.bounds[i].radius;
        (v.lowMesh&&d>v.far?far:next).push(i);
      }
      v.previous=matrixSet(v,v.mesh,next,v.previous);
      if(v.lowMesh)v.lowPrevious=matrixSet(v,v.lowMesh,far,v.lowPrevious);
      count+=next.length+far.length;lowCount+=far.length;drawn+=next.length*v.triangles+far.length*v.lowTriangles;
    }
    const spatialStats=spatial.prepare(C);
    root.userData.spatialBudget=spatialStats;
    cutTriangles=spatialStats.staticMain;
    const living=environment.prepare(C,frustum);
    root.userData.activeVegetation={...living,instances:count+living.instances,lowCount:lowCount+living.lowCount,triangles:drawn+living.triangles,staticTriangles:cutTriangles};
  }
  return {root,stats:root.userData.stats,prepare,
    update(t){hour.value=board.still?0:t;},
    setWet(below){wet.value=below?1:0; environment.setWet(below);},
    dispose(){for(const x of instanceMeshes)x.dispose();for(const x of geometry)x.dispose();for(const x of materialArray)x.dispose();environment.dispose();grainMap.dispose();root.clear();}
  };
}
