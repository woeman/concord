// puts the new body on Agora's own skeleton and clips: node build.mjs <agora plain glb> <n> <out.glb> [small]
import {createRequire} from 'node:module';import {pathToFileURL} from 'node:url';import fs from 'node:fs';
const r=createRequire('/root/work/nm/x.js'),L=n=>import(pathToFileURL(r.resolve(n)).href);
const {NodeIO}=await L('@gltf-transform/core'),{ALL_EXTENSIONS}=await L('@gltf-transform/extensions'),F=await L('@gltf-transform/functions'),{MeshoptDecoder,MeshoptEncoder,MeshoptSimplifier}=await L('meshoptimizer'),sharp=(await L('sharp')).default;
await MeshoptDecoder.ready;await MeshoptEncoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder,'meshopt.encoder':MeshoptEncoder});
const [,,src,n,out,small]=process.argv,d=await io.read(src),R=d.getRoot(),buf=R.listBuffers()[0],info=JSON.parse(fs.readFileSync(`o${n}.json`)),skin=R.listSkins()[0],joints=skin.listJoints();
const was={},now=info.joints;for(const j of joints)was[j.getName()]=j.getWorldTranslation();
const inv=q=>[-q[0],-q[1],-q[2],q[3]],turn=(q,v)=>{const [x,y,z,w]=q,[a,b,c]=v,tx=2*(y*c-z*b),ty=2*(z*a-x*c),tz=2*(x*b-y*a);return [a+w*tx+y*tz-z*ty,b+w*ty+z*tx-x*tz,c+w*tz+x*ty-y*tx]};
// joints move, turns stay: every clip still plays, on longer or shorter bones
const shift=new Map(),kids=new Map();for(const j of joints)for(const c of j.listChildren())kids.set(c,j);
const rest=joints.map(j=>({j,q:j.getWorldRotation(),t:j.getTranslation()}));
for(const {j,t} of rest){const p=kids.get(j);if(!p)continue;const a=was[j.getName()],b=was[p.getName()],c=now[j.getName()],e=now[p.getName()],w=[0,1,2].map(i=>(c[i]-e[i])-(a[i]-b[i])),l=turn(inv(p.getWorldRotation()),w);shift.set(j,l);j.setTranslation(t.map((v,i)=>v+l[i]))}
const M=new Float32Array(16*joints.length);joints.forEach((j,i)=>{const m=j.getWorldMatrix(),o=[];/* rigid */const s=[Math.hypot(m[0],m[1],m[2]),Math.hypot(m[4],m[5],m[6]),Math.hypot(m[8],m[9],m[10])];const R9=[m[0]/s[0]/s[0],m[4]/s[1]/s[1],m[8]/s[2]/s[2],0,m[1]/s[0]/s[0],m[5]/s[1]/s[1],m[9]/s[2]/s[2],0,m[2]/s[0]/s[0],m[6]/s[1]/s[1],m[10]/s[2]/s[2],0,0,0,0,1];const t=[m[12],m[13],m[14]];R9[12]=-(R9[0]*t[0]+R9[4]*t[1]+R9[8]*t[2]);R9[13]=-(R9[1]*t[0]+R9[5]*t[1]+R9[9]*t[2]);R9[14]=-(R9[2]*t[0]+R9[6]*t[1]+R9[10]*t[2]);M.set(R9,16*i)});
skin.setInverseBindMatrices(d.createAccessor('bind').setType('MAT4').setArray(M).setBuffer(buf));
const done=new Set();for(const a of R.listAnimations())for(const c of a.listChannels()){if(c.getTargetPath()==='weights'){const s=c.getSampler();c.dispose();s.dispose();continue}
 if(c.getTargetPath()!=='translation')continue;const s=c.getSampler(),l=shift.get(c.getTargetNode());if(!l||done.has(s))continue;done.add(s);const o=s.getOutput(),A=new Float32Array(o.getCount()*3),v=[];for(let i=0;i<o.getCount();i++){o.getElement(i,v);for(let k=0;k<3;k++)A[3*i+k]=v[k]+l[k]}s.setOutput(d.createAccessor().setType('VEC3').setArray(A).setBuffer(buf))}
