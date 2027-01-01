// Native Ur render budget: immutable authored meshes, conservative compact draw ranges.
// All original triangles and attributes remain in the packet; this only avoids
// submitting off-camera triangles (and, for FrontSide materials, back faces the
// GPU already discards). Independent light-frustum range keeps off-camera shadows.
// No silhouette deletion, camera projection, draw-distance cutoff, gameplay LOD,
// or modification to the exact board/mosaic/champion geometry.
import * as T from 'three';

const KEEP=/^(pale|lapis|shell|red)$/;
const FOLIAGE=/^(reed|frond)$/;
const MARGIN=.015;
const same=(a,b)=>!!a&&!!b&&a.length===b.length&&a.every((v,i)=>v===b[i]);

// Group exact source triangles in fixed spatial cells. Every group's box
// includes all of its triangles' vertices, not merely their centroids.
// Preserve original triangle order when compacting, including coplanar faces.
function clustered(pos, source, singleSided) {
  const n=source.length/3, groups=[], map=new Map(), member=new Uint32Array(n),
    planes=singleSided?new Float32Array(n*4):null;
  const ax=new T.Vector3(),bx=new T.Vector3(),cx=new T.Vector3(),u=new T.Vector3(),v=new T.Vector3(),nor=new T.Vector3();
  for(let i=0;i<n;i++){
    const k=i*3;
    ax.fromArray(pos,source[k]*3);bx.fromArray(pos,source[k+1]*3);cx.fromArray(pos,source[k+2]*3);
    // A two-unit cell is small around the board yet permits one draw per material.
    // All true vertices populate the bounds; long triangles remain conservative.
    const key=Math.floor((ax.x+bx.x+cx.x)/6)+','+Math.floor((ax.z+bx.z+cx.z)/6);
    let g=map.get(key);
    if(g===undefined){g=groups.length;map.set(key,g);groups.push(new T.Box3());}
    groups[g].expandByPoint(ax).expandByPoint(bx).expandByPoint(cx);member[i]=g;
    if(planes){
      nor.crossVectors(u.subVectors(bx,ax),v.subVectors(cx,ax));
      const length=nor.length();
      if(length>1e-12){
        nor.multiplyScalar(1/length);const p=i*4;
        planes[p]=nor.x;planes[p+1]=nor.y;planes[p+2]=nor.z;planes[p+3]=nor.dot(ax);
      }
    }
  }
  for(const b of groups)b.expandByScalar(MARGIN);
  return {groups,member,planes};
}

function writeStatic(v, frustum, destination, start, viewpoint, orient=true) {
  const {groups,member,planes,source,chosen}=v;
  for(let i=0;i<groups.length;i++)chosen[i]=frustum==null||frustum.intersectsBox(groups[i])?1:0;
  let off=start;
  const facing=orient&&planes!=null&&viewpoint!=null;
  // For orthographic view, the vector is the direction toward camera; for
  // perspective the plane equation uses the eye position. A positive margin
  // retains silhouette / numerical-border triangles, never a visible cut.
  const x=viewpoint?.x||0,y=viewpoint?.y||0,z=viewpoint?.z||0,ortho=viewpoint?.ortho||false;
  for(let i=0;i<member.length;i++){
    if(!chosen[member[i]])continue;
    if(facing){
      const p=i*4,d=planes[p]*x+planes[p+1]*y+planes[p+2]*z-(ortho?0:planes[p+3]);
      if(d < -MARGIN)continue;
    }
    const k=i*3;
    destination[off++]=source[k];destination[off++]=source[k+1];destination[off++]=source[k+2];
  }
  return off-start;
}

function copyMatrices(row, mesh, ids, previous) {
  if(same(ids,previous))return previous;
  const target=mesh.instanceMatrix.array;
  for(let i=0;i<ids.length;i++){const o=ids[i]*16;target.set(row.mx.subarray(o,o+16),i*16);}
  mesh.count=ids.length;mesh.visible=ids.length>0;
  mesh.instanceMatrix.clearUpdateRanges?.();
  if(ids.length){mesh.instanceMatrix.addUpdateRange?.(0,ids.length*16);mesh.instanceMatrix.needsUpdate=true;}
  return ids;
}

