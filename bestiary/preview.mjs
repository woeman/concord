// A single on-demand real GLB viewer. No battle, no simulation, no music.
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
function disposeTree(root){
 const geometries=new Set(),materials=new Set(),textures=new Set();
 root?.traverse(o=>{if(o.geometry)geometries.add(o.geometry);for(const m of [o.material].flat())if(m){materials.add(m);for(const v of Object.values(m))if(v?.isTexture)textures.add(v)}});
 for(const t of textures)t.dispose();for(const m of materials)m.dispose();for(const g of geometries)g.dispose();
}
export function createPreview(box){
 const status=box.querySelector('.preview-status');
 const renderer=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'});
 renderer.setPixelRatio(Math.min(1.5,window.devicePixelRatio||1));renderer.outputColorSpace=T.SRGBColorSpace;
 renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.20;
 renderer.domElement.setAttribute('aria-label','Interactive three-dimensional champion model');renderer.domElement.setAttribute('role','img');box.prepend(renderer.domElement);
 const scene=new T.Scene(),camera=new T.PerspectiveCamera(37,1,.05,100);camera.position.set(3.5,2.1,4.4);camera.lookAt(0,1.25,0);
 scene.add(new T.HemisphereLight(0xb8cce1,0x443420,2.25));
 for(const [color,power,pos] of [[0xffd5a0,3,[3,4,5]],[0x91bbf1,2.2,[-4,2,-3]],[0xffba6b,1.1,[0,4,-4]]]){const light=new T.DirectionalLight(color,power);light.position.set(...pos);scene.add(light)}
 const floor=new T.Mesh(new T.CircleGeometry(1.55,64),new T.MeshBasicMaterial({color:0x51412f,transparent:true,opacity:.26,depthWrite:false}));
 floor.rotation.x=-Math.PI/2;floor.position.y=-.025;scene.add(floor);
 const pivot=new T.Group();scene.add(pivot);
 const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder),abort=new AbortController(),clock=new T.Clock();
 let disposed=false,frame=0,model=null,mixer=null,action=null,clip='',meshes=0,url='',playing=!matchMedia('(prefers-reduced-motion:reduce)').matches,drag=null,yaw=-.15,dirty=true;
 function size(){if(disposed)return;const w=Math.max(1,box.clientWidth),h=Math.max(1,box.clientHeight);renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();if(model)renderer.render(scene,camera)}
 const resize=new ResizeObserver(size);resize.observe(box);
 const rotate=x=>{yaw+=x;pivot.rotation.y=yaw;dirty=true};
 const draw=()=>{if(disposed)return;frame=requestAnimationFrame(draw);const dt=Math.min(.05,clock.getDelta());if(document.hidden||!model)return;if(playing&&mixer){mixer.update(dt);dirty=true}if(dirty){renderer.render(scene,camera);dirty=false}};
 renderer.domElement.addEventListener('pointerdown',e=>{drag=e.clientX;try{renderer.domElement.setPointerCapture(e.pointerId)}catch{}});
 renderer.domElement.addEventListener('pointermove',e=>{if(drag===null)return;rotate((e.clientX-drag)*.009);drag=e.clientX});
 for(const event of ['pointerup','pointercancel','lostpointercapture'])renderer.domElement.addEventListener(event,()=>drag=null);
 async function load(uri){
  url=uri;status.hidden=false;
  try{
   const response=await fetch(uri,{signal:abort.signal});if(!response.ok)throw Error('Model HTTP '+response.status);const buffer=await response.arrayBuffer();
   if(disposed)return;
   const gltf=await loader.parseAsync(buffer,new URL('.',uri).href);
   if(disposed){disposeTree(gltf.scene);return}
   model=gltf.scene;model.updateMatrixWorld(true);
   const bounds=new T.Box3().setFromObject(model);if(bounds.isEmpty())throw Error('Model geometry missing');
   const dimensions=bounds.getSize(new T.Vector3()),mid=bounds.getCenter(new T.Vector3()),span=Math.max(dimensions.x,dimensions.y,dimensions.z);
   if(!Number.isFinite(span)||span<=0)throw Error('Model bounds unavailable');
   // Normalize the displayed miniature only, not its actual combat rig.
   const fit=2.6/span,holder=new T.Group();holder.add(model);holder.scale.setScalar(fit);holder.position.set(-mid.x*fit,-bounds.min.y*fit,-mid.z*fit);pivot.add(holder);pivot.rotation.y=yaw;const cy=dimensions.y*fit/2;camera.position.set(3.5,cy+1.18,4.4);camera.lookAt(0,cy,0);dirty=true;
   meshCount();
   const actual=gltf.animations.find(c=>/idle|stand|rest/i.test(c.name));if(actual){clip=actual.name;mixer=new T.AnimationMixer(model);action=mixer.clipAction(actual);action.play()}
   status.hidden=true;size();frame=requestAnimationFrame(draw);
  }catch(error){if(disposed||error.name==='AbortError')return;status.hidden=false;status.textContent='Model unavailable on this device. Use Painting.';throw error}
 }
 function meshCount(){meshes=0;model?.traverse(o=>{if(o.isMesh)meshes++})}
 function stop(){if(disposed)return;disposed=true;abort.abort();cancelAnimationFrame(frame);resize.disconnect();action?.stop();mixer?.stopAllAction();disposeTree(model);disposeTree(floor);renderer.dispose();renderer.forceContextLoss();renderer.domElement.remove()}
 return {load,stop,toggle(){playing=!playing;return playing},control(cmd){if(cmd==='reset'){yaw=-.15;pivot.rotation.y=yaw;dirty=true}else rotate(cmd==='left'?-.32:.32)},state:()=>({loaded:!!model,meshes,clip,url,playing,yaw,contexts:box.querySelectorAll('canvas').length})};
}
