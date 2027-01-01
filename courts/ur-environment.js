// Ur's physical river and date palms. Independent native world module;
// no screen-space photo, second scene renderer, reflection render pass or game rules.
import * as T from 'three';
const clamp=(a,l=0,h=1)=>Math.max(l,Math.min(h,a));
const tau=Math.PI*2;
const vec=(a,i)=>new T.Vector3(a[i*3],a[i*3+1],a[i*3+2]);
function foliageTexture(){
  // Original date palms have narrow paired, tapering leaflets. Bake 29 pairs
  // into a small translucent foliage cutout on each genuinely curved WORLD-
  // space frond (not a camera-facing tree card). Mips retain the silhouette.
  const c=document.createElement('canvas');c.width=512;c.height=128;
  const ctx=c.getContext('2d');const W=c.width,H=c.height;
  ctx.clearRect(0,0,W,H);
  ctx.lineCap='round';ctx.strokeStyle='#d3bd74';ctx.lineWidth=3.7;
  ctx.beginPath();ctx.moveTo(2,H*.50);ctx.lineTo(W-4,H*.50);ctx.stroke();
  for(let i=0;i<29;i++)for(const side of [-1,1]){
    const t=.035+i*.031, base=t*W+1.1*Math.sin(i*4.1+side), n=side*(H*(.45+.038*Math.sin(i*2.7+side))),tip=base+W*(.075+.018*Math.sin(i*1.1));
    const midY=H*.5;const v=clamp(1-t,.2,1),k=232+12*Math.sin(i*2.17+side*1.7);
    const r=Math.round(k),g=Math.min(255,Math.round(k*(1.00+.04*v))),b=Math.round(k*(.75+.13*v));
    ctx.fillStyle=`rgb(${r},${g},${b})`;ctx.beginPath();ctx.moveTo(base-2,midY-side*2);ctx.quadraticCurveTo(base+6,midY+n*.35,tip-10,midY+n*.81);ctx.lineTo(tip,midY+n);ctx.quadraticCurveTo(tip-7,midY+n*.61,base+19,midY+n*.32);ctx.lineTo(base+8,midY+side*2);ctx.closePath();ctx.fill();
    // Narrow sunlit midvein stays on the leaflet surface.
    ctx.strokeStyle='rgba(237,225,154,.49)';ctx.lineWidth=.85;
    ctx.beginPath();ctx.moveTo(base+3,midY);ctx.quadraticCurveTo(base+15,midY+n*.4,tip-2,midY+n*.95);ctx.stroke();
  }
  const a=new T.CanvasTexture(c);a.colorSpace=T.SRGBColorSpace;a.minFilter=T.LinearMipmapLinearFilter;a.magFilter=T.LinearFilter;a.generateMipmaps=true;return a;
}
function finishGeo(pos,col,uv,indices){
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(col,3));
  if(uv)g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(indices);g.computeVertexNormals();g.computeBoundingSphere();return g;
}
// Preserve each of the 22 authored frond midrib curves, including all azimuths,
// the same palm transforms, the 3D crown envelope and paired leaflet directions.
// The envelope is sampled from that frond's actual old geometric leaflet tips.
// A slightly denser crown reproduces the 46×58 original render's leafy appearance
// without the cost of individually tessellating thousands of sub-pixel leaves.
function palmRibbon(geo,sections){
  const src=geo.attributes.position.array,old=geo.attributes.color;const pos=[],col=[],uv=[],idx=[];
  for(let f=0;f<22;f++){
    const off=f*250, P=[];
    for(let i=0;i<25;i++)P.push(vec(src,off+4*i).lerp(vec(src,off+4*i+1),.5));
    P.push(vec(src,off+98).lerp(vec(src,off+99),.5));
    const side=vec(src,off+1).sub(vec(src,off)).normalize();
    const widths=[];
    for(let k=0;k<15;k++){
      const t=.1+.9*k/15,n=t*25,i=Math.min(24,Math.floor(n)),p=P[i].clone().lerp(P[i+1],n-i);
      const tipL=vec(src,off+100+k*10+4),tipR=vec(src,off+100+k*10+9);
      const left=Math.max(Math.abs(tipL.clone().sub(p).dot(side)),.02),right=Math.max(Math.abs(tipR.clone().sub(p).dot(side)),.02);
      widths.push([left,right]);
    }
    const base=pos.length/3;
    for(let row=0;row<=sections;row++){
      const t=row/sections,s=t*25,i=Math.min(24,Math.floor(s)),p=P[i].clone().lerp(P[i+1],s-i);
      const k=clamp((t-.1)/.9*15,0,14),j=Math.floor(k),w=widths[j],wNext=widths[Math.min(14,j+1)],envelope=Math.min(1,t/.10,(1-t)/.14);
      const wl=(w[0]+(wNext[0]-w[0])*(k-j))*1.065*Math.max(.045,envelope),wr=(w[1]+(wNext[1]-w[1])*(k-j))*1.065*Math.max(.045,envelope);
      const tangent=P[Math.min(25,i+1)].clone().sub(P[Math.max(0,i-1)]).normalize();const up=side.clone().cross(tangent).normalize();if(up.y<0)up.multiplyScalar(-1);
      // A shallow chevron cross-section catches light in a real 3D sheet.
      const edgeBend=.10*Math.max(wl,wr), left=p.clone().addScaledVector(side,-wl).addScaledVector(up,-edgeBend),right=p.clone().addScaledVector(side,wr).addScaledVector(up,-edgeBend);
      const rr=old.getX(off+4*i),gg=old.getY(off+4*i),bb=old.getZ(off+4*i),shade=.73+.22*Math.sin(f*1.7)+.19*t;
      for(const [j,v] of [left,p,right].entries()){
        pos.push(...v.toArray());uv.push(t,j*.5);const edge=j===1?1.06:.95;
        col.push(clamp((rr*1.14+.018)*shade*edge),clamp((gg*1.32+.023)*shade*edge),clamp((bb*.91+.010)*shade*edge));
      }
      if(row){const a=base+(row-1)*3,b=base+row*3;idx.push(a,a+1,b+1,a,b+1,b,a+1,a+2,b+2,a+1,b+2,b+1);}
    }
  }
  return finishGeo(pos,col,uv,idx);
}
function reedRibbon(geo,rows){
  const src=geo.attributes.position.array,old=geo.attributes.color;const pos=[],col=[],idx=[];
  for(let f=0;f<64;f++){
    const base=pos.length/3;const off=f*8;
    // Keep the base, bend, and tip of EVERY source reed; widen the very thin
    // blades a little so they read at real phone dimensions instead of flicker.
    const age=.67+.42*(.5+.5*Math.sin(f*9.21));
    for(let k=0;k<rows.length;k++){
      const j=rows[k],a=vec(src,off+j*2),b=vec(src,off+j*2+1),mid=a.clone().lerp(b,.5);
      const stretch=rows.length===2?2.40:2.20;
      for(const v of [a,b]){v.sub(mid).multiplyScalar(stretch).add(mid);pos.push(...v.toArray());
        const edge=.34+.66*j/3; // shade at wet roots, pale old tips
        col.push(clamp((old.getX(off+j*2)*.90+.009)*age*edge),clamp((old.getY(off+j*2)*.98+.013)*age*edge),clamp((old.getZ(off+j*2)*.71+.002)*age*edge));}
      if(k){const n=base+(k-1)*2,m=base+k*2;idx.push(n,n+1,m+1,n,m+1,m);}
    }
  }
  return finishGeo(pos,col,null,idx);
}
function vegetationMaterial(map,hour){
  const m=new T.MeshLambertMaterial({name:map?'Ur sunlit date fronds':'Ur reeds',vertexColors:true,side:T.DoubleSide,map,alphaTest:map?.21:0,
    emissive:map?0x1f3012:0x14210d,emissiveIntensity:map?.13:.08});
  // A gentle motion of the tips only, bounded within the conservative cull
  // sphere. hour=0 during reduced motion. No vertex animation on the trunks.
  m.customProgramCacheKey=()=>`ur-natural-vegetation-${map?'palm':'reed'}`;
  m.onBeforeCompile=s=>{s.uniforms.urHour=hour;s.vertexShader='uniform float urHour;\n'+s.vertexShader;
    s.vertexShader=s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
      #ifdef USE_INSTANCING
      vec3 urAt=instanceMatrix[3].xyz;
      float urFlow=sin(urHour*.82+urAt.x*.43+urAt.z*.17)-sin(urAt.x*.43+urAt.z*.17);
      float urTip=${map?'uv.x*uv.x':'clamp(position.y+.20,0.,1.)'};
      transformed.x+=urFlow*urTip*${map?'.027':'.045'};
      transformed.z+=urFlow*urTip*.018;
      #endif
    `);};return m;
}
function noiseTexture(){
  // Tileable derivative/height data. Two differently scaled and rotated taps
  // supply layers of animated ripple normals rather than evaluating 12 FBM
  // calls (and ~48 sin hashes) in each water fragment or rendering a reflection.
  const n=128,raw=new Uint8Array(n*n*4),waves=[[1,2,.37,.71],[2,-1,.30,2.15],[3,5,.16,3.9],[-4,3,.21,4.8],[6,2,.08,.34],[3,-9,.06,5.32],[-8,7,.047,1.12],[14,6,.027,2.2],[11,-14,.018,.8]];
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){
    let dx=0,dz=0,h=0;
    for(const [a,b,w,phase] of waves){const q=(a*x+b*y)/n*tau+phase,c=Math.cos(q)*w;dx+=c*a;dz+=c*b;h+=Math.sin(q)*w;}
    const o=(y*n+x)*4;raw[o]=Math.round(clamp(.5+dx*.15)*255);raw[o+1]=Math.round(clamp(.5+dz*.15)*255);raw[o+2]=Math.round(clamp(.5+h*.38)*255);raw[o+3]=255;
  }
  const t=new T.DataTexture(raw,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.needsUpdate=true;return t;
}
// Sparse reflection atlas constructed from physical authored placements rather
// than a screenshot. Each channel is an occupancy proxy at the approximate
// height of the relevant geometry (low boat hulls, stone, upper palm crowns).
// Sample with the reflected world ray, not the camera's image coordinates.
// This is an economical, stylized static reflection, not a perfect mirror.
function reflectionTexture(palms,reeds){
  const N=512,extent=112,raw=new Uint8Array(N*N*4),step=extent/N;
  const mark=(x,z,rx,rz,angle,channel,amount,soft=.3)=>{
    const R=Math.max(rx,rz)+step, x0=Math.max(0,Math.floor((x-R+extent*.5)/step)),x1=Math.min(N-1,Math.ceil((x+R+extent*.5)/step)),z0=Math.max(0,Math.floor((z-R+extent*.5)/step)),z1=Math.min(N-1,Math.ceil((z+R+extent*.5)/step)),c=Math.cos(angle),s=Math.sin(angle);
    for(let iy=z0;iy<=z1;iy++)for(let ix=x0;ix<=x1;ix++){
      const dx=(ix+.5)*step-extent*.5-x,dz=(iy+.5)*step-extent*.5-z;
      const u=(dx*c+dz*s)/rx,v=(-dx*s+dz*c)/rz;
      const d=Math.hypot(u,v),w=clamp((1-d)/soft),o=(iy*N+ix)*4+channel;
      raw[o]=Math.max(raw[o],Math.round(amount*w*255));
    }
  };
  // Exact source boat centres/length/turn from courts/build/ur.py. Their
  // reflection and current rings sit at the physical hull, not at screen x/y.
  const boats=[[-10.6,1,1.52,5],[-12.3,5.6,1.15,4.4],[10.7,-.4,1.62,5],[13.2,9.3,.35,4.6],[6.4,13.4,.12,4.4],[-7.6,12.6,-.25,4.8],[22,21,.5,4.6],[30,12,.1,5],[-14.5,-3.4,1.7,4.8],[13.6,-5.4,1.3,4.6]];
  // R=profile of actual upturned hulls; A=static shore/contact shadow.
  for(const [x,y,a,l] of boats){
    mark(x,-y,l*.54,.76,-a,0,.98,.25);
    mark(x+.22,-y-.32,l*.56,.82,-a,3,.88,.53);
  }
  // Wet quay boundary, in native world metres, following the authored
  // paving-flat bounds and causeway. Small irregular depth/shore variation
  // is painted into the existing world atlas, not a separate card or pass.
  const xMin=Math.floor(N*(.5-30/extent)),xMax=Math.ceil(N*(.5+30/extent));
  const zMin=Math.floor(N*(.5-29/extent)),zMax=Math.ceil(N*(.5+24/extent));
  for(let iy=zMin;iy<zMax;iy++)for(let ix=xMin;ix<xMax;ix++){
    const x=(ix+.5)*step-extent*.5,z=(iy+.5)*step-extent*.5;
    const cut=(a,b,c,d)=>Math.max(Math.abs(x-a)-b,Math.abs(z-c)-d);
    const d=Math.min(cut(0,8.72,2.,11),cut(0,2.50,-13.2,4.7));
    const wav=.10*Math.sin(x*1.76+z*.71)+.09*Math.sin(z*2.81-x*1.3);
    const shallow=clamp(1-Math.max(0,d+wav)/1.9);
    const rim=clamp(1-Math.max(0,d+wav)/.65);
    const o=(iy*N+ix)*4+3;
    raw[o]=Math.max(raw[o],Math.round(255*(.32*shallow+.22*rim)));
  }
  // Ziggurat/landing footprints are world-aligned and fixed in source. This
  // low-cost broad faceted reflection deliberately softens under wave normals.
  for(const [x,z,rx,rz] of [[0,-29.4,20,5.5],[0,-34.5,12,5.9],[0,-40.8,7,5.3],[0,-21,5.4,1.7],[0,24,6.5,4.1]])mark(x,z,rx,rz,0,1,.87,.5);
  // Approximate physically cast palm/reed silhouettes into the same texture
  // using the dry court's unchanged authored sun position (-10,8,15.2).
  // This is a static occlusion tint on WATER only, not a shadow map/render.
  for(const p of palms){
    mark(p.x,p.z,p.r*.95,p.r*.95,0,2,.82,.55);
    mark(p.x,p.z,.24,.24,0,0,.55,.55);mark(p.x,p.z,.70,.70,0,3,.65,.62);
    const sx=p.x+1.25*p.y,sz=p.z-1.90*p.y;
    // Fine radial crown shape instead of a conspicuous opaque disc.
    for(let j=0;j<9;j++){
      const angle=j*tau/9+p.x*.27;
      mark(sx+Math.cos(angle)*p.r*.43,sz+Math.sin(angle)*p.r*.53,p.r*.78,p.r*.22,angle,3,.54,.50);
    }
  }
  for(const p of reeds){
    mark(p.x,p.z,p.r*.84,p.r*.84,0,3,.79,.63);
    mark(p.x+.47,p.z-.72,p.r*.91,p.r*.55,-.99,3,.58,.55);
  }
  const t=new T.DataTexture(raw,N,N);t.wrapS=t.wrapT=T.ClampToEdgeWrapping;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.needsUpdate=true;return t;
}
const WVERT=`varying vec3 p; void main(){vec4 w=modelMatrix*vec4(position,1.);p=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const WFRAG=`uniform float hour;uniform sampler2D ripple,reflectMap;varying vec3 p;
vec4 objects(vec2 q){vec2 u=q/112.+.5;vec2 e=abs(u-.5);return texture2D(reflectMap,u)*(1.-smoothstep(.46,.5,max(e.x,e.y)));}
void main(){
  vec2 q=p.xz;vec3 see=normalize(cameraPosition-p);float d=length(cameraPosition-p);
  vec4 a=texture2D(ripple,q*.155+hour*vec2(.0048,-.0029));
  vec2 rotated=vec2(dot(q,vec2(.81,.586)),dot(q,vec2(-.586,.81)));
  vec4 b=texture2D(ripple,rotated*.52+hour*vec2(-.011,.008));
  vec2 n=((a.rg-.5)*.24+(b.rg-.5)*.11)*(1.-.6*smoothstep(29.,92.,d));
  vec3 up=normalize(vec3(n.x,1.,n.y)),refl=reflect(-see,up);
  float facing=clamp(dot(see,up),0.,1.);float fresnel=.12+.77*pow(1.-facing,4.);
  vec3 water=mix(vec3(.005,.014,.020),vec3(.014,.034,.041),clamp(a.b*.77+b.b*.23,0.,1.));
  vec3 reflectedSky=mix(vec3(.21,.127,.165),vec3(.045,.071,.135),smoothstep(-.05,.85,refl.y));
  vec2 rise=refl.xz/max(.18,refl.y);
  float hull=objects(q+rise*.34+n*.40).r;
  float quay=objects(q+rise*2.20+n*.75).g;
  float crown=objects(q+rise*5.6+n*1.3).b;
  reflectedSky=mix(reflectedSky,vec3(.13,.095,.068),quay*.57);
  reflectedSky=mix(reflectedSky,vec3(.031,.059,.030),crown*.74);
  reflectedSky=mix(reflectedSky,vec3(.013,.017,.012),hull*.85);
  vec3 c=mix(water,reflectedSky,fresnel);
  // Low rolling silver facets and warm sky colour, no neon bands.
  vec3 sun=normalize(vec3(-.50,.40,.76));
  c+=vec3(.70,.46,.23)*pow(max(dot(refl,sun),0.),38.)*.49;
  float wave=smoothstep(.68,.86,a.b*.78+b.b*.22)*(.34+.66*smoothstep(.24,.76,b.b));
  c+=vec3(.039,.051,.061)*wave*(1.-smoothstep(24.,75.,d));
  // Mooring disturbance/small rings, driven from actual boat footprints.
  // A boat is stationary here, so do not show a moving ship's long V-wake.
  vec4 surface=objects(q);
  float nearBoat=surface.r;
  float scallop=smoothstep(.49,.70,b.b+.18*a.b)*smoothstep(.10,.55,nearBoat)*(1.-smoothstep(.72,.99,nearBoat));
  c+=vec3(.125,.099,.054)*scallop*.44;
  // Layer subdued wet silt/reflected foliage at actual contact zones; this
  // makes a sheltered channel read as depth rather than flat gray-blue.
  c*=mix(vec3(1.),vec3(.21,.31,.36),surface.a*.86);
  c+=vec3(.012,.015,.009)*surface.a*(a.b*.45+b.b*.55);
  c=mix(c,vec3(.32,.245,.247),smoothstep(55.,120.,d)*.76);
  gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
}`;
// Draw the atmosphere last at the far depth; foreground geometry writes depth
// first. This preserves its world-space ray while preventing sky and water
// fragment programs from shading pixels already hidden by real geometry.
const SKYVERT=`varying vec3 p; void main(){vec4 w=modelMatrix*vec4(position,1.);p=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;gl_Position.z=gl_Position.w*.999999;}`;
const SKYFRAG=`uniform float hour,wet;uniform sampler2D ripple;varying vec3 p;
void main(){
  vec3 ray=normalize(p-cameraPosition);float y=max(0.,ray.y);
  vec3 clear=mix(vec3(.39,.293,.287),vec3(.145,.192,.30),smoothstep(.02,.80,y));
  vec2 w=ray.xz/max(.10,ray.y+.20);
  float a=texture2D(ripple,w*.24+hour*vec2(.0013,-.0009)).b*.73+texture2D(ripple,w*.63+hour*.0008).b*.27;
  vec3 cloud=mix(vec3(.32,.27,.31),vec3(.64,.47,.39),smoothstep(.32,.70,a));
  clear=mix(clear,cloud,smoothstep(.40,.73,a)*smoothstep(.02,.23,y)*.69);
  vec3 sun=normalize(vec3(-.50,.40,.76));clear+=vec3(.35,.17,.07)*pow(max(0.,dot(sun,ray)),23.);
  vec3 below=mix(vec3(.022,.10,.12),vec3(.075,.25,.26),smoothstep(0.,.8,y));
  gl_FragColor=vec4(mix(clear,below,wet),1.);
  #include <colorspace_fragment>
}`;
export function makeUrEnvironment(root,hour,wet){
  const maps=[],mats=[],geos=[],meshes=[],groups=[],palms=[],reeds=[];
  const frondMap=foliageTexture(),ripple=noiseTexture();maps.push(frondMap,ripple);
  const palmMat=vegetationMaterial(frondMap,hour),reedMat=vegetationMaterial(null,hour);mats.push(palmMat,reedMat);
  let water=null,sourceTri=0,optimizedTri=0;const matrix=new T.Matrix4();
  function vegetation(m,geo,mx){
    const isPalm=m.mat==='frond'&&m.v===5500,isReed=m.mat==='reed'&&m.v===512;if(!isPalm&&!isReed)return null;
    const levels=isPalm?[palmRibbon(geo,10),palmRibbon(geo,5)]:[reedRibbon(geo,[0,1,2,3]),reedRibbon(geo,[0,2,3]),reedRibbon(geo,[0,3])], count=m.instances;
    const instances=[],bounds=[];
    for(let i=0;i<count;i++){
      matrix.fromArray(mx,16*i);const s=geo.boundingSphere.clone().applyMatrix4(matrix);s.radius+=.25;bounds.push(s);
      const p=new T.Vector3().setFromMatrixPosition(matrix);(isPalm?palms:reeds).push({x:p.x,y:p.y,z:p.z,r:s.radius});
    }
    for(const [i,g] of levels.entries()){
      const obj=new T.InstancedMesh(g,isPalm?palmMat:reedMat,count);obj.name=`Ur ${isPalm?'date palm':'reed'} world ribbons ${i}`;
      obj.instanceMatrix.setUsage(T.DynamicDrawUsage);obj.frustumCulled=false;obj.count=0;obj.visible=false;
      obj.castShadow=false;obj.receiveShadow=false;obj.userData.visualOnly=true;root.add(obj);geos.push(g);meshes.push(obj);
      instances.push({obj,previous:null,tri:g.index.count/3});
    }
    const original=m.i/3*count,max=instances[0].tri*count;
    groups.push({isPalm,instances,bounds,mx});sourceTri+=original;optimizedTri+=max;return {max,vertices:levels.reduce((sum,g)=>sum+g.attributes.position.count,0)};
  }
  function finish(){
    const reflect=reflectionTexture(palms,reeds);maps.push(reflect);
    const waterGeo=new T.PlaneGeometry(240,240).rotateX(-Math.PI/2);geos.push(waterGeo);
    const waterMat=new T.ShaderMaterial({name:'Ur river ripples and moorings',vertexShader:WVERT,fragmentShader:WFRAG,uniforms:{hour,ripple:{value:ripple},reflectMap:{value:reflect}},toneMapped:false});mats.push(waterMat);
    water=new T.Mesh(waterGeo,waterMat);water.position.y=-.10;water.name='Ur river surface';water.renderOrder=100;root.add(water);
    const skyGeo=new T.SphereGeometry(112,24,14);geos.push(skyGeo);
    const skyMat=new T.ShaderMaterial({name:'Ur full sky',vertexShader:SKYVERT,fragmentShader:SKYFRAG,uniforms:{hour,wet,ripple:{value:ripple}},side:T.BackSide,depthWrite:false,toneMapped:false});mats.push(skyMat);
    const sky=new T.Mesh(skyGeo,skyMat);sky.frustumCulled=false;sky.renderOrder=200;sky.name='Ur surrounding sky';root.add(sky);
    root.userData.environmentStats={sourceFoliageTriangles:sourceTri,optimizedMaxFoliageTriangles:optimizedTri,palmCount:palms.length,reedClumpCount:reeds.length,textures:3,rawTextureBytes:512*128*4+128*128*4+512*512*4};
  }
  function prepare(C,frustum){
    let count=0,lowCount=0,triangles=0,byLod=[0,0,0],bySpecies={palms:0,reeds:0};
    for(const g of groups){
      const next=g.instances.map(()=>[]);
      for(let i=0;i<g.bounds.length;i++)if(frustum.intersectsSphere(g.bounds[i])){
        const d=g.bounds[i].center.distanceTo(C.position)-g.bounds[i].radius;
        // All plants stay on their original physical transform. The distance
        // only changes the number of segments across that curved world ribbon.
        const j=g.isPalm?(d>34?1:0):(d>42?2:d>19?1:0);next[j].push(i);count++;if(j)lowCount++;byLod[j]++;bySpecies[g.isPalm?'palms':'reeds']++;
      }
      for(let j=0;j<next.length;j++){
        const {obj,tri,previous}=g.instances[j],a=next[j];triangles+=a.length*tri;
        if(!previous||a.length!==previous.length||a.some((x,i)=>x!==previous[i])){
          const buf=obj.instanceMatrix.array;
          for(let i=0;i<a.length;i++){const at=a[i]*16;buf.set(g.mx.subarray(at,at+16),i*16);}
          obj.count=a.length;obj.visible=!!a.length;obj.instanceMatrix.clearUpdateRanges?.();if(a.length)obj.instanceMatrix.addUpdateRange?.(0,a.length*16);obj.instanceMatrix.needsUpdate=true;g.instances[j].previous=a;
        }
      }
    }
    return {instances:count,lowCount,triangles,byLod,bySpecies};
  }
  return {vegetation,finish,prepare,setWet(below){if(water)water.visible=!below;},dispose(){for(const m of meshes)m.dispose();for(const g of geos)g.dispose();for(const m of mats)m.dispose();for(const t of maps)t.dispose();}};
}