// Return a lane-local controller so foliage/water/material passes can compose
// independently. Only generated non-vegetation geometry with opaque, non-
// displacing materials is eligible. Additional future lights conservatively
// use the full source fallback instead of a guessed light-frustum.
export function createUrSpatial(root, board, geometry, instanceMeshes) {
  const statics=[],props=[],viewMat=new T.Matrix4(),shadowMat=new T.Matrix4(),inverse=new T.Matrix4(),
    worldVP=new T.Matrix4(),frustum=new T.Frustum(),shadowFrustum=new T.Frustum(),eye=new T.Vector3(),look=new T.Vector3();
  let beforeView=null,beforeShadow=null,shadowKnown=false,lightCamera=null,totals=null;

  function register(m, mesh, geo, pos, packet) {
    if(KEEP.test(m.mat)||FOLIAGE.test(m.mat)||!geo.index||
      mesh.material.transparent||mesh.material.displacementMap||mesh.material.wireframe)return;
    const source=geo.index.array;
    if(m.instances){
      if(m.instances<2)return;
      const mx=new Float32Array(packet.data,packet.start+m.offsets.m,m.instances*16);
      geo.computeBoundingBox();const matrix=new T.Matrix4(),bounds=[];
      for(let i=0;i<m.instances;i++)bounds.push(geo.boundingBox.clone().applyMatrix4(matrix.fromArray(mx,i*16)).expandByScalar(MARGIN));
      mesh.instanceMatrix.setUsage(T.DynamicDrawUsage);mesh.frustumCulled=false;
      const cast=mesh.castShadow;
      let shade=null;
      if(cast){
        mesh.castShadow=false;
        // A separate instance set permits light-frustum culling without
        // discarding off-camera shadow casters or uploading matrices mid-pass.
        const sg=new T.BufferGeometry();
        for(const [name,attr] of Object.entries(geo.attributes))sg.setAttribute(name,attr);
        sg.setIndex(geo.index);sg.boundingSphere=geo.boundingSphere?.clone()||null;
        sg.boundingBox=geo.boundingBox.clone();sg.setDrawRange(0,0);
        shade=new T.InstancedMesh(sg,mesh.material,m.instances);
        shade.name='Ur shadow-only '+m.mat;shade.castShadow=true;shade.receiveShadow=false;
        shade.frustumCulled=false;shade.userData.visualOnly=true;
        shade.instanceMatrix.setUsage(T.DynamicDrawUsage);
        // The exact same geometry appears only in shadow pass. Keep a full
        // fallback draw range for native lights; no main-pass pixels or tris.
        shade.onBeforeShadow=()=>sg.setDrawRange(0,source.length);
        shade.onAfterShadow=()=>sg.setDrawRange(0,0);
        root.add(shade);geometry.push(sg);instanceMeshes.push(shade);
      }
      props.push({mesh,shade,mx,bounds,previous:null,shadePrevious:null,triangles:source.length/3});
      return;
    }

    if(source.length<900)return;
    const oneSided=mesh.material.side===T.FrontSide;
    const row=clustered(pos,source,oneSided);
    mesh.frustumCulled=false;
    // Main and shadow ranges use one shared GPU index buffer. The third fixed
    // range retains exact geometry for an unexpected future shadow light.
    const cast=mesh.castShadow, len=source.length;
    const dynamic=new T.BufferAttribute(new source.constructor(len*(cast?3:1)),1).setUsage(T.DynamicDrawUsage);
    dynamic.array.set(source,0);
    if(cast){dynamic.array.set(source,len);dynamic.array.set(source,len*2);}
    geo.setIndex(dynamic);
    const v={mesh,geo,source,dynamic,...row,chosen:new Uint8Array(row.groups.length),cast,
      mainCount:len,shadowCount:len,mainStart:0,shadowStart:len,fullStart:len*2};
    if(cast){
      mesh.onBeforeShadow=(_r,_o,_cam,shadowCamera)=>{
        if(shadowKnown&&shadowCamera===lightCamera)geo.setDrawRange(v.shadowStart,v.shadowCount);
        else geo.setDrawRange(v.fullStart,len);
      };
      mesh.onAfterShadow=()=>geo.setDrawRange(v.mainStart,v.mainCount);
    }
    statics.push(v);
  }

  function prepare(C) {
    // The native arena is static but take its current world transform into
    // account, including during a camera transition/resize.
    root.updateWorldMatrix(true,false);
    C.updateMatrixWorld();
    worldVP.multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse);
    viewMat.multiplyMatrices(worldVP,root.matrixWorld);
    inverse.copy(root.matrixWorld).invert();
    eye.setFromMatrixPosition(C.matrixWorld).applyMatrix4(inverse);
    const viewpoint=C.isOrthographicCamera
      ?look.set(0,0,1).transformDirection(C.matrixWorld).transformDirection(inverse)
      :eye;
    viewpoint.ortho=!!C.isOrthographicCamera;
    const nextView=[...viewMat.elements,viewpoint.x,viewpoint.y,viewpoint.z,viewpoint.ortho];
    const changedView=!same(beforeView,nextView);
    if(changedView){frustum.setFromProjectionMatrix(viewMat);beforeView=nextView;}

    // Agora currently has one native casting sun. Update its camera exactly as
    // three.js does, with the live light and target before shadow rendering.
    // In unknown/multiple casting configurations, every instance is retained
    // in the shadow set; the static shadow hook falls back per light.
    const sun=board.sun;
    const active=!!sun?.castShadow&&!!sun.shadow?.camera;
    let other=false;
    if(active)board.S?.traverse(o=>{if(o!==sun&&o.isLight&&o.castShadow)other=true;});
    shadowKnown=active&&!other;
    lightCamera=shadowKnown?sun.shadow.camera:null;
    if(shadowKnown){
      sun.updateWorldMatrix(true,false);sun.target?.updateWorldMatrix(true,false);
      sun.shadow.updateMatrices(sun);
      shadowMat.multiplyMatrices(lightCamera.projectionMatrix,lightCamera.matrixWorldInverse).multiply(root.matrixWorld);
    }
    const nextShadow=shadowKnown?[...shadowMat.elements]:[null];
    const changedShadow=!same(beforeShadow,nextShadow);
    if(changedShadow){if(shadowKnown)shadowFrustum.setFromProjectionMatrix(shadowMat);beforeShadow=nextShadow;}
    if(!changedView&&!changedShadow&&totals)return totals;

    let staticMain=0,staticShadow=0,sourceTriangles=0,propMain=0,propShadow=0,propInstances=0,shadowInstances=0,clusters=0;
    for(const v of statics){
      const d=v.dynamic;
      if(changedView||changedShadow&&v.cast){
        d.clearUpdateRanges?.();
        if(changedView){
          v.mainCount=writeStatic(v,frustum,d.array,0,viewpoint,true);
          if(v.mainCount)d.addUpdateRange?.(0,v.mainCount);
        }
        if(changedShadow&&v.cast){
          v.shadowCount=writeStatic(v,shadowKnown?shadowFrustum:null,d.array,v.shadowStart,null,false);
          if(v.shadowCount)d.addUpdateRange?.(v.shadowStart,v.shadowCount);
        }
        if(!d.updateRanges||d.updateRanges.length)d.needsUpdate=true;
      }
      v.geo.setDrawRange(0,v.mainCount);
      // Keep true for a casting static even with no visible main triangles.
      // An off-camera object can still cast into the native play board.
      v.mesh.visible=v.cast||v.mainCount>0;
      staticMain+=v.mainCount/3;staticShadow+=v.cast?v.shadowCount/3:0;
      sourceTriangles+=v.source.length/3;clusters+=v.groups.length;
    }
    for(const row of props){
      if(changedView)row.previous=copyMatrices(row,row.mesh,row.bounds.map((b,i)=>frustum.intersectsBox(b)?i:-1).filter(i=>i>=0),row.previous);
      if(row.shade&&changedShadow)row.shadePrevious=copyMatrices(row,row.shade,row.bounds.map((b,i)=>!shadowKnown||shadowFrustum.intersectsBox(b)?i:-1).filter(i=>i>=0),row.shadePrevious);
      propInstances+=(row.previous?.length||0);shadowInstances+=(row.shadePrevious?.length||0);
      propMain+=(row.previous?.length||0)*row.triangles;propShadow+=(row.shadePrevious?.length||0)*row.triangles;
      sourceTriangles+=row.bounds.length*row.triangles;
    }
    totals={version:1,statics:statics.length,clusters,props:props.length,sourceTriangles,
      staticMain,staticShadow,propMain,propShadow,propInstances,shadowInstances,
      mainTriangles:staticMain+propMain,shadowTriangles:staticShadow+propShadow};
    return totals;
  }

  return {register,prepare};
}
