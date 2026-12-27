// Iraq for match 1, dressed by Concord: its own buildings, fields and rivers over Vassalia's own map. A plain script for the
// game's page. It runs straight after js/world3d.js, before the first board is built. The map, the rules, the houses and the pictures stay Vassalia's; this
// changes only what the 3D board looks like. Where each place and shape comes from: SOURCES.md. How it is built: NOTES.md.
(() => {
  const ID = 'irq', HERE = typeof document !== 'undefined' && document.currentScript ? new URL('.', document.currentScript.src).href : '';
  if (!HERE || typeof THREE === 'undefined' || typeof MODELS3D === 'undefined' || typeof SIGHTS === 'undefined' || typeof BIOMES === 'undefined') return;
  const T = THREE, M = MODELS3D, KEY = n => `mes-${n}`, here = () => typeof MAPD !== 'undefined' && MAPD.id === ID, lin = h => new T.Color(h).convertSRGBToLinear();
  const noise = seed => { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };

  // ---------- the land: snow and oak in the north, wheat below it, date country between the rivers, reeds in the south, desert in the west ----------
  Object.assign(BIOMES, {
    'irq-peaks': { a: '#77804a', b: '#989458', trees: { broad: 0.8, poplar: 0.2 }, dens: 0.34, hills: 0.6 },
    'irq-wheat': { a: '#b39c55', b: '#cbb068', trees: { broad: 0.6, poplar: 0.4 }, dens: 0.05, hills: 0.4 },
    'irq-middle': { a: '#a5945e', b: '#bfa86c', trees: { palm: 0.6, broad: 0.25, poplar: 0.15 }, dens: 0.05, hills: 0 },
    'irq-dates': { a: '#87894f', b: '#a89a5e', trees: { palm: 0.9, broad: 0.1 }, dens: 0.16, hills: 0 },
    'irq-reeds': { a: '#74824f', b: '#93945c', trees: { palm: 0.45, reed: 0.55 }, dens: 0.2, hills: 0 },
    'irq-desert': { a: '#cb9f6c', b: '#e2bb86', trees: { scrub: 1 }, dens: 0.05, hills: 0, dunes: 1 },
  });
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = { Duhok: 'irq-peaks', Erbil: 'irq-peaks', Sulaymaniyah: 'irq-peaks', Halabja: 'irq-peaks', Nineveh: 'irq-wheat', Kirkuk: 'irq-wheat', Saladin: 'irq-middle', Diyala: 'irq-dates', Baghdad: 'irq-dates', Wasit: 'irq-dates',
    Babil: 'irq-dates', Karbala: 'irq-dates', Qadisiyyah: 'irq-dates', 'Dhi Qar': 'irq-reeds', Maysan: 'irq-reeds', Basra: 'irq-reeds', Anbar: 'irq-desert', Najaf: 'irq-desert', Muthanna: 'irq-desert' };

  // The game asks what each province makes to decide its scenery. Fields are painted here along the rivers instead of in a square
  // of squares round the town, and only oil has works. The same answer tells us which province is being dressed, so that a house in
  // the mountains can be a stone one.
  const HILLS = new Set(['Duhok', 'Erbil', 'Sulaymaniyah', 'Halabja', 'Nineveh', 'Kirkuk']); let dressing = '', bare = false;
  if (typeof prodFx === 'function') { const was = prodFx; prodFx = pr => {
    const s = was(pr); if (!here()) return s;
    for (const k of ['fields', 'paddy', 'orchard', 'pasture', 'fish']) s.delete(k); if (!/oil/i.test(pr)) s.delete('quarry');
    const has = s.has.bind(s), p = P.find(q => q.pr === pr && !told.has(q)) || P.find(q => q.pr === pr); told.add(p); s.has = k => { dressing = p.n; if (k === 'urban' && plain >= 0 && P[plain] === p) { bare = true; return false; } return has(k); }; return s; }; }
  let told = new Set();
  if (typeof THEMES !== 'undefined' && THEMES[ID]) THEMES[ID].landmark = 'none'; // the drawn ziggurat beside the three great cities: the real sights stand near by

  // ---------- the models ----------
  // the game's own pieces: file, footprint in its scenery units, and the one used in the hills
  const PIECES = { town: ['town', 1.25], village: ['village', 1.05, 'hillvillage'], mine: ['oil', 0.95], house: ['house', 0.5, 'hillhouse'], 'house~2': ['house2', 0.5, 'hillhouse'], castle: ['castle', 1.18], stall: ['stall', 0.36], shrine: ['shrine', 0.62], sign: ['sign', 0.42] };
  // sights and life: file (the name, if it is ours), footprint in map cells
  const OURS = ['malwiya', 'roundcity', 'citadel', 'nineveh', 'hatra', 'ukhaidir', 'urziggurat', 'uruk', 'hadba', 'hilltown', 'zakho', 'gurgur', 'wasit', 'mudhif', 'basra', 'farm'];
  const FILES = Object.fromEntries([...OURS, ...Object.values(PIECES).flatMap(p => [p[0], p[2]]).filter(Boolean)].map(n => [n, `models/irq-${n}.glb`]));
  Object.assign(FILES, { pumpjack: 'models/pumpjack.glbz', lamassu: '../iran/models/lamassu.glbz', camel: '../saudi/models/sau-camel.glb', camel2: '../saudi/models/sau-camel2.glb', tent: '../saudi/models/sau-tent.glb', goat: '../saudi/models/sau-goat.glb',
    ishtar: '../babylon/models/bab-ishtar.glb', taqkasra: '../babylon/models/bab-taqkasra.glb', nippur: '../babylon/models/bab-nippur.glb', khan: '../babylon/models/bab-khan.glb', noria: '../babylon/models/bab-noria.glb' });
  const was = { need: M.need, versions: M.versions, get: M.get };
  const AR = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, TOP = { 5120: 127, 5121: 255, 5122: 32767, 5123: 65535 }, NC = { SCALAR: 1, VEC2: 2, VEC3: 3 };
  async function load(n) {
    const r = await fetch(HERE + FILES[n]); if (!r.ok) throw new Error(`${n}: ${r.status}`);
    const buf = await (/z$/.test(FILES[n]) ? new Response(r.body.pipeThrough(new DecompressionStream('gzip'))) : r).arrayBuffer(), dv = new DataView(buf), jl = dv.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), bin = 28 + jl;
    const read = i => { const a = j.accessors[i], v = j.bufferViews[a.bufferView], A = AR[a.componentType], c = NC[a.type], z = A.BYTES_PER_ELEMENT, at = bin + (v.byteOffset || 0) + (a.byteOffset || 0), step = (v.byteStride || c * z) / z, src = new A(buf.slice(at, at + ((a.count - 1) * step + c) * z)); if (a.type === 'SCALAR') return src;
      const out = new Float32Array(a.count * c), k = a.normalized ? 1 / TOP[a.componentType] : 1; for (let q = 0; q < a.count; q++) for (let e = 0; e < c; e++) out[q * c + e] = src[q * step + e] * k; return out; };
    const node = j.nodes.find(q => q.mesh !== undefined), pr = j.meshes[node.mesh].primitives[0], s = node.scale || [1, 1, 1], t = node.translation || [0, 0, 0], g = new T.BufferGeometry(), pos = read(pr.attributes.POSITION);
    for (let i = 0; i < pos.length; i++) pos[i] = pos[i] * s[i % 3] + t[i % 3];
    g.setAttribute('position', new T.BufferAttribute(pos, 3)); g.setAttribute('normal', new T.BufferAttribute(read(pr.attributes.NORMAL), 3)); g.setAttribute('uv', new T.BufferAttribute(read(pr.attributes.TEXCOORD_0), 2)); g.setIndex(new T.BufferAttribute(read(pr.indices), 1)); g.computeBoundingBox(); g.computeBoundingSphere();
    const b = g.boundingBox, w = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); if (Math.abs(w - 1) > 0.02) { g.scale(1 / w, 1 / w, 1 / w); g.computeBoundingBox(); g.computeBoundingSphere(); } // every model one cell wide
    const im = j.images[0], v = j.bufferViews[im.bufferView], at = bin + (v.byteOffset || 0), url = URL.createObjectURL(new Blob([buf.slice(at, at + v.byteLength)], { type: im.mimeType })), pic = new Image(); pic.src = url;
    try { await pic.decode(); } finally { URL.revokeObjectURL(url); }
    const tx = new T.Texture(pic); tx.flipY = false; tx.encoding = T.sRGBEncoding; tx.anisotropy = 8; tx.needsUpdate = true;
    M.geo[KEY(n)] = g; M.size[KEY(n)] = g.boundingBox.max.y; M.pic[KEY(n)] = tx;
  }
  let asked = null; const wide = {}; for (const [n, w, hill] of Object.values(PIECES)) { wide[KEY(n)] = w; if (hill) wide[KEY(hill)] = w; }
  M.need = id => id !== ID ? was.need(id) : asked || (asked = Promise.all(Object.keys(FILES).map(n => load(n).catch(e => { M.failed.push(KEY(n)); console.warn('Iraq model missing', e.message); }))).then(() => { M.done[ID] = true; M.ready = true; if (M.onReady) M.onReady(ID); }));
  M.versions = (id, piece) => id !== ID ? was.versions(id, piece) : [...new Set(Object.keys(PIECES).filter(k => k === piece || k.startsWith(piece + '~')).map(k => KEY(HILLS.has(dressing) && PIECES[k][2] || PIECES[k][0])))];
  M.get = (key, s) => !(key in wide) ? was.get(key, s) : M.geo[key] ? { g: M.geo[key], k: 1.3 * wide[key] * s } : null;
  { const at = SIGHTS.at; SIGHTS.at = (map, name, biome) => { if (map !== ID) return at(map, name, biome); dressing = name; return []; }; } // the sights are set down below, each at its true place
  let plain = -1; { const clear = T.Object3D.prototype.clear; T.Object3D.prototype.clear = function () { if (here() && window.__v3) { const i = __v3().tiles.findIndex(t => t.mk === this); if (i >= 0) { dressing = P[i].n; plain = S.pv[i].o < 0 ? i : -1; bare = false; if (plain >= 0 && typeof KEYC !== 'undefined' && !Object.hasOwn(KEYC, 'includes')) KEYC.includes = function (p) { if (bare && p === plain) { bare = false; plain = -1; return false; } return Array.prototype.includes.call(this, p); }; } } return clear.call(this); }; } // the game empties a town before building it again, so this says whose houses come next, and leaves out the bare grey tower that a great city nobody holds would get

  // ---------- true places: longitude and latitude, laid over the map's own shape ----------
  let box = null; const XY = (lon, lat) => { if (!box) { let x0 = 1e9, x1 = 0, y0 = 1e9, y1 = 0; for (let k = 0; k < W * H; k++) if (G[k] > 0) { const x = k % W, y = k / W | 0; x0 = Math.min(x0, x); x1 = Math.max(x1, x + 1); y0 = Math.min(y0, y); y1 = Math.max(y1, y + 1); } box = [x0, x1, y0, y1]; }
    return [box[0] + (lon - 38.79) / 9.78 * (box[1] - box[0]), box[2] + (37.385 - lat) / 8.325 * (box[3] - box[2])]; };
  // each river from its source to its end: half its width in cells at the start and the end, then its course. A second river that starts or ends on an earlier one joins it there
  const RIVERS = [
    { n: 'Tigris', w: [0.42, 0.72], at: [[41.6, 37.25], [42.42, 37.0], [42.83, 36.63], [43.13, 36.34], [43.4, 35.95], [43.28, 35.5], [43.5, 34.93], [43.68, 34.6], [43.87, 34.2], [44.25, 33.9], [44.4, 33.35], [44.75, 32.95], [45.06, 32.85], [45.4, 32.55], [45.82, 32.5], [46.68, 32.46], [47.15, 31.84], [47.28, 31.5], [47.44, 31.0]] },
    { n: 'Euphrates', w: [0.42, 0.66], at: [[40.2, 35.0], [41.05, 34.4], [41.98, 34.37], [42.38, 34.13], [42.83, 33.64], [43.3, 33.43], [43.78, 33.3], [44.27, 32.78], [44.22, 32.5], [44.4, 32.03], [44.7, 31.75], [45.28, 31.31], [45.8, 31.2], [46.26, 31.05], [46.9, 30.95], [47.44, 31.0]] },
    { n: 'Shatt al-Arab', w: [0.85, 0.95], at: [[47.44, 31.0], [47.83, 30.53], [48.2, 30.3], [48.5, 29.98]] },
    { n: 'Great Zab', w: [0.2, 0.3], at: [[44.0, 37.7], [43.75, 37.2], [43.9, 36.7], [43.6, 36.3], [43.38, 35.98]] },
    { n: 'Little Zab', w: [0.2, 0.28], at: [[45.7, 36.2], [45.2, 36.0], [44.6, 35.85], [44.1, 35.65], [43.42, 35.24]] },
    { n: 'Diyala', w: [0.2, 0.32], at: [[46.2, 35.3], [45.7, 35.1], [45.2, 34.5], [44.95, 34.1], [44.7, 33.75], [44.5, 33.25]] },
    { n: 'Hilla branch', w: [0.26, 0.26], at: [[44.29, 32.74], [44.43, 32.48], [44.9, 31.99], [45.28, 31.31]] },
    { n: 'Gharraf', w: [0.22, 0.2], at: [[45.82, 32.5], [46.05, 31.95], [46.18, 31.5], [46.26, 31.05]] },
  ];
  // lakes: longitude, latitude, half width, half height, turn
  const LAKES = [[43.05, 34.0, 2.5, 5.4, 0.1], [43.35, 32.78, 2.1, 3.4, -0.15], [43.42, 33.18, 1.7, 1.1, 0], [42.72, 36.75, 2.0, 1.2, 0.6], [44.98, 34.32, 1.5, 1.0, 0.4], [44.95, 36.1, 0.95, 1.7, -0.4], [44.12, 31.95, 1.1, 2.3, -0.3], [47.05, 30.72, 4.0, 1.25, 0.05], [47.0, 31.35, 2.4, 1.7, 0.3], [47.62, 31.45, 1.5, 2.6, 0.1], [46.55, 31.5, 1.3, 1.0, 0.2]];
  // sights: model, longitude, latitude, footprint in cells, turn
  const STAND = [['zakho', 42.68, 37.14, 5.0, 0.1], ['hilltown', 43.6, 37.12, 5.6, -0.2], ['nineveh', 43.35, 36.5, 6.2, -0.15], ['hadba', 42.95, 36.2, 3.6, 0.2], ['hatra', 42.72, 35.59, 6.0, 0.15], ['citadel', 44.0, 35.95, 6.2, 0], ['gurgur', 44.2, 35.55, 5.2, 0.2], ['hilltown', 45.75, 35.95, 5.4, 0.25], ['hilltown', 44.65, 36.65, 5.2, 0.1],
    ['malwiya', 43.95, 34.25, 6.4, -0.1], ['roundcity', 44.3, 33.45, 6.0, 0], ['taqkasra', 44.62, 33.12, 4.4, 0.1], ['ishtar', 44.55, 32.62, 5.0, 0.2], ['ukhaidir', 43.6, 32.44, 6.0, 0.15], ['noria', 42.7, 33.8, 4.2, -0.2], ['khan', 41.2, 33.0, 4.2, 0.2], ['khan', 44.25, 31.5, 4.0, -0.2], ['nippur', 45.23, 32.13, 4.8, 0.15], ['wasit', 46.3, 32.2, 5.0, -0.1],
    ['uruk', 45.64, 31.32, 6.4, 0.1], ['urziggurat', 46.1, 30.9, 6.6, 0.2], ['mudhif', 46.95, 31.15, 4.8, 0.3], ['mudhif', 47.35, 31.75, 4.8, -0.3], ['basra', 47.85, 30.6, 6.4, 0.05], ['noria', 44.95, 33.95, 3.8, 0.2],
    ['farm', 45.3, 32.75, 3.6, 0.1], ['farm', 44.75, 34.05, 3.4, -0.2], ['hillvillage', 42.3, 36.3, 3.4, 0.2], ['farm', 43.7, 34.75, 3.4, 0.1], ['farm', 44.05, 32.45, 3.2, -0.1], ['farm', 44.9, 32.2, 3.2, 0.2], ['farm', 46.0, 32.85, 3.4, -0.2], ['hillvillage', 44.1, 35.9, 3.0, 0.1], ['oil', 47.45, 32.05, 3.4, 0.2], ['oil', 47.4, 30.35, 3.6, -0.2],
    ['dunes', 41.6, 32.0, 7.5, 0.4], ['dunes', 43.0, 31.0, 7.5, 0.5], ['dunes', 45.6, 30.1, 8.0, 0.35], ['dunes', 44.4, 30.3, 7.0, 0.6], ['dunes', 40.4, 32.9, 6.5, 0.3], ['dunes', 42.4, 34.9, 6.0, 0.5], ['tent', 40.6, 33.7, 2.0, 0.3], ['tent', 42.1, 32.6, 2.0, -0.2], ['tent', 45.0, 30.7, 2.0, 0.2], ['tent', 43.7, 30.8, 1.9, 0.5], ['tent', 41.9, 35.6, 1.9, 0.1], ['tent', 46.6, 30.2, 1.9, -0.3]];
  // what stands beside some of them: model, offset in footprints, size, turn
  const LINE = (n, x, z, dx, dz, t, ks = ['camel', 'camel2']) => Array.from({ length: n }, (_, i) => [ks[i % ks.length], x + dx * i, z + dz * i + 0.02 * Math.sin(i * 2.1), 0.16 + 0.012 * (i % 3), t + 0.09 * Math.sin(i * 1.7)]);
  const WITH = { nineveh: [['lamassu', -0.098, 0.135, 0.105, 0], ['lamassu', 0.098, 0.135, 0.105, 0]], khan: LINE(4, -0.55, 0.62, 0.21, 0.03, 0), gurgur: [['pumpjack', 0.62, 0.32, 0.3, 0.3], ['pumpjack', -0.66, -0.1, 0.3, -0.2]], oil: [['pumpjack', 0.75, 0.15, 0.42, 0.3], ['pumpjack', -0.72, 0.35, 0.42, -0.1], ['pumpjack', 0.42, 0.72, 0.42, 0.1]],
    tent: [['tent', 1.1, 0.35, 0.85, 0.6], ['tent', -0.55, 1.05, 0.8, -0.5], ...LINE(3, 0.45, 1.3, 0.42, 0.06, 0.4).map(q => [q[0], q[1], q[2], 0.42, q[4]]), ...Array.from({ length: 7 }, (_, i) => ['goat', -0.9 + (i % 4) * 0.2, -0.5 - (i >> 2) * 0.22, 0.14, i * 1.7])], dunes: LINE(6, -0.42, 0.5, 0.155, -0.012, 0.05).map(q => [q[0], q[1], q[2], 0.12, q[4]]) };

  let tiles = [], ground = null; const mats = {};
  const add = T.Object3D.prototype.add, Canvas = T.CanvasTexture;
  T.CanvasTexture = function (cv, ...rest) { // the painted ground, taken at twice the size so that fields and tracks stay sharp close up
    if (!here() || !cv || !cv.width || rest.length || Math.abs(cv.width / cv.height - W / H) > 0.01 || cv.width < W * 4) return new Canvas(cv, ...rest);
    const big = document.createElement('canvas'), k = Math.min(2, 4096 / cv.width); big.width = cv.width * k | 0; big.height = cv.height * k | 0; big.getContext('2d').drawImage(cv, 0, 0, big.width, big.height);
    const tex = new Canvas(big); ground = { from: cv, big, tex }; return tex;
  };
  T.CanvasTexture.prototype = Canvas.prototype;
  const group = T.Group.prototype.add;
  T.Group.prototype.add = function (...o) {
    const m = o[0];
    if (o.length === 1 && m && m.isMesh && here()) {
      try {
        const key = String(m.userData.key || '');
        if (m.userData.p >= 0 && Array.isArray(m.material) && !m.isInstancedMesh) { if (m.userData.p === 0) tiles = []; tile(m); }
        else if (m.isInstancedMesh && key.startsWith('tree-')) { mats[key.slice(5)] = m; if (/broad|oak|scrub/.test(key) && m.instanceColor) { const a = m.instanceColor.array; for (let i = 0; i < a.length; i += 3) { a[i] *= 0.74; a[i + 1] *= 0.66; a[i + 2] *= 0.7; } } } // the greens of a dry country
        else if (m.isInstancedMesh && key.startsWith('mt-')) m.material.color.setRGB(0.84, 0.82, 0.8);
        else if (m.isInstancedMesh && key.startsWith('mes-')) m.material.color.setRGB(1.2, 1.17, 1.1);
        else if (m.material && m.material.uniforms && m.material.uniforms.uDist && tiles.length === P.length) finish(this);
      } catch (e) { console.warn('Iraq land', e); }
    }
    return group.apply(this, o);
  };
  const skins = {}, LIFT = { lamassu: [1.7, 1.56, 1.28], pumpjack: [0.72, 0.95, 0.95], ishtar: [0.74, 0.78, 0.66], urziggurat: [1.02, 0.95, 0.84], hatra: [1.02, 0.96, 0.86] };
  const skin = n => skins[n] || (skins[n] = new T.MeshStandardMaterial({ map: M.pic[KEY(n)], roughness: 0.86, metalness: 0, envMapIntensity: 1.2, color: new T.Color(...(LIFT[n] || [1.2, 1.17, 1.1])) }));
  function tile(mesh) {
    const i = mesh.userData.p, deco = mesh.children.find(c => c.userData.p === i && c.isMesh); mesh.geometry.computeBoundingBox(); tiles[i] = { mesh, deco, top: mesh.geometry.boundingBox.max.y }; if (!deco) return;
    // the boulders, sheds and tents the game cuts from plain blocks are left out: everything on this map is a made model
    const c = deco.geometry.attributes; for (const k in c) deco.geometry.setAttribute(k, new T.Float32BufferAttribute(new Float32Array(3 * c[k].itemSize), c[k].itemSize)); deco.geometry.setIndex(null); deco.geometry.computeBoundingBox(); deco.geometry.computeBoundingSphere();
  }
  const provAt = (x, z) => { const a = Math.floor(x), b = Math.floor(z); return a >= 0 && b >= 0 && a < W && b < H ? G[b * W + a] - 1 : -1; };
  const smooth = (pts, times) => { for (let t = 0; t < times; t++) { const o = [pts[0]]; for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [pts[i], pts[i + 1]]; o.push([a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]); } o.push(pts[pts.length - 1]); pts = o; } return pts; };

  // ---------- what is in the way: the ring round each town, and the mountains ----------
  const SUB = 3;
  function survey(root) {
    const w = W * SUB, h = H * SUB, n = w * h, cost = new Float32Array(n), size = P.map(() => 0); for (let k = 0; k < W * H; k++) if (G[k] > 0) size[G[k] - 1]++;
    const mean = size.reduce((a, b) => a + b) / P.length, ms = Math.max(1.1, Math.min(3, Math.sqrt(mean) * 0.27)), ring = P.map((p, i) => Math.max(1.6, ms * 0.95 * Math.max(0.62, Math.min(1, Math.sqrt(size[i] / mean) * 1.1)))), peaks = [];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) cost[y * w + x] = G[(y / SUB | 0) * W + (x / SUB | 0)] > 0 ? 1 : 1e9;
    const mark = (px, pz, r, c) => { const x0 = Math.max(0, Math.floor((px - r) * SUB)), x1 = Math.min(w - 1, Math.ceil((px + r) * SUB)), y0 = Math.max(0, Math.floor((pz - r) * SUB)), y1 = Math.min(h - 1, Math.ceil((pz + r) * SUB)); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) if (Math.hypot((x + 0.5) / SUB - px, (y + 0.5) / SUB - pz) <= r) cost[y * w + x] += c; };
    P.forEach((p, i) => mark(p.lx + 0.5, p.ly + 0.5, ring[i] * 1.22, 60));
    const m4 = new T.Matrix4(), v = new T.Vector3(), q = new T.Quaternion(), s = new T.Vector3();
    for (const m of root.children) if (m.isInstancedMesh && /^mt-/.test(m.userData.key || '')) for (let j = 0; j < m.count; j++) { m.getMatrixAt(j, m4); m4.decompose(v, q, s); const hill = /hill/.test(m.userData.key), r = s.x * (hill ? 0.8 : 0.95); peaks.push([v.x, v.z, r, hill]); mark(v.x, v.z, r, hill ? 3 : 14); }
    return { w, h, n, cost, ring, peaks, at: (x, z) => Math.min(h - 1, Math.max(0, Math.floor(z * SUB))) * w + Math.min(w - 1, Math.max(0, Math.floor(x * SUB))) };
  }
  // the cheapest way from one point to another, staying close to the true course
  function route(sv, pts) {
    const { w, h, n, cost, at } = sv, dist = new Float64Array(n).fill(1e9), from = new Int32Array(n).fill(-1), heap = [], up = (k, d) => { let i = heap.length; heap.push([d, k]); while (i) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } };
    const pop = () => { const a = heap[0], b = heap.pop(); if (heap.length) { heap[0] = b; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[i][0] <= heap[c][0]) break; [heap[c], heap[i]] = [heap[i], heap[c]]; i = c; } } return a; };
    const off = new Float32Array(n).fill(99); // how far each spot is from the true line
    for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [pts[i], pts[i + 1]], dx = b[0] - a[0], dz = b[1] - a[1], l2 = dx * dx + dz * dz || 1, x0 = Math.max(0, (Math.min(a[0], b[0]) - 7) * SUB | 0), x1 = Math.min(w - 1, (Math.max(a[0], b[0]) + 7) * SUB | 0), y0 = Math.max(0, (Math.min(a[1], b[1]) - 7) * SUB | 0), y1 = Math.min(h - 1, (Math.max(a[1], b[1]) + 7) * SUB | 0);
      for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const px = (x + 0.5) / SUB, pz = (y + 0.5) / SUB, t = Math.max(0, Math.min(1, ((px - a[0]) * dx + (pz - a[1]) * dz) / l2)), d = Math.hypot(px - a[0] - dx * t, pz - a[1] - dz * t), k = y * w + x; if (d < off[k]) off[k] = d; } }
    const start = at(...pts[0]), stop = at(...pts[pts.length - 1]); dist[start] = 0; up(start, 0);
    while (heap.length) { const [d, k] = pop(); if (d > dist[k]) continue; if (k === stop) break; for (const [o, l] of [[-1, 1], [1, 1], [-w, 1], [w, 1], [-w - 1, 1.414], [-w + 1, 1.414], [w - 1, 1.414], [w + 1, 1.414]]) { const q = k + o; if (q < 0 || q >= n || cost[q] > 1e8 || off[q] > 7) continue; const e = d + l * (cost[q] + off[q] * off[q] * 0.5 + off[q] * 0.3); if (e < dist[q]) { dist[q] = e; from[q] = k; up(q, e); } } }
    if (dist[stop] > 1e8) return null; const out = []; for (let k = stop; k >= 0; k = from[k]) out.push([((k % w) + 0.5) / SUB, (Math.floor(k / w) + 0.5) / SUB]); return out.reverse();
  }

  function finish(root) {
    const t0 = performance.now(), sv = survey(root), rivers = flow(sv), lakes = pond(sv, rivers), sights = settle(sv, rivers, lakes), feeders = ditches(sv, rivers, sights), runs = [...rivers, ...feeders];
    puddles(sv, runs, lakes, sights); clear(runs, lakes, sights); dig(runs); fill(lakes); plant(runs, lakes, sights, sv); paint(runs, lakes, sights, sv); put(sights); sands(sights); hearths(root, sights);
    window.__irqLand = { ms: Math.round(performance.now() - t0), rivers: rivers.map(r => [r.n, r.pts.length]), feeders: feeders.length, lakes: lakes.length, sights: sights.map(s => [s.n, P[s.p].n, +s.k.toFixed(1), +s.moved.toFixed(1)]), lost: sights.lost };
  }

  // ---------- the rivers ----------
  function flow(sv) {
    const out = [];
    for (const r of RIVERS) {
      const all = r.at.map(q => XY(...q)), fine = []; all.forEach((a, i) => { const b = all[i + 1]; if (!b) return fine.push(a); for (let t = 0; t < 8; t++) fine.push([a[0] + (b[0] - a[0]) * t / 8, a[1] + (b[1] - a[1]) * t / 8]); });
      let a = fine.findIndex(q => provAt(...q) >= 0), z = fine.length - 1; while (z > a && provAt(...fine[z]) < 0) z--; if (a < 0 || z - a < 4) continue;
      const near = q => { let best = null, bd = 2.6; for (const o of out) for (const p of o.pts) { const d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d < bd) { bd = d; best = p; } } return best; }, head = near(fine[a]), foot = near(fine[z]), line = fine.slice(a, z + 1); if (head) line[0] = head; if (foot) line[line.length - 1] = foot;
      let way = route(sv, line); if (!way) { console.warn('Iraq river', r.n); continue; }
      way = way.filter((q, i) => i % 4 === 0 || i === way.length - 1); if (head) way[0] = head; if (foot) way[way.length - 1] = foot;
      // gentle bends of its own, so no reach runs straight
      let len = 0; way = way.map((q, i) => { if (!i || i === way.length - 1) return q; const A = way[i - 1], B = way[i + 1], l = Math.hypot(B[0] - A[0], B[1] - A[1]) || 1; len += Math.hypot(q[0] - A[0], q[1] - A[1]); const o = Math.sin(len * 0.95 + r.n.length) * 0.34 + Math.sin(len * 0.41 + 2) * 0.2, e = [q[0] - (B[1] - A[1]) / l * o, q[1] + (B[0] - A[0]) / l * o]; return sv.cost[sv.at(...e)] < 50 ? e : q; });
      const pts = smooth(way, 3).map((q, i, L) => [q[0], q[1], r.w[0] + (r.w[1] - r.w[0]) * i / (L.length - 1)]);
      if (!foot) { const e = pts[pts.length - 1], b = pts[pts.length - 6], l = Math.hypot(e[0] - b[0], e[1] - b[1]) || 1; for (let t = 1; t < 5; t++) pts.push([e[0] + (e[0] - b[0]) / l * t * 0.4, e[1] + (e[1] - b[1]) / l * t * 0.4, r.w[1]]); }
      out.push({ n: r.n, pts, big: r.w[1] > 0.5, true_: fine, join: !!foot, born: !!head }); pts.forEach(q => { sv.wet = sv.wet || new Uint8Array(sv.n); });
    }
    return out;
  }
  const nearRun = (runs, x, z, reach) => { let bd = reach; for (const r of runs) for (let i = 0; i < r.pts.length; i += 2) { const q = r.pts[i], d = Math.hypot(q[0] - x, q[1] - z) - q[2]; if (d < bd) bd = d; } return bd; };
  // lakes keep inside one province and out of the towns' rings
  function pond(sv, rivers) {
    const R = noise(77), out = [];
    for (const [lon, lat, rx, rz, turn] of LAKES) {
      const [x, z] = XY(lon, lat), p = provAt(x, z); if (p < 0 || sv.cost[sv.at(x, z)] > 20) continue; const N = 44, a0 = R() * 9, edge = [];
      for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2, wob = 1 + 0.16 * Math.sin(a * 3 + a0) + 0.1 * Math.sin(a * 5 + a0 * 2) + 0.05 * Math.sin(a * 9 + a0), ux = Math.cos(a) * rx * wob, uz = Math.sin(a) * rz * wob, dx = ux * Math.cos(turn) - uz * Math.sin(turn), dz = ux * Math.sin(turn) + uz * Math.cos(turn); let t = 0; while (t < 1 && provAt(x + dx * (t + 0.05), z + dz * (t + 0.05)) === p && sv.cost[sv.at(x + dx * (t + 0.05), z + dz * (t + 0.05))] < 12) t += 0.05; edge.push(Math.max(0.12, t * 0.94)); edge[i] = [dx * edge[i], dz * edge[i]]; }
      for (let s = 0; s < 2; s++) { const e = edge.map(q => q.slice()); edge.forEach((q, i) => { const a = e[(i + N - 1) % N], b = e[(i + 1) % N]; q[0] = (a[0] + q[0] * 2 + b[0]) / 4; q[1] = (a[1] + q[1] * 2 + b[1]) / 4; }); }
      out.push({ p, x, z, edge, r: Math.max(...edge.map(q => Math.hypot(...q))) });
    }
    return out;
  }
  // and in the marsh country, many small open waters among the reeds
  function puddles(sv, runs, lakes, sights) {
    const R = noise(5150), LAND = PROV_LAND[ID]; for (let t = 0, n = 0; t < 900 && n < 34; t++) {
      const x = R() * W, z = R() * H, p = provAt(x, z), rx = 0.5 + R() * R() * 1.3; if (p < 0 || LAND[P[p].n] !== 'irq-reeds' || sv.cost[sv.at(x, z)] > 4 || nearRun(runs, x, z, 4) < rx + 0.5 || lakes.some(l => Math.hypot(l.x - x, l.z - z) < l.r + rx + 0.5) || sights.some(s => Math.hypot(s.x - x, s.z - z) < s.r + rx + 0.4)) continue;
      let ok = true; for (let a = 0; a < 8; a++) if (provAt(x + Math.cos(a * 0.785) * (rx + 0.8), z + Math.sin(a * 0.785) * (rx + 0.8)) !== p) ok = false; if (!ok) continue;
      const a0 = R() * 9, f = 0.6 + R() * 0.4, turn = R() * 3, edge = Array.from({ length: 28 }, (_, i) => { const a = i / 28 * Math.PI * 2, k = rx * (1 + 0.2 * Math.sin(a * 2 + a0) + 0.12 * Math.sin(a * 5 + a0)), u = Math.cos(a) * k, v = Math.sin(a) * k * f; return [u * Math.cos(turn) - v * Math.sin(turn), u * Math.sin(turn) + v * Math.cos(turn)]; });
      lakes.push({ p, x, z, edge, r: Math.max(...edge.map(q => Math.hypot(...q))), small: true }); n++;
    }
  }
  const inLake = (lakes, x, z, more = 0) => lakes.some(l => { const dx = x - l.x, dz = z - l.z, d = Math.hypot(dx, dz); if (d > l.r + more) return false; const a = Math.atan2(dz, dx); let best = 9, e = 0; for (const q of l.edge) { const b = Math.abs(Math.atan2(Math.sin(Math.atan2(q[1], q[0]) - a), Math.cos(Math.atan2(q[1], q[0]) - a))); if (b < best) { best = b; e = Math.hypot(...q); } } return d < e + more; });

  // ---------- each sight goes to its true place, then steps aside for towns, mountains, water and its neighbours ----------
  function settle(sv, rivers, lakes) {
    const out = []; out.lost = [];
    const free = (x, z, r, tall, p, own) => { const q = provAt(x, z); if (q < 0 || own && q !== p) return false; for (let a = 0; a < 8; a++) if (provAt(x + Math.cos(a * 0.785) * r * 0.86, z + Math.sin(a * 0.785) * r * 0.86) !== q) return false;
      if (P.some((c, i) => { const dx = x - c.lx - 0.5, dz = z - c.ly - 0.5; return Math.hypot(dx, dz) < sv.ring[i] * 1.16 + r * 0.9 + (dz > 0 && Math.abs(dx) < r + 1.5 ? tall : 0); })) return false;
      if (sv.peaks.some(m => Math.hypot(x - m[0], z - m[1]) < m[2] * (m[3] ? 0.7 : 1) + r * 0.85) || out.some(o => Math.hypot(x - o.x, z - o.z) < o.r + r + 0.2) || inLake(lakes, x, z, r + 0.2)) return false; return nearRun(rivers, x, z, r + 1) > r * 0.95 + 0.15; };
    const HIGH = { malwiya: 3, hadba: 2.6, hatra: 1.4, nineveh: 1.6, urziggurat: 1.7, citadel: 1.2, gurgur: 1.6, hilltown: 1.8, ishtar: 1.8, taqkasra: 1.6, dunes: 0.4, tent: 0.3, farm: 0.5 };
    for (const [n, lon, lat, k0, ry] of STAND) {
      const [x0, z0] = XY(lon, lat), p = provAt(x0, z0), life = n === 'dunes' || n === 'tent' || n === 'farm' || n === 'oil'; let hit = null;
      for (const f of life ? [1, 0.8] : [1, 0.9, 0.8, 0.7, 0.6, 0.5]) { const k = k0 * f, r = k * 0.5; for (const own of [true, false]) { for (let d = 0; d < (own ? 11 : 5) && !hit; d += 0.45) for (let a = 0, m = Math.max(1, Math.round(d * 7)); a < m && !hit; a++) { const x = x0 + Math.cos(a / m * 6.283) * d, z = z0 + Math.sin(a / m * 6.283) * d; if (free(x, z, r, (HIGH[n] || 1.1) * f, p, own)) hit = { n, x, z, k, r, ry, p: provAt(x, z), moved: d }; } if (hit) break; } if (hit) break; }
      if (hit) out.push(hit); else out.lost.push(n);
    }
    return out;
  }
  function put(sights) {
    const by = {};
    for (const s of sights) for (const [n, dx, dz, k, t] of [[s.n, 0, 0, 1, 0], ...(WITH[s.n] || [])]) { const c = Math.cos(s.ry), q = Math.sin(s.ry), x = s.x + (dx * c + dz * q) * s.k, z = s.z + (dz * c - dx * q) * s.k; if (n !== s.n && provAt(x, z) !== s.p) continue; (by[s.p + ':' + n] = by[s.p + ':' + n] || []).push([x, z, k * s.k, s.ry + t]); }
    const m4 = new T.Matrix4(), q = new T.Quaternion(), up = new T.Vector3(0, 1, 0), v = new T.Vector3(), s3 = new T.Vector3();
    for (const id in by) { const [p, n] = id.split(':'), t = tiles[p]; if (!M.geo[KEY(n)] || !t.deco) continue; const m = new T.InstancedMesh(M.geo[KEY(n)], skin(n), by[id].length); by[id].forEach(([x, z, k, a], j) => m.setMatrixAt(j, m4.compose(v.set(x, t.top - 0.012 - k * 0.008, z), q.setFromAxisAngle(up, a), s3.set(k, k, k)))); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.userData.p = +p; add.call(t.deco, m); }
  }

  // ---------- sand seas: ridges with a long slope to the wind and a steep one behind, thinning out into the plain ----------
  const sandMat = new T.MeshStandardMaterial({ vertexColors: true, roughness: 1, transparent: true });
  function sands(sights) {
    for (const s of sights) if (s.n === 'dunes') {
      const R = noise(s.x * 97 + s.z * 31 | 0), a0 = R() * 9, NX = 72, NZ = 52, rx = s.k * 0.66, rz = s.k * 0.46, c = Math.cos(s.ry), q = Math.sin(s.ry), pos = [], col = [], idx = [], SAND = lin('#a67d4f'), PALE = lin('#bd9665'), t = tiles[s.p], ss = (a, b, x) => { const e = Math.max(0, Math.min(1, (x - a) / (b - a))); return e * e * (3 - 2 * e); };
      for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) {
        const u = i / NX * 2 - 1, v = j / NZ * 2 - 1, rr = Math.hypot(u, v) * (1 + 0.10 * Math.sin(Math.atan2(v, u) * 3 + a0) + 0.06 * Math.sin(Math.atan2(v, u) * 7 + a0)), fall = Math.max(0, 1 - rr * rr);
        const ph = u * 1.75 + 0.30 * Math.sin(v * 2.6 + a0) + 0.16 * Math.sin(v * 5.7 + a0 * 2) + 5, k = Math.floor(ph), f = ph - k, crest = f < 0.72 ? ss(-0.1, 0.72, f) : 1 - ss(0.72, 1.0, f), big = 0.55 + 0.45 * Math.sin(v * 3.1 + k * 2.4 + a0), h = Math.pow(fall, 0.9) * (0.10 + crest * big) * 0.95;
        const x = u * rx, z = v * rz, wx = s.x + x * c + z * q, wz = s.z + z * c - x * q, on = provAt(wx, wz) === s.p ? 1 : 0, m = ss(0.1, 1, crest * big); pos.push(wx, t.top + 0.012 + h * on, wz); col.push(SAND.r + (PALE.r - SAND.r) * m, SAND.g + (PALE.g - SAND.g) * m, SAND.b + (PALE.b - SAND.b) * m, ss(0.0, 0.42, fall) * on);
        if (i < NX && j < NZ) { const o = j * (NX + 1) + i; idx.push(o, o + NX + 1, o + 1, o + 1, o + NX + 1, o + NX + 2); }
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new T.Float32BufferAttribute(col, 4)); g.setIndex(idx); g.computeVertexNormals(); const m = new T.Mesh(g, sandMat); m.castShadow = m.receiveShadow = true; m.userData.p = s.p; add.call(t.deco, m);
    }
  }

  // ---------- small channels off the rivers, side by side like the bones of a fish, as the levees here were always watered ----------
  function ditches(sv, rivers, sights) {
    const R = noise(311), out = [], WET = new Set(['irq-dates', 'irq-middle', 'irq-reeds']), land = p => p < 0 ? '' : (PROV_LAND[ID] || {})[P[p].n];
    for (const r of rivers) {
      let len = 0, next = 2; const L = r.pts;
      for (let i = 1; i < L.length - 6; i++) {
        len += Math.hypot(L[i][0] - L[i - 1][0], L[i][1] - L[i - 1][1]); if (len < next) continue; next = len + 1.7 + R() * 1.5; const p = provAt(L[i][0], L[i][1]); if (!WET.has(land(p))) continue;
        for (const side of R() < 0.75 ? [-1, 1] : [R() < 0.5 ? -1 : 1]) {
          const a = L[i - 1], b = L[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; let dir = Math.atan2(b[1] - a[1], b[0] - a[0]) + side * (1.05 + R() * 0.35), x = L[i][0], z = L[i][1]; const pts = [[x, z, 0.1]], want = 3 + R() * 5.5, turn = (R() - 0.5) * 0.1; let d = 0;
          while (d < want) { dir += turn + (R() - 0.5) * 0.09; const nx = x + Math.cos(dir) * 0.42, nz = z + Math.sin(dir) * 0.42; if (provAt(nx, nz) !== p || provAt(nx + Math.cos(dir), nz + Math.sin(dir)) !== p || sv.cost[sv.at(nx, nz)] > 4 || sights.some(s => Math.hypot(s.x - nx, s.z - nz) < s.r + 0.35) || d > 1.4 && (nearRun(rivers, nx, nz, 2) < 0.9 || out.some(o => o.pts.some(q => Math.hypot(q[0] - nx, q[1] - nz) < 1.0)))) break; x = nx; z = nz; d += 0.42; pts.push([x, z, 0.1]); }
          if (d > 2) out.push({ n: '', pts: smooth(pts.map(q => q.slice(0, 2)), 1).map((q, j, A) => [q[0], q[1], 0.115 - 0.04 * j / A.length]), small: true });
        }
      }
    }
    return out;
  }
  // the game's own trees and houses that would stand in the water or under a sight are folded away
  function clear(runs, lakes, sights) {
    const all = window.__v3 ? __v3().tiles : []; let n = 0;
    for (const t of all) for (const o of t.inst || []) { if (/^mt-/.test(o.key)) continue; const tree = /^tree-/.test(o.key), r = tree ? 0.3 : o.k * 0.5; if (sights.some(s => Math.hypot(s.x - o.x, s.z - o.z) < s.r * 0.98 + r * 0.8) || nearRun(runs, o.x, o.z, 3) < r + 0.05 || inLake(lakes, o.x, o.z, r)) { o.k = o.sy = o.sz = 1e-5; n++; o.mesh.setMatrixAt(o.j, new T.Matrix4().makeScale(1e-5, 1e-5, 1e-5)); o.mesh.instanceMatrix.needsUpdate = true; } }
    return n;
  }

  // ---------- drawing the water: a bank of earth each side, grass at its edge, the stream between ----------
  let river = null;
  const water = () => { if (river) return river; const m = typeof MAPLIGHT !== 'undefined' && MAPLIGHT && MAPLIGHT.stream(); if (!m) return river = new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.22, side: T.DoubleSide }); m.uniforms.uDeep.value.copy(lin('#1f4a46')); m.uniforms.uMid.value.copy(lin('#3f7467')); m.uniforms.uEdge.value.copy(lin('#6f7040')); return river = m; };
  const meshOf = (d, mat, p) => { if (!d.i.length) return; const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(d.p, 3)); g.setAttribute('color', new T.Float32BufferAttribute(d.c, d.r ? 3 : 4)); if (d.r) g.setAttribute('run', new T.Float32BufferAttribute(d.r, 2)); g.setIndex(d.i); g.computeVertexNormals(); const m = new T.Mesh(g, mat); m.receiveShadow = true; m.userData.p = p; add.call(tiles[p].deco || tiles[p].mesh, m); };
  const bankMat = new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.96, side: T.DoubleSide, transparent: true, depthWrite: false });
  function dig(runs) {
    const bank = P.map(() => ({ p: [], c: [], i: [] })), wat = P.map(() => ({ p: [], c: [], i: [], r: [] })), GRASS = lin('#6d7440'), EARTH = lin('#8a7448'), DAMP = lin('#3d3c22'), BLUE = lin('#4f8a86'), DEEP = lin('#1f5a5c'); let layer = 0;
    const near = new Map(), spot = (x, z) => Math.floor(x) * 1000 + Math.floor(z); for (const r of runs) for (const [x, z, w] of r.pts) { const k = spot(x, z); if (!near.has(k)) near.set(k, []); near.get(k).push([x, z, r, w]); }
    const inside = (x, z, own) => { for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (const [u, v, r, w] of near.get(spot(x + a, z + b)) || []) if (r !== own && Math.hypot(u - x, v - z) < w + 0.05) return true; return false; };
    for (const run of runs) {
      const pts = run.pts, y = run.small ? 0.012 + (layer = (layer + 1) % 5) * 0.0011 : run.big ? 0.026 + (run.n === 'Euphrates' ? 0.0022 : run.n === 'Tigris' ? 0 : 0.0044) : 0.0205 + (layer = (layer + 1) % 4) * 0.0011; let open = null, len = 0;
      const line = pts.map(([x, z, w], i) => { const [ax, az] = pts[Math.max(0, i - 1)], [bx, bz] = pts[Math.min(pts.length - 1, i + 1)], l = Math.hypot(bx - ax, bz - az) || 1; if (i) len += Math.hypot(x - pts[i - 1][0], z - pts[i - 1][1]); return [x, z, -(bz - az) / l, (bx - ax) / l, provAt(x, z), len, w]; }); run.at = line;
      const row = (p, i, joined) => {
        const [x, z, nx, nz, , , w0] = line[i], small = run.small, w = w0 * (1 + (small ? 0 : 0.14 * Math.sin(line[i][5] * 0.7) + 0.08 * Math.sin(line[i][5] * 1.9))), e = small ? 0.5 : 1, top = tiles[p].top + y, B = bank[p], A = wat[p], b0 = B.p.length / 3, a0 = A.p.length / 3;
        const rows = [[-w - 0.55 * e, 0, GRASS, 0], [-w - 0.16 * e, 0.045 * e, EARTH, 0.8], [-w, 0, DAMP, 1]], all = [...rows, ...rows.map(([o, a, c, f]) => [-o, a, c, f]).reverse()];
        for (const [o, a, c, f] of all) { const vx = x + nx * o, vz = z + nz * o, sunk = inside(vx, vz, run); B.p.push(vx, top + (sunk ? -0.14 : a - 0.008), vz); B.c.push(c.r, c.g, c.b, f); }
        for (const [o, c] of [[-w - 0.02, BLUE], [0, DEEP], [w + 0.02, BLUE]]) { A.p.push(x + nx * o, top, z + nz * o); A.c.push(c.r, c.g, c.b); A.r.push(o / w, line[i][5]); }
        if (joined) { for (const q of [0, 1, 3, 4]) { const a = b0 - 6 + q, b = b0 + q; B.i.push(a, a + 1, b, a + 1, b + 1, b); } for (const q of [0, 1]) { const a = a0 - 3 + q, b = a0 + q; A.i.push(a, a + 1, b, a + 1, b + 1, b); } }
      };
      line.forEach((s, i) => { const p = s[4] < 0 ? open : s[4]; if (p === null) return; if (open !== null && p !== open) { row(open, i, true); row(p, i - 1, false); row(p, i, true); } else row(p, i, open === p); open = p; });
    }
    P.forEach((_, p) => { meshOf(bank[p], bankMat, p); meshOf(wat[p], water(), p); });
  }
  function fill(lakes) {
    const EDGE = lin('#4f8a86'), DEEP = lin('#1f5a5c'), SAND = lin('#c0a877'), DAMP = lin('#4a4a2c');
    for (const l of lakes) {
      const A = { p: [], c: [], i: [], r: [] }, B = { p: [], c: [], i: [] }, N = l.edge.length, y = tiles[l.p].top + 0.0225; A.p.push(l.x, y, l.z); A.c.push(DEEP.r, DEEP.g, DEEP.b); A.r.push(0, 0);
      [0.45, 0.8, 1.01].forEach((f, j) => { l.edge.forEach(([a, b], i) => { A.p.push(l.x + a * f, y, l.z + b * f); const c = j < 2 ? DEEP : EDGE; A.c.push(c.r, c.g, c.b); A.r.push([0.2, 0.62, 1][j], i * 0.4); const n = (i + 1) % N, k = 1 + j * N; if (!j) A.i.push(0, k + n, k + i); else A.i.push(k - N + i, k - N + n, k + i, k - N + n, k + n, k + i); }); });
      [[1.0, 0, DAMP, 1], [1.0, 0.16, SAND, 0.85], [1.0, 0.75, SAND, 0]].forEach(([, o, c, f], j) => l.edge.forEach(([a, b], i) => { const d = Math.hypot(a, b) || 1; B.p.push(l.x + a + a / d * o, y + (j === 1 ? 0.03 : -0.005), l.z + b + b / d * o); B.c.push(c.r, c.g, c.b, f); if (j) { const n = (i + 1) % N, k = j * N; B.i.push(k - N + i, k - N + n, k + i, k - N + n, k + n, k + i); } }));
      meshOf(B, bankMat, l.p); meshOf(A, water(), l.p);
    }
  }

  // ---------- trees by the water: poplars in the north, date palms in the middle, reeds in the south ----------
  function plant(runs, lakes, sights, sv) {
    if (typeof LOOK3D === 'undefined' || !mats.palm) return; const R = noise(4177), kinds = {}, taken = new Map(), deco = typeof CFG !== 'undefined' && CFG.quality === 'low' ? 0.5 : 1;
    const put = (kind, x, z, k, gap = 0.5) => { const p = provAt(x, z); if (p < 0 || !tiles[p].deco || R() > deco) return; if (sv.cost[sv.at(x, z)] > 4 || sights.some(s => Math.hypot(s.x - x, s.z - z) < s.r) || inLake(lakes, x, z, kind === 'reed' ? -0.35 : 0.1)) return; if (kind !== 'reed' && nearRun(runs, x, z, 1) < 0.1) return;
      const c = Math.floor(x) * 1000 + Math.floor(z), L = taken.get(c) || []; if (gap && L.some(t => Math.hypot(t[0] - x, t[1] - z) < gap)) return; L.push([x, z]); taken.set(c, L); const id = p + ':' + kind; (kinds[id] = kinds[id] || []).push([x, z, k * (0.8 + R() * 0.45), R() * 6.28, R()]); };
    const LAND = PROV_LAND[ID];
    for (const run of runs) { let next = 0.6; for (const [x, z, nx, nz, p, len, w] of run.at) { if (p < 0) continue; const land = LAND[P[p].n], south = land === 'irq-reeds', north = land === 'irq-peaks' || land === 'irq-wheat', dry = land === 'irq-desert';
        if (len > next) { next = len + (run.small ? 1.5 : north ? 0.85 : dry ? 0.7 : 0.5) * (0.6 + R() * 0.8); for (const q of [-1, 1]) { if (R() < (run.small ? 0.5 : 0.2)) continue; const n = run.small ? 1 : 1 + (R() < 0.6) + (R() < 0.35); for (let i = 0; i < n; i++) { const o = q * (w + 0.42 + i * 0.55 + R() * 0.4); put(north ? R() < 0.6 && mats.poplar ? 'poplar' : 'oak' : 'palm', x + nx * o + (R() - 0.5) * 0.4, z + nz * o + (R() - 0.5) * 0.4, north ? 0.95 : 1.28); } } }
        if (south || !north && R() < 0.25) for (const q of [-1, 1]) if (R() < (south ? 0.8 : 0.4) * Math.max(0, Math.sin(len * 0.6 + q * 1.7) + 0.5)) { const o = q * (w - 0.04 + R() * 0.2); put('reed', x + nx * o, z + nz * o, 0.8 + R() * 0.5, 0); } } }
    for (const l of lakes) { const land = LAND[P[l.p].n], south = land === 'irq-reeds', n = l.edge.length; for (let i = 0; i < n * (l.small ? 1.6 : south ? 5 : 2); i++) { const [a, b] = l.edge[Math.floor(R() * n)], f = south ? 0.72 + R() * 0.4 : 0.95 + R() * 0.12; if (south || Math.sin(i * 0.4) > 0) put('reed', l.x + a * f, l.z + b * f, 0.85 + R() * 0.5, 0); if (R() < (south ? 0.18 : 0.06)) put('palm', l.x + a * 1.25, l.z + b * 1.25, 1.2); } }
    // date gardens: planted rows, near the water, in the provinces known for them
    for (const [n, lon, lat, rows, cols, t] of [['Diyala', 44.75, 33.85, 6, 9, 0.4], ['Diyala', 45.05, 33.6, 5, 8, 0.1], ['Karbala', 44.1, 32.75, 5, 7, 0.2], ['Babil', 44.55, 32.35, 5, 8, -0.3], ['Basra', 47.9, 30.75, 6, 10, 0.7], ['Basra', 47.6, 30.5, 6, 8, 0.6], ['Basra', 48.1, 30.35, 5, 8, 0.6], ['Wasit', 45.2, 32.85, 5, 7, 0.1], ['Dhi Qar', 46.4, 31.2, 5, 8, -0.1], ['Baghdad', 44.5, 33.5, 4, 6, 0.2], ['Qadisiyyah', 44.85, 31.85, 5, 7, 0.5]]) { const [x, z] = XY(lon, lat); for (let a = 0; a < rows; a++) for (let b = 0; b < cols; b++) { if (R() < 0.08) continue; const u = (b - cols / 2) * 0.62 + (R() - 0.5) * 0.12, v = (a - rows / 2) * 0.66 + (R() - 0.5) * 0.12; put('palm', x + u * Math.cos(t) - v * Math.sin(t), z + u * Math.sin(t) + v * Math.cos(t), 1.15, 0.4); } }
    const m4 = new T.Matrix4(), q = new T.Quaternion(), up = new T.Vector3(0, 1, 0), v = new T.Vector3(), s = new T.Vector3(), c = new T.Color(), GR = { palm: ['#6c8f42', '#557a38', '#84994c'], poplar: ['#8a9c4a', '#76904a', '#a3a552'], oak: ['#66803c', '#7c8c48', '#8f9450'], reed: ['#8f9a50', '#74884a', '#b0a45c'] };
    for (const id in kinds) { const [p, kind] = id.split(':'), list = kinds[id], src = mats[kind] || mats.palm, geo = kind === 'reed' ? MAPLIGHT && MAPLIGHT.plant('reed') : mats[kind] ? src.geometry : MAPLIGHT.plant(kind); if (!geo) continue; const m = new T.InstancedMesh(geo, src.material, list.length), pal = GR[kind].map(lin); list.forEach(([x, z, k, a, t], j) => { m.setMatrixAt(j, m4.compose(v.set(x, tiles[p].top - 0.02, z), q.setFromAxisAngle(up, a), s.set(k, k * (0.92 + t * 0.35), k))); m.setColorAt(j, c.copy(pal[Math.floor(t * 3)]).multiplyScalar(0.85 + t * 0.3)); }); m.castShadow = kind !== 'reed'; m.receiveShadow = true; m.frustumCulled = false; m.userData.p = +p; add.call(tiles[p].deco, m); }
  }

  // ---------- the painted ground: strips of wheat and green along the water, wide wheat country in the north, dry valleys in the desert ----------
  function paint(runs, lakes, sights, sv) {
    if (!ground) return; const { from, big, tex } = ground, g = big.getContext('2d'), k = big.width / W, R = noise(9091), LAND = PROV_LAND[ID];
    g.globalAlpha = 1; g.drawImage(from, 0, 0, big.width, big.height); g.lineCap = g.lineJoin = 'round';
    const line = (pts, w, c) => { g.lineWidth = w * k; g.strokeStyle = c; g.beginPath(); pts.forEach(([x, z], i) => i ? g.lineTo(x * k, z * k) : g.moveTo(x * k, z * k)); g.stroke(); };
    // the neighbours are drawn as the margin of an old map: warm, pale paper, with the rivers coming in across it
    const mask = document.createElement('canvas'); mask.width = W; mask.height = H; const mg = mask.getContext('2d'), im = mg.createImageData(W, H); for (let i = 0; i < W * H; i++) if (G[i] < 0) { im.data[i * 4] = 196; im.data[i * 4 + 1] = 168; im.data[i * 4 + 2] = 122; im.data[i * 4 + 3] = 150; } mg.putImageData(im, 0, 0); g.imageSmoothingEnabled = true; g.drawImage(mask, 0, 0, big.width, big.height);
    for (const r of runs) if (r.true_) for (const end of [r.true_, r.true_.slice().reverse()]) { const out = []; for (const q of end) { out.push(q); if (provAt(...q) >= 0) break; } if (out.length > 3 && out[0] && provAt(...out[0]) < 0) { line(smooth(out, 2), 1.5, 'rgba(120,112,70,.35)'); line(smooth(out, 2), 0.62, '#4d7a74'); } }
    // dry valleys: pale beds that gather on their way down to the Euphrates, with a dark cut bank on one side
    const beds = [], wadi = (x, z, dir, w, n, deep, own = []) => {
      const pts = [[x, z]], bend = R() * 6; beds.push(own);
      for (let i = 0; i < n; i++) {
        dir += (R() - 0.5) * 0.5 + 0.2 * Math.sin(i * 0.8 + bend); x += Math.cos(dir) * 0.62; z += Math.sin(dir) * 0.62; const p = provAt(x, z);
        if (p < 0 || LAND[P[p].n] !== 'irq-desert' || sv.cost[sv.at(x, z)] > 20 || inLake(lakes, x, z, 0.3) || beds.some(b => b !== own && b.some(q => Math.hypot(q[0] - x, q[1] - z) < 1.7))) break; pts.push([x, z]);
        if (deep && i > 3 && R() < 0.2) { const side = R() < 0.5 ? -1 : 1, a = dir + side * (0.7 + R() * 0.4); own.kids = (own.kids || []).concat([[x + Math.cos(a) * 0.3, z + Math.sin(a) * 0.3, a, w * (0.7 - 0.4 * i / n), Math.round((n - i) * 0.6), deep - 1]]); }
        own.push([x, z]);
      }
      if (pts.length > 4) { const s = smooth(pts, 2), m = s.length, f = i => w * Math.min(1, 0.25 + i / 14) * (1 - 0.85 * i / m); for (const [dx, dz, k, c] of [[0.05, -0.08, 2.8, 'rgba(120,82,50,.055)'], [0.04, -0.07, 1.35, 'rgba(104,70,42,.16)'], [0, 0, 0.9, 'rgba(236,216,176,.34)'], [0, 0.02, 0.3, 'rgba(120,122,74,.20)']]) for (let i = 0; i < m - 1; i += 2) line(s.slice(i, i + 4).map(([a, b]) => [a + dx, b + dz]), f(i) * k, c); }
      for (const k of own.kids || []) wadi(...k.slice(0, 6), Object.assign([], { from: own }));
    };
    { const river = runs.find(r => r.n === 'Euphrates'); let next = 3; for (const [x, z, nx, nz, , len] of river ? river.at : []) { if (len < next) continue; next = len + 5 + R() * 5; for (const q of [-1, 1]) for (let d = 3; d < 22; d += 0.7) { const a = x + nx * d * q, b = z + nz * d * q, p = provAt(a, b); if (p >= 0 && LAND[P[p].n] === 'irq-desert') { wadi(a, b, Math.atan2(nz * q, nx * q) + (R() - 0.5) * 0.5, 0.42, 46, 2); break; } } } }
    // low scarps of limestone across the western plateau, hatched as a mapmaker would
    for (let i = 0; i < 46; i++) { let x = 6 + R() * 100, z = 58 + R() * 100, d = 0.5 + (R() - 0.5) * 0.7; const pts = []; for (let j = 0; j < 9; j++) { const p = provAt(x, z); if (p < 0 || LAND[P[p].n] !== 'irq-desert') break; pts.push([x, z]); d += (R() - 0.5) * 0.5; x += Math.cos(d) * 0.8; z += Math.sin(d) * 0.8; } if (pts.length < 5) continue; const s = smooth(pts, 2); line(s.map(([a, b]) => [a, b + 0.16]), 0.5, 'rgba(96,62,40,.13)'); line(s, 0.11, 'rgba(92,60,38,.42)'); line(s.map(([a, b]) => [a, b - 0.1]), 0.14, 'rgba(250,234,200,.4)'); s.forEach(([a, b], j) => { if (j % 2) line([[a, b], [a + 0.05, b + 0.22 + R() * 0.2]], 0.04, 'rgba(92,60,38,.3)'); }); }
    // the green reach of the water, soft at its edge
    for (const r of runs) for (const [w, a] of r.small ? [[3.6, 0.07], [2.4, 0.1]] : [[8, 0.07], [6, 0.09], [4.2, 0.12]]) line(r.at.filter(q => q[4] >= 0), w, `rgba(108,124,58,${a})`);
    const PAL = { gold: ['#cbb078', '#bfa067', '#ccb27c', '#b2935f', '#c6a873', '#8a6d4c', '#9c9a62'], mixed: ['#7a8d4c', '#909a58', '#c4a868', '#ae9058', '#698046', '#806345', '#9ca064', '#cdb47c'], green: ['#6c874b', '#7e9254', '#5b7947', '#949c5f', '#b0a066', '#4f7047'] };
    const strip = (Q, c, rows) => { g.globalAlpha = 0.8; g.fillStyle = c; g.beginPath(); Q.forEach(([x, z], j) => j ? g.lineTo(x * k, z * k) : g.moveTo(x * k, z * k)); g.closePath(); g.fill(); g.globalAlpha = 0.42; g.lineWidth = Math.max(1, 0.045 * k); g.strokeStyle = '#66532e'; g.stroke(); g.globalAlpha = 0.2; g.lineWidth = Math.max(0.8, 0.03 * k); g.strokeStyle = R() < 0.5 ? '#fff0b8' : '#3a3a16'; for (let f = 1; f < rows; f++) { const u = f / rows, m = (a, b) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]; const a = m(Q[0], Q[1]), b = m(Q[3], Q[2]); g.beginPath(); g.moveTo(a[0] * k, a[1] * k); g.lineTo(b[0] * k, b[1] * k); g.stroke(); } g.globalAlpha = 1; };
    const open = (x, z) => { const p = provAt(x, z); return p >= 0 && sv.cost[sv.at(x, z)] < 20 && !inLake(lakes, x, z, 0.25) ? p : -1; };
    for (const run of [...runs].sort((a, b) => !!b.small - !!a.small)) for (const side of [-1, 1]) {
      const at = run.at, end = at[at.length - 1][5]; let next = 0.5, i = 0; const find = l => { while (i < at.length - 2 && at[i + 1][5] < l) i++; const a = at[i], b = at[i + 1], t = Math.max(0, Math.min(1, (l - a[5]) / ((b[5] - a[5]) || 1))); return a.map((v, j) => v + (b[j] - v) * t); };
      while (next < end - 0.6) {
        const w = 0.4 + R() * 0.42, a = find(next), b = find(next + w - 0.05); next += w; if (R() < 0.08 || a[2] * b[2] + a[3] * b[3] < 0.98) continue;
        const p = provAt(a[0], a[1]); if (p < 0) continue; const land = LAND[P[p].n], pal = PAL[land === 'irq-wheat' || land === 'irq-peaks' ? 'gold' : land === 'irq-reeds' ? 'green' : 'mixed'], o0 = side * (a[6] + (run.small ? 0.18 : 0.42)), o1 = side * (a[6] + (run.small ? 1.35 : land === 'irq-desert' ? 1.7 : 3.1) * (0.7 + R() * 0.5)), Q = [[a, o0], [b, o0], [b, o1], [a, o1]].map(([s, o]) => [s[0] + s[2] * o, s[1] + s[3] * o]);
        if (Q.some(q => open(...q) !== p)) continue; strip(Q, pal[Math.floor(R() * pal.length)], Math.max(2, Math.round(w / 0.12)));
      }
    }
    // wheat country: big sets of long strips that turn with the roll of the plain
    const wheat = (name, tries) => { const p = P.findIndex(q => q.n === name); if (p < 0) return; const cells = []; for (let c = 0; c < W * H; c++) if (G[c] === p + 1) cells.push(c); const done = []; for (let t = 0; t < tries; t++) { const c = cells[Math.floor(R() * cells.length)], x = c % W + 0.5, z = (c / W | 0) + 0.5, r = 2.0 + R() * 2.0; if (done.some(d => Math.hypot(d[0] - x, d[1] - z) < (d[2] + r) * 0.86) || sights.some(s => Math.hypot(s.x - x, s.z - z) < s.r * 0.7 + r * 0.5)) continue; done.push([x, z, r]); const a = Math.sin(x * 0.07) * 0.9 + z * 0.03 + (R() - 0.5) * 0.5, C = Math.cos(a), S = Math.sin(a); for (let u = -r; u < r; ) { const w = 0.42 + R() * 0.55, h = Math.sqrt(Math.max(0, r * r - u * u)) * (0.75 + R() * 0.25); if (h > 0.7 && R() > 0.06) { const Q = [[u, -h], [u + w - 0.05, -h], [u + w - 0.05, h], [u, h]].map(([e, f]) => [x + e * C - f * S, z + e * S + f * C]); if (Q.every(q => open(...q) === p) && nearRun(runs, x + u * C, z + u * S, 1) > 0.5) strip(Q, PAL.gold[Math.floor(R() ** 1.3 * PAL.gold.length)], Math.max(2, Math.round(w / 0.13))); } u += w; } } };
    wheat('Nineveh', 520); wheat('Kirkuk', 240); wheat('Erbil', 160); wheat('Saladin', 90); wheat('Wasit', 160); wheat('Sulaymaniyah', 90); wheat('Diyala', 90); wheat('Qadisiyyah', 60);
    for (const r of runs) line(r.at.filter(q => q[4] >= 0), r.at[0][6] * 2 + (r.small ? 0.4 : 1.0), 'rgba(112,120,62,.5)');
    // trodden earth under each sight, and the shadow of a track to it
    for (const s of sights) { const q = g.createRadialGradient(s.x * k, s.z * k, s.r * 0.3 * k, s.x * k, s.z * k, s.r * 1.12 * k), c = s.n === 'hilltown' || s.n === 'zakho' || s.n === 'mudhif' ? '122,124,74' : s.n === 'dunes' ? '216,184,138' : '186,152,102'; q.addColorStop(0, `rgba(${c},.85)`); q.addColorStop(0.72, `rgba(${c},.6)`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.fillRect((s.x - s.r * 1.2) * k, (s.z - s.r * 1.2) * k, s.r * 2.4 * k, s.r * 2.4 * k); }
    tex.needsUpdate = true;
  }
  // a lamp at each door and a few in every town, as in Babylon
  function hearths(root, sights) {
    if (typeof MAPLIGHT === 'undefined' || !MAPLIGHT) return; const R = noise(1207), list = [];
    for (const t of window.__v3 ? __v3().tiles : []) for (const o of t.inst || []) if (o.key.startsWith('mes-') && o.k > 0.01) { const n = /town|castle|village/.test(o.key) ? 4 : 1; for (let i = 0; i < n; i++) { const a = R() * 6.28, r = o.k * (n > 1 ? 0.12 + R() * 0.3 : 0.3); list.push([o.x + Math.cos(a) * r, o.y + o.k * 0.1, o.z + Math.sin(a) * r, 0.28 + R() * 0.2]); } }
    for (const s of sights) if (/city|citadel|basra|hadba|hilltown|khan|mudhif|wasit|tent/.test(s.n)) for (let i = 0; i < (s.n === 'tent' ? 1 : 5); i++) { const a = R() * 6.28, r = s.r * (0.2 + R() * 0.55); list.push([s.x + Math.cos(a) * r, tiles[s.p].top + s.k * 0.08, s.z + Math.sin(a) * r, 0.3 + R() * 0.22]); }
    if (list.length) add.call(root, MAPLIGHT.lamps(list));
  }
})();
