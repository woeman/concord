// Offline browser-only evidence. Sample skinned vertices for the actual
// contact regions; no meshes, bones, simulation data or render transforms
// are changed. This is a finite-sample visual gap, never physics collision.
import {Vector3} from 'three';
const cache=new WeakMap(),limit=120;
function visible(m){for(let p=m;p;p=p.parent)if(p.visible===false)return false;return true}
function sampleVertices(figure,role){
 const old=cache.get(figure.body)||new Map();cache.set(figure.body,old);
 const key=role+(figure.modelKey||figure.cid),prev=old.get(key);if(prev)return prev;
 const parts=[];
 figure.body.traverse(mesh=>{
  if(!mesh.isSkinnedMesh||!mesh.geometry?.attributes?.skinIndex||!visible(mesh))return;
  const {skinIndex:ix,skinWeight:wt,position:pos}=mesh.geometry.attributes,bones=mesh.skeleton?.bones||[];
  const indices=[];
  for(let i=0;i<pos.count;i++){
   let weight=0;
   for(let k=0;k<4;k++){
    const bone=bones[ix.getComponent(i,k)]?.name||'';
    const valid=role==='torso'?/^(hips|head|spine(?:_\d+)?|chest|neck(?:_\d+)?|abd_[12])$/i.test(bone):
     role==='club'?/^club$/i.test(bone):role==='left'?/^hand_L$/i.test(bone):/^hand_R$/i.test(bone);
    if(valid)weight+=wt.getComponent(i,k);
   }
   if(weight>.55)indices.push(i);
  }
  if(indices.length){const stride=Math.max(1,Math.ceil(indices.length/limit));parts.push({mesh,indices:indices.filter((_,i)=>i%stride===0)})}
 });
 old.set(key,parts);return parts;
}
function points(figure,role){
 figure.g.updateMatrixWorld(true);const p=[];
 for(const {mesh,indices} of sampleVertices(figure,role))if(visible(mesh)){
  for(const i of indices){const q=mesh.getVertexPosition(i,new Vector3()).applyMatrix4(mesh.matrixWorld);if([q.x,q.y,q.z].every(Number.isFinite))p.push(q)}
 }
 return p;
}
const xyz=v=>v?{x:v.x,y:v.y,z:v.z}:null;
export function surfaceContact(actor,target){
 if(!actor?.body||!target?.body||actor.dead||target.dead)return null;
 const torso=points(target,'torso'),result={torsoSamples:torso.length,regions:{}};
 if(!torso.length)return result;
 for(const role of ['club','left','right']){
  const source=points(actor,role);let gap=Infinity,a=null,b=null;
  for(const s of source)for(const t of torso){const d=s.distanceToSquared(t);if(d<gap){gap=d;a=s;b=t}}
  result.regions[role]={samples:source.length,gap:Number.isFinite(gap)?Math.sqrt(gap):null,actorPoint:xyz(a),targetPoint:xyz(b)};
 }
 return result;
}
