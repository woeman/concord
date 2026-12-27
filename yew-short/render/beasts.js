// Animals, from free Meshy models (models/, sources in docs/YEW-SHORT.md). A GLB with one mesh and one material is simple
// enough to read here, so no loader comes with it.
import * as T from '../../../yew/three.module.min.js';

const HIGH = { heron: 1.0, goat: .84, donkey: 1.45, camel: 2.25, 'caravan-camel': 2.5, buffalo: 1.5 }, read = new Map();
const TYPE = { 5121: Uint8Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, SIZE = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 };
let blot = null;
const soft = () => { if (blot) return blot; const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 2, 32, 32, 31); g.addColorStop(0, 'rgba(12,10,14,1)'); g.addColorStop(.55, 'rgba(12,10,14,.6)'); g.addColorStop(1, 'rgba(12,10,14,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return blot = new T.CanvasTexture(c); };
async function load(name) {
  const data = await (await fetch(new URL(`../models/${name}.glb`, import.meta.url))).arrayBuffer(), v = new DataView(data), n = v.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(data, 20, n))), bin = 28 + n;
  const part = i => { const b = j.bufferViews[i]; return [bin + (b.byteOffset || 0), b.byteLength]; };
  const take = i => { const a = j.accessors[i], [o] = part(a.bufferView), A = TYPE[a.componentType], len = a.count * SIZE[a.type], from = o + (a.byteOffset || 0); return new T.BufferAttribute(new A(data.slice(from, from + len * A.BYTES_PER_ELEMENT)), SIZE[a.type]); };
  const picture = async (t, colour) => { if (!t) return null; const im = j.images[j.textures[t.index].source], [o, l] = part(im.bufferView), url = URL.createObjectURL(new Blob([new Uint8Array(data, o, l)], { type: im.mimeType })), x = await new T.TextureLoader().loadAsync(url); URL.revokeObjectURL(url); x.flipY = false; x.wrapS = x.wrapT = T.RepeatWrapping; x.anisotropy = 4; if (colour) x.colorSpace = T.SRGBColorSpace; return x; };
  const P = j.meshes[0].primitives[0], M = j.materials[P.material], g = new T.BufferGeometry();
  g.setAttribute('position', take(P.attributes.POSITION)); g.setAttribute('normal', take(P.attributes.NORMAL)); g.setAttribute('uv', take(P.attributes.TEXCOORD_0)); g.setIndex(take(P.indices)); g.computeBoundingBox();
  const [map, normalMap] = await Promise.all([picture(M.pbrMetallicRoughness.baseColorTexture, true), picture(M.normalTexture)]);
  return { g, map, normalMap, high: g.boundingBox.max.y - g.boundingBox.min.y };
}
// spots: [x, y, z, which way it faces, how big, how light]
export async function herd(scene, name, spots) {
  if (!read.has(name)) read.set(name, load(name)); const { g, map, normalMap, high } = await read.get(name);
  const m = new T.MeshStandardMaterial({ map, normalMap, roughness: .88, side: T.DoubleSide }), mesh = new T.InstancedMesh(g, m, spots.length), at = new T.Matrix4(), q = new T.Quaternion(), up = new T.Vector3(0, 1, 0), c = new T.Color();
  spots.forEach(([x, y, z, yaw = 0, size = 1, tone = 1], i) => { const s = HIGH[name] / high * size; at.compose(new T.Vector3(x, y - g.boundingBox.min.y * s, z), q.setFromAxisAngle(up, yaw), new T.Vector3(s, s, s)); mesh.setMatrixAt(i, at); mesh.setColorAt(i, c.setScalar(tone)); });
  // Yew has no shadow map, so each is given the soft shadow of a low sun, which stands beyond the enemy.
  const w = g.boundingBox.max.x - g.boundingBox.min.x, l = g.boundingBox.max.z - g.boundingBox.min.z, pg = new T.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), pm = new T.MeshBasicMaterial({ map: soft(), transparent: true, depthWrite: false, opacity: .55, polygonOffset: true, polygonOffsetFactor: -2 }), dark = new T.InstancedMesh(pg, pm, spots.length);
  spots.forEach(([x, y, z, yaw = 0, size = 1], i) => { const k = HIGH[name] / high * size, across = (Math.abs(Math.sin(yaw)) * l + Math.abs(Math.cos(yaw)) * w) * k, along = (Math.abs(Math.cos(yaw)) * l + Math.abs(Math.sin(yaw)) * w) * k + HIGH[name] * size * 1.1; at.compose(new T.Vector3(x + .2 * along, y + .03, z + along * .28), q.identity(), new T.Vector3(across * 1.25, 1, along * 1.2)); dark.setMatrixAt(i, at); });
  dark.frustumCulled = false; dark.name = mesh.name + ' shadows'; scene.add(dark);
  mesh.name = 'beasts • ' + name; mesh.frustumCulled = false; scene.add(mesh); return mesh;
}
