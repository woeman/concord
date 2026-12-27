// What the scenes share: easing, pictures, and models that hold still for the carver.
import * as T from 'three';
export const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }, mix = (a, b, t) => a + (b - a) * t, out = t => 1 - (1 - Math.min(1, Math.max(0, t))) ** 3;
export const picture = (url, o = {}) => new T.TextureLoader().loadAsync(url).then(t => { t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = T.NoColorSpace; Object.assign(t, o); return t; });
export const stone = () => picture(new URL('../../../shell/stone/slate.webp', import.meta.url).href, { colorSpace: T.NoColorSpace });
let loader = null;
async function gltf(url) {
  const [{ GLTFLoader }, { MeshoptDecoder }] = await Promise.all([import('three/addons/loaders/GLTFLoader.js'), import('three/addons/libs/meshopt_decoder.module.js')]); await MeshoptDecoder.ready; loader ||= new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  let b = await (await fetch(url)).arrayBuffer(); if (/z$/.test(url)) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); return loader.parseAsync(b, url.replace(/[^/]*$/, ''));
}
// A model one unit tall, feet on the ground, in the middle, with its own paint and no light on it. flat: how much of its depth is kept.
export async function model(url, { tall = 1, turn = 0, tip = 0, flat = .35, wide = 0, hide = null } = {}) {
  const g = await gltf(url), root = g.scene, gone = []; if (hide) root.traverse(o => { if (hide.test(o.name)) gone.push(o); });
  const clips = Object.fromEntries(g.animations.map(c => [c.name, c])), mixer = g.animations.length ? new T.AnimationMixer(root) : null;
  root.traverse(o => { if (o.isMesh) { const one = m => new T.MeshBasicMaterial({ map: m.map || null, color: m.map ? 0xffffff : m.color, side: T.DoubleSide, vertexColors: !!o.geometry.attributes.color, alphaTest: m.map ? .3 : 0 }); if (Array.isArray(o.material)) o.material = o.material.map(one); else o.material = one(o.material); if (o.material.map) o.material.map.colorSpace = T.NoColorSpace; o.frustumCulled = false; } });
  if (mixer && clips.idle) { mixer.clipAction(clips.idle).play(); mixer.setTime(.01); }
  root.updateMatrixWorld(true); const box = new T.Box3().setFromObject(root, true), size = box.getSize(new T.Vector3()), mid = box.getCenter(new T.Vector3()), k = wide ? wide / size.x : tall / size.y;
  const inner = new T.Group(); inner.add(root); root.position.sub(new T.Vector3(mid.x, box.min.y, mid.z)); inner.scale.setScalar(k); const spin = new T.Group(); spin.add(inner); spin.rotation.set(tip, turn, 0, 'XYZ'); const hold = new T.Group(); hold.add(spin); hold.scale.z = flat;
  // play one clip, timed by hand: at(name, seconds) with an ease back to rest
  const acts = {}; const act = n => acts[n] ||= (() => { const a = mixer.clipAction(clips[n]); a.play(); a.paused = true; a.setEffectiveWeight(0); return a; })();
  if (mixer) mixer.stopAllAction();
  return { root: hold, spin, clips, size, has: n => !!clips[n],
    pose(list) { for (const n in acts) acts[n].setEffectiveWeight(0); let left = 1; for (const [n, t, w = 1] of list) { if (!clips[n]) continue; const a = act(n), d = clips[n].duration, use = Math.min(left, w); left -= use; a.time = n === 'idle' || n === 'walk' ? ((t % d) + d) % d : Math.min(d - .001, Math.max(0, t)); a.setEffectiveWeight(use); } mixer.update(0); for (const o of gone) o.scale.setScalar(1e-4); } };
}
export const canvasTexture = (n, draw) => { const c = document.createElement('canvas'); c.width = c.height = n; draw(c.getContext('2d'), n); const t = new T.CanvasTexture(c); t.colorSpace = T.NoColorSpace; return t; };
export { T };
