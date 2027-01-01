// Intrinsic texture bakes from Concord's existing real Blender materials.
// Data textures: world-space albedo ratios and signed height in real metres.
// This is not a lit screenshot, projected camera picture or billboard.
import * as T from 'three';
const maps = ['quay','brick','stone'];
const targets = new Set(['paving-flat','brick','blue','paved','damp','dry','trim']);
export function usesUrBakedMaterial(name){return targets.has(name);}
export async function prepareUrBakedMaterials(){
  const loader=new T.TextureLoader();
  const out=await Promise.all(maps.map(async key=>{
    const tex=await loader.loadAsync(new URL('./ur-baked-'+key+'.webp',import.meta.url).href);
    tex.name='Ur world-space '+key+' material bake';
    tex.colorSpace=T.NoColorSpace; tex.wrapS=tex.wrapT=key==='quay'?T.ClampToEdgeWrapping:T.RepeatWrapping;
    tex.minFilter=T.LinearMipmapLinearFilter;tex.magFilter=T.LinearFilter;tex.generateMipmaps=true;
    tex.flipY=true;tex.premultiplyAlpha=false;tex.anisotropy=4;
    tex.needsUpdate=true;return [key,tex];
  }));
  return Object.fromEntries(out);
}
export function makeUrBakedMaterial(name,wet,maps){
  const slab=name==='paved', quay=name==='paving-flat', brick=name==='brick'||name==='blue', blue=name==='blue';
  // Source texture recipe is intrinsic, independent of the actual ray-baked
  // ambient occlusion, existing vertex colours and dynamic unit shadows.
  // The rough opaque stone groups are matte dielectrics, not polished metal.
  // Retain bump relief, dynamic sun/hemi and native shadows, but avoid the
  // standard shader's view-dependent microfacet BRDF on these surfaces.
  // Glazed blue and protected pale/mosaic/precious materials stay PBR.
  const matte=!blue&&!slab;
  const props={name:'Ur '+name,vertexColors:true,color:slab||quay?0xf4ead9:0xffffff,flatShading:slab,side:T.FrontSide};
  const mat=matte?new T.MeshLambertMaterial(props):new T.MeshStandardMaterial({...props,
    roughness:quay?.84:blue?.72:brick?.90:name==='damp'?.81:.86,metalness:blue?.10:0});
  mat.customProgramCacheKey=()=>`ur360-world-bake-v2-${matte?'matte':'pbr'}-${name}`;
  mat.onBeforeCompile=shader=>{
    shader.uniforms.urWet=wet;
    shader.uniforms.urBake={value:maps[quay?'quay':brick?'brick':'stone']};
    shader.uniforms.urStoneBake={value:maps.stone};
    shader.vertexShader='varying vec3 urP; varying float urShadow; attribute float urSunOcclusion;\n'+shader.vertexShader;
    shader.vertexShader=shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
      vec4 urW=vec4(transformed,1.);
      #ifdef USE_INSTANCING
      urW=instanceMatrix*urW;
      #endif
      urP=(modelMatrix*urW).xyz; urShadow=urSunOcclusion;`);
    shader.fragmentShader='varying vec3 urP; varying float urShadow; uniform float urWet; uniform sampler2D urBake; uniform sampler2D urStoneBake;\n'+shader.fragmentShader;
    shader.fragmentShader=shader.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
      vec3 un=normalize(cross(dFdx(urP),dFdy(urP)));
      vec2 uvp=abs(un.y)>.6?urP.xz:(abs(un.x)>abs(un.z)?urP.zy:urP.xy);
      ${quay?`
      // Blender XY = Three X,-Z. One unique court atlas with exact physical extents.
      vec2 bakeUV=(vec2(urP.x,-urP.z)-vec2(-8.72,-13.))/vec2(17.44,22.);
      vec4 urSample=texture2D(urBake,bakeUV);`:brick?`
      // Mortar courses repeat in physical wall axes; horizontal ledges use actual stone.
      vec4 urSample=abs(un.y)>.68?
        texture2D(urStoneBake,uvp*.25):texture2D(urBake,uvp/vec2(4.4,2.6));`:`
      vec4 urSample=texture2D(urBake,uvp*.25);`}
      vec3 urTint=urSample.rgb*1.6;
      ${blue?`// Preserve existing deep blue/gold pigment and protected geometry.
      urTint=mix(vec3(dot(urTint,vec3(.3,.55,.15))),urTint,.28);`:''}
      diffuseColor.rgb*=urTint;
      ${brick?`diffuseColor.rgb*=mix(.87,1.,smoothstep(.04,1.05,urP.y));`:''}
    `);
    // Height relief is already authored and filtered in the RGBA bake. One texel
    // lookup per visible opaque stone fragment replaces numerous hash/noise calls.
    // Original derivative tangent frame remains, with gradual far-detail fade.
    shader.fragmentShader=shader.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
      float urGrainFade=1.-smoothstep(14.,46.,length(vViewPosition));
      float urRelief=(urSample.a-.5)*.05*urGrainFade;
      vec3 urDx=dFdx(-vViewPosition),urDy=dFdy(-vViewPosition);
      vec3 urR1=cross(urDy,normal),urR2=cross(normal,urDx);
      float urDet=dot(urDx,urR1)*faceDirection;
      vec3 urGrad=sign(urDet)*(urR1*dFdx(urRelief)+urR2*dFdy(urRelief));
      if(abs(urDet)>.0000001)normal=normalize(abs(urDet)*normal-urGrad);
    `);
    shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
      float urSunFactor=1.-.88*urShadow*(1.-urWet);
      reflectedLight.directDiffuse*=urSunFactor;reflectedLight.directSpecular*=urSunFactor;
    `);
  };
  return mat;
}
