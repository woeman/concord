// Look at a map's landmarks close up, away from the game: each one from the front, from the side and from above.
//   node tests/close.mjs maps/tigris/sights.js tig /tmp/out.jpg [name name ...]
// Works for any map whose sights file leaves its drawings in SIGHTS.drawn[id].DRAW. Needs playwright; three.js comes from VASSALIA or ../Anatolia.
import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright'), root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const [file, id, out, ...only] = process.argv.slice(2), game = process.env.VASSALIA || path.join(root, '../Anatolia');
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
p.on('pageerror', e => console.log('ERROR', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text()));
await p.addScriptTag({ path: path.join(game, 'js/vendor/three-r14x-orbit.js') });
await p.addScriptTag({ content: 'const MAPD = { id: ' + JSON.stringify(id) + ' }; const SIGHTS = { at: () => null, meta: () => ({}), build: () => {} };' });
await p.addScriptTag({ path: path.join(root, file) });
const url = await p.evaluate(([id, only]) => {
  const T = THREE, { DRAW, META } = SIGHTS.drawn[id], names = only.length ? only : Object.keys(DRAW), cell = [430, 330], views = [[0.35, 0.5], [2.2, 0.35], [-0.4, 1.0]];
  const flat = g => { const o = g.index ? g.toNonIndexed() : g; o.computeVertexNormals(); return o; }, up = g => flat(g.translate(0, 0.5, 0));
  const geo = { box: up(new T.BoxGeometry(1, 1, 1)), cyl: up(new T.CylinderGeometry(1, 1, 1, 8)), cyl6: up(new T.CylinderGeometry(1, 1, 1, 6)), taper: up(new T.CylinderGeometry(0.72, 1, 1, 7)), cone: up(new T.ConeGeometry(1, 1, 7)), cone8: up(new T.ConeGeometry(1, 1, 10)), pyr: up(new T.ConeGeometry(1, 1, 4).rotateY(Math.PI / 4)), ico: flat(new T.IcosahedronGeometry(1, 0)), ball: flat(new T.IcosahedronGeometry(1, 1)), dome: flat(new T.SphereGeometry(1, 12, 6, 0, 7, 0, Math.PI / 2)), wedge: flat(new T.CylinderGeometry(0.6, 0.6, 1, 3).rotateX(Math.PI / 2).translate(0, 0.3, 0)) };
  const r = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setSize(...cell); r.shadowMap.enabled = true; r.shadowMap.type = T.PCFSoftShadowMap; r.outputEncoding = T.sRGBEncoding; r.toneMapping = T.ACESFilmicToneMapping;
  const cols = 2, sheet = document.createElement('canvas'); sheet.width = cell[0] * 3 * cols; sheet.height = cell[1] * Math.ceil(names.length / cols); const pen = sheet.getContext('2d'), tris = {};
  names.forEach((name, i) => {
    let seed = 7; const R = () => (seed = seed * 16807 % 2147483647) / 2147483647, s = new T.Scene(); s.background = new T.Color('#8fa3ad'); tris[name] = 0;
    const put = (g, x, y, z, w, h, d, c, ry = 0, wave = 0, rx = 0, rz = 0) => { const o = new T.Mesh(g, new T.MeshStandardMaterial({ color: new T.Color(c).convertSRGBToLinear(), roughness: 0.9 })); o.position.set(x, y, z); o.scale.set(w, h, d); o.rotation.set(rx, ry, rz); o.castShadow = o.receiveShadow = true; s.add(o); tris[name] += g.attributes.position.count / 3; };
    const tree = (k, x, y, z, q) => { put(geo.cyl6, x, y, z, 0.02 * q, 0.1 * q, 0.02 * q, '#6b4f33'); put(k === 'conifer' ? geo.cone : geo.ball, x, y + (k === 'conifer' ? 0.06 : k === 'poplar' ? 0.26 : 0.16) * q, z, (k === 'poplar' ? 0.06 : 0.11) * q, (k === 'conifer' ? 0.4 : k === 'poplar' ? 0.25 : 0.11) * q, (k === 'poplar' ? 0.06 : 0.11) * q, k === 'conifer' ? '#3d5c2f' : '#6f8a42'); };
    put(geo.box, 0, -0.2, 0, 3.2, 0.2, 2.6, '#8b9170'); SIGHTS.build(name, { gb: { add: put }, geo, tree, map: id, name: '' }, 0, 0, 0, 1, 0, R, 1);
    s.add(new T.HemisphereLight('#dfe9f2', '#5a5648', 0.6)); const sun = new T.DirectionalLight('#fff1dc', 1.35); sun.position.set(-3, 4.5, 2.5); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.normalBias = 0.015; Object.assign(sun.shadow.camera, { left: -2, right: 2, top: 2, bottom: -2, near: 0.5, far: 12 }); s.add(sun);
    const m = META[name] || { h: 1 }, cam = new T.PerspectiveCamera(30, cell[0] / cell[1], 0.1, 50);
    views.forEach(([a, e], v) => { const d = 4.1; cam.position.set(Math.sin(a) * Math.cos(e) * d, m.h * 0.4 + Math.sin(e) * d, Math.cos(a) * Math.cos(e) * d); cam.lookAt(0, m.h * 0.36, 0); r.render(s, cam); pen.drawImage(r.domElement, (i % cols * 3 + v) * cell[0], Math.floor(i / cols) * cell[1]); });
    pen.font = '600 20px sans-serif'; pen.fillStyle = '#fff'; pen.fillText(`${name}  ${Math.round(tris[name])}`, i % cols * 3 * cell[0] + 12, Math.floor(i / cols) * cell[1] + 26);
  });
  return sheet.toDataURL('image/jpeg', 0.88);
}, [id, only]);
(await import('node:fs')).writeFileSync(out, Buffer.from(url.split(',')[1], 'base64')); await b.close(); console.log(out);
