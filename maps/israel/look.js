// Israel and Judah: how the board looks. A spring morning after rain: honey stone, silver olives, almond blossom, red earth in the
// valleys, a white desert and a turquoise salt sea. The land is real (build/terrain.py) and every building is our own (build/models).
// A plain script for Vassalia's page. Each table of the game is checked before it is touched, so tests can run this without a page.
(() => {
  const ID = 'isr';
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 9; EASY_RULES.HEAD[ID] = 2; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Name today';
  // the game would strew its own hills, woods and farms about; this board brings its own, so its lands are left bare
  if (typeof BIOMES !== 'undefined') for (const [k, a, b] of [['green', '#93a865', '#b9b874'], ['hill', '#a9ad6e', '#d9cfae'], ['dry', '#d5b283', '#e2c698'], ['chalk', '#e6d6b4', '#efe4cb']]) BIOMES[ID + k] = { a, b, trees: { olive: 1 }, dens: 0, hills: 0 };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = Object.fromEntries([['green', 'Upper Galilee|Hazor|Plain of Acco|Lower Galilee|Carmel|Megiddo|Jezreel|Beth Shean|Dor|Sharon|Yarkon|Joppa|Dothan'], ['hill', 'Gilboa|Samaria|Tirzah|Ephraim|Benjamin|Gezer|Sorek|Shephelah|Judah|Lachish|Ashkelon'], ['dry', 'Besor|Beersheba|Arad|Zin|Negev|Jordan Valley|Jericho'], ['chalk', 'Judean Desert|En Gedi']].flatMap(([k, l]) => l.split('|').map(n => [n, ID + k])));
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { GAL: ID + 'green', VAL: ID + 'green', COA: ID + 'green', HIL: ID + 'hill', LOW: ID + 'hill', SAL: ID + 'chalk', SOU: ID + 'dry' }, build: 'isrstone', landmark: 'ziggurat', accent: '#74294a', accent2: '#c9b27a', sea: ['#0a3a58', '#1a7d9c', '#63c9c6'] };
  if (typeof BUILD !== 'undefined') BUILD.isrstone = { wall: '#dcc79c', roof: '#cdb48a', roof2: '#b99c70', tower: '#d2bb8e', top: 'crenel', stone: '#cbb488', flat: 1, walls: ['#e2d0a8', '#d3bb8d', '#c9ab7b'] };

  // ---------- the light: clear air after rain, the sun well up in the east, a blue sky in the shade; by the last round it is low in the west ----------
  if (typeof MAPLIGHT !== 'undefined' && MAPLIGHT) MAPLIGHT.LOOKS[ID] = {
    sun: [0.72, 0.58, 0.36], sunCol: '#fff0d6', sunK: 2.35, cloud: 0.05, sky: ['#4f92d6', '#dbe8ee', '#8a7a58'], skyK: 0.74,
    haze: ['#b4cfe0', '#e9ece4', 0.10], mist: ['#eaf3f4', 0.03], shade: [0.90, 0.97, 1.15], glow: [1.03, 1.01, 0.965],
    water: ['#06304e', '#10688c', '#5fc8c4'], foam: 0.42, shine: ['#2f86c0', '#e3ecea', 0.30],
    land: [[0.93, 0.95, 0.90], [1.03, 1.01, 0.97], 0.40, 0.7], sat: 1.0, bank: ['#b99a6a', '#4a3826'], leaf: '#dfe0a0', wind: ['#f4ead0', '#e9c9cf', '#dfe0b8'], trees: ['palm', 'broad', 'oak', 'olive', 'cypress', 'scrub'],
  };
  if (typeof MAPALIVE !== 'undefined' && MAPALIVE) {
    MAPALIVE.DAY[ID] = { sun: [-0.84, 0.40, 0.34], sunCol: '#ffd2a0', sunK: 3.3, haze: ['#a9b4d0', '#fbd0a8', 0.24], mist: ['#eed9d2', 0.05], shade: [0.88, 0.92, 1.19], glow: [1.05, 1.0, 0.94], hor: '#f0cdb0', dim: 0.97 };
    // storks come up the Jordan valley from Africa every spring, and gulls work the harbours
    MAPALIVE.LIFE[ID] = { smoke: [20, 1.9, 0.75, '#eee9df', '#9a9aa0'], fires: 33, birds: [{ way: 'line', n: 17, at: 'Jericho', to: 'Hazor', off: [5, 0], up: 4.4, size: 0.62, body: '#fbf9f3', tip: '#1d1a1c' }, { way: 'swarm', n: 26, at: 'Ashkelon', r: 5, up: 3.4, size: 0.26, body: '#f6f4ee', tip: '#8a8f98' }, { way: 'wheel', n: 4, at: 'Judean Desert', r: 6, up: 4.4, size: 0.72, body: '#4a3626', tip: '#17120e' }] };
  }
  if (typeof MUSIC_SETS !== 'undefined') MUSIC_SETS[ID] = { peace: ['irq-4', 'tur-peace-02', 'irq-2', 'turk-1', 'tur-peace-03'] };
  if (typeof THREE === 'undefined' || typeof document === 'undefined' || !document.currentScript) return;

  const T = THREE, home = new URL('./', document.currentScript.src).href, here = () => typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID, lin = h => new T.Color(h).convertSRGBToLinear(), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const rnd = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };

  // ---------- where the sights stand: [what, x, z, radius in cells, turn]. Written by build/seats.py, and the land is levelled under each ----------
  const SEATS = /*seats*/{
    "Upper Galilee": [["oakhamlet",89.12,23.12,3.3,0]],
    "Hazor": [["hazor",106.62,25.62,4.9,0],["dan",107.62,14.88,3.1,0]],
    "Plain of Acco": [["acco",75.38,36.38,4.3,0]],
    "Lower Galilee": [["kinneret",101,42.38,3.5,0.75]],
    "Carmel": [["caves",69.12,54.12,3.4,0],["winepress",79.38,47.38,2.3,0]],
    "Megiddo": [["megiddo",79.62,62.62,6,0]],
    "Jezreel": [["threshing",86.12,54.88,3.1,0]],
    "Beth Shean": [["bethshean",102.88,57.12,4.5,0],["beehives",101.38,69.88,2.1,0]],
    "Gilboa": [["sheepfold",93.62,70.62,2.7,0]],
    "Dor": [["dor",65.2,61.8,4,0]],
    "Sharon": [["flock",61.88,81.12,3.1,0]],
    "Dothan": [["almonds",84.88,73.62,3.3,0]],
    "Samaria": [["samaria",81.88,88.62,4.6,0]],
    "Tirzah": [["tirzah",90.62,85.38,3.7,0]],
    "Jordan Valley": [["figs",101.38,96.12,3.2,0]],
    "Ephraim": [["terraces",87.12,100.62,3.7,0]],
    "Yarkon": [["aphek",65.88,100.38,3.7,0]],
    "Joppa": [["joppa",53.12,106.38,4.2,0]],
    "Gezer": [["gezer",68.38,114.38,3.9,0]],
    "Benjamin": [["gibeon",75.88,111.62,3.7,0]],
    "Jericho": [["jericho",101.38,116.62,4,0]],
    "Sorek": [["ekron",56.12,127.62,3.9,0]],
    "Shephelah": [["bellcaves",64.88,139.62,3.5,0]],
    "Judah": [["ramatrahel",80.38,135.88,3.8,0],["vineyard",71.38,149.88,2.4,0]],
    "Judean Desert": [["scrollcaves",93.62,130.88,3.5,0]],
    "En Gedi": [["masada",88.12,163.38,4.1,0],["engedi",88.38,152.62,2.9,0]],
    "Lachish": [["lachish",61.12,154.62,5.65,0]],
    "Ashkelon": [["ashkelon",39.88,135.38,4.4,0]],
    "Besor": [["besor",27.12,155.38,3.5,0]],
    "Beersheba": [["beersheba",57.88,165.62,4.8,0]],
    "Arad": [["arad",71.88,162.88,4,0]],
    "Zin": [["negevfort",67.62,186.12,3.9,0],["copper",86.12,193.12,3.2,0]],
    "Negev": [["avdat",54.88,200.12,4.8,0],["desertfarm",38.38,188.62,3.6,0]],
  }/*end*/;
  // the town pieces the game itself asks for, and how wide each stands
  const TOWN = { castle: [['castle1', 1.5], ['castle2', 1.5]], house: [['house1', 0.9], ['house2', 0.92]], stall: [['stall', 0.8]] };

  // ---------- loading: shapes, pictures and the land ----------
  const land = { ready: false }, geo = {}, pic = {}, wide = {};
  const image = async f => { const r = await fetch(home + 'land/' + f); if (!r.ok) throw new Error(f + ' ' + r.status); const im = new Image(), u = URL.createObjectURL(await r.blob()); im.src = u; try { await im.decode(); } finally { URL.revokeObjectURL(u); } return im; };
  const bytes = async f => { const r = await fetch(home + 'land/' + f); if (!r.ok) throw new Error(f + ' ' + r.status); return new Uint8Array(await r.arrayBuffer()); };
  const load = f => CONCORD_GLB(`${home}models/${f}.glbz`).then(m => { const g = m.g, t = m.tx, b = g.boundingBox; geo[f] = g; pic[f] = t; t.anisotropy = 8; wide[f] = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); });
  async function loadLand() {
    const [ground, relief, beyond, plants] = await Promise.all([image('ground.webp'), bytes('relief.bin'), ISR_BEYOND.load(image, bytes), fetch(home + 'land/plants.json').then(r => r.json())]), sea = beyond.sea; land.roads = await fetch(home + 'land/roads.json').then(r => r.ok ? r.json() : [], () => []);
    if (relief.length !== (2 * MAPS[ID].W + 1) * (2 * MAPS[ID].H + 1)) throw new Error('the heights do not fit the board'); Object.assign(land, { ground, relief, beyond, sea, plants, ready: true });
  }
  if (typeof MODELS3D !== 'undefined' && MODELS3D.need && typeof CONCORD_GLB !== 'undefined') {
    const M = MODELS3D, was = { need: M.need, versions: M.versions, get: M.get }, KEY = f => `${ID}-m-${f}`; let asked = null;
    M.versions = (id, piece) => id === ID ? (TOWN[piece] || []).map(t => KEY(t[0])).filter(k => M.geo[k]) : was.versions(id, piece);
    M.get = (key, s) => { if (!key.startsWith(ID + '-m-')) return was.get(key, s); const f = key.slice(ID.length + 3), t = Object.values(TOWN).flat().find(q => q[0] === f); return M.geo[key] && t ? { g: M.geo[key], k: t[1] * s / wide[f] } : null; };
    M.need = id => id !== ID ? was.need(id) : asked || (asked = Promise.all([loadLand().catch(e => console.warn('Israel: the plain ground is used instead', e)), ...[...new Set([...Object.values(SEATS).flat().map(s => s[0]), ...Object.values(TOWN).flat().map(t => t[0]), 'trader', 'caravan', 'herd'])].map(f => load(f).then(() => { if (Object.values(TOWN).flat().some(t => t[0] === f)) { M.geo[KEY(f)] = geo[f]; M.pic[KEY(f)] = pic[f]; } }, () => M.failed.push(KEY(f))))])
      .then(() => { M.done[ID] = true; if (M.onReady) M.onReady(ID); }));
  }

  // ---------- the lie of the land ----------
  const GAP = -0.034; // a square with no rise hides just under the flat top
  function rise(x, z) { const a = land.relief, W = MAPD.W; if (!a || x < 0 || z < 0 || x >= W || z >= MAPD.H) return 0; const n = 2 * W + 1, u = Math.floor(x * 2), w = Math.floor(z * 2), j = w * n + u, h = q => a[q] ? a[q] / 24 : GAP, p = 2 * x - u, r = 2 * z - w, l = h(j), b = h(j + 1), c = h(j + n), d = h(j + n + 1); return Math.max(0, p + r < 1 ? l + (b - l) * p + (c - l) * r : d + (b - d) * (1 - r) + (c - d) * (1 - p)); }
  function raise(tiles) { // a sheet of hills on each land, joined to its own flat top so one paint covers both
    const W = MAPD.W, n = 2 * W + 1, a = land.relief, cells = atob(MAPS[ID].g), quads = tiles.map(() => []);
    for (let k = 0, at = 0; k < cells.length; k += 2) { const i = cells.charCodeAt(k) - 1, to = at + cells.charCodeAt(k + 1); if (quads[i]) for (let t = at; t < to; t++) { const q = 2 * (t % W + Math.floor(t / W) * n); for (const j of [q, q + 1, q + n, q + n + 1]) if (a[j] || a[j + 1] || a[j + n] || a[j + n + 1]) quads[i].push(j); } at = to; }
    quads.forEach((list, i) => {
      const t = tiles[i], old = t.mesh.geometry, [cap, side] = old.groups; if (!list.length || !cap || !side || old.index || old.userData.raised) return; const ids = new Map(), P = [], U = [], ix = [], from = old.attributes.position.count;
      const v = j => { let o = ids.get(j); if (o === undefined) { ids.set(j, o = from + P.length / 3); P.push((j % n) * 0.5, t.top + (a[j] ? a[j] / 24 : GAP), Math.floor(j / n) * 0.5); U.push((j % n) * 0.5, -Math.floor(j / n) * 0.5); } return o; };
      for (let k = 0; k < cap.count; k++) ix.push(cap.start + k);
      for (const j of list) { const A = a[j], B = a[j + 1], C = a[j + n], D = a[j + n + 1]; if (Math.abs(A - D) < Math.abs(B - C)) ix.push(v(j), v(j + n), v(j + n + 1), v(j), v(j + n + 1), v(j + 1)); else ix.push(v(j), v(j + n), v(j + 1), v(j + 1), v(j + n), v(j + n + 1)); } // split along the gentler diagonal, so ridges stay sharp
      const top = ix.length, g = new T.BufferGeometry(), join = (k, more, z) => { const b = old.attributes[k].array, c = new Float32Array(b.length + more.length); c.set(b); c.set(more, b.length); g.setAttribute(k, new T.BufferAttribute(c, z)); }; for (let k = 0; k < side.count; k++) ix.push(side.start + k);
      join('position', P, 3); join('uv', U, 2); g.setIndex(ix); g.addGroup(0, top, 0); g.addGroup(top, side.count, 1); g.computeVertexNormals(); g.attributes.normal.array.set(old.attributes.normal.array); g.computeBoundingSphere(); g.userData.raised = true; t.mesh.geometry = g; old.dispose();
    });
  }

  // ---------- rock on the hillsides. A picture laid flat is drawn out into streaks on a slope, so there it gives way to beds of limestone seen from the side, with scrub on the ledges ----------
  function crag(tiles) {
    if (!land.beyond || !land.beyond.grain) return; const rock = texture(land.beyond.grain); rock.wrapS = rock.wrapT = T.RepeatWrapping;
    const swap = (s, from, to) => { if (!s.includes(from)) { console.warn('Israel rock: not found', from); return s; } return s.replace(from, () => to); };
    for (const t of tiles) { const m = t.topM, was = m.onBeforeCompile, old = m.customProgramCacheKey; if (m.userData.crag) continue; m.userData.crag = true; m.userData.plain = { onBeforeCompile: (...a) => was.apply(m, a), customProgramCacheKey: () => old ? old.call(m) : '' };
      m.onBeforeCompile = (sh, r) => { was.call(m, sh, r); sh.uniforms.uRock = { value: rock }; let s = 'uniform sampler2D uRock;\n#define kP (vDetW.xz + vec2(0.25, -0.75) * vDetW.y)\n' + sh.fragmentShader.replace(/vDetW\.xz(?= \* 0\.)/g, 'kP'); // the fine grain leans with the height, so a cliff is not drawn out into streaks
        s = swap(s, '#include <map_fragment>', `vec3 kN = inverseTransformDirection(normalize(vNormal), viewMatrix); float kS = smoothstep(0.10, 0.34, 1.0 - kN.y), kR = 0.5, kB = 0.0;
          if (kS > 0.0) { vec2 q = vec2(vDetW.x * 0.8 + vDetW.z * 0.6, vDetW.y), bed = q * vec2(0.055, 0.17) + vec2(0.0, 0.35 * sin(vDetW.x * 0.37 + vDetW.z * 0.29)); // no two hills have their beds at the same height. One look from the side is enough: beds run level, so they may be drawn out along the hill
            kR = texture2D(uRock, bed).r; kB = (texture2D(uRock, bed + vec2(0.0, 0.0085), 0.8).r - kR) / 0.05; // how fast the beds change going up, for the light to catch their edges
            kR = kR * 0.72 + texture2D(uRock, q * vec2(0.21, 0.43) + 0.3).r * 0.28; }
          #ifdef USE_MAP
            diffuseColor *= texture2D(map, vUv, 2.6 * kS + 1.8 * smoothstep(0.40, 0.72, 1.0 - kN.y));
          #endif
          { float l = dot(diffuseColor.rgb, vec3(0.3, 0.59, 0.11)), b = smoothstep(0.50, 0.66, kR) * kS; vec3 stone = mix(vec3(l), diffuseColor.rgb, 0.55) * vec3(1.20, 1.08, 0.90);
            diffuseColor.rgb = mix(diffuseColor.rgb, stone * 1.10, b * 0.62) * (1.0 + (kR - 0.5) * 1.05 * kS);
            float g = smoothstep(0.92, 1.04, diffuseColor.g / max(diffuseColor.r, 0.001)), f = length(fwidth(vDetW));
            if (g > 0.0 && f < 0.24) { float h = texture2D(uNoise, vDetW.xz * 0.37 + 0.2).b * 0.45 + texture2D(uNoise, vDetW.xz * 1.10).b * 0.55, e = 0.015 + f * 0.25; diffuseColor.rgb *= mix(vec3(1.0), vec3(0.60, 0.72, 0.52), smoothstep(0.60 - e, 0.60 + e, h) * (1.0 - smoothstep(0.05, 0.24, f)) * g * (0.35 + 0.65 * kS) * (1.0 - b)); } }`);
        s = swap(s, '#include <normal_fragment_begin>', `#include <normal_fragment_begin>
          normal = normalize(normal - (viewMatrix * vec4(0.0, clamp(kB, -2.0, 2.0) * kS * 0.17 * (1.0 - smoothstep(0.05, 0.20, length(fwidth(vDetW)))), 0.0, 0.0)).xyz);`);
        sh.fragmentShader = (/uniform[^;]*\buNoise\b/.test(s) ? '' : 'uniform sampler2D uNoise;\n') + s; if (!sh.uniforms.uNoise) sh.uniforms.uNoise = BOARDFX.U.uNoise; };
      m.customProgramCacheKey = () => 'isr-crag-' + (old ? old.call(m) : ''); m.needsUpdate = true; }
  }

  // ---------- plants: the shared feathered trees in this map's colours, almond in flower, and vines ----------
  const LEAF = { olive: ['olive', '#a3ae8c', 1.5], almond: ['broad', '#ffd9e2', 1.55], oak: ['oak', '#6f8a46', 1.5], palm: ['palm', '#8fa45c', 1.75], cypress: ['cypress', '#4f6a3e', 1.35], vine: ['scrub', '#8fb04a', 1.5] };
  function plantShape(k) {
    const key = ID + '-plant-' + k; if (LOOK3D.shapes[key]) return LOOK3D.shapes[key];
    const [from, hex] = LEAF[k], g = MAPLIGHT.plant(from).clone(), c = g.attributes.color, w = g.attributes.mixw, q = lin(hex), p = g.attributes.position, n = c.count / 3;
    for (let i = 0; i < c.count; i++) { const leaf = w ? w.getX(i) > 0.5 : true, face = Math.floor(i / 3), v = k === 'almond' ? (rnd(face, 3) < 0.16 ? [0.78, 0.36, 0.46] : rnd(face, 5) < 0.3 ? [1.05, 1.06, 1.02] : [1, 1, 1]) : [1, 1, 1], lift = k === 'almond' ? 0.55 : 0; if (leaf) c.setXYZ(i, (c.getX(i) * (1 - lift) + lift) * q.r * v[0], (c.getY(i) * (1 - lift) + lift) * q.g * v[1], (c.getZ(i) * (1 - lift) + lift) * q.b * v[2]); }
    return LOOK3D.shapes[key] = g;
  }
  function planting(root, tiles) {
    for (const k in LEAF) { const list = (land.plants[k] || []).filter(([x, z]) => !(Math.abs(x - 79.8) < 3.3 && z > 129.2 && z < 132.6) && !Object.values(SEATS).flat().some(([, a, b, r]) => Math.hypot(x - a, z - b) < r * 1.12 || Math.abs(x - a) < r * 0.85 && z > b && z < b + r * 1.75)); // nothing grows over the one name, or in front of a sight if (!list.length || typeof MAPLIGHT === 'undefined' || !MAPLIGHT) continue;
      const m = new T.InstancedMesh(plantShape(k), new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, metalness: 0, side: T.DoubleSide }), list.length), tint = new T.Color(), size = LEAF[k][2]; m.userData = { p: -1, key: 'tree-' + ID + k, ps: list.map(q => q[3]), plant: k };
      list.forEach(([x, z, s, i], j) => { const t = tiles[i], o = { mesh: m, j, p: i, key: m.userData.key, x, y: t.top + rise(x, z) - 0.03, z, k: s * size, ry: rnd(j, 2) * 6.28 }; (t.inst ||= []).push(o); m.setMatrixAt(j, new T.Matrix4().compose(new T.Vector3(x, o.y + t.mesh.position.y, z), new T.Quaternion().setFromAxisAngle(new T.Vector3(0, 1, 0), o.ry), new T.Vector3(o.k, o.k, o.k))); const f = 0.86 + rnd(j, 7) * 0.26; m.setColorAt(j, tint.setRGB(f * (0.97 + rnd(j, 8) * 0.06), f, f * (0.94 + rnd(j, 9) * 0.1))); });
      m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.raycast = () => {}; root.add(m); }
  }

  // ---------- the sights ----------
  const skins = {}; const skin = f => skins[f] || (skins[f] = new T.MeshStandardMaterial({ map: pic[f], roughness: 0.86, metalness: 0, color: new T.Color(1.06, 1.05, 1.03), envMapIntensity: 1.2, bumpMap: pic[f], bumpScale: 0.012 }));
  const one = (f, k, ry = 0) => { const m = new T.InstancedMesh(geo[f], skin(f).clone(), 1); m.setMatrixAt(0, new T.Matrix4().compose(new T.Vector3(), new T.Quaternion().setFromAxisAngle(new T.Vector3(0, 1, 0), ry), new T.Vector3(k, k, k))); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.raycast = () => {}; return m; }; // one copy each, but in a list of copies, so far.js can draw it plainer from far away
  function sights(tiles) { MAPD.p.forEach((p, i) => { for (const [f, x, z, r, turn] of SEATS[p.n] || []) { if (!geo[f]) continue; const g = new T.Group(); g.position.set(x, tiles[i].top + rise(x, z) + 0.006, z); g.add(one(f, 2 * r / wide[f], turn)); g.userData.sight = f; tiles[i].mesh.add(g); } }); }

  // ---------- the board is finished: take the game's own scenery off it and put ours on ----------
  const done = new WeakSet();
  function dress(root) {
    const v = window.__v3 && window.__v3(), tiles = v && v.tiles; if (!here() || !tiles || !tiles.length || done.has(tiles) || tiles[0].mesh.parent !== root) return; done.add(tiles);
    for (const m of root.children) if (m.isInstancedMesh && m.userData.ps) { m.count = 0; m.visible = false; }
    for (const t of tiles) { t.inst = []; if (t.deco) { t.deco.geometry.dispose(); t.deco.geometry = new T.BufferGeometry(); t.deco.visible = false; t.deco.raycast = () => {}; } tidy(t.dyn); }
    if (!land.ready) return; const plate = tiles[0].topM.map; if (plate && plate.image !== land.drawn) { paint(plate.image); plate.dispose(); plate.needsUpdate = true; } // the game keeps its first painting of the ground, made before ours had come
    crag(tiles); raise(tiles); planting(root, tiles); sights(tiles); if (geo.trader) ships(root, tiles); try { walkers(root, tiles); } catch (e) { console.warn('Israel roads', e); }
  }
  // the game marks key towns with a stepped tower, and every market with a stone cross. Neither belongs here, so both are left out as a town is drawn
  const OUT = ['#c9ad7d', '#bb9e6e', '#a8875a', '#b3ab9b'].map(lin);
  function tidy(dyn) { let g = dyn.geometry; const clean = q => { const c = q.attributes.color, p = q.attributes.position; if (!c || q.index) return q; const keep = []; for (let i = 0; i < c.count; i += 3) if (!OUT.some(o => Math.abs(c.getX(i) / (c.getY(i) || 1) - o.r / o.g) < 0.004 && Math.abs(c.getZ(i) / (c.getY(i) || 1) - o.b / o.g) < 0.004)) keep.push(i, i + 1, i + 2);
      if (keep.length === c.count) return q; q.setIndex(keep); return q; };
    Object.defineProperty(dyn, 'geometry', { configurable: true, enumerable: true, get: () => g, set: q => { g = clean(q); } }); clean(g); }
  function ships(root, tiles) { const s = new T.BufferGeometry().copy(geo.trader); s.scale(2.6 / wide.trader, 2.6 / wide.trader, 2.6 / wide.trader); for (const m of root.children) if (m.isMesh && m.material === tiles[0].dyn.material) { m.geometry.dispose(); m.geometry = s; m.material = skin('trader').clone(); } }

  // ---------- life on the roads: laden donkeys and camels, and flocks with their shepherds, bending with the road and climbing with the hills ----------
  function walkers(root, tiles) {
    const roads = (land.roads || []).filter(r => r.length > 30); if (!roads.length) return;
    const W = MAPD.W, own = new Int16Array(W * MAPD.H), cells = atob(MAPS[ID].g); for (let k = 0, at = 0; k < cells.length; k += 2) { const to = at + cells.charCodeAt(k + 1); own.fill(cells.charCodeAt(k), at, to); at = to; }
    const on = (x, z) => x < 0 || z < 0 || x >= W || z >= MAPD.H ? null : tiles[own[(z | 0) * W + (x | 0)] - 1], high = (x, z, t) => { const q = on(x, z) || t; return q ? q.top + q.mesh.position.y + rise(x, z) : 0; };
    const keep = [...Object.values(SEATS).flat().map(s => [s[1], s[2], s[3] * 0.92]), ...MAPD.p.map(p => [p.lx + 0.5, p.ly + 0.5, 1.9])], room = (x, z) => { let d = 9; if (!on(x, z)) return 0; for (const [a, b, r] of keep) d = Math.min(d, Math.hypot(x - a, z - b) - r); return Math.min(1, Math.max(0, d / 0.9)); }; // they are lost from sight as they come in at a gate
    const still = typeof reduce !== 'undefined' && reduce, cv = document.createElement('canvas'); cv.width = 128; cv.height = 24; const g2 = cv.getContext('2d'); g2.filter = 'blur(3px)'; for (let i = 0; i < 7; i++) { g2.beginPath(); g2.ellipse(14 + i * 16.5, 12, 8, 4, 0, 0, 7); g2.fill(); } const dark = new Canvas(cv);
    const bow = (m, name) => { const was = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { was.call(m, sh, r); sh.vertexShader = 'attribute vec3 bend;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed.z += bend.x * transformed.x * transformed.x; transformed.y += (bend.y + bend.z * transformed.x) * transformed.x;'); }; m.customProgramCacheKey = () => 'isr-walk-' + name; return m; };
    for (const [f, LONG, every, pace, lane] of [['caravan', 3.7, 19, 0.20, 0.18], ['herd', 2.9, 41, 0.11, -0.16]]) {
      if (!geo[f]) continue; const k = LONG / wide[f], L = roads.map(R => (R.length - 1) * 0.5), who = []; L.forEach((l, r) => { for (let i = 0, n = Math.max(1, Math.round(l / every)); i < n; i++) who.push({ r, s: (i + (f === 'herd' ? 0.52 : 0.15)) * l / n, way: (i + r) % 2 ? -1 : 1 }); });
      const N = who.length, bend = new T.InstancedBufferAttribute(new Float32Array(N * 3), 3), g = geo[f].clone(); g.setAttribute('bend', bend); const m = new T.InstancedMesh(g, bow(new T.MeshStandardMaterial({ map: pic[f], roughness: 0.88, metalness: 0, envMapIntensity: 1.2 }), 'body'), N);
      const pg = new T.PlaneGeometry(wide[f] * 1.06, wide[f] * 0.16, 12, 1).rotateX(-Math.PI / 2); pg.setAttribute('bend', bend); const sh = new T.InstancedMesh(pg, bow(new T.MeshBasicMaterial({ map: dark, color: '#1c1320', transparent: true, opacity: 0.55, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 }), 'shade'), N);
      for (const o of [m, sh]) { o.frustumCulled = false; o.raycast = () => {}; o.userData.p = -1; o.userData.alive = true; root.add(o); } m.receiveShadow = true; sh.renderOrder = 1;
      const M4 = new T.Matrix4(), Q = new T.Quaternion(), UP = new T.Vector3(0, 1, 0), P = new T.Vector3(), S = new T.Vector3(), spot = (R, s) => { const q = Math.max(0, Math.min(R.length - 1.001, s * 2)), i = q | 0, t = q - i; return [R[i][0] + (R[i + 1][0] - R[i][0]) * t, R[i][1] + (R[i + 1][1] - R[i][1]) * t]; };
      const go = time => { who.forEach((c, i) => { const R = roads[c.r], l = L[c.r], s = (((c.s + time * pace * c.way) % l) + l) % l, D = LONG * 0.42 * c.way, [ax, az] = spot(R, s - D), [x, z] = spot(R, s), [bx, bz] = spot(R, s + D), a = Math.atan2(az - bz, bx - ax), sa = Math.sin(a), ca = Math.cos(a);
          const t = on(x, z), y0 = high(x, z), ya = high(ax, az, t), yb = high(bx, bz, t), half = Math.hypot(bx - ax, bz - az) / 2 || 1, side = ((ax + bx) / 2 - x) * sa + ((az + bz) / 2 - z) * ca, size = Math.max(0.001, Math.min(room(x, z), room(ax, az), room(bx, bz), Math.min(s, l - s) / 2)), K = k * size;
          bend.setXYZ(i, side / half / half * K, (yb - ya) / 2 / half, ((ya + yb) / 2 - y0) / half / half * K); Q.setFromAxisAngle(UP, a); P.set(x + sa * lane, y0 + 0.02, z + ca * lane); S.setScalar(K); sh.setMatrixAt(i, M4.compose(P, Q, S)); P.y += Math.abs(Math.sin(time * 3.1 + i)) * 0.010; m.setMatrixAt(i, M4.compose(P, Q, S)); });
        m.instanceMatrix.needsUpdate = sh.instanceMatrix.needsUpdate = bend.needsUpdate = true; };
      go(0); (window.ISR_WALK ||= {})[f] = { who, at: () => who.map((c, i) => { m.getMatrixAt(i, M4); M4.decompose(P, Q, S); return [+P.x.toFixed(1), +P.y.toFixed(2), +P.z.toFixed(1), +(S.x / k).toFixed(2)]; }) }; if (!still) { let last = 0; m.onBeforeRender = () => { const t = performance.now(); if (t - last > 15 && !ISR_WALK.hold) { last = t; go(t / 1000); } }; }
    }
  }

  // ---------- the painted ground: our plate goes over the game's own picture of the land ----------
  function paint(cv) {
    const M = MAPS[ID], big = cv.width >= M.W * 10; if (big) { cv.width = M.W * 18; cv.height = M.H * 18; } land.drawn = cv; const g = cv.getContext('2d'), k = cv.width / M.W; g.imageSmoothingQuality = 'high'; g.drawImage(land.ground, 0, 0, cv.width, cv.height);
    // a name on the map and nothing more
    g.save(); g.translate(80.5 * k, 131.15 * k); g.textAlign = 'center'; g.font = `600 ${0.62 * k}px Cinzel, Georgia, serif`; g.lineJoin = 'round'; g.lineWidth = 0.26 * k; g.strokeStyle = 'rgba(250,240,214,.85)'; g.strokeText('JERUSALEM', 0, 0); g.fillStyle = '#3c1226'; g.fillText('JERUSALEM', 0, 0); g.restore();
  }
  const Canvas = T.CanvasTexture; T.CanvasTexture = function (cv, ...rest) { if (here() && land.ready && cv && cv.width >= MAPD.W * 4 && cv.width / MAPD.W === cv.height / MAPD.H) try { paint(cv); } catch (e) { console.warn('Israel ground', e); } return new Canvas(cv, ...rest); }; T.CanvasTexture.prototype = Canvas.prototype;

  // ---------- the country round the board, the shallows and the salt, and the ways by sea ----------
  const X0 = -90, Z0 = -75, WX = 320, WZ = 380, NX = 128, NZ = 152;
  const texture = (im, srgb) => { const t = new T.Texture(im); if (srgb) t.encoding = T.sRGBEncoding; t.anisotropy = 8; t.needsUpdate = true; return t; };
  function beyond() { // the shape, the paint and the life of it are in beyond.js
    const tile = window.__v3().tiles[0].topM, plain = () => tile.userData.plain || tile; // the far country has rock of its own
    return ISR_BEYOND.build({ land, geo, skin, plantShape, sizes: LEAF, top: { onBeforeCompile: (...a) => plain().onBeforeCompile(...a), customProgramCacheKey: () => plain().customProgramCacheKey() } });
  }
  function shallows(mat) {
    const at = 'col *= 1.0 - 0.17 * g;', s = mat.fragmentShader; if (!s.includes(at) || !s.includes('float foam = 0.0, sand = 0.0;') || mat.uniforms.uIsrSea) return; const t = texture(land.sea); t.flipY = false; t.wrapS = t.wrapT = T.ClampToEdgeWrapping; mat.uniforms.uIsrSea = { value: t };
    mat.fragmentShader = 'uniform sampler2D uIsrSea;\n' + s.replace(at, `{ vec4 q = texture2D(uIsrSea, (vW.xz + vec2(${-X0}.0, ${-Z0}.0)) / vec2(${WX}.0, ${WZ}.0)); vec3 c = q.rgb; c = c * (c * (c * 0.305306 + 0.682171) + 0.012523); col = mix(col, c, min(1.0, q.a * 1.28)); sand *= 1.0 - 0.7 * q.a; foam *= 1.0 - 0.4 * q.a; }\n ${at}`); mat.needsUpdate = true;
  }
  function seaRoads(y) {
    const cells = atob(MAPS[ID].g), G = [], W = MAPD.W, H = MAPD.H; for (let i = 0; i < cells.length; i += 2) for (let j = cells.charCodeAt(i + 1); j--;) G.push(cells.charCodeAt(i)); const wet = (x, z) => x < 0 || (x < W && z >= 0 && z < H && G[(z | 0) * W + (x | 0)] === 0), spots = [];
    for (const [a, b] of MAPD.sea || []) { const A = MAPD.p[a], B = MAPD.p[b], x0 = A.lx, z0 = A.ly, x1 = B.lx, z1 = B.ly, L = Math.hypot(x1 - x0, z1 - z0), side = -0.30, cx = (x0 + x1) / 2 + (z1 - z0) * side, cz = (z0 + z1) / 2 - (x1 - x0) * side; for (let i = 0, n = Math.round(L / 1.35); i <= n; i++) { const t = i / n, x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1, z = (1 - t) ** 2 * z0 + 2 * t * (1 - t) * cz + t * t * z1; if ([[0, 0], [1, 0], [-1, 0], [0, 1]].every(([u, v]) => wet(x + u, z + v))) spots.push([x, z]); } }
    const cv = document.createElement('canvas'); cv.width = cv.height = 64; const g = cv.getContext('2d'); g.fillStyle = 'rgba(6,34,54,.75)'; g.beginPath(); g.arc(32, 32, 30, 0, 7); g.fill(); g.fillStyle = '#fff3d0'; g.beginPath(); g.arc(32, 32, 19, 0, 7); g.fill(); const t = new Canvas(cv); t.encoding = T.sRGBEncoding;
    const m = new T.InstancedMesh(new T.PlaneGeometry(0.62, 0.62).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, opacity: 0.9 }), Math.max(1, spots.length)); spots.forEach(([x, z], i) => m.setMatrixAt(i, new T.Matrix4().setPosition(x, y, z))); m.count = spots.length; m.renderOrder = 3; m.frustumCulled = false; m.raycast = () => {}; m.userData.p = -1; m.userData.alive = true; return m;
  }
  const add = T.Object3D.prototype.add;
  T.Group.prototype.add = function (...o) {
    const m = o[0]; if (o.length === 1 && m && here()) {
      if (land.ready && m.isMesh && Array.isArray(m.material) && m.userData.p === -1 && m.material[0] && m.material[0].map) return this; // the grey rim: the real country carries on instead
      if (m.isLine && m.material && m.material.isLineDashedMaterial) return this; // the dashed arcs: beads on the water show the way
      if (m.isMesh && m.material && m.material.uniforms && m.material.uniforms.uDist) { const root = this; queueMicrotask(() => { try { dress(root); } catch (e) { console.warn('Israel board', e); } }); if (land.ready) try { shallows(m.material); add.call(this, beyond()); add.call(this, seaRoads(m.position.y + 0.09)); } catch (e) { console.warn('Israel sea', e); } }
    } return add.apply(this, o);
  };
})();

