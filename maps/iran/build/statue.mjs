// The small landmark on the parapet: the Gonbad-e Qabus tower (AD 1006), ten sharp flanges of brick under a cone.
//   node statue.mjs ../ui        needs playwright; three.js is read from the game folder (or VASSALIA)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const out = process.argv[2] || '../ui', game = process.env.VASSALIA || path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../../Anatolia');
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
await p.addScriptTag({ path: path.join(game, 'js/vendor/three-r14x-orbit.js') });
const url = await p.evaluate(() => {
  const w = 520, h = 600, r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }), s = new THREE.Scene();
  r.setSize(w, h); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = .5; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  // courses of brick, drawn once and wrapped round the tower
  const c = document.createElement('canvas'); c.width = 256; c.height = 1024; const x = c.getContext('2d'); let n = 7; const rnd = () => (n = n * 16807 % 2147483647) / 2147483647;
  x.fillStyle = '#7d5a36'; x.fillRect(0, 0, 256, 1024); for (let j = 0; j < 85; j++) for (let i = -1; i < 9; i++) { x.fillStyle = `hsl(${29 + rnd() * 6} ${42 + rnd() * 10}% ${53 + rnd() * 11}%)`; x.fillRect(i * 32 + (j % 2) * 16 + 1, j * 12 + 1, 30, 10); }
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(.9, .28);
  const brick = new THREE.MeshStandardMaterial({ map: tex, roughness: .85 }), band = new THREE.MeshStandardMaterial({ color: 0xe4c48a, roughness: .7 }), gold = new THREE.MeshStandardMaterial({ color: 0xb08a48, roughness: .35, metalness: .75 });
  const add = (g, m, y) => { const o = new THREE.Mesh(g, m); o.position.y = y; o.castShadow = o.receiveShadow = true; s.add(o); return o; };
  const plan = k => { const q = new THREE.Shape(); for (let i = 0; i <= 20; i++) { const a = i * Math.PI / 10, R = (i % 2 ? .74 : 1) * k; q[i ? 'lineTo' : 'moveTo'](R * Math.cos(a), R * Math.sin(a)); } return q; };
  const star = (k, H, m, y) => { const o = add(new THREE.ExtrudeGeometry(plan(k), { depth: H, bevelEnabled: false }), m, y); o.rotation.x = -Math.PI / 2; };
  star(1.08, .3, band, 0); star(1, 5.2, brick, .3); star(1.05, .12, band, .95); star(1.05, .12, band, 5.2);
  add(new THREE.CylinderGeometry(1.0, 1.02, .16, 48), band, 5.58); add(new THREE.ConeGeometry(1.0, 2.5, 48), brick, 6.9);
  add(new THREE.BoxGeometry(.46, 1.0, .5), brick, .8).position.set(.24, .8, .86);
  add(new THREE.CylinderGeometry(1.55, 1.55, .22, 64), gold, -.11); add(new THREE.CylinderGeometry(1.72, 1.72, .22, 64), gold, -.33);
  s.add(new THREE.HemisphereLight(0xdfe8ff, 0x4a3420, 1.2)); const d = new THREE.DirectionalLight(0xffe2b0, 3.2); d.position.set(-7, 12, 9); d.target.position.y = 4; s.add(d.target, d); d.castShadow = true; d.shadow.mapSize.set(2048, 2048); d.shadow.normalBias = .04; Object.assign(d.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 30 });
  const cam = new THREE.PerspectiveCamera(18, w / h, .1, 100); cam.position.set(10, 10.5, 27); cam.lookAt(0, 3.8, 0); r.render(s, cam);
  const t = document.createElement('canvas'); t.width = w; t.height = h; const z = t.getContext('2d'); z.drawImage(r.domElement, 0, 0); const a = z.getImageData(0, 0, w, h).data; let x0 = w, y0 = h, x1 = 0, y1 = 0;
  for (let i = 3; i < a.length; i += 4) if (a[i] > 8) { const k = (i - 3) / 4, X = k % w, Y = k / w | 0; x0 = Math.min(x0, X); x1 = Math.max(x1, X); y0 = Math.min(y0, Y); y1 = Math.max(y1, Y); }
  const q = Math.min(1, 300 / (y1 - y0)), o = document.createElement('canvas'); o.width = (x1 - x0 + 1) * q; o.height = (y1 - y0 + 1) * q; const k = o.getContext('2d'); k.imageSmoothingQuality = 'high'; k.drawImage(t, x0, y0, x1 - x0 + 1, y1 - y0 + 1, 0, 0, o.width, o.height); return o.toDataURL('image/webp', .9);
});
fs.writeFileSync(path.join(out, 'w-statue.webp'), Buffer.from(url.split(',')[1], 'base64')); await b.close();
