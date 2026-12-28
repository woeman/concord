// The last step for a figure written plain by glb.py: pictures to webp, still keys dropped, meshes and clips packed as Agora packs its own.
// node pack.mjs plain.glb out.glb [largest picture]        (needs gltf-transform, meshoptimizer and sharp in /root/work/nm)
import {createRequire} from 'node:module';import {pathToFileURL} from 'node:url';import fs from 'node:fs';
const r=createRequire('/root/work/nm/x.js'),L=n=>import(pathToFileURL(r.resolve(n)).href);
const {NodeIO}=await L('@gltf-transform/core'),{ALL_EXTENSIONS}=await L('@gltf-transform/extensions'),F=await L('@gltf-transform/functions'),{MeshoptDecoder,MeshoptEncoder}=await L('meshoptimizer'),sharp=(await L('sharp')).default;
await MeshoptDecoder.ready;await MeshoptEncoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder,'meshopt.encoder':MeshoptEncoder}),[,,src,out,big='1024']=process.argv,d=await io.read(src);
await d.transform(F.dedup(),F.prune({keepExtras:true}),F.resample({tolerance:2e-4}),F.weld(),F.textureCompress({encoder:sharp,targetFormat:'webp',quality:86,resize:[+big,+big]}),F.reorder({encoder:MeshoptEncoder}),
  F.quantize({quantizePosition:14,quantizeTexcoord:13,quantizeNormal:10,quantizeColor:8,quantizeWeight:8}),F.meshopt({encoder:MeshoptEncoder,level:'medium'}));
await io.write(out,d);
const R=d.getRoot();console.log(out,(fs.statSync(out).size/1e6).toFixed(2)+' MB',R.listMeshes().flatMap(m=>m.listPrimitives()).reduce((a,p)=>a+p.getIndices().getCount()/3,0)+' triangles',R.listTextures().map(t=>t.getSize()?.join('x')).join(' '));
