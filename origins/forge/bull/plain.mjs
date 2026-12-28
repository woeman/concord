import {createRequire} from 'node:module';import {pathToFileURL} from 'node:url';
const r=createRequire('/root/work/nm/x.js'),L=n=>import(pathToFileURL(r.resolve(n)).href);
const {NodeIO,PropertyType}=await L('@gltf-transform/core'),{ALL_EXTENSIONS}=await L('@gltf-transform/extensions'),F=await L('@gltf-transform/functions'),{MeshoptDecoder,MeshoptEncoder}=await L('meshoptimizer');
await MeshoptDecoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder});
const d=await io.read(process.argv[2]);console.log(d.getRoot().listExtensionsUsed().map(e=>e.extensionName),d.getRoot().listTextures().map(t=>[t.getName(),t.getMimeType(),t.getSize()]),d.getRoot().listMaterials().map(m=>[m.getName(),m.getMetallicFactor(),m.getRoughnessFactor(),m.getBaseColorFactor()]),d.getRoot().listAnimations().map(a=>[a.getName(),Math.max(...a.listSamplers().map(s=>s.getInput().getMax([])[0])).toFixed(2)]).join(' '));
await d.transform(F.dequantize());for(const e of d.getRoot().listExtensionsUsed())if(/meshopt|quant/.test(e.extensionName))e.dispose();await io.write(process.argv[3],d);