// On phones: restore the original mobile dock layout overridden by the ornate desktop skin.
(() => {
  if(typeof THREE==='undefined'||typeof document==='undefined'||!document.head)return; // tests run this without a page
  const style=document.createElement('style');
  style.textContent=`
  @media (max-width:860px){
    html[data-campaign=isr] .turnctl{bottom:auto!important}
    html[data-campaign=isr] .inspector,html[data-campaign=isr] body.dock-lift .inspector{top:auto!important;bottom:62px;max-height:min(46vh,calc(100vh - var(--top) - 160px))}
    html[data-campaign=isr] .rail{padding:4px;overflow:visible;background:var(--w-wall) 0 0/64px 128px repeat}
    html[data-campaign=isr] .rail::after,html[data-campaign=isr] .turnctl::after{display:none}
    html[data-campaign=isr] #stabs{flex-direction:row;justify-content:center;gap:14px;padding:0}
    html[data-campaign=isr] #stabs button,html[data-campaign=isr] #stabs button:hover,html[data-campaign=isr] #stabs button[aria-selected=true]{flex:none;width:54px;min-height:52px;padding:6px 0 2px;background-size:54px 52px}
    html[data-campaign=isr] .mapctl{bottom:74px!important}
    html[data-campaign=isr] body.inspecting .mapctl,html[data-campaign=isr] body.drawer-open .mapctl{display:none}
    html[data-campaign=isr] .drawer{top:calc(var(--top) + 84px);bottom:62px}
  }
  @media (max-width:520px){
    html[data-campaign=isr] .topbar{gap:4px 6px;justify-content:space-between;align-content:center;padding:4px 6px}
    html[data-campaign=isr] .brand h1,html[data-campaign=isr] .brand #houseName,html[data-campaign=isr] .brandemb{display:none}
    html[data-campaign=isr] .brand{flex:0 0 auto}
    html[data-campaign=isr] .hud{order:5;flex-basis:100%;min-width:0;justify-content:center}
    html[data-campaign=isr] .hud .res{padding:1px 5px;column-gap:3px}
    html[data-campaign=isr] .status{margin-left:0;gap:4px;font-size:12px}
    html[data-campaign=isr] .turnctl{left:4px;right:4px;width:auto;top:calc(var(--top) + 17px);gap:3px;justify-content:center;padding:3px;min-height:0}
    html[data-campaign=isr] .turnctl .endturn,html[data-campaign=isr] .turnctl .endturn:disabled{min-width:112px;min-height:44px;padding:0 13px;font-size:13px}
    html[data-campaign=isr] .turnctl .die{width:26px;height:26px;padding:4px}
    html[data-campaign=isr] .turnctl .hintbtn{font-size:13px;padding:3px 5px!important}
    html[data-campaign=isr] .mapctl{left:4px;right:4px;max-width:calc(100vw - 8px);width:auto;justify-content:center;gap:3px;transform:none}
    html[data-campaign=isr] .mapctl select{display:block;width:110px;max-width:30vw}
    html[data-campaign=isr] .mapctl button.icon{width:30px}
    html[data-campaign=isr] .drawer{padding-top:14px}
    html[data-campaign=isr] .inspector{max-height:46vh}
  }`;
  document.head.append(style);
})();