// out with the old body
const old=R.listNodes().filter(x=>x.getMesh()),home=old[0].getParentNode?.()||null;for(const x of old){x.getMesh().dispose();x.dispose()}for(const m of R.listMaterials())m.dispose();for(const t of R.listTextures())t.dispose();
const T=new Map(),tex=async(f,q,size)=>{if(!T.has(f)){let s=sharp(f);if(size)s=s.resize(size,size);T.set(f,d.createTexture(f.replace(/^o\d?-?|\.png$/g,'')).setMimeType('image/webp').setImage(new Uint8Array(await s.webp({quality:q}).toBuffer())))}return T.get(f)};
const E=n>0?1:1;let mesh;const {EXTTextureWebP}=await L('@gltf-transform/extensions');d.createExtension(EXTTextureWebP).setRequired(true);
const group=d.createMesh('Kusarikku'),node=d.createNode('Kusarikku').setMesh(group).setSkin(skin);const rootBone=joints[0],up=kids.get(rootBone)||R.listNodes().find(x=>x.listChildren().includes(rootBone));(up||R.listScenes()[0]).addChild(node);
for(const p of info.parts){const rd=(k,A)=>{const b=fs.readFileSync(p.file+'.'+k);return new A(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength))},[kind,skinOf]=p.key.split('|'),m=d.createMaterial('kusarikku '+kind+(p.key==='hide|plain'?' pupil':'')).setDoubleSided(true).setRoughnessFactor(1).setMetallicFactor(1);
 if(skinOf==='body'){m.setBaseColorTexture(await tex(`o${n}-body-c.png`,86,small?1024:1536)).setNormalTexture(await tex(`o${n}-body-n.png`,88)).setMetallicRoughnessTexture(await tex(`o${n}-body-s.png`,82)).setNormalScale(1.1)}
 else if(skinOf==='leg'){m.setBaseColorTexture(await tex(`o${n}-leg-c.png`,82)).setNormalTexture(await tex(`o${n}-leg-n.png`,84)).setMetallicFactor(0).setRoughnessFactor(.72)}
 else if(skinOf==='hair'){m.setBaseColorTexture(await tex('o-hair-c.png',80,256)).setNormalTexture(await tex('o-hair-n.png',84,256)).setMetallicFactor(0).setRoughnessFactor(.6)}
 else if(kind==='metal')m.setMetallicFactor(.95).setRoughnessFactor(.34);else if(kind==='wood')m.setMetallicFactor(0).setRoughnessFactor(.42);else if(kind==='soul')m.setMetallicFactor(0).setRoughnessFactor(.5).setBaseColorFactor([.1,.06,.02,1]).setEmissiveFactor([1,.55,.12]);else m.setMetallicFactor(0).setRoughnessFactor(.15);
 const ac=(k,A,t)=>d.createAccessor().setType(t).setArray(rd(k,A)).setBuffer(buf),q=d.createPrimitive().setMaterial(m).setAttribute('POSITION',ac('P',Float32Array,'VEC3')).setAttribute('NORMAL',ac('N',Float32Array,'VEC3')).setAttribute('JOINTS_0',ac('J',Uint16Array,'VEC4')).setAttribute('WEIGHTS_0',ac('W',Float32Array,'VEC4')).setIndices(ac('F',Uint32Array,'SCALAR'));
 if(skinOf!=='plain')q.setAttribute('TEXCOORD_0',ac('U',Float32Array,'VEC2'));if(skinOf==='hair'||(skinOf==='plain'&&kind!=='soul'))q.setAttribute('COLOR_0',ac('C',Float32Array,'VEC3'));group.addPrimitive(q)}
await d.transform(F.prune({keepExtras:true}),F.dedup());await io.write(out.replace('.glb','-plain.glb'),d);
await d.transform(F.reorder({encoder:MeshoptEncoder}),F.quantize({quantizePosition:14,quantizeTexcoord:13,quantizeNormal:10,quantizeColor:8,quantizeWeight:8}),F.meshopt({encoder:MeshoptEncoder,level:'medium'}));await io.write(out,d);console.log(out,(fs.statSync(out).size/1e6).toFixed(2)+' MB');
