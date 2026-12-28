// Lightens a dressed philosopher for the board: fewer triangles, smaller pictures, packed the way Agora's own models are.
//   npm i @gltf-transform/core @gltf-transform/extensions @gltf-transform/functions meshoptimizer sharp   (outside the repo, then NODE_PATH or a link)
//   node pack.mjs <in.glb> <out.glb> [triangles] [colour px]
import { createRequire } from 'node:module';
const need = createRequire(process.env.PACK_FROM || import.meta.url), get = async n => import(need.resolve(n));
const { NodeIO } = await get('@gltf-transform/core'), { ALL_EXTENSIONS } = await get('@gltf-transform/extensions'), { weld, simplify, prune, dedup, meshopt } = await get('@gltf-transform/functions'), { MeshoptSimplifier, MeshoptEncoder, MeshoptDecoder } = await get('meshoptimizer'), sharp = (await get('sharp')).default;
const [src, out, target = 36000, px = 2048] = process.argv.slice(2);
await MeshoptEncoder.ready; await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder }), doc = await io.read(src), root = doc.getRoot(), buffer = root.listBuffers()[0];
const tris = () => root.listMeshes().flatMap(m => m.listPrimitives()).reduce((n, p) => n + p.getIndices().getCount() / 3, 0), before = tris();
await doc.transform(weld(), simplify({ simplifier: MeshoptSimplifier, ratio: Math.min(1, target / before), error: .004 }));
const mat = root.listMaterials()[0];
for (const t of root.listTextures()) { const colour = t === mat.getBaseColorTexture(), s = colour ? +px : t === mat.getNormalTexture() ? 1024 : 1024; t.setImage(new Uint8Array(await sharp(Buffer.from(t.getImage())).resize(s, s).jpeg({ quality: colour ? 84 : 82, chromaSubsampling: '4:4:4' }).toBuffer())).setMimeType('image/jpeg').setURI(''); }
// Agora only seats a figure that has an idle clip; the real movement is Agora's own (oratory.js)
const bone = n => root.listNodes().find(o => o.getName() === n), time = doc.createAccessor().setType('SCALAR').setArray(new Float32Array([0, 2, 4])).setBuffer(buffer), idle = doc.createAnimation('idle');
for (const n of ['Spine', 'Head']) { const q = bone(n).getRotation(), s = doc.createAnimationSampler().setInput(time).setOutput(doc.createAccessor().setType('VEC4').setBuffer(buffer).setArray(new Float32Array([...q, ...q, ...q]))); idle.addSampler(s).addChannel(doc.createAnimationChannel().setTargetNode(bone(n)).setTargetPath('rotation').setSampler(s)); }
await doc.transform(prune({ keepLeaves: true }), dedup(), meshopt({ encoder: MeshoptEncoder, level: 'medium' })); await io.write(out, doc); console.log(out, before, '->', tris());
