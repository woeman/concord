// How Moab looks in Vassalia: its land, light, landmarks and movement. A plain script: runs after js/easy-rules.js, before js/easy.js,
// beside dress.js (frames, shields, title). Every table is checked before it is touched, so the bot tests can run it without a page.
// The ground is not the game's flat plates. build/terrain.py raises one continuous land (land/land.bin), build/paint_ground.py paints
// it, and shape() below drapes the game's own 33 lands over it, so that owners, borders, lifting and picking work as they always did.
// To restyle: the light is LOOKS and DAY below, the paint is build/paint_ground.py, the models are build/models/paint.py. See NOTES.md.
(() => {
  const ID = 'jor';
  // ---------- the quick game ---------- (tuned with tests/iran/balance.mjs)
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 9; EASY_RULES.HEAD[ID] = 0; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Name today';

  // ---------- kinds of land (the game's own trees and houses follow these; the paint does not) ----------
  const LAND = {
    wood: ['#6f8448', '#8fa04e', { broad: .7, olive: .3 }, .55, 'Ajlun|Gadara|Gerasa'], field: ['#b98f3e', '#d9b45c', { olive: .7, broad: .3 }, .2, 'Arbela|Rabbath Ammon|Heshbon|Madaba|Dhiban|Areopolis|Bozrah|Shobak|Nebo|Ataroth'],
    vale: ['#8c9a50', '#cdb583', { palm: .6, broad: .4 }, .25, 'Pella|Succoth|Zoar'], gorge: ['#a9764f', '#c79f6e', { broad: 1 }, .1, 'Arnon Gorge|Karak|Tannur'], rose: ['#b4603f', '#d98f62', { olive: 1 }, .05, 'Feynan|Petra|Humayma|Rum|Ezion-Geber|Maan'],
    steppe: ['#c69a63', '#dcb987', { olive: 1 }, .04, 'Mephaat|Lejjun|Kharana|Bayir|Jafr'], lava: ['#45413f', '#6a6050', { broad: 1 }, .06, 'Bostra|Umm el-Jimal|Azraq'],
  }, lands = {};
  for (const [k, [a, b, trees, dens, places]] of Object.entries(LAND)) { if (typeof BIOMES !== 'undefined') BIOMES[ID + k] = { a, b, trees, dens, hills: 0 }; for (const p of places.split('|')) lands[p] = ID + k; }
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = lands;
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { HAU: 'jorlava', JAB: 'jorwood', MOA: 'jorfield', KAR: 'jorgorge', EDO: 'jorfield', RED: 'jorrose', DES: 'jorsteppe' }, build: 'jorstone', landmark: 'ziggurat', accent: '#a8322a', accent2: '#c9a566', sea: ['#1d5f78', '#3f97a0', '#8fd0c8'] };
  if (typeof BUILD !== 'undefined') BUILD.jorstone = { wall: '#e0cda4', roof: '#cbb283', roof2: '#a98f68', tower: '#d9c49a', top: 'crenel', stone: '#cdb78c', flat: 1, walls: ['#e6d6b2', '#d9c49a', '#cdb384'] };

  // ---------- the light: the last hour before sunset after spring rain, the sun low in the west-south-west ----------
  if (typeof MAPLIGHT !== 'undefined' && MAPLIGHT) MAPLIGHT.LOOKS[ID] = {
    sun: [-.80, .47, .37], sunCol: '#ffdcae', sunK: 2.15, sky: ['#5f74c4', '#d9c0b4', '#5c4a48'], skyK: .74,
    haze: ['#a89bb8', '#e9bd90', .17], mist: ['#e3d3cf', .03], shade: [.90, .93, 1.20], glow: [1.03, 1.0, .94],
    water: ['#1a5a76', '#3b979e', '#a5ded2'], foam: .12, shine: ['#5f92b4', '#f3dcc0', .62],
    land: [[.93, .93, .93], [1.03, 1.0, .95], .30, .45], sat: 1, bank: ['#b08a5c', '#4a3428'], leaf: '#c9c070',
    wind: ['#f0dcae', '#dfb878', '#cf8f62'], trees: ['palm', 'broad', 'oak', 'olive', 'scrub'],
  };
  if (typeof MAPALIVE !== 'undefined' && MAPALIVE) MAPALIVE.DAY[ID] = {
    sun: [-.87, .31, .33], sunCol: '#ffbd86', sunK: 2.6, haze: ['#9c8ab4', '#f4b184', .32], mist: ['#dcbcc0', .08], shade: [.84, .87, 1.28], glow: [1.07, .98, .91], hor: '#e8b494', dim: .95,
  };
  // storks go north up the Jordan valley, vultures wheel over Dana, swifts over Petra; cooking smoke and evening lamps in the villages
  if (typeof MAPALIVE !== 'undefined' && MAPALIVE && MAPALIVE.LIFE) MAPALIVE.LIFE[ID] = { smoke: [22, 2.0, .8, '#eadccb', '#94838a'], fires: 90, birds: [
    { way: 'line', n: 15, at: 'Zoar', to: 'Succoth', off: [3, -46], up: 7.5, size: .62, body: '#f8f4ea', tip: '#1b191b' }, { way: 'wheel', n: 5, at: 'Feynan', r: 6, up: 6, size: .5, body: '#6b4d33', tip: '#1d1511' }, { way: 'swarm', n: 30, at: 'Petra', r: 5, up: 8, size: .22, body: '#3a3130', tip: '#211c1d' }] };

  // the game blurs what is near and far, like a photograph of a small model. Here the land is meant to be looked at, so most of that goes
  if (typeof LOOK3D !== 'undefined' && LOOK3D.lens) { const lens = LOOK3D.lens; LOOK3D.lens = r => { const L = lens(r); if (!L) return L; const render = L.render; L.render = (scene, camera, o) => render(scene, camera, typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID ? { ...o, mini: o.mini * .25 } : o); return L; }; }

  const W = 184, H = 194, land = { on: false };
  if (typeof MODELS3D === 'undefined' || !MODELS3D.need || typeof SIGHTS === 'undefined' || typeof document === 'undefined' || !document.currentScript || !window.THREE) return;
  const T = THREE, HERE = new URL('./', document.currentScript.src).href, here = () => typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID;

  // ---------- the height of the ground ----------
  async function readLand() {
    const pic = async f => { const r = await fetch(HERE + 'land/' + f); if (!r.ok) throw new Error(f + ' ' + r.status); const u = URL.createObjectURL(await r.blob()), i = new Image(); i.src = u; await i.decode(); URL.revokeObjectURL(u); return i; };
    const [things, bin, ground, normal, round, fine] = await Promise.all([fetch(HERE + 'land/things.json').then(r => r.json()), fetch(HERE + 'land/land.bin').then(r => { if (!r.ok) throw new Error('land.bin'); return r.arrayBuffer(); }), pic('ground.webp'), pic('normal.webp'), pic('round.webp'), pic('fine.webp')]);
    const [w, h, qw, qh, x0, y0] = new Int32Array(bin, 0, 6); Object.assign(land, { w, h, a: new Uint16Array(bin, 24, w * h), qw, qh, x0, y0, q: new Uint16Array(bin.slice(24 + w * h * 2)), ground, normal, round, fine, things, on: true });
    { // mountains beyond the board: the Judean ridge in the west, Hermon's foothills in the north, sandstone in the south, low swells in the east
      const H1 = (i, j) => { const n = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return n - Math.floor(n); }, N = (x, y) => { const i = Math.floor(x), j = Math.floor(y), e = t => t * t * (3 - 2 * t), a = e(x - i), b = e(y - j); return (H1(i, j) * (1 - a) + H1(i + 1, j) * a) * (1 - b) + (H1(i, j + 1) * (1 - a) + H1(i + 1, j + 1) * a) * b; }, R = (x, y) => 1 - Math.abs(2 * N(x, y) - 1), st = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
      for (let j = 0; j < qh; j++) for (let i = 0; i < qw; i++) { const x = x0 + i * 2, z = y0 + j * 2, k = j * qw + i, we = Math.max(0, -x), ea = Math.max(0, x - W), no = Math.max(0, -z), so = Math.max(0, z - H), o = Math.hypot(we + ea, no + so); if (o < 8) continue; const was = land.q[k] / 4000 - 2;
        const amp = (we * 9 + ea * 3.2 + no * 8 + so * 8) / (we + ea + no + so), r = R(x * .034 + 3, z * .034) * .55 + R(x * .075, z * .075 + 9) * .30 + R(x * .16 + 5, z * .16) * .15, up = amp * Math.pow(r, 1.8) * st(8, 32, o) * st(.1, .7, was); land.q[k] = Math.round((was + up + 2) * 4000); } }
  }
  const mixAt = (a, w, h, u, v) => { u = Math.max(0, Math.min(w - 1.001, u)); v = Math.max(0, Math.min(h - 1.001, v)); const i = u | 0, j = v | 0, p = u - i, q = v - j, k = j * w + i; return (a[k] * (1 - p) * (1 - q) + a[k + 1] * p * (1 - q) + a[k + w] * (1 - p) * q + a[k + w + 1] * p * q) / 4000 - 2; };
  const high = (x, z) => x >= 0 && z >= 0 && x <= W && z <= H ? mixAt(land.a, land.w, land.h, x * 2, z * 2) : mixAt(land.q, land.qw, land.qh, (x - land.x0) / 2, (z - land.y0) / 2);
  const tilt = (x, z, e = .5) => Math.hypot(high(x + e, z) - high(x - e, z), high(x, z + e) - high(x, z - e)) / (2 * e);

  // ---------- drape one land over it ----------
  function loopsOf(tris, P) { // the outline of a set of triangles: every edge that only one of them has
    const key = i => Math.round(P[i * 3] * 500) + ',' + Math.round(P[i * 3 + 2] * 500), at = new Map(), E = new Map();
    for (let t = 0; t < tris.length; t += 3) for (let k = 0; k < 3; k++) { const a = tris[t + k], b = tris[t + (k + 1) % 3], A = key(a), B = key(b); if (A === B) continue; at.set(A, a); at.set(B, b); if (E.has(B + '|' + A)) E.delete(B + '|' + A); else E.set(A + '|' + B, [A, B]); }
    const next = new Map(); for (const [A, B] of E.values()) next.set(A, B); const out = [];
    while (next.size) { const s = next.keys().next().value, L = []; let c = s; while (next.has(c)) { const i = at.get(c); L.push(new T.Vector2(P[i * 3], P[i * 3 + 2])); const n = next.get(c); next.delete(c); c = n; } if (L.length > 2) out.push(L); }
    return out;
  }
  function drape(t, i, cells) {
    const g = t.mesh.geometry, P = g.attributes.position.array, cap = g.groups.find(q => q.materialIndex === 0), side = g.groups.find(q => q.materialIndex === 1), top = t.top; if (!cap || !side || g.userData.jor) return;
    const tris = []; for (let k = cap.start; k < cap.start + cap.count; k += 3) { const q = [k, k + 1, k + 2].map(j => g.index ? g.index.getX(j) : j); if (q.every(j => P[j * 3 + 1] > top - .03)) tris.push(...q); }
    // the line of the land, set a little further out than the game does (the join between two lands is a fine line here, not a trench) and cut fine
    const rim = loopsOf(tris, P).map(L => { const n = L.length, out = []; const sg = T.ShapeUtils.area(L) > 0 ? 1 : -1, N = L.map((p, k) => { const a = L[(k + n - 1) % n], b = L[(k + 1) % n], x = (b.y - a.y) * sg, y = -(b.x - a.x) * sg, l = Math.hypot(x, y) || 1; return new T.Vector2(p.x + x / l * .295, p.y + y / l * .295); });
      N.forEach((p, k) => { const q = N[(k + 1) % n], c = Math.max(1, Math.ceil(p.distanceTo(q) / .55)); for (let j = 0; j < c; j++) { const r = p.clone().lerp(q, j / c); if (!out.length || r.distanceTo(out[out.length - 1]) > .12) out.push(r); } }); if (out[0].distanceTo(out[out.length - 1]) < .12) out.pop();
      let Q = out; for (let r = 0; r < 4; r++) Q = Q.map((p, k) => { const m = Q.length, a = Q[(k + m - 1) % m], b = Q[(k + 1) % m]; return new T.Vector2(p.x * .5 + (a.x + b.x) * .25, p.y * .5 + (a.y + b.y) * .25); }); return Q; }); // the game's map is squares: this takes the corners off
    rim.sort((a, b) => Math.abs(T.ShapeUtils.area(b)) - Math.abs(T.ShapeUtils.area(a)));
    // the squares wholly inside, half a cell each, and the line round them
    const N = 2 * W + 1, inn = new Set(), edge = rim.flatMap(L => L.map((a, k) => [a, L[(k + 1) % L.length]]));
    const clear = (x, z) => { for (const [a, b] of edge) { const dx = b.x - a.x, dz = b.y - a.y, l = dx * dx + dz * dz, s = l ? Math.max(0, Math.min(1, ((x - a.x) * dx + (z - a.y) * dz) / l)) : 0, ex = a.x + dx * s - x, ez = a.y + dz * s - z; if (ex * ex + ez * ez < .2) return false; } return true; };
    for (const c of cells) { const x = c % W, z = c / W | 0, by = [c - 1, c + 1, c - W, c + W, c - W - 1, c - W + 1, c + W - 1, c + W + 1].every(k => cells.has(k)); for (const [dx, dz] of [[0, 0], [1, 0], [0, 1], [1, 1]]) if (by || clear(x + dx / 2 + .25, z + dz / 2 + .25)) inn.add((z * 2 + dz) * N + x * 2 + dx); }
    const pos = [], idx = [], id = new Map(), v = (x, z) => { const k = Math.round(x * 1000) + ',' + Math.round(z * 1000); if (id.has(k)) return id.get(k); const n = pos.length / 3; id.set(k, n); pos.push(x, high(x, z), z); return n; };
    const quad = (a, b, c, d) => { if (Math.abs(pos[a * 3 + 1] - pos[c * 3 + 1]) < Math.abs(pos[b * 3 + 1] - pos[d * 3 + 1])) idx.push(a, d, c, a, c, b); else idx.push(a, d, b, d, c, b); };
    for (const k of inn) { const x = k % N / 2, z = (k / N | 0) / 2; quad(v(x, z), v(x + .5, z), v(x + .5, z + .5), v(x, z + .5)); }
    // the squares that the edge runs through are cut to its line, one by one
    const inside = (p, L) => { let on = false; for (let a = 0, b = L.length - 1; a < L.length; b = a++) if ((L[a].y > p.y) !== (L[b].y > p.y) && p.x < (L[b].x - L[a].x) * (p.y - L[a].y) / (L[b].y - L[a].y) + L[a].x) on = !on; return on; };
    const cut = (L, ax, at, keep) => { const out = []; for (let k = 0; k < L.length; k++) { const p = L[k], q = L[(k + 1) % L.length], a = (p[ax] - at) * keep, b = (q[ax] - at) * keep; if (a >= 0) out.push(p); if ((a > 0 && b < 0) || (a < 0 && b > 0)) { const t = a / (a - b), r = [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]; r[ax] = at; out.push(r); } } return out; };
    const rims = rim.map(L => L.map(p => [p.x, p.y])), some = new Set(); for (const c of cells) for (const [a, b] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) for (const [dx, dz] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const k = (((c / W | 0) + b) * 2 + dz) * N + (c % W + a) * 2 + dx; if (!inn.has(k)) some.add(k); }
    for (const k of some) { const x = k % N / 2, z = (k / N | 0) / 2;
      for (const L of rims) { let R = cut(cut(cut(cut(L, 0, x, 1), 0, x + .5, -1), 1, z, 1), 1, z + .5, -1); R = R.filter((p, j) => { const q = R[(j + 1) % R.length]; return Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]) > 1e-5; }); if (R.length < 3) continue; const V = R.map(p => new T.Vector2(p[0], p[1])), A = T.ShapeUtils.area(V); if (Math.abs(A) < 1e-5) continue; if (A < 0) { V.reverse(); }
        for (const f of T.ShapeUtils.triangulateShape(V.slice(), [])) { const [i0, i1, i2] = f.map(j => v(V[j].x, V[j].y)), up = (V[f[1]].x - V[f[0]].x) * (V[f[2]].y - V[f[0]].y) - (V[f[1]].y - V[f[0]].y) * (V[f[2]].x - V[f[0]].x); if (up > 0) idx.push(i0, i2, i1); else if (up < 0) idx.push(i0, i1, i2); } } }
    // the cut sides: over the edge, then down. Their upper edge rises and falls with the land
    const uv = []; for (let k = 0; k < pos.length / 3; k++) uv.push(pos[k * 3], -pos[k * 3 + 2]); const sideIdx = [], STEP = [[0, 0], [.02, -.03], [.03, -.12], [.02, -1.2]];
    for (const L of rim) { const n = L.length, sg = T.ShapeUtils.area(L) > 0 ? 1 : -1, hole = rim[0] !== L && inside(L[0], rim[0]) ? -1 : 1, from = pos.length / 3;
      L.forEach((p, k) => { const a = L[(k + n - 1) % n], b = L[(k + 1) % n], x = (b.y - a.y) * sg * hole, z = -(b.x - a.x) * sg * hole, l = Math.hypot(x, z) || 1, h = high(p.x, p.y); for (const [o, d] of STEP) { pos.push(p.x + x / l * o, h + d, p.y + z / l * o); uv.push(p.x, -p.y); } });
      for (let k = 0; k < n; k++) for (let r = 0; r < 3; r++) { const a = from + k * 4 + r, b = from + ((k + 1) % n) * 4 + r, f = sg * hole > 0; f ? sideIdx.push(a, b, a + 1, b, b + 1, a + 1) : sideIdx.push(a, a + 1, b, b, a + 1, b + 1); } }
    const G = new T.BufferGeometry(); G.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); G.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); G.setIndex(idx.concat(sideIdx)); G.addGroup(0, idx.length, 0); G.addGroup(idx.length, sideIdx.length, 1); G.computeVertexNormals(); { const n = G.attributes.normal.array; for (let k = 0; k < n.length; k += 3) if (!(n[k] * n[k] + n[k + 1] * n[k + 1] + n[k + 2] * n[k + 2] > .25)) { n[k] = 0; n[k + 1] = 1; n[k + 2] = 0; } } G.computeBoundingSphere(); G.computeBoundingBox(); G.userData.jor = true; G.userData.round = true;
    t.mesh.geometry = G; g.dispose();
    // the owner's colour along the edge, cut finer so that it follows every rise
    const rb = t.rb.geometry, R = rb.attributes.position.array, rp = [], re = [], S = 3, wd = []; for (let k = 0; k < R.length; k += 18) wd.push(Math.hypot(R[k + 15] - R[k], R[k + 17] - R[k + 2])); wd.sort((a, b) => a - b); const wide = wd[wd.length >> 1] || .6;
    const lie = (x, z) => [x, Math.max(high(x, z), high(x + .12, z), high(x - .12, z), high(x, z + .12), high(x, z - .12)) + .04, z];
    for (const L of rim) { const n = L.length, sg = (T.ShapeUtils.area(L) > 0 ? 1 : -1) * (rim[0] !== L && inside(L[0], rim[0]) ? -1 : 1), D = L.map((p, k) => { const a = L[(k + n - 1) % n], b = L[(k + 1) % n], x = -(b.y - a.y) * sg, z = (b.x - a.x) * sg, l = Math.hypot(x, z) || 1; return [x / l, z / l]; });
      const row = (k, f) => { const a = L[k], b = L[(k + 1) % n], c = D[k], d = D[(k + 1) % n], x = a.x + (b.x - a.x) * f, z = a.y + (b.y - a.y) * f, nx = c[0] + (d[0] - c[0]) * f, nz = c[1] + (d[1] - c[1]) * f, o = []; for (let s = 0; s <= S; s++) o.push(lie(x + nx * (.05 + wide * s / S), z + nz * (.05 + wide * s / S))); return o; };
      for (let k = 0; k < n; k++) for (let h = 0; h < 2; h++) { const a = row(k, h / 2), b = h ? row((k + 1) % n, 0) : row(k, .5); for (let s = 0; s < S; s++) { const A = a[s], B = b[s], C = b[s + 1], E = a[s + 1]; if (Math.max(A[1], B[1], C[1], E[1]) - Math.min(A[1], B[1], C[1], E[1]) > 2.4) continue; rp.push(...A, ...B, ...C, ...A, ...C, ...E); re.push(s / S, s / S, (s + 1) / S, s / S, (s + 1) / S, (s + 1) / S); } } }
    const rg = new T.BufferGeometry(); rg.setAttribute('position', new T.Float32BufferAttribute(rp, 3)); rg.setAttribute('edge', new T.Float32BufferAttribute(re, 1)); t.rb.geometry = rg; rb.dispose(); t.rbm.polygonOffsetFactor = -3; t.rbm.polygonOffsetUnits = -6;
  }

  // ---------- the paint ----------
  const tex = (img, srgb) => { const t = new T.Texture(img); if (srgb) t.encoding = T.sRGBEncoding; t.flipY = false; t.anisotropy = 8; t.wrapS = t.wrapT = T.ClampToEdgeWrapping; t.needsUpdate = true; return t; };
  let normalT = null; const uN = { value: null }; const uF = { get value() { if (!fineT && land.fine) { fineT = new T.Texture(land.fine); fineT.flipY = false; fineT.wrapS = fineT.wrapT = T.RepeatWrapping; fineT.anisotropy = 8; fineT.needsUpdate = true; } return fineT; } }; let fineT = null;
  // the small patterns of build/fine.py: soil, rock face, leaf. They come in where the painted picture would go soft
  const FINE = `uniform sampler2D uF;
    float finS(vec2 p) { return texture2D(uF, p * .15).r * .58 + texture2D(uF, mat2(.8, -.6, .6, .8) * p * .047 + .37).r * .42 - .5; }
    float finL(vec2 p) { return texture2D(uF, p * .135).b * .62 + texture2D(uF, mat2(.8, .6, -.6, .8) * p * .043 + .21).b * .38 - .5; }
    float finR(float u, float y) { return texture2D(uF, vec2(u * .11, y * .17)).g * .62 + texture2D(uF, vec2(u * .04 + .4, y * .065)).g * .38 - .5; }
    float finG(vec3 c) { return smoothstep(-.22, .04, (c.g - c.r) / (c.g + .02)); }\n`;
  function grain(m) { // the fine shape of the ground, read from a picture: cliffs in beds, furrows, scrub
    if (m.userData.jor) return; m.userData.jor = true; const was = m.onBeforeCompile, key = m.customProgramCacheKey;
    m.onBeforeCompile = function (sh, r) { was.call(this, sh, r); if (!sh.fragmentShader.includes('vDetW')) return; sh.uniforms.uJorN = uN; sh.uniforms.uF = uF; sh.uniforms.uJorR = BOARDFX.U.uNoise; sh.uniforms.uJorT = BOARDFX.U.uTime;
      // a picture laid from above smears down a cliff, so the steep parts are drawn from the side: beds lying level, joints running down
      sh.fragmentShader = FINE + 'uniform sampler2D uJorN, uJorR; uniform float uJorT; vec3 jorN; float jorS, jorB, jorW; vec2 jorR; float jorBeds(float u, float y) { float bed = texture2D(uJorR, vec2(u * .035, y * .95)).b, thin = texture2D(uJorR, vec2(u * .11 + .3, y * 2.7)).b, joint = texture2D(uJorR, vec2(u * .55, y * .10)).b, grit = texture2D(uJorR, vec2(u, y) * 1.3).b; return (bed - .5) * 1.5 + (thin - .5) * 1.1 - smoothstep(.44, .34, joint) * .55 + (grit - .5) * .5; }\n' + sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
        { jorN = normalize(texture2D(uJorN, vDetW.xz / vec2(${W}.0, ${H}.0)).xyz * 2.0 - 1.0); vec3 gn = normalize((vec4(normalize(vNormal), 0.0) * viewMatrix).xyz); jorS = smoothstep(.86, .60, abs(gn.y)) * step(.16, vDetW.y);
          // once from the east and once from the south, so that the two drawings melt together round a corner
          vec2 a = gn.xz * gn.xz; float e = smoothstep(.25, .75, a.x / (a.x + a.y + 1e-4)), y = vDetW.y + (texture2D(uJorR, vDetW.xz * .05).b - .5) * .35;
          jorB = mix(jorBeds(vDetW.x, y), jorBeds(vDetW.z, y), e);
          diffuseColor.rgb *= 1.0 + jorS * clamp(jorB, -.62, .42);
          // the rivers are paint, and this makes them run: the Jordan southward, every other stream down to the west
          jorW = smoothstep(.03, .12, min(diffuseColor.g, diffuseColor.b) - diffuseColor.r * 1.12) * smoothstep(.72, .9, abs(gn.y)); vec2 way = vDetW.x < 46.0 ? vec2(0.0, 1.0) : vec2(-1.0, 0.0), wp = vDetW.xz * .13 - way * uJorT * .05;
          vec2 r1 = texture2D(uJorR, wp).rg, r2 = texture2D(uJorR, vDetW.xz * .31 - way * uJorT * .085 + .4).rg; jorR = (r1 + r2 - 1.0) * jorW; float foam = smoothstep(1.16, 1.42, r1.x + r2.y) * jorW;
          float leaf = finG(diffuseColor.rgb), low = mix(finS(vDetW.xz), finL(vDetW.xz), leaf), face = mix(finR(vDetW.x, vDetW.y), finR(vDetW.z, vDetW.y), e), f = mix(low, face, smoothstep(.9, .68, abs(gn.y)) * step(.16, vDetW.y));
          diffuseColor.rgb *= max(.25, 1.0 + f * 1.25 * (1.0 - jorW)); diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * (1.0 + jorR.x * 1.6) + vec3(.34, .40, .38) * foam, jorW); diffuseColor.rgb *= mix(1.0, .62, smoothstep(.34, .80, dot(diffuseColor.rgb, vec3(.3, .59, .11))) * (1.0 - jorW)); }`).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor = mix(roughnessFactor, .16, jorW);').replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        { normal = normalize((viewMatrix * vec4(jorN, 0.0)).xyz); vec2 d = vec2(dFdx(jorB), dFdy(jorB)) * jorS; normal = normalize(normal - vec3(d * .9, 0.0)); normal = normalize(mix(normal, (viewMatrix * vec4(normalize(vec3(jorR.x * .5, 1.0, jorR.y * .5)), 0.0)).xyz, jorW)); }`); };
    m.customProgramCacheKey = function () { return 'jor-' + key.call(this); }; m.needsUpdate = true;
  }

  // ---------- the land carried on past the board: the hills beyond the Dead Sea, the steppe, the far crest ----------
  function around(G, skinT) {
    const pos = [], uv = [], idx = [], { x0, y0, qw, qh } = land, tw = (qw - 1) * 2, th = (qh - 1) * 2, part = () => ({ pos: [], uv: [], idx: [], put(x, z, y, u, v) { this.pos.push(x, y, z); this.uv.push(u, v); return this.pos.length / 3 - 1; } }), A = part(), B = part();
    // near the lands: the board's own paint. It also lies a little under their edges, so that the joins read as fine dark lines
    const mineAt = (x, z) => { const v = x >= 0 && z >= 0 && x < W && z < H ? G[z * W + x] : 255; return v > 0 && v < 255 ? v : 0; }, same = (x, z) => { const v = mineAt(x, z); if (!v) return false; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if (mineAt(x + b, z + a) !== v) return false; return true; };
    const ids = new Map(), at = (x, z) => { const k = z * 2 * 1000 + x * 2; if (!ids.has(k)) { let n = 0; for (const [a, b] of [[.1, .1], [-.1, .1], [.1, -.1], [-.1, -.1]]) if (mineAt(Math.floor(x + a), Math.floor(z + b))) n++; let y = high(x, z); if (n === 4) { for (let a = -2; a < 3; a++) for (let b = -2; b < 3; b++) y = Math.min(y, high(x + a * .26, z + b * .26)); y -= .08; } else if (n) y -= .05; ids.set(k, A.put(x, z, y, x, -z)); } return ids.get(k); };
    for (let z = 0; z < H; z++) for (let x = 0; x < W; x++) { if (same(x, z)) continue; const fine = mineAt(x, z) || Math.abs(high(x + .5, z + .5)) < .5 || tilt(x + .5, z + .5, 1) > .22 || mineAt(x + 1, z) || mineAt(x - 1, z) || mineAt(x, z + 1) || mineAt(x, z - 1), s = fine ? .5 : 1; for (let j = 0; j < 1; j += s) for (let i = 0; i < 1; i += s) { const a = at(x + i, z + j), b = at(x + i + s, z + j), c = at(x + i + s, z + j + s), d = at(x + i, z + j + s); A.idx.push(a, d, b, b, d, c); } }
    const far = new Map(), f = (i, j) => { const k = j * qw + i; if (!far.has(k)) { const x = x0 + i * 2, z = y0 + j * 2, over = x > 0 && x < W && z > 0 && z < H; far.set(k, B.put(x, z, land.q[k] / 4000 - 2 - (over ? .5 : 0), i / (qw - 1), j / (qh - 1))); } return far.get(k); };
    for (let j = 0; j < qh - 1; j++) for (let i = 0; i < qw - 1; i++) { const x = x0 + i * 2, z = y0 + j * 2; if (x >= 2 && x < W - 3 && z >= 2 && z < H - 3) continue; const a = f(i, j), b = f(i + 1, j), c = f(i + 1, j + 1), d = f(i, j + 1); B.idx.push(a, d, b, b, d, c); }
    const fog = new T.Color('#c9b3b0').convertSRGBToLinear(), group = new T.Group(); group.userData.p = -1;
    for (const [P, map] of [[A, skinT], [B, tex(land.round, true)]]) {
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P.pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(P.uv, 2)); g.setIndex(P.idx); g.computeVertexNormals();
      const m = new T.MeshStandardMaterial({ map, roughness: 1, metalness: 0 });
      m.onBeforeCompile = sh => { sh.uniforms.uEdge = { value: fog }; sh.vertexShader = 'varying vec3 vDetW;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vDetW = (modelMatrix * vec4(transformed, 1.0)).xyz;');
        sh.fragmentShader = 'uniform vec3 uEdge; varying vec3 vDetW;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
        { float o = length(max(vec2(0.0), max(-vDetW.xz, vDetW.xz - vec2(${W}.0, ${H}.0)))); float l = dot(diffuseColor.rgb, vec3(.3, .59, .11)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l) * vec3(1.02, .97, .98), .16 + .14 * smoothstep(2.0, 30.0, o)) * .90; }`)
          .replace('#include <output_fragment>', `{ vec2 c = (vDetW.xz - vec2(${W / 2}.0, ${H / 2}.0)) / vec2(160.0, 148.0); outgoingLight = mix(outgoingLight, uEdge * .62, smoothstep(.62, 1.0, length(c))); }\n#include <output_fragment>`); };
      if (P === B) { const was = m.onBeforeCompile; m.onBeforeCompile = sh => { was(sh); sh.uniforms.uF = uF; sh.fragmentShader = FINE + sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
        { vec3 gn = normalize((vec4(normalize(vNormal), 0.0) * viewMatrix).xyz); float st = smoothstep(.90, .70, abs(gn.y)); float bed = mix(finR(vDetW.x, vDetW.y * 1.4), finR(vDetW.z, vDetW.y * 1.4), smoothstep(.3, .7, abs(gn.x) / (abs(gn.x) + abs(gn.z) + 1e-4)));
          float big = texture2D(uF, vDetW.xz * .016).r - .5, leaf = finG(diffuseColor.rgb), low = mix(finS(vDetW.xz) + big * .5, finL(vDetW.xz) + big * .4, leaf); diffuseColor.rgb *= max(.25, 1.0 + mix(low, bed, st) * 1.35); diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * vec3(.92, .74, .62), st * .7); }`); }; }
      m.customProgramCacheKey = () => 'jor-round' + (P === B ? 'B' : ''); if (P === A) grain(m); const mesh = new T.Mesh(g, m); mesh.receiveShadow = true; mesh.raycast = () => {}; mesh.userData.p = -1; group.add(mesh);
    }
    // past the last hill the plain runs on into the haze, so no camera finds an edge
    { const X = x0 + tw, Z = y0 + th, F = 900, g = new T.BufferGeometry(), p = [], n = [], q = (a, b, c, d) => { const i = p.length / 3; p.push(a, .07, b, c, .07, b, c, .07, d, a, .07, d); n.push(i, i + 3, i + 1, i + 1, i + 3, i + 2); };
      q(x0 - F, y0 - F, X + F, y0 + .5); q(x0 - F, Z - .5, X + F, Z + F); q(x0 - F, y0, x0 + .5, Z); q(X - .5, y0, X + F, Z); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setIndex(n);
      const m = new T.Mesh(g, new T.MeshBasicMaterial({ color: fog.clone().multiplyScalar(.62) })); m.raycast = () => {}; m.userData.p = -1; m.frustumCulled = false; group.add(m); }
    return group;
  }

  // ---------- once for each board the game builds ----------
  const done = new WeakSet(), SEATS = {'Bostra': [130.5, 9.5, 4.7], 'Gadara': [57.5, 7.5, 3.5], 'Arbela': [82.5, 9.5, 3.0], 'Pella': [39.5, 13.5, 3.4], 'Ajlun': [75.5, 21.5, 3.9], 'Gerasa': [111.5, 27.5, 4.7], 'Umm el-Jimal': [134.5, 30.5, 4.0], 'Succoth': [39.5, 31.5, 3.4], 'Rabbath Ammon': [87.5, 36.5, 4.2], 'Heshbon': [78.5, 44.5, 3.2], 'Nebo': [46.5, 51.5, 3.3], 'Madaba': [95.5, 62.5, 3.8], 'Ataroth': [61.5, 64.5, 3.3], 'Dhiban': [70.5, 79.6, 5.4], 'Arnon Gorge': [90.5, 93.5, 3.3], 'Mephaat': [110.5, 78.5, 3.4], 'Areopolis': [71.5, 101.5, 3.4], 'Karak': [54.5, 114.5, 5.0], 'Lejjun': [99.5, 109.5, 4.0], 'Zoar': [37.5, 123.5, 3.4], 'Tannur': [95.5, 132.5, 3.4], 'Bozrah': [70.5, 137.5, 3.5], 'Feynan': [31.5, 141.5, 3.6], 'Shobak': [67.5, 147.5, 4.0], 'Petra': [45.5, 153.5, 5.2], 'Maan': [97.5, 160.5, 3.2], 'Humayma': [60.5, 167.5, 3.4], 'Rum': [85.5, 179.5, 3.2], 'Ezion-Geber': [18.4, 187.4, 4.2], 'Kharana': [116.5, 48.5, 3.6], 'Azraq': [154.5, 47.5, 4.4], 'Bayir': [138.5, 128.5, 3.2], 'Jafr': [124.5, 152.5, 3.2]};
  function shape() {
    if (!here() || !land.on) return; const v = window.__v3 && window.__v3(); if (!v || !v.tiles.length || done.has(v.tiles)) return; done.add(v.tiles);
    const root = v.tiles[0].mesh.parent, M = MAPS[ID], G = new Uint8Array(W * H), run = atob(M.g), cells = v.tiles.map(() => new Set()); for (let k = 0, n = 0; k < run.length; k += 2) { const c = run.charCodeAt(k), e = n + run.charCodeAt(k + 1); G.fill(c, n, e); if (c && c < 255) for (let j = n; j < e; j++) cells[c - 1].add(j); n = e; }
    land.own = G;
    for (const o of root.children) if (o.isMesh && o.userData.p === -1 && Array.isArray(o.material) || o.material === v.tiles[0].dyn.material) o.visible = false; // the game's flat earth under the lands, and its flat neighbours
    if (!uN.value) uN.value = tex(land.normal, false);
    const map = v.tiles[0].topM.map; if (map && map.image !== land.ground) { map.dispose(); map.image = land.ground; map.anisotropy = 8; map.needsUpdate = true; }
    root.add(around(G, map));
    v.tiles.forEach((t, i) => {
      drape(t, i, cells[i]); grain(t.topM); t.topM.roughness = .96;
      if (t.deco && t.deco.geometry) t.deco.geometry.setDrawRange(0, 0); // the game's block boulders and herds; it turns 'visible' back on by itself
      const p = M.p[i]; t.top = high(p.lx + .5, p.ly + .5); t.key = '';
      for (const o of t.inst || []) seat(o, p); t.iy = undefined;
    });
    for (const t of v.tiles) if (t.inst) t.inst = t.inst.filter(o => !o.gone);
    if (typeof V3 !== 'undefined' && V3.sync) V3.sync();
    window.dispatchEvent(new Event('jor-land'));
  }
  const WHITE = new T.Color(1, 1, 1), ZERO = new T.Matrix4().makeScale(0, 0, 0);
  function seat(o, p) { // what the game scattered: trees stay where trees would, the rest goes
    const tree = o.key.startsWith('tree-'), s = tilt(o.x, o.z), near = Math.hypot(o.x - p.lx - .5, o.z - p.ly - .5), S = SEATS[p.n], by = S ? Math.hypot(o.x - S[0], o.z - S[1]) - S[2] : 9;
    if (!tree || s > .85 || near < 2.6 || by < .3 || high(o.x, o.z) < .15) { o.gone = true; o.mesh.setMatrixAt(o.j, ZERO); o.mesh.instanceMatrix.needsUpdate = true; return; }
    o.y = high(o.x, o.z) - .03;
  }

  // ---------- the models ----------
  const M = MODELS3D, KEY = f => `${ID}-m-${f}`, wide = {}, at = HERE + 'models/';
  const TOWNS = { castle: ['castle1', 1.45], 'castle~2': ['castle2', 1.45], house: ['hut1', .8], 'house~2': ['hut2', .84], town: ['town', 1.75], village: ['village', 1.45], farm: ['farm', 1.45], mine: ['mine', 1.2], stall: ['stall', .66], sign: ['milestone', .5], mill: ['stall', .66], shrine: ['village', 1.2] };
  const TYPE = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, PARTS = { SCALAR: 1, VEC2: 2, VEC3: 3 };
    const readModel = async buf => {
      const v = new DataView(buf), jl = v.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), bin = 28 + jl, node = j.nodes.find(n => n.mesh !== undefined), pr = j.meshes[node.mesh].primitives[0], sc = node.scale || [1, 1, 1], mv = node.translation || [0, 0, 0];
      const read = i => { const a = j.accessors[i], b = j.bufferViews[a.bufferView], A = TYPE[a.componentType], n = PARTS[a.type], z = A.BYTES_PER_ELEMENT, w = (b.byteStride || n * z) / z, src = new A(buf.slice(bin + (b.byteOffset || 0) + (a.byteOffset || 0), bin + (b.byteOffset || 0) + (a.byteOffset || 0) + ((a.count - 1) * w + n) * z)), d = a.normalized ? { 1: A === Int8Array ? 127 : 255, 2: A === Int16Array ? 32767 : 65535 }[z] : 1, out = new Float32Array(a.count * n); for (let q = 0; q < a.count; q++) for (let c = 0; c < n; c++) out[q * n + c] = src[q * w + c] / d; return out; };
      const p = read(pr.attributes.POSITION), g = new THREE.BufferGeometry(), ix = j.accessors[pr.indices], ib = j.bufferViews[ix.bufferView], I = TYPE[ix.componentType], from = bin + (ib.byteOffset || 0) + (ix.byteOffset || 0); for (let i = 0; i < p.length; i++) p[i] = p[i] * sc[i % 3] + mv[i % 3];
      g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(read(pr.attributes.NORMAL), 3)); g.setAttribute('uv', new THREE.BufferAttribute(read(pr.attributes.TEXCOORD_0), 2)); g.setIndex(new THREE.BufferAttribute(new I(buf.slice(from, from + ix.count * I.BYTES_PER_ELEMENT)), 1)); g.computeBoundingBox(); g.computeBoundingSphere();
      const im = j.images[0], iv = j.bufferViews[im.bufferView], url = URL.createObjectURL(new Blob([buf.slice(bin + (iv.byteOffset || 0), bin + (iv.byteOffset || 0) + iv.byteLength)], { type: im.mimeType })), img = new Image(), t = new THREE.Texture(); img.src = url; await img.decode(); URL.revokeObjectURL(url);
      t.image = img; t.flipY = false; t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; t.needsUpdate = true; return { g, t };
    };
    // the small trees carved beside the landmarks are smooth lumps. Each lump that is the colour of leaf or blossom grows real leaves here
    const sprout = ({ g, t }, f) => {
      const P = g.attributes.position.array, N = g.attributes.normal.array, U = g.attributes.uv.array, I = g.index.array, n = P.length / 3, up = new Int32Array(n).map((_, i) => i), find = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }, at = new Map(), wd = Math.max(g.boundingBox.max.x - g.boundingBox.min.x, g.boundingBox.max.z - g.boundingBox.min.z);
      for (let i = 0; i < n; i++) { const k = Math.round(P[i * 3] / wd * 4000) + ',' + Math.round(P[i * 3 + 1] / wd * 4000) + ',' + Math.round(P[i * 3 + 2] / wd * 4000); if (at.has(k)) up[find(i)] = find(at.get(k)); else at.set(k, i); }
      for (let k = 0; k < I.length; k += 3) { up[find(I[k])] = find(I[k + 1]); up[find(I[k + 1])] = find(I[k + 2]); }
      const S = 256, c = document.createElement('canvas'); c.width = c.height = S; const x2 = c.getContext('2d', { willReadFrequently: true }); x2.drawImage(t.image, 0, 0, S, S); const D = x2.getImageData(0, 0, S, S).data, parts = new Map(); for (let k = 0; k < I.length; k += 3) { const r = find(I[k]); if (!parts.has(r)) parts.set(r, []); parts.get(r).push(k); }
      const p = [], nn = [], u = [], tuft = new Float32Array(n); let sd = 7 + f.length * 131; const R = () => (sd = (sd * 16807) % 2147483647) / 2147483647; let lumps = 0;
      for (const K of parts.values()) { if (K.length < 12 || K.length > 130) continue; const lo = [9e9, 9e9, 9e9], hi = [-9e9, -9e9, -9e9]; let r = 0, gr = 0, b = 0;
        for (const k of K) { let a = 0, e = 0; for (let j = 0; j < 3; j++) { const i = I[k + j]; a += U[i * 2] / 3; e += U[i * 2 + 1] / 3; for (let m = 0; m < 3; m++) { lo[m] = Math.min(lo[m], P[i * 3 + m]); hi[m] = Math.max(hi[m], P[i * 3 + m]); } } const q = (Math.min(S - 1, Math.max(0, e * S | 0)) * S + Math.min(S - 1, Math.max(0, a * S | 0))) * 4; r += D[q]; gr += D[q + 1]; b += D[q + 2]; }
        r /= K.length; gr /= K.length; b /= K.length; const dx = hi[0] - lo[0], dy = hi[1] - lo[1], dz = hi[2] - lo[2], w = Math.max(dx, dz), green = gr > r * .97 && gr > b * 1.08, pink = r > gr * 1.06 && b > gr * .88 && r > 110 && f === 'shobak'; if (Math.min(dx, dz) < w * .6 || dy < w * .35 || dy > w * 1.35 || w > wd * .15 || w < wd * .012 || !(green || pink) || (f === 'madaba' && lo[1] < wd * .03)) continue; // Madaba's low green heap is mosaic stone
        lumps++; for (const k of K) for (let j = 0; j < 3; j++) tuft[I[k + j]] = 1; const C = [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2], area = K.map(k => { const [a, e, o] = [I[k] * 3, I[k + 1] * 3, I[k + 2] * 3], A = [P[e] - P[a], P[e + 1] - P[a + 1], P[e + 2] - P[a + 2]], B = [P[o] - P[a], P[o + 1] - P[a + 1], P[o + 2] - P[a + 2]]; return Math.hypot(A[1] * B[2] - A[2] * B[1], A[2] * B[0] - A[0] * B[2], A[0] * B[1] - A[1] * B[0]); }), sum = area.reduce((a, e) => a + e, 0), many = TOWNSET.has(f) ? 9 : 22;
        for (let l = 0; l < many; l++) { let h = (l + R()) / many * sum, j = 0; while (j < K.length - 1 && h > area[j]) h -= area[j++]; const V = [0, 1, 2].map(m => I[K[j] + m]); let a = R(), e = R(); if (a + e > 1) { a = 1 - a; e = 1 - e; } const mix = (A, z, m) => A[V[0] * z + m] * (1 - a - e) + A[V[1] * z + m] * a + A[V[2] * z + m] * e, q = [0, 1, 2].map(m => mix(P, 3, m)); let d = q.map((v, m) => v - C[m]); d[1] += dy * .12; const L = Math.hypot(...d) || 1; d = d.map(v => v / L);
          let s1 = Math.abs(d[1]) > .9 ? [1, 0, 0] : [d[2], 0, -d[0]]; const l1 = Math.hypot(...s1); s1 = s1.map(v => v / l1); const s2 = [d[1] * s1[2] - d[2] * s1[1], d[2] * s1[0] - d[0] * s1[2], d[0] * s1[1] - d[1] * s1[0]], z0 = w * (.23 + R() * .14), t0 = R() * 6.283, pt = (ang, k, o) => q.map((v, m) => v + (s1[m] * Math.cos(ang) + s2[m] * Math.sin(ang)) * z0 * k + d[m] * o * z0), uu = mix(U, 2, 0), vv = mix(U, 2, 1);
          for (const [ang, k, o] of [[t0, 1.15, .42], [t0 + 2.2, .8, .02], [t0 - 2.2, .8, .02]]) { p.push(...pt(ang, k, o)); nn.push(...d); u.push(uu, vv); } } }
      if (!p.length) { g.setAttribute('tuft', new THREE.BufferAttribute(tuft, 1)); return; }
      const m = p.length / 3, cat = (A, B) => { const o = new Float32Array(A.length + B.length); o.set(A); o.set(B, A.length); return o; }, ix = new Uint32Array(I.length + m); ix.set(I); for (let k = 0; k < m; k++) ix[I.length + k] = n + k;
      g.setAttribute('position', new THREE.BufferAttribute(cat(P, p), 3)); g.setAttribute('normal', new THREE.BufferAttribute(cat(N, nn), 3)); g.setAttribute('uv', new THREE.BufferAttribute(cat(U, u), 2)); g.setAttribute('tuft', new THREE.BufferAttribute(cat(tuft, new Float32Array(m).fill(2)), 1)); g.setIndex(new THREE.BufferAttribute(ix, 1)); M.lumps = { ...M.lumps, [f]: lumps };
    };
    const TOWNSET = new Set(Object.values(TOWNS).map(t => t[0]));
    const load = f => fetch(`${at}${f}.glbz`).then(r => { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); }).then(readModel).then(m => { try { sprout(m, f); } catch (e) { console.warn('leaves', f, e); } const k = KEY(f), b = m.g.boundingBox; M.geo[k] = m.g; M.pic[k] = m.t; wide[k] = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); }).catch(() => M.failed.push(KEY(f)));

  const own = { need: M.need, versions: M.versions, get: M.get }, pieces = {}; let asked = null;
  for (const k in TOWNS) { const p = k.split('~')[0]; (pieces[p] || (pieces[p] = [])).push(KEY(TOWNS[k][0])); wide[KEY(TOWNS[k][0]) + '*'] = TOWNS[k][1]; }
  M.versions = (id, piece) => id === ID ? (pieces[piece] || []).filter(k => M.geo[k]) : own.versions(id, piece);
  M.get = (key, s) => key.startsWith(ID + '-m-') ? M.done[ID] && M.geo[key] ? { g: M.geo[key], k: wide[key + '*'] * s / wide[key] } : null : own.get(key, s);
  // what stands where: [model, x, z, width, turn, land, lift] in cells, on the ground shape() made
  const PLACE = [
    ['bostra', 130.5, 9.5, 10.0, 0, 'Bostra'], ['gadara', 57.5, 7.5, 7.4, 0, 'Gadara'], ['arbela', 82.5, 9.5, 6.4, 0, 'Arbela'], ['pella', 39.5, 13.5, 7.2, 0, 'Pella'],
    ['ajlun', 75.5, 21.5, 8.3, 0, 'Ajlun'], ['gerasa', 111.5, 27.5, 10.0, 0, 'Gerasa'], ['ummeljimal', 134.5, 30.5, 8.5, 0, 'Umm el-Jimal'], ['succoth', 39.5, 31.5, 7.2, 0, 'Succoth'],
    ['ammon', 87.5, 36.5, 8.9, 0, 'Rabbath Ammon'], ['heshbon', 78.5, 44.5, 6.8, 0, 'Heshbon'], ['nebo', 46.5, 51.5, 7.0, 0, 'Nebo'], ['madaba', 95.5, 62.5, 8.1, 0, 'Madaba'],
    ['ataroth', 61.5, 64.5, 7.0, 0, 'Ataroth'], ['dhiban', 70.5, 79.6, 11.4, 0, 'Dhiban'], ['arnon', 90.5, 93.5, 7.4, -.95, 'Arnon Gorge'], ['mephaat', 110.5, 78.5, 7.2, 0, 'Mephaat'],
    ['areopolis', 71.5, 101.5, 7.2, 0, 'Areopolis'], ['karak', 54.5, 114.5, 10.6, 0, 'Karak'], ['lejjun', 99.5, 109.5, 8.5, 0, 'Lejjun'], ['zoar', 37.5, 123.5, 7.2, 0, 'Zoar'],
    ['tannur', 95.5, 132.5, 7.2, 0, 'Tannur'], ['bozrah', 70.5, 137.5, 7.4, 0, 'Bozrah'], ['feynan', 31.5, 141.5, 7.6, 0, 'Feynan'], ['shobak', 67.5, 147.5, 8.5, 0, 'Shobak'],
    ['petra', 45.5, 153.5, 11.0, 0, 'Petra'], ['maan', 97.5, 160.5, 6.8, 0, 'Maan'], ['humayma', 60.5, 167.5, 7.2, 0, 'Humayma'], ['rum', 85.5, 179.5, 6.8, 0, 'Rum'],
    ['eziongeber', 18.4, 187.4, 8.6, 0, 'Ezion-Geber', .14], ['kharana', 116.5, 48.5, 7.6, 0, 'Kharana'], ['azraq', 154.5, 47.5, 9.3, 0, 'Azraq'], ['bayir', 138.5, 128.5, 6.8, 0, 'Bayir'],
    ['jafr', 124.5, 152.5, 6.8, 0, 'Jafr'],
  ];
  M.need = id => { if (id !== ID) return own.need(id); return asked || (asked = Promise.all([readLand(), ...[...new Set([...PLACE.map(p => p[0]), ...SMALL, ...Object.values(TOWNS).map(t => t[0])])].map(f => load(f).catch(e => console.warn('Moab: no model', f, e.message)))]).catch(e => console.warn('Moab: the land could not be read', e)).then(() => { M.done[ID] = true; if (M.onReady) M.onReady(ID); })); };
  const SMALL = ['house3', 'farm', 'village', 'tent1', 'palmtree', 'acaciatree', 'scrubs', 'milestone', 'caravan'];
  // the painted picture of each model, with the rim of its own floor melting into the ground it stands on
  const stuff = {}, uG = { value: null }, skin = k => { if (stuff[k]) return stuff[k]; const b = M.geo[k].boundingBox, m = stuff[k] = new T.MeshStandardMaterial({ map: M.pic[k], roughness: .88, metalness: 0, color: new T.Color(1.06, 1.05, 1.04), envMapIntensity: 1.1 });
    const size = new T.Vector4((b.max.x + b.min.x) / 2, (b.max.z + b.min.z) / 2, 2 / (b.max.x - b.min.x), 2 / (b.max.z - b.min.z));
    const sea = k === KEY('eziongeber');
    m.onBeforeCompile = sh => { sh.uniforms.uG = uG; sh.uniforms.uF = uF; sh.uniforms.uJorN = uN; sh.uniforms.uSz = { value: size };
      sh.vertexShader = 'uniform vec4 uSz; attribute float tuft; varying float vTuft; varying vec3 vRim, vWp;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vTuft = tuft; vRim = vec3((position.xz - uSz.xy) * uSz.zw, position.y); { vec4 q = vec4(transformed, 1.0);\n#ifdef USE_INSTANCING\n q = instanceMatrix * q;\n#endif\n vWp = (modelMatrix * q).xyz; } if (normal.y < .5) vRim.z += .2;`);
      sh.fragmentShader = FINE + 'uniform sampler2D uG, uJorN; varying float vTuft; varying vec3 vRim, vWp; float rimW;\n' + sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
        { vec2 gr = vWp.xz / vec2(${W}.0, ${H}.0); float r = length(vRim.xy), flat_ = 1.0 - smoothstep(.022, .045, vRim.z), rag = finS(vWp.xz * 1.7) * .5 + (texture2D(uF, vWp.xz * .05).r - .5) * .5;
          ${sea ? 'rimW = 0.0; diffuseColor.a *= 1.0 - smoothstep(.72, 1.02, r) * step(vRim.z, .05);' : 'if (flat_ > .5 && r + rag * .3 > .99) discard; rimW = max(smoothstep(.46, .80, r + rag * .6), smoothstep(.84, .90, r + rag)) * flat_; // the torn edge wears the paint of the ground, so no shadow shows through holes'}
          vec3 gn = normalize((vec4(normalize(vNormal), 0.0) * viewMatrix).xyz); vec2 a = gn.xz * gn.xz; float e = smoothstep(.25, .75, a.x / (a.x + a.y + 1e-4)), up = smoothstep(.55, .8, abs(gn.y)), leaf = finG(diffuseColor.rgb);
          float top = finS(vWp.xz * 1.5), side = mix(finS(vWp.xy * 1.5), finS(vWp.zy * 1.5), e), run = mix(texture2D(uF, vec2(vWp.x * .5, vWp.y * .06)).r, texture2D(uF, vec2(vWp.z * .5, vWp.y * .06)).r, e) - .5;
          float lf = mix(mix(finL(vWp.xy * 1.3), finL(vWp.zy * 1.3), e), finL(vWp.xz * 1.3), up), st = mix(side * .8 + run * .35, top * .85, up);
          if (vTuft > .5) { vec3 tn = abs(gn); tn = tn * tn / dot(tn, tn); float l = dot(vec3(texture2D(uF, vWp.zy * .9).b, texture2D(uF, vWp.xz * .9).b, texture2D(uF, vWp.xy * .9).b), tn); if (vTuft > 1.5 && l < .38) discard; diffuseColor.rgb *= (vTuft > 1.5 ? .55 + .95 * l : .32 + .80 * l); }
          else diffuseColor.rgb *= max(.3, 1.0 + mix(st, lf * 1.7, leaf));
          diffuseColor.rgb *= mix(1.0, .70, smoothstep(.38, .85, dot(diffuseColor.rgb, vec3(.3, .59, .11)))); // pale stone keeps its joints in full sun
          if (rimW > 0.0) { vec3 g = texture2D(uG, gr).rgb; g *= max(.25, 1.0 + mix(finS(vWp.xz), finL(vWp.xz), finG(g)) * 1.25); diffuseColor.rgb = mix(diffuseColor.rgb, g * .93, rimW); } }`).replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if (rimW > 0.0) normal = normalize(mix(normal, (viewMatrix * vec4(normalize(texture2D(uJorN, vWp.xz / vec2(${W}.0, ${H}.0)).xyz * 2.0 - 1.0), 0.0)).xyz, rimW));`); };
    m.customProgramCacheKey = () => 'jor-skin' + (k === KEY('eziongeber')); if (k === KEY('eziongeber')) m.transparent = true; return m; };
  const owner = (x, z) => land.own ? land.own[Math.floor(z) * W + Math.floor(x)] : 0;
  const dressed = new WeakSet();
  function settle() { // after the ground is laid
    const v = window.__v3(); if (!here() || !v.tiles.length || !v.tiles[0].mesh.geometry.userData.jor) return; if (dressed.has(v.tiles)) return; dressed.add(v.tiles); const names = MAPD.p.map(p => p.n), root = v.tiles[0].mesh.parent; uG.value = v.tiles[0].topM.map;
    for (const [f, x, z, k, turn, name, dy] of PLACE) { const key = KEY(f), t = v.tiles[names.indexOf(name)]; if (!M.geo[key] || !t) continue; const m = new T.Mesh(M.geo[key], skin(key)); m.position.set(x, high(x, z) + .02 + (dy || 0), z); m.rotation.y = turn || 0; m.scale.setScalar(k / wide[key]); m.castShadow = m.receiveShadow = true; m.raycast = () => {}; m.userData.sight = f; t.mesh.add(m); }
    const like = {}; for (const t of v.tiles) for (const o of t.inst) if (o.key.startsWith('tree-') && !like[o.key]) like[o.key] = o;
    for (const f in land.things.things) { const L = land.things.things[f], g = f.startsWith('tree-') ? like[f] : null, key = g ? f : KEY(f); if (!L.length || !(g || M.geo[key])) continue; if (g) { g.mesh.geometry.computeBoundingBox(); const b = g.mesh.geometry.boundingBox; wide[key] = b.max.x - b.min.x; }
      const m = new T.InstancedMesh(g ? g.mesh.geometry : M.geo[key], g ? g.mesh.material : skin(key), L.length); if (g && g.mesh.instanceColor) for (let j = 0; j < L.length; j++) { g.mesh.getColorAt((j * 7) % g.mesh.count, WHITE); m.setColorAt(j, WHITE); } if (g) m.customDepthMaterial = g.mesh.customDepthMaterial; m.castShadow = m.receiveShadow = true; m.raycast = () => {}; m.frustumCulled = false; m.userData.p = -1; root.add(m);
      L.forEach(([x, z, k, ry], j) => { const t = v.tiles[owner(x, z) - 1]; if (t) t.inst.push({ key, x, z, y: high(x, z) - .02, k: k / wide[key], ry, mesh: m, j }); }); }
    beyond(root, like);
    for (const key in like) if (!/palm/.test(key)) { leaves(like[key].mesh.material); break; }
    caravans(v, root);
    { let top = root; while (top.parent) top = top.parent; top.traverse(o => { if (o.isDirectionalLight && o.castShadow) { const c = o.shadow.camera, px = (c.right - c.left) / o.shadow.mapSize.x; o.shadow.normalBias = Math.max(o.shadow.normalBias, px * 1.6); if (px > .1) o.shadow.bias = Math.min(o.shadow.bias, -.0012); window.JORDAN.shade = [px, o.shadow.mapSize.x, o.shadow.normalBias, o.shadow.bias]; } }); } // a hilly land shades itself in stripes where the shadow picture is coarse, as on a phone
    for (const t of v.tiles) t.iy = undefined; if (typeof V3 !== 'undefined' && V3.sync) V3.sync();
  }
  // the country round the board is lived in too: groves and villages over the river, woods to the north, tents and thorn trees in the steppe
  function beyond(root, like) {
    let s = 90210; const R = () => (s = (s * 16807) % 2147483647) / 2147483647, out = {}, put = (f, x, z, k) => { const y = high(x, z); if (y < .16 || owner2(x, z) || Math.abs(high(x + .6, z) - y) + Math.abs(high(x, z + .6) - y) > (/tree|scrub/.test(f) ? 1.0 : .35)) return false; (out[f] = out[f] || []).push([x, y - .03, z, k, R() * 6.283]); return true; };
    const owner2 = (x, z) => { if (x < 1 || z < 1 || x > W - 2 || z > H - 2) return false; for (const [a, b] of [[0, 0], [1.6, 0], [-1.6, 0], [0, 1.6], [0, -1.6]]) { const o = owner(Math.min(W - 1, Math.max(0, x + a)), Math.min(H - 1, Math.max(0, z + b))); if (o && o < 255) return true; } return false; };
    const grove = (f, x, z, n, r, k) => { for (let i = 0; i < n; i++) { const a = R() * 6.283, d = Math.sqrt(R()) * r; put(f, x + Math.cos(a) * d, z + Math.sin(a) * d, k * (.75 + R() * .5)); } };
    const spot = (x0, x1, z0, z1, n, f) => { for (let i = 0, t = 0; i < n && t < n * 30; t++) { const x = x0 + R() * (x1 - x0), z = z0 + R() * (z1 - z0); if (high(x, z) > .16 && !owner2(x, z)) { f(x, z); i++; } } };
    spot(-34, 30, 0, 125, 9, (x, z) => { if (put('village', x, z, 3.0 + R())) { grove('tree-olive', x + 4, z + 2, 12, 4, 1.0); grove('tree-broad', x - 3, z - 3, 4, 3, 1.1); } });
    spot(-40, 34, -10, 130, 12, (x, z) => grove('tree-olive', x, z, 9, 4.5, 1.0)); spot(6, 34, 20, 60, 5, (x, z) => grove('palmtree', x, z, 8, 3, 1.5)); spot(4, 36, 120, 180, 4, (x, z) => grove('palmtree', x, z, 5, 3, 1.4));
    spot(10, 150, -40, 6, 8, (x, z) => grove('tree-broad', x, z, 14, 6, 1.25)); spot(10, 150, -36, 6, 6, (x, z) => { if (put(R() < .5 ? 'farm' : 'village', x, z, 3.2)) grove('tree-olive', x - 4, z + 2, 9, 4, 1.0); });
    spot(150, 222, -20, 190, 14, (x, z) => grove('acaciatree', x, z, 3, 5, 1.5)); spot(150, 220, 20, 190, 6, (x, z) => { for (let i = 0; i < 3; i++) put('tent1', x + R() * 5, z + R() * 5, 1.9); });
    spot(40, 190, 186, 226, 9, (x, z) => grove('acaciatree', x, z, 3, 5, 1.5)); spot(40, 190, 186, 226, 4, (x, z) => { for (let i = 0; i < 3; i++) put('tent1', x + R() * 5, z + R() * 5, 1.9); });
    spot(-40, 226, -40, 226, 150, (x, z) => grove('scrubs', x, z, 2, 2, .9));
    const o3 = new T.Object3D();
    for (const f in out) { const g = like[f], key = g ? f : KEY(f); if (!g && !M.geo[key]) continue; if (!wide[key]) { const e = g.mesh.geometry; e.computeBoundingBox(); wide[key] = e.boundingBox.max.x - e.boundingBox.min.x; }
      const L = out[f], m = new T.InstancedMesh(g ? g.mesh.geometry : M.geo[key], g ? g.mesh.material : skin(key), L.length); if (g) { m.customDepthMaterial = g.mesh.customDepthMaterial; if (g.mesh.instanceColor) L.forEach((_, j) => { g.mesh.getColorAt((j * 7) % g.mesh.count, WHITE); m.setColorAt(j, WHITE); }); }
      L.forEach(([x, y, z, k, ry], j) => { o3.position.set(x, y, z); o3.rotation.y = ry; o3.scale.setScalar(k / wide[key]); o3.updateMatrix(); m.setMatrixAt(j, o3.matrix); }); m.castShadow = m.receiveShadow = true; m.raycast = () => {}; m.frustumCulled = false; m.userData.p = -1; root.add(m); }
  }
  // the game's crowns are dark hearts with broad leaves standing off them: this cuts each broad leaf into many small ones
  function leaves(m) {
    if (m.userData.jorLeaf) return; m.userData.jorLeaf = true; const was = m.onBeforeCompile, key = m.customProgramCacheKey;
    m.onBeforeCompile = function (sh, r) { was.call(this, sh, r); sh.uniforms.uF = uF;
      sh.vertexShader = 'varying vec3 vLf, vLn;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vLf = position; vLn = normal;\n#ifdef USE_INSTANCING\n { mat3 q = mat3(instanceMatrix); vLf = q * position + instanceMatrix[3].xyz; vLn = normalize(q * normal); }\n#endif\n`);
      sh.fragmentShader = 'uniform sampler2D uF; varying vec3 vLf, vLn;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
        { vec3 n = abs(vLn); n = n * n / dot(n, n); float l = dot(vec3(texture2D(uF, vLf.zy * .55).b, texture2D(uF, vLf.xz * .55).b, texture2D(uF, vLf.xy * .55).b), n); float green = smoothstep(-.02, .03, diffuseColor.g - diffuseColor.r * .92);
          if (green > .5 && l < .40) discard; diffuseColor.rgb *= mix(1.0, .34 + 1.32 * l, green); diffuseColor.rgb = mix(diffuseColor.rgb, dot(diffuseColor.rgb, vec3(.3, .59, .11)) * vec3(1.22, 1.06, .56), green * .42); }`); }; // the grey-green of oak and olive, not of a lawn
    m.customProgramCacheKey = function () { return 'jor-leaf' + key.call(this); }; m.needsUpdate = true;
  }
  // ---------- the King's Highway: strings of camels going both ways, bending with the road and climbing with the hills ----------
  function caravans(v, root) {
    const key = KEY('caravan'), R = land.things.road; if (!M.geo[key] || !R || R.length < 9) return;
    const N = 12, LONG = 3.1, k = LONG / wide[key], still = typeof reduce !== 'undefined' && reduce, at = [0]; for (let i = 1; i < R.length; i++) at.push(at[i - 1] + Math.hypot(R[i][0] - R[i - 1][0], R[i][1] - R[i - 1][1]));
    const len = at[at.length - 1], spot = s => { s = Math.max(0, Math.min(len - .01, s)); let a = 0, b = at.length - 1; while (b - a > 1) { const c = (a + b) >> 1; if (at[c] <= s) a = c; else b = c; } const f = (s - at[a]) / (at[b] - at[a] || 1); return [R[a][0] + (R[b][0] - R[a][0]) * f, R[a][1] + (R[b][1] - R[a][1]) * f]; };
    const S = [...Object.values(SEATS), ...MAPD.p.map(p => [p.lx + .5, p.ly + .5, 2.5])], room = (x, z) => Math.min(1, Math.max(0, Math.min(...S.map(([a, b, r]) => Math.hypot(x - a, z - b) - r * .86)) / .9)), lift = (x, z) => { const t = v.tiles[owner(x, z) - 1]; return t ? t.mesh.position.y : 0; };
    const bend = new T.InstancedBufferAttribute(new Float32Array(N * 3), 3), bow = m => { const was = m.onBeforeCompile, name = m.customProgramCacheKey(); m.onBeforeCompile = (sh, r) => { was && was.call(m, sh, r); sh.vertexShader = 'attribute vec3 bend;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed.z += bend.x * transformed.x * transformed.x; transformed.y += (bend.y + bend.z * transformed.x) * transformed.x;'); }; m.customProgramCacheKey = () => 'jor-bow' + String(name).slice(0, 9); return m; };
    const g = M.geo[key].clone(), skinB = new T.MeshStandardMaterial({ map: M.pic[key], roughness: .88, metalness: 0 }); g.setAttribute('bend', bend); const m = new T.InstancedMesh(g, bow(skinB), N);
    const c = document.createElement('canvas'); c.width = 64; c.height = 16; const x2 = c.getContext('2d'); x2.filter = 'blur(2px)'; x2.fillStyle = '#000'; for (let i = 0; i < 5; i++) { x2.beginPath(); x2.ellipse(8 + i * 11, 8, 5, 3, 0, 0, 7); x2.fill(); }
    const pg = new T.PlaneGeometry(1, .2, 12, 1).rotateX(-Math.PI / 2); pg.setAttribute('bend', bend); const sh = new T.InstancedMesh(pg, bow(new T.MeshBasicMaterial({ map: new T.CanvasTexture(c), color: '#2a1626', transparent: true, opacity: .5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 })), N);
    const w = wide[key]; for (const o of [m, sh]) { o.frustumCulled = false; o.raycast = () => {}; o.userData.p = -1; root.add(o); } m.receiveShadow = true; sh.renderOrder = 1; const M4 = new T.Matrix4(), Q = new T.Quaternion(), UP = new T.Vector3(0, 1, 0), P0 = new T.Vector3(), SC = new T.Vector3();
    const go = time => { for (let i = 0; i < N; i++) { const way = i % 2 ? -1 : 1, s0 = (i * len / N + 4 + time * .20 * way) % len, s = s0 < 0 ? s0 + len : s0, D = LONG * .42, [ax, az] = spot(s - D * way), [x, z] = spot(s), [bx, bz] = spot(s + D * way), a = Math.atan2(az - bz, bx - ax), ca = Math.cos(a), sa = Math.sin(a), px = x + sa * .17, pz = z + ca * .17; // each keeps to its own side
        const mx = (ax + bx) / 2, mz = (az + bz) / 2, side = (mx - x) * sa + (mz - z) * ca, half = Math.hypot(bx - ax, bz - az) / 2 || 1, y0 = high(x, z), ya = high(ax, az), yb = high(bx, bz), edge = Math.min(1, Math.min(s, len - s) / 2), size = Math.max(.001, Math.min(room(x, z), room(ax, az), room(bx, bz)) * edge), K = k * size;
        bend.setXYZ(i, side / half / half * K, (yb - ya) / 2 / half, ((ya + yb) / 2 - y0) / half / half * K); Q.setFromAxisAngle(UP, a); P0.set(px, y0 + .015 + lift(x, z) + Math.abs(Math.sin(time * 3 + i)) * .008, pz); m.setMatrixAt(i, M4.compose(P0, Q, SC.setScalar(K))); P0.x += .07; P0.z += .03; P0.y += .01; sh.setMatrixAt(i, M4.compose(P0, Q, SC.setScalar(K))); } m.instanceMatrix.needsUpdate = sh.instanceMatrix.needsUpdate = bend.needsUpdate = true; };
    sh.geometry.scale(w, 1, w); go(0); window.JORDAN.camels = () => { const o = [], V = new T.Vector3(); for (let i = 0; i < N; i++) { m.getMatrixAt(i, M4); M4.decompose(V, Q, SC); if (SC.x > k * .99) o.push([V.x, V.z]); } return o; }; if (!still) { let last = 0; m.onBeforeRender = () => { const t = performance.now(); if (t - last > 15 && !window.JORDAN.hold) { last = t; go(t / 1000); } }; }
  }
  function bare(gb) { // the game puts a block ziggurat by each capital: none stood in this land
    const B = gb && Object.getPrototypeOf(gb); if (!B || B.jor || !B.add) return; B.jor = true; const add = B.add, no = ['#c9ad7d', '#bb9e6e', '#a8875a'];
    B.add = function (g, x, y, z, sx, sy, sz, col, ...r) { if (here() && no.includes(col)) return; return add.call(this, g, x, y, z, sx, sy, sz, col, ...r); };
  }
  const base = { at: SIGHTS.at, meta: SIGHTS.meta, build: SIGHTS.build };
  SIGHTS.at = (map, name, biome) => map === ID ? ['jor:land'] : base.at(map, name, biome);
  SIGHTS.meta = key => key === 'jor:land' ? { r: .5, h: .2 } : base.meta(key);
  SIGHTS.build = (key, api, ...a) => { if (api.map !== ID) return base.build(key, api, ...a); bare(api.gb); if (M.done[ID]) { queueMicrotask(shape); queueMicrotask(settle); } };
  window.JORDAN = { high, tilt, land, shape }; // for build/look.mjs and the tests
})();
