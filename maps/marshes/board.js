// The Marshes for Vassalia, part three: the living board. Still silver water, reed banks, mist, islands of reed, bridges of
// boats, and the models of models.js set in place. Loaded by look.js. It wraps the game's own hooks (docs/MAPS.md) and
// changes no rule. On any other map every hook passes straight through.
(() => {
  const ID = 'ahw', T = window.THREE;
  if (!T || typeof AHWAR === 'undefined' || !AHWAR || typeof V3 === 'undefined' || typeof SIGHTS === 'undefined') return;
  const here = () => typeof MAPD !== 'undefined' && MAPD.id === ID, lin = AHWAR.lin, WATER = 1.1, TAU = Math.PI * 2; // the water stands high, just below the banks

  // ---------- kinds of ground, all this map's own ----------
  Object.assign(BIOMES, {
    'ahw-reed':  { a: '#66803f', b: '#839a4e', trees: { poplar: 0.62, scrub: 0.3, palm: 0.08 }, dens: 0.5, hills: 0, pools: 0.5 },  // the marsh: standing reeds and dark pools
    'ahw-field': { a: '#7f9550', b: '#a3ad66', trees: { palm: 0.72, scrub: 0.28 }, dens: 0.13, hills: 0 },                         // watered fields along the Tigris and the Gharraf
    'ahw-grove': { a: '#5f7f3e', b: '#7f9a4c', trees: { palm: 0.94, scrub: 0.06 }, dens: 0.5, hills: 0 },                          // the date groves of the Shatt al-Arab
    'ahw-bank':  { a: '#94995c', b: '#b0aa70', trees: { palm: 0.6, scrub: 0.4 }, dens: 0.09, hills: 0 },                           // drier ground on the Euphrates
    'ahw-salt':  { a: '#b1ab88', b: '#cac3a3', trees: { scrub: 0.8, palm: 0.2 }, dens: 0.06, hills: 0 },                           // pale salt flats towards the Gulf
  });

  // ---------- plants of the marsh in place of the usual trees ----------
  if (typeof LOOK3D !== 'undefined' && LOOK3D && LOOK3D.get) {
    const get = LOOK3D.get, own = { 'tree-poplar': 'reed', 'tree-scrub': 'rush', 'tree-palm': 'palm' };
    LOOK3D.get = k => here() && own[k] ? AHWAR.plant(own[k]) : get(k);
  }

  // ---------- the water: slow and silver, no surf ----------
  if (typeof BOARDFX !== 'undefined' && BOARDFX.seaMaterial) {
    const was = BOARDFX.seaMaterial;
    BOARDFX.seaMaterial = o => {
      const m = was(o); if (!here()) return m;
      m.uniforms.uSand.value = lin('#7f8a5c'); m.uniforms.uFoam.value = lin('#dfe8e2');
      const from = 'col = mix(mix(col, wet, sand), uFoam', s = m.fragmentShader; if (!s.includes(from)) return m;
      m.fragmentShader = s.replace(from, `foam = 0.0; sand *= 0.35;                                 // rivers and marsh: a wet edge, never breakers
          { float sheen = N4(p * 0.013 + vec2(t * 0.0016, -t * 0.0011)).b, streak = N4(vec2(p.x * 0.018 + t * 0.002, p.y * 0.11)).b;
            col = mix(col, vec3(0.62, 0.71, 0.70), smoothstep(0.44, 0.74, sheen * 0.62 + streak * 0.38) * 0.42);   // the pale sky lying on still water
            col = mix(vec3(dot(col, vec3(0.30, 0.59, 0.11))) * vec3(1.02, 1.12, 1.08), col, 0.42);                  // silver, not sea blue
            col = mix(col, vec3(0.50, 0.59, 0.57), smoothstep(3.0, 20.0, dw) * 0.94); }                            // beyond the map, only mist
          ` + from);
      m.needsUpdate = true; return m;
    };
  }

  // ---------- which sight stands where ----------
  const AT = {
    'Al-Rifai': ['ahw-palms'], 'Al-Shatra': ['ahw-shanasheel'], Nasiriyah: ['ahw-kiln'], 'Qalat Sukkar': ['ahw-palms'], 'Al-Dawaya': ['ahw-tents', 'ahw-mound'], 'Abu Zirig': ['ahw-byre', 'ahw-homestead'],
    Chibayish: ['ahw-mudhif', 'ahw-boatyard'], Ur: ['ahw-ziggurat', 'ahw-palms'], 'Suq al-Shuyukh': ['ahw-shanasheel', 'ahw-palms'], 'Ali al-Gharbi': ['ahw-tents'], 'Al-Tayyib': ['ahw-tents'], Amara: ['ahw-shanasheel', 'ahw-palms'],
    Kumait: ['ahw-palms'], 'Al-Maimouna': ['ahw-rice', 'ahw-byre'], 'Al-Majar al-Kabir': ['ahw-mudhif', 'ahw-rice'], 'Central Marshes': ['ahw-mudhif', 'ahw-herd', 'ahw-byre'], 'Qalat Saleh': ['ahw-boatyard'],
    'Hawizeh Marsh': ['ahw-mudhif', 'ahw-herd', 'ahw-homestead'], 'Al-Qurnah': ['ahw-oldtree'], Majnoon: ['ahw-derrick', 'ahw-pump', 'ahw-herd'], 'Shatt al-Arab': ['ahw-palms', 'ahw-herd'], 'Al-Madina': ['ahw-mudhif'],
    'Hammar Marsh': ['ahw-mudhif', 'ahw-homestead', 'ahw-herd'], 'Al-Dair': ['ahw-charax'], Basra: ['ahw-shanasheel', 'ahw-palms'], 'Abu al-Khasib': ['ahw-palms', 'ahw-boatyard'], Rumaila: ['ahw-derrick', 'ahw-pump', 'ahw-tents'],
    Zubair: ['ahw-pump', 'ahw-tents'], 'Umm Qasr': ['ahw-quay'], 'Al-Faw': ['ahw-saltpans', 'ahw-palms'],
  };
  // [times life size, room it needs, height, where]
  const SIZE = { mudhif: [1.25, 1.15, 0.7], homestead: [1.45, 1.0, 0.45], byre: [1.5, 0.75, 0.4], shanasheel: [1.25, 1.05, 0.65], kiln: [1.15, 0.8, 0.9], tents: [1.45, 1.05, 0.35], boatyard: [1.35, 0.95, 0.4], ziggurat: [1.35, 1.35, 1.1], rice: [1.4, 1.05, 0.25],
    herd: [1.6, 0.9, 0.35], oldtree: [1.4, 0.75, 1.1], derrick: [1.2, 0.8, 1.3], pump: [1.3, 0.75, 0.6], charax: [1.5, 1.15, 0.35], quay: [1.3, 1.1, 1.0, 'coast'], saltpans: [1.4, 1.0, 0.2] };
  const at = SIGHTS.at, meta = SIGHTS.meta, build = SIGHTS.build; let laid = [];
  SIGHTS.at = (map, name, biome) => map === ID ? AT[name] || null : at(map, name, biome);
  SIGHTS.meta = k => { if (!k.startsWith('ahw-')) return meta(k); const z = SIZE[k.slice(4)]; return z ? { r: z[1], h: z[2], where: z[3] } : { r: 0.85, h: 0.5 }; };
  SIGHTS.build = (kind, api, x, y, z, k, ry, R, seed) => {
    if (!kind.startsWith('ahw-')) return build(kind, api, x, y, z, k, ry, R, seed);
    const m = kind.slice(4), i = P.findIndex(p => p.n === api.name);
    if (m === 'palms') { for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) { const a = (c - 2) * 0.38 + (R() - 0.5) * 0.14, b = (r - 1.5) * 0.4 + (R() - 0.5) * 0.14; api.tree('palm', x + (a * Math.cos(ry) + b * Math.sin(ry)) * k, y, z + (b * Math.cos(ry) - a * Math.sin(ry)) * k, k * (0.95 + R() * 0.3), seed + r * 5 + c); } return; } // a planted grove, in rows
    if (m === 'mound') return laid.push({ i, m: 'charax', x, y: y - 0.02, z, k: k * 1.15, ry });
    laid.push({ i, m, x, y: y - (m === 'mudhif' || m === 'homestead' ? 0.02 : 0), z, k: k * SIZE[m][0], ry });
  };

  // ---------- laying it all out, once for each new board ----------
  const _m = new T.Matrix4(), _q = new T.Quaternion(), _p = new T.Vector3(), _s = new T.Vector3(), _e = new T.Euler(), rnd = AHWAR.rnd;
  const plantMat = (() => { let m = null; return () => m || (m = sway(new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.95, side: T.DoubleSide, envMapIntensity: 0.9 }))); })();
  function sh0(m) { const f = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { f(sh, r); sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal = normalize(vNormal);'); }; } // both faces of a leaf take the same light
  function sway(m) { m.onBeforeCompile = sh => { sh.uniforms.uTime = BOARDFX.U.uTime; sh.vertexShader = 'uniform float uTime;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      { float a = instanceMatrix[3].x * 0.7 + instanceMatrix[3].z * 0.9, h = max(0.0, transformed.y); transformed.xz += vec2(0.05, 0.03) * sin(uTime * 1.1 + a) * h * h * 1.6; }`); }; sh0(m); m.customProgramCacheKey = () => 'ahw-sway'; return m; }
  function many(key, list, geo, mat) {
    const m = new T.InstancedMesh(geo || AHWAR.get(key), mat || AHWAR.material(), list.length);
    list.forEach((o, j) => { _q.setFromEuler(_e.set(o.rx || 0, o.ry || 0, o.rz || 0, 'YXZ')); _m.compose(_p.set(o.x, o.y, o.z), _q, _s.set(o.k, o.ky || o.k, o.kz || o.k)); m.setMatrixAt(j, _m); if (o.c) m.setColorAt(j, o.c); });
    m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false; m.userData.p = -1; m.raycast = () => {}; return m;
  }
  function group(list, into) { const by = {}; for (const o of list) (by[o.m] || (by[o.m] = [])).push(o); for (const k in by) into.add(many(k, by[k])); }

  let seen = null, scenery = null, tileBits = [];
  const wet = (x, y) => x >= 0 && y >= 0 && x < W && y < H && G[y * W + x] === 0, landAt = (x, y) => x >= 0 && y >= 0 && x < W && y < H ? G[y * W + x] : -1;
  function depth() { // steps from the nearest bank, for every cell of water
    const d = new Float32Array(W * H), q = []; for (let k = 0; k < W * H; k++) if (G[k] === 0) d[k] = 99; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (wet(x, y) && [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => landAt(x + a, y + b) !== 0)) { d[y * W + x] = 1; q.push(y * W + x); }
    for (let h = 0; h < q.length; h++) { const k = q[h], x = k % W, y = (k / W) | 0; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) if (wet(x + a, y + b) && d[k + a + b * W] > d[k] + 1) { d[k + a + b * W] = d[k] + 1; q.push(k + a + b * W); } } return d;
  }
  function bridges(root, tiles) { // a bridge of boats at every crossing, in place of the dashed arc
    const list = [], shore = P.map(() => []); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const g = landAt(x, y); if (g > 0 && [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => wet(x + a, y + b))) shore[g - 1].push([x + 0.5, y + 0.5]); }
    const ends = [];
    for (const [a, b] of SEA) {
      let best = null, bd = 1e9; for (const A of shore[a]) for (const B of shore[b]) { const d = Math.hypot(A[0] - B[0], A[1] - B[1]); if (d > 14) continue; const v = d * 2.2 + 0.16 * (Math.hypot(A[0] - P[a].lx, A[1] - P[a].ly) + Math.hypot(B[0] - P[b].lx, B[1] - P[b].ly)) + (ends.some(e => Math.hypot(e[0] - A[0], e[1] - A[1]) < 5) ? 6 : 0); if (v < bd) { bd = v; best = [A, B]; } }
      if (!best) continue; const [A, B] = best, L = Math.hypot(B[0] - A[0], B[1] - A[1]), ux = (B[0] - A[0]) / L, uz = (B[1] - A[1]) / L, ry = Math.atan2(-uz, ux), k = 2.5; ends.push([(A[0] + B[0]) / 2, (A[1] + B[1]) / 2]);
      const ta = tiles[a].top, tb = tiles[b].top, deck = WATER + 0.107 * k - 0.05, in0 = 0.05, in1 = L - 0.05, R0 = 0.44 * k * 0.62, len = Math.max(0.6, in1 - in0 - R0 * 2), n = Math.max(1, Math.round(len / (0.47 * k))), sx = len / n / 0.47;
      for (let j = 0; j < n; j++) { const s = in0 + R0 + (j + 0.5) * len / n; list.push({ m: 'span', x: A[0] + ux * s, y: WATER - 0.05, z: A[1] + uz * s, k: sx, ky: k, kz: k, ry }); }
      for (const [s, t, f] of [[in0 + R0 / 2, ta, Math.PI], [in1 - R0 / 2, tb, 0]]) { const ky = Math.max(0.35, (t + 0.06 - deck) / 0.265); list.push({ m: 'ramp', x: A[0] + ux * s, y: deck - 0.1 * ky, z: A[1] + uz * s, k: R0 / 0.44, ky, kz: k, ry: ry + f }); }
    }
    group(list, root); return ends;
  }
  const HOR = { HOR: 1, EUP: 0.55, TIG: 0.5, QUR: 0.5, GHA: 0.45, GUL: 0.16 };
  function shores(D, q) { // reeds along every bank, thick in the marshes and thin towards the Gulf
    const R = rnd(77), green = [], dry = [], c = h => lin(h), G3 = ['#6f8f3c', '#83a046', '#5d7f3a', '#94a552'].map(c), D3 = ['#b7a562', '#c4b274', '#a3995a'].map(c);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (wet(x, y) && D[y * W + x] <= 2) {
      let best = 0, n = [0, 0]; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, 1], [1, -1], [-1, -1]]) { const g = landAt(x + a, y + b); if (g > 0) { best = Math.max(best, HOR[P[g - 1].r] || 0); n[0] += a; n[1] += b; } }
      const patch = 0.5 + 0.5 * Math.sin(x * 0.31 + Math.sin(y * 0.23) * 2) * Math.sin(y * 0.27 + 1.3), want = best * (0.35 + patch) * (D[y * W + x] > 1 ? (best === 1 ? 0.5 : 0) : 1) * q; if (!want) continue;
      const l = Math.hypot(...n) || 1; for (let k = 0; k < (best === 1 ? 2 : 1); k++) if (R() < want) { const push = D[y * W + x] > 1 ? 0 : 0.22, o = { x: x + 0.5 + n[0] / l * push + (R() - 0.5) * 0.7, y: WATER - 0.05, z: y + 0.5 + n[1] / l * push + (R() - 0.5) * 0.7, k: 1.25 + R() * 0.75, ry: R() * TAU }; const d = R() < 0.27; o.c = (d ? D3 : G3)[R() * (d ? 3 : 4) | 0]; (d ? dry : green).push(o); }
    }
    return [green, dry];
  }
  function afloat(D, q, ends) { // islands of reed, canoes, buffalo and birds, wherever the water is wide enough
    const R = rnd(501), list = [], cells = []; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (wet(x, y)) cells.push([x, y, D[y * W + x]]); for (let i = cells.length - 1; i > 0; i--) { const j = R() * (i + 1) | 0; [cells[i], cells[j]] = [cells[j], cells[i]]; }
    const fits = (x, y, r) => !list.some(o => Math.hypot(o.x - x, o.z - y) < o.r + r) && !ends.some(e => Math.hypot(e[0] - x, e[1] - y) < r + 2) && !P.some(p => Math.hypot(p.lx - x, p.ly - y) < r + 2.2), gulf = (x, y) => y > H * 0.8;
    const along = (x, y) => { let b = 0, bl = -1; for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI; let l = 0; for (const s of [-1, 1]) for (let t = 1; t < 7 && wet((x + Math.cos(a) * t * s) | 0, (y - Math.sin(a) * t * s) | 0); t++) l++; if (l > bl) { bl = l; b = a; } } return b; }; // the way the channel runs
    const put = (m, want, min, r, k, y, turn, ok = () => true) => { let n = 0; for (const [cx, cy, d] of cells) { if (n >= want) return; if (d < min || !ok(cx, cy)) continue; const x = cx + 0.5, z = cy + 0.5; if (!fits(x, z, r)) continue; list.push({ m, x, z, y: WATER + y, k: k * (0.92 + R() * 0.16), ry: turn === 'along' ? along(x, z) + (R() < 0.5 ? Math.PI : 0) + (R() - 0.5) * 0.3 : (R() - 0.5) * 1.2, r }); n++; } };
    const marsh = (x, y) => !gulf(x, y); put('mudhif', 3, 4, 2.2, 1.9, -0.02, 0, marsh); put('homestead', Math.round(16 * q), 3, 1.6, 1.9, -0.02, 0, marsh); put('dhow', 5, 3, 1.2, 1.9, -0.09, 'along', gulf); put('fishtrap', Math.round(8 * q), 2, 0.8, 1.35, 0, 'along', marsh);
    put('swimmers', Math.round(12 * q), 2, 0.8, 1.5, 0, 'along', marsh); put('reedboat', Math.round(16 * q), 2, 0.8, 1.55, -0.03, 'along', marsh); put('mashuf', Math.round(36 * q), 1, 0.7, 1.5, -0.03, 'along', marsh); put('heron', Math.round(36 * q), 1, 0.5, 2.1, 0.0, 0, marsh); put('dhow', 5, 2, 1.0, 1.35, -0.07, 'along', (x, y) => y > H * 0.62); return list;
  }
  function mist(D) { // low banks of mist lying on the marsh, drifting slowly
    const R = rnd(9), s = []; for (let t = 0; t < 4000 && s.length < 26 * 4; t++) { const x = R() * W, y = R() * H, g = landAt(x | 0, y | 0); if (g > 0 && P[g - 1].r !== 'HOR' || g < 0 || g === 0 && y > H * 0.78) continue; if (g === 0 && D[(y | 0) * W + (x | 0)] < 2 && R() < 0.6) continue; s.push(x, y, 5 + R() * 8, R()); }
    for (let k = 0; k < 40; k++) { const a = k / 40 * TAU; s.push(W / 2 + Math.cos(a) * W * (0.64 + R() * 0.12), H / 2 + Math.sin(a) * H * (0.62 + R() * 0.12), 16 + R() * 14, R()); } // and all round the edge of the board
    const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute([-1, 0, 1, 1, 0, 1, 1, 0, -1, -1, 0, -1], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('seed', new T.InstancedBufferAttribute(new Float32Array(s), 4)); g.instanceCount = s.length / 4;
    const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uNoise: BOARDFX.U.uNoise, uTime: BOARDFX.U.uTime, uLit: { value: lin('#eef4ef') }, uK: { value: 1 } },
      vertexShader: 'uniform float uTime; attribute vec4 seed; varying vec2 vQ; varying float vS, vF; void main(){ vQ = position.xz; vS = seed.w; vec3 c = vec3(seed.x + sin(uTime * 0.03 + seed.w * 6.28) * 2.2, 1.55 + seed.w * 0.7, seed.y + cos(uTime * 0.022 + seed.w * 9.0) * 1.4); gl_Position = projectionMatrix * viewMatrix * vec4(c + position * seed.z * vec3(1.5, 1.0, 0.85), 1.0); vF = seed.z > 15.0 ? 1.0 : smoothstep(45.0, 120.0, distance(cameraPosition, c)); }',
      fragmentShader: `uniform sampler2D uNoise; uniform float uTime; uniform vec3 uLit; uniform float uK; varying vec2 vQ; varying float vS, vF; void main(){ vec2 p = vQ * 0.15 + vS * 5.7; float t = uTime * 0.0022, n = texture2D(uNoise, p + t).b * 0.6 + texture2D(uNoise, p * 2.4 - t * 1.4).b * 0.4, d = smoothstep(0.0, 0.85, (1.0 - length(vQ)) * 1.1 + (n - 0.62) * 1.3); if (d < 0.004) discard; gl_FragColor = vec4(uLit, d * uK * vF * 0.26);
        #include <tonemapping_fragment>
        #include <encodings_fragment>
      }` }));
    m.frustumCulled = false; m.renderOrder = 3; m.raycast = () => {}; m.userData.p = -1; return m;
  }
  const isHut = k => /-(house|village)(~|$)/.test(k);
  const MUD = /^irq-(house|village|farm|town)(~|$)/, BIG = /village|farm|town/;
  function reeds(tiles, lists) { // and so do the farms and hamlets that stand about the countryside
    tiles.forEach((t, i) => { if (!t.inst) return; const marsh = P[i].r === 'HOR'; let n = 0; t.inst = t.inst.filter(o => { const big = BIG.test(o.key); if (!MUD.test(o.key) || !marsh && !big) return true; o.mesh.setMatrixAt(o.j, _m.makeScale(0, 0, 0)); o.mesh.instanceMatrix.needsUpdate = true; lists.push({ i, m: !marsh ? (/farm/.test(o.key) || n % 3 === 2 ? 'farm' : 'hamlet') : big ? (n % 2 ? 'byre' : 'homestead') : 'hut', x: o.x, y: o.y - (marsh && big && n % 2 === 0 ? 0.03 : 0), z: o.z, k: o.k * (big ? 1.25 : 1.1), ry: ((n * 1.7) % 1.6) - 0.8 }); n++; return false; }); });
  }
  function huts(tiles) { // in the marshes people live in reed houses: the game's mud houses there give way to them
    tiles.forEach((t, i) => { if (P[i].r !== 'HOR' || !t.homes) return; const h = t.homes.filter(o => isHut(o.key)); if (!h.length) return; t.homes = t.homes.filter(o => !isHut(o.key)); if (t.reed) { t.mesh.remove(t.reed); t.reed.dispose(); } t.reed = many('hut', h.map((o, j) => ({ x: o.x, y: o.y, z: o.z, k: o.k * 1.1, ry: o.ry * 0.3 + (j % 2 ? 0.5 : -0.4) }))); t.mesh.add(t.reed); });
  }
  function dress() {
    if (!here() || !V3.on || V3.built !== ID) return; const v = window.__v3 && window.__v3(); if (!v || !v.tiles.length) return;
    if (seen !== v.tiles) {
      seen = v.tiles; tileBits = []; const root = v.tiles[0].mesh.parent, q = v.q.deco >= 1 ? 1 : v.q.deco >= 0.6 ? 0.7 : 0.35;
      for (const o of root.children) { // lift the water and the lands beyond, so the country lies low in it
        if (o.material && o.material.uniforms && o.material.uniforms.uDist) o.position.y = WATER; else if (o.isMesh && Array.isArray(o.material) && o.userData.p === -1 && o.geometry.boundingBox === null) { o.geometry.computeBoundingBox(); if (o.geometry.boundingBox.max.y < 0.8) o.position.y = WATER - 0.12; }
        else if (o.isGroup && o.children.length && o.children.every(l => l.isLine)) o.visible = false; // the dashed arcs: the bridges show the crossings
      }
      for (const t of v.tiles) if (t.deco) { t.mesh.remove(t.deco); t.deco.raycast = () => {}; t.deco = null; } // the game's stock pieces of countryside give way to this map's sculpted ones
      const D = depth(), solid = new T.Group(); root.add(solid); const ends = bridges(solid, v.tiles);
      scenery = new T.Group(); root.add(scenery); group(afloat(D, q, ends), scenery);
      const [g, d] = shores(D, q); if (g.length) scenery.add(many('', g, tinted('bank'), plantMat())); if (d.length) scenery.add(many('', d, tinted('bankdry'), plantMat())); scenery.add(mist(D));
      reeds(v.tiles, laid); const by = {}; for (const o of laid) (by[o.i] || (by[o.i] = [])).push(o); for (const i in by) { const t = new T.Group(); group(by[i], t); v.tiles[i].mesh.add(t); tileBits.push(t); } laid = [];
      root.traverse(o => { if (o.userData.p === undefined) o.userData.p = -1; });
    }
    huts(v.tiles); const flat = V3.view === 'political' || (typeof showKnow !== 'undefined' && showKnow); scenery.visible = !flat; for (const t of tileBits) t.visible = !flat; for (const t of v.tiles) if (t.reed) t.reed.visible = !flat;
    v.renderer.shadowMap.needsUpdate = true;
  }
  const tg = {}; function tinted(k) { // bank plants take their colour from the copy, so the painted share is folded in here
    if (tg[k]) return tg[k]; const g = AHWAR.plant(k).clone(); return tg[k] = g; }

  // the ground is built without the mountains that a +1 territory gets elsewhere, and without the stock mines and piers
  const PLAIN = /oil|gravel|fish|port|boat|salt|steel|reeds|silver|paper|brick|buffalo|livestock|sheep/i;
  let deep = 0;
  function level(f) {
    return function (...a) {
      if (!here() || deep) return f.apply(this, a); const keep = P.map(p => [p.h, p.pr]); deep++;
      P.forEach(p => { p.h = 0; if (PLAIN.test(p.pr)) p.pr = ''; });
      try { return f.apply(this, a); } finally { P.forEach((p, i) => { [p.h, p.pr] = keep[i]; }); deep--; try { dress(); } catch (e) { console.error('marshes board', e); } }
    };
  }
  for (const k of ['sync', 'enable', 'setQuality', 'rebuild', 'setView']) if (typeof V3[k] === 'function') V3[k] = level(V3[k]);
})();
