// The sights of the headwaters, modelled here in code: smooth arches, real crags, snow that lies on the flat of the rock.
// A plain script, after look.js. Everything is built from three.js shapes, so there is no file to load and no licence to keep.
// Sizes are in scenery units: a sight is about 2 across, and y is up from the ground.
(() => {
  const ID = 'tig';
  if (typeof SIGHTS === 'undefined' || typeof THREE === 'undefined') return;
  const T = THREE, made = {}, once = (key, f) => made[key] || (made[key] = f());
  const flat = g => { const o = g.index ? g.toNonIndexed() : g; o.computeVertexNormals(); return o; };
  const smooth = g => { g.computeVertexNormals(); return g.index ? g.toNonIndexed() : g; };
  const noise = (x, y, z) => { const v = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return v - Math.floor(v); };
  const soft = (x, y, z) => { // value noise, so that neighbouring points agree
    const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), e = t => t * t * (3 - 2 * t), a = e(x - i), b = e(y - j), c = e(z - k), m = (p, q, t) => p + (q - p) * t;
    const n = (u, v, w) => noise(i + u, j + v, k + w);
    return m(m(m(n(0, 0, 0), n(1, 0, 0), a), m(n(0, 1, 0), n(1, 1, 0), a), b), m(m(n(0, 0, 1), n(1, 0, 1), a), m(n(0, 1, 1), n(1, 1, 1), a), b), c);
  };
  const BASALT = '#4a4b4f', BASALT2 = '#5b5c60', PALE = '#d8d2c2', TUFF = '#b9826a', TUFF2 = '#a5705a', LIME = '#cfc4aa', LIME2 = '#b9ac90', ROCK = '#7f7c76', ROCK2 = '#96918a', SNOW = '#f1f5f7', WATER = '#4f9db0', FOAM = '#dcecef', DARK = '#23262a', GRASS = '#7f8f5c', LEAD = '#75808a', WOOD = '#6b513a';

  // ---------- shapes ----------
  // an arch with a point, traced from the left foot to the right
  const arch = (p, x, y, w, h, point = 0.18) => { const s = h * (1 - point) * 0.45; p.moveTo(x - w / 2, y); p.lineTo(x - w / 2, y + s); p.quadraticCurveTo(x - w / 2, y + h * 0.86, x, y + h); p.quadraticCurveTo(x + w / 2, y + h * 0.86, x + w / 2, y + s); p.lineTo(x + w / 2, y); p.closePath(); return p; };
  const slab = (shape, depth) => flat(new T.ExtrudeGeometry(shape, { depth, bevelEnabled: false, curveSegments: 10 }).translate(0, 0, -depth / 2));
  // a wall with arched openings: holes are [x, y, width, height]
  const pierced = (key, w, h, d, holes) => once(key, () => { const s = new T.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2, h); s.lineTo(-w / 2, h); s.closePath(); for (const [x, y, ...q] of holes) s.holes.push(arch(new T.Path(), x, Math.max(y, 0.004), ...q)); return slab(s, d); }); // an opening must stay inside the wall
  // a bridge: a road that climbs to the crown of its arch
  const bridge = (key, L, foot, crown, depth, holes) => once(key, () => { const s = new T.Shape(); s.moveTo(-L / 2, -0.06); s.lineTo(-L / 2, foot); s.lineTo(-L * 0.06, crown - (crown - foot) * 0.07); s.quadraticCurveTo(0, crown + 0.012, L * 0.06, crown - (crown - foot) * 0.07); s.lineTo(L / 2, foot); s.lineTo(L / 2, -0.06); s.closePath(); for (const q of holes) s.holes.push(arch(new T.Path(), ...q)); return slab(s, depth); });
  const turned = (key, pts, n = 20) => once(key, () => smooth(new T.LatheGeometry(pts.map(([x, y]) => new T.Vector2(x, y)), n)));
  // a crag: a ball pushed about by noise, cut flat underneath
  const crag = v => once('crag' + v, () => { const g = new T.IcosahedronGeometry(1, 4), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 0.74 + soft(x * 2.1 + v * 9, y * 1.3, z * 2.1) * 0.42 + soft(x * 5 + v, y * 5, z * 5) * 0.16; p.setXYZ(i, x * k, Math.max(-0.08, y * k), z * k); } return flat(g); });
  // a cliff: steep sides in beds of rock, split by gullies, with a nearly level top at y = 1, so that things can stand on it
  const cliffR = (v, a, t) => { const n = soft(Math.cos(a) * 1.7 + v * 7, t * 0.7, Math.sin(a) * 1.7 + 3), gully = Math.pow(Math.abs(Math.sin(a * 3.5 + v * 2 + soft(Math.cos(a) * 1.4, t * 2, Math.sin(a) * 1.4 + v) * 1.6)), 0.4), bed = Math.floor(t * 3.4 + soft(Math.cos(a) * 1.5 + v, 6, Math.sin(a) * 1.5) * 2) / 3.4; return (0.66 + n * 0.5) * (0.8 + gully * 0.2) * (1 - bed * 0.2 - t * 0.12 - Math.max(0, t - 0.8) * 0.5); };
  const cliff = v => once('cliff' + v, () => {
    const N = 40, M = 12, out = [], P = (i, j) => { const a = i % N / N * 6.2832, t = j / M, r = cliffR(v, a, t); return [Math.cos(a) * r, t * (0.94 + soft(Math.cos(a) * 2 + v, 4, Math.sin(a) * 2) * 0.1), Math.sin(a) * r]; }, tri = (...q) => q.forEach(c => out.push(...c));
    for (let i = 0; i < N; i++) { for (let j = 0; j < M; j++) { const a = P(i, j), b = P(i, j + 1), c = P(i + 1, j + 1), d = P(i + 1, j); tri(a, b, c); tri(a, c, d); } const a = P(i, M), b = P(i + 1, M), m = q => [q[0] * 0.5, q[1] * 0.5 + 0.5, q[2] * 0.5]; tri(a, m(a), m(b)); tri(a, m(b), b); tri(m(a), [0, 1.01, 0], m(b)); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(out, 3)); g.computeVertexNormals(); return g;
  });
  // snow on a cliff's top, thinning to its edge
  const drift = v => once('drift' + v, () => { const N = 40, out = [], at = (i, k, y) => { const a = i % N / N * 6.2832, r = cliffR(v, a, 1) * k * (0.86 + noise(i % N, v, 1) * 0.12); return [Math.cos(a) * r, y, Math.sin(a) * r]; }; for (let i = 0; i < N; i++) { const a = at(i, 1, 0.99), b = at(i + 1, 1, 0.99), c = at(i, 0.7, 1.05), d = at(i + 1, 0.7, 1.05); out.push(...a, ...c, ...d, ...a, ...d, ...b, ...c, 0, 1.07, 0, ...d); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(out, 3)); g.computeVertexNormals(); return g; });
  // a river: one smooth ribbon through its points, narrowing at both ends so that it sinks into the ground
  const ribbon = (pts, w) => { const c = new T.CatmullRomCurve3(pts.map(([x, z]) => new T.Vector3(x, 0, z))), N = 28, out = [], at = i => { const t = i / N, q = c.getPoint(t), d = c.getTangent(t), k = w / 2 * Math.min(1, 0.35 + Math.min(t, 1 - t) * 7) * (0.93 + noise(i, w, 2) * 0.14); return [[q.x - d.z * k, 0, q.z + d.x * k], [q.x + d.z * k, 0, q.z - d.x * k]]; }; for (let i = 0; i < N; i++) { const [a, b] = at(i), [e, f] = at(i + 1); out.push(...a, ...e, ...b, ...b, ...e, ...f); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(out, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(out.map((_, i) => i % 3 === 1 ? 1 : 0), 3)); return g; };
  // a mountain: ridges run down from the top. Snow and rock are separate shapes, so each keeps its colour: snow lies where it is high and not too steep.
  const peak = (v, line, o = {}) => once(`peak${v}/${line}`, () => {
    const N = 30, sharp = o.sharp ?? 1.25, h = (x, z) => { const r = Math.hypot(x, z), a = Math.atan2(z, x); if (r >= 1) return -0.05; const ridge = 1 - Math.abs(Math.sin(a * (o.ridges || 2.5) + v * 1.7 + r * 1.4)) * 0.3 * Math.min(1, r * 3), n = soft(x * 3.4 + v * 5, 1.5, z * 3.4) * 0.3 + soft(x * 8 + v, 3.1, z * 8) * 0.13;
      let y = Math.pow(1 - r, sharp) * ridge + (n - 0.2) * Math.min(1, r * 3) * (1 - r) * 1.15; if (o.crater) y = Math.min(y, o.crater[0] - Math.max(0, o.crater[1] - r) * 0.9); return Math.max(-0.05, y); };
    const snow = [], rock = [], P = (i, j) => { const x = i / N * 2 - 1, z = j / N * 2 - 1, r = Math.max(Math.abs(x), Math.abs(z)), l = Math.hypot(x, z) || 1, X = x * r / l, Z = z * r / l; return [X, h(X, Z), Z]; };
    const put = (a, b, c) => { const y = (a[1] + b[1] + c[1]) / 3, ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], wx = c[0] - a[0], wy = c[1] - a[1], wz = c[2] - a[2], nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx, up = Math.abs(ny) / (Math.hypot(nx, ny, nz) || 1); if (y < -0.045) return; (y > line - up * 0.16 + noise(a[0], b[2], v) * 0.07 && up > 0.3 ? snow : rock).push(...a, ...b, ...c); };
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) { const a = P(i, j), b = P(i, j + 1), c = P(i + 1, j + 1), d = P(i + 1, j); if ((i + j) % 2) { put(a, b, c); put(a, c, d); } else { put(a, b, d); put(b, c, d); } }
    const g = a => { const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(a, 3)); q.computeVertexNormals(); return q; };
    return { snow: g(snow), rock: g(rock) };
  });
  // a dome or cone cut into flutes, as the tombs of Ahlat are
  const fluted = (key, r, h, n, pointed) => once(key, () => { const g = new T.CylinderGeometry(pointed ? 0.001 : r, r, h, n * 4, 1).translate(0, h / 2, 0), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), a = Math.atan2(z, x), k = 1 - 0.07 * (0.5 + 0.5 * Math.cos(a * n)); p.setX(i, x * k); p.setZ(i, z * k); } return smooth(g); });

  const dome = () => turned('dome', [[1, 0], [0.97, 0.3], [0.72, 0.72], [0.3, 0.97], [0, 1.06]], 18);
  const mincap = () => turned('mincap', [[1, 0], [0, 1]], 14);
  const shore = () => turned('shore', [[1, 0], [0.96, 1], [0, 1]], 26);
  const mound = () => turned('mound', [[1, 0], [0.85, 0.5], [0.5, 0.92], [0, 1]], 28);
  const hoop = () => turned('ring', [[1.0, 0], [1.03, 0], [1.03, 1], [1.0, 1]], 18);
  const door = () => once('door', () => slab(arch(new T.Shape(), 0, 0, 1, 1.4), 0.4));

  // ---------- where they stand ----------
  const AT = {
    'Diyarbakır': ['birkleyn', 'amida'], Batman: ['malabadi', 'hasankeyf'], Mardin: ['mardin'], Siirt: ['poplars'], 'Şırnak': ['gorge'], 'Şanlıurfa': ['gobekli', 'beehives'], Gaziantep: ['castlehill'], 'Adıyaman': ['nemrut'],
    Malatya: ['apricots', 'castlehill'], 'Elazığ': ['harput'], Tunceli: ['munzur'], Erzincan: ['gorge'], 'Bingöl': ['tarns'], 'Muş': ['muratbridge'], Bitlis: ['ahlat', 'crater'], Van: ['tushpa', 'akdamar'], Hakkari: ['cilo'],
    'Ağrı': ['ishakpasha'], 'Iğdır': ['ararat'], Kars: ['ani'], Ardahan: ['cragcastle'], Erzurum: ['minarets', 'cilo'],
  };
  const META = {
    birkleyn: { r: 1.25, h: 1.0 }, amida: { r: 1.15, h: 0.7 }, malabadi: { r: 1.2, h: 0.7 }, hasankeyf: { r: 1.15, h: 1.0 }, mardin: { r: 1.15, h: 1.1 }, poplars: { r: 1.0, h: 0.8 }, gorge: { r: 1.2, h: 0.9 }, gobekli: { r: 1.05, h: 0.5 }, beehives: { r: 0.9, h: 0.5 },
    castlehill: { r: 1.0, h: 0.9 }, nemrut: { r: 1.2, h: 1.0 }, apricots: { r: 1.0, h: 0.5 }, harput: { r: 1.05, h: 1.0 }, munzur: { r: 1.15, h: 0.9 }, tarns: { r: 1.15, h: 0.3 }, muratbridge: { r: 1.2, h: 0.5 }, ahlat: { r: 1.05, h: 1.2 }, crater: { r: 1.2, h: 0.7 },
    tushpa: { r: 1.25, h: 0.9 }, akdamar: { r: 0.85, h: 0.9, where: 'sea' }, cilo: { r: 1.3, h: 1.4 }, ishakpasha: { r: 1.15, h: 1.0 }, ararat: { r: 1.45, h: 1.6 }, ani: { r: 1.2, h: 0.9 }, cragcastle: { r: 1.0, h: 1.2 }, minarets: { r: 1.0, h: 1.2 },
  };

  // ---------- parts used by several ----------
  const PART = {
    tower: (k, x, y, z, r, h, col, band = PALE) => { k.g(turned('tower', [[1.08, 0], [1, 0.12], [0.96, 0.8], [1.06, 0.84], [1.06, 1], [0, 1]], 18), x, y, z, r, h, r, col); if (band) k.g(hoop(), x, y + h * 0.5, z, r, h * 0.07, r, band); for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283; k.box(x + Math.cos(a) * r * 0.97, y + h, z + Math.sin(a) * r * 0.97, r * 0.34, h * 0.12, r * 0.2, col, -a + 1.571); } },
    battlement: (k, x1, z1, x2, z2, y, h, d, col, band) => { const L = Math.hypot(x2 - x1, z2 - z1), a = -Math.atan2(z2 - z1, x2 - x1), x = (x1 + x2) / 2, z = (z1 + z2) / 2; k.box(x, y, z, L, h, d, col, a); if (band) k.box(x, y + h * 0.62, z, L * 1.002, h * 0.1, d * 1.06, band, a); const n = Math.max(2, Math.round(L / 0.07)); for (let i = 0; i < n; i++) { const t = (i + 0.5) / n; if (i % 2 === 0) k.box(x1 + (x2 - x1) * t, y + h, z1 + (z2 - z1) * t, L / n, h * 0.2, d * 0.9, col, a); } },
    cone: (k, x, y, z, r, h, wall, roof, n = 12) => { k.g(turned('drum', [[1.06, 0], [1.06, 0.06], [1, 0.08], [1, 0.92], [1.08, 0.95], [1.08, 1], [0, 1]], 16), x, y, z, r, h, r, wall); k.g(fluted('cone' + n, 1.1, 1, n, true), x, y + h, z, r, r * 1.75, r, roof); },
    minaret: (k, x, y, z, r, h, col, top = LEAD) => { k.g(turned('min', [[1.25, 0], [1.25, 0.12], [1, 0.16], [0.9, 0.78], [1.45, 0.82], [1.45, 0.86], [0.8, 0.87], [0.76, 1], [0, 1]], 14), x, y, z, r, h, r, col); k.g(mincap(), x, y + h, z, r * 0.95, h * 0.16, r * 0.95, top); },
    house: (k, x, y, z, w, h, d, col, r = 0) => { k.box(x, y, z, w, h, d, col, r); k.box(x, y + h, z, w * 1.05, 0.016, d * 1.05, '#a89a80', r); const c = Math.cos(r), s = Math.sin(r); for (const q of [-0.24, 0.24]) k.box(x + c * w * q + s * d * 0.503, y + h * 0.42, z - s * w * q + c * d * 0.503, w * 0.15, h * 0.3, 0.006, DARK, r); },
    river: (k, pts, w, col = WATER) => { k.g(ribbon(pts, w * 1.3), 0, 0.006, 0, 1, 1, 1, '#9b9886'); k.g(ribbon(pts, w), 0, 0.014, 0, 1, 1, 1, col); k.g(ribbon(pts.map(([x, z], i) => [x + (i % 2 ? 0.12 : -0.12) * w, z]), w * 0.3), 0, 0.019, 0, 1, 1, 1, '#79bccb'); },
    stones: (k, n, x, z, rx, rz, s = 0.05) => { for (let i = 0; i < n; i++) { const a = k.R() * 6.283, q = Math.sqrt(k.R()), r = s * (0.6 + k.R() * 0.9); k.g(crag(i % 4), x + Math.cos(a) * rx * q, -0.01, z + Math.sin(a) * rz * q, r, r * 0.75, r, i % 2 ? ROCK : ROCK2, k.R() * 6); } },
    mount: (k, v, line, x, z, r, h, rock = ROCK, o) => { const m = peak(v, line, o); k.g(m.rock, x, -0.02, z, r, h, r, rock, 0); k.g(m.snow, x, -0.02, z, r, h, r, SNOW, 0); },
  };

  const DRAW = {
    birkleyn: k => { // the cave the Tigris comes out of, and the king cut into the rock beside it
      k.g(cliff(0), -0.68, -0.02, -0.42, 0.62, 0.84, 0.52, ROCK); k.g(cliff(1), 0.72, -0.02, -0.44, 0.62, 0.74, 0.5, ROCK2, 1); k.g(cliff(2), 0.02, 0.0, -0.72, 0.62, 0.98, 0.34, ROCK, 2); k.g(drift(2), 0.02, 0.0, -0.72, 0.62, 0.98, 0.34, SNOW, 2); k.g(drift(0), -0.68, -0.02, -0.42, 0.62, 0.84, 0.52, SNOW);
      k.g(once('mouthrock', () => { const q = new T.Shape(); q.moveTo(-0.5, 0); for (const [x, y] of [[-0.55, 0.22], [-0.47, 0.4], [-0.5, 0.56], [-0.36, 0.7], [-0.22, 0.69], [-0.1, 0.83], [0.08, 0.78], [0.2, 0.85], [0.36, 0.68], [0.47, 0.6], [0.45, 0.4], [0.53, 0.2], [0.5, 0]]) q.lineTo(x, y); q.closePath(); const c = new T.Path(); c.moveTo(-0.27, -0.01); c.bezierCurveTo(-0.31, 0.3, -0.18, 0.5, 0.03, 0.52); c.bezierCurveTo(0.22, 0.5, 0.29, 0.28, 0.26, -0.01); c.closePath(); q.holes.push(c); return slab(q, 0.34); }), 0.01, -0.01, -0.22, 1, 1, 1, ROCK2);
      k.box(0.01, 0, -0.4, 0.6, 0.56, 0.02, '#12161a'); for (const [x, y, w] of [[-0.18, 0.37, 0.05], [0.02, 0.44, 0.06], [0.16, 0.36, 0.045]]) k.g(mincap(), x, y + 0.08, -0.1, w * 0.5, -0.12, w * 0.5, ROCK);
      PART.river(k, [[0, -0.36], [0.02, 0], [-0.08, 0.32], [0.1, 0.64], [0.02, 0.98]], 0.34);
      k.box(0.62, 0.1, 0.03, 0.24, 0.36, 0.08, LIME, 0.06); k.box(0.62, 0.13, 0.07, 0.19, 0.3, 0.02, '#8d8470', 0.06); k.box(0.6, 0.14, 0.085, 0.06, 0.18, 0.02, LIME, 0.06); k.g(crag(3), 0.6, 0.345, 0.09, 0.026, 0.034, 0.018, LIME); k.box(0.645, 0.27, 0.088, 0.07, 0.018, 0.014, LIME, 0.06);
      PART.stones(k, 18, 0, 0.42, 0.85, 0.42, 0.045); for (let i = 0; i < 7; i++) k.tree('poplar', (i % 2 ? 1 : -1) * (0.42 + k.R() * 0.5), 0.35 + k.R() * 0.5, 0.62);
    },
    amida: k => { // the black walls of Diyarbakır, banded in white, round a town of flat roofs
      const n = 12, at = i => { const a = i / n * 6.283; return [Math.cos(a) * 0.86, Math.sin(a) * 0.62]; };
      for (let i = 0; i < n; i++) { if (i !== 3) PART.battlement(k, ...at(i), ...at(i + 1), 0, 0.24, 0.09, BASALT, PALE); PART.tower(k, at(i)[0], 0, at(i)[1], i % 3 ? 0.085 : 0.12, i % 3 ? 0.33 : 0.42, i % 2 ? BASALT : BASALT2); }
      const [a, b] = [at(3), at(4)]; k.g(pierced('gate', 0.44, 0.34, 0.12, [[0, -0.01, 0.17, 0.23]]), (a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2, 1, 1, 1, BASALT2, -Math.atan2(b[1] - a[1], b[0] - a[0]));
      for (let i = 0; i < 13; i++) { const q = i * 2.4, r = 0.14 + (i % 4) * 0.13; PART.house(k, Math.cos(q) * r * 1.25, 0, Math.sin(q) * r * 0.85, 0.15, 0.1 + k.R() * 0.07, 0.13, i % 3 ? '#8d8a84' : LIME, (i % 4) * 0.3); }
      k.box(-0.08, 0, -0.06, 0.32, 0.2, 0.17, BASALT2); k.box(-0.08, 0.11, -0.06, 0.325, 0.024, 0.175, PALE); k.box(0.16, 0, -0.1, 0.09, 0.62, 0.09, BASALT); for (const y of [0.2, 0.38, 0.52]) k.box(0.16, y, -0.1, 0.098, 0.022, 0.098, PALE); k.g(mincap(), 0.16, 0.62, -0.1, 0.06, 0.12, 0.06, LEAD);
    },
    malabadi: k => { // Malabadi bridge, 1147: one arch wider than any stone arch of its day
      PART.river(k, [[0.04, -0.95], [-0.05, -0.45], [0.02, 0], [0.05, 0.45], [-0.04, 0.95]], 0.52);
      k.g(bridge('malabadi', 2.1, 0.14, 0.58, 0.2, [[0, -0.05, 0.74, 0.54], [-0.62, -0.05, 0.13, 0.17], [0.6, -0.05, 0.15, 0.18]]), 0, 0, 0, 1, 1, 1, LIME); for (const q of [-0.1, 0.1]) k.g(bridge('malabadi2', 2.1, 0.17, 0.62, 0.03, [[0, -0.05, 0.86, 0.555], [-0.62, -0.05, 0.19, 0.2], [0.6, -0.05, 0.21, 0.21]]), 0, 0, q, 1, 1, 1, LIME2);
      for (const q of [-1, 1]) { k.g(once('pier', () => flat(new T.CylinderGeometry(1, 1, 1, 3).translate(0, 0.5, 0))), q * 0.44, -0.02, 0.14, 0.09, 0.2, 0.11, LIME2, 0); k.box(q * 0.4, 0.26, 0.118, 0.035, 0.06, 0.01, DARK); }
      PART.stones(k, 14, 0, 0.05, 0.62, 0.85, 0.045); for (let i = 0; i < 6; i++) k.tree('poplar', (i % 2 ? 1 : -1) * (0.55 + k.R() * 0.35), (i < 3 ? -1 : 1) * (0.4 + k.R() * 0.4), 0.7);
    },
    hasankeyf: k => { // the drowned town: cliffs cut full of rooms, and the piers of a bridge that no longer meets
      k.g(cliff(1), -0.35, -0.02, -0.4, 0.72, 0.8, 0.42, LIME); k.g(cliff(2), 0.42, -0.02, -0.42, 0.6, 0.66, 0.4, LIME2, 1); k.box(-0.05, 0, -0.16, 1.5, 0.4, 0.16, LIME, 0.03);
      for (let i = 0; i < 16; i++) k.g(door(), -0.7 + (i % 8) * 0.19 + (i > 7 ? 0.08 : 0), 0.07 + (i > 7 ? 0.17 : 0), -0.085, 0.05, 0.055, 0.05, DARK, 0.03);
      PART.river(k, [[-1, 0.35], [-0.4, 0.3], [0.3, 0.38], [1, 0.32]], 0.5); for (const [x, h] of [[-0.62, 0.3], [-0.22, 0.42], [0.26, 0.4], [0.66, 0.26]]) { k.box(x, -0.02, 0.33, 0.13, h, 0.2, LIME2); k.g(turned('nose', [[1, 0], [1, 0.7], [0, 1]], 10), x, -0.02, 0.45, 0.066, h * 0.7, 0.07, LIME2); }
      PART.minaret(k, 0.62, 0, 0.02, 0.045, 0.62, LIME); PART.cone(k, -0.86, 0, 0.72, 0.1, 0.2, TUFF, '#4f9aa0', 8); PART.stones(k, 8, 0.3, 0.75, 0.6, 0.12);
    },
    mardin: k => { // Mardin, stepped up its hill in honey stone, looking out over the plain
      k.g(turned('hillside', [[1, 0], [0.9, 0.2], [0.62, 0.72], [0.5, 0.86], [0, 0.88]], 26), 0, -0.02, -0.38, 1.02, 0.68, 0.72, '#a39170'); k.g(cliff(1), 0, 0.5, -0.46, 0.5, 0.3, 0.3, '#b39f7a'); const y0 = 0.79; k.box(0, y0 - 0.02, -0.46, 0.6, 0.03, 0.32, '#c3ae86');
      const q = [[-0.32, -0.32], [0.32, -0.32], [0.3, -0.6], [-0.3, -0.6]]; q.forEach((a, i) => { PART.battlement(k, ...a, ...q[(i + 1) % 4], y0, 0.11, 0.045, '#cbb283'); PART.tower(k, a[0], y0 - 0.06, a[1], 0.05, 0.23, '#c0a676', null); }); k.box(0.04, y0, -0.46, 0.2, 0.14, 0.12, '#d6bf90');
      for (let r = 0; r < 4; r++) for (let i = 0; i < 9 - r; i++) { const x = -0.84 + i * 0.21 + r * 0.105 + (k.R() - 0.5) * 0.03, z = 0.56 - r * 0.155, y = r * 0.12; k.box(x, -0.01, z, 0.2, y + 0.03, 0.155, '#b09468'); PART.house(k, x, y, z, 0.18, 0.12 + k.R() * 0.03, 0.14, ['#dcc08c', '#cfae78', '#e4cc9e'][(i + r * 2) % 3]); if (i % 3 === 1) k.g(pierced('loggia', 1, 0.8, 0.1, [[-0.25, 0, 0.32, 0.6], [0.25, 0, 0.32, 0.6]]), x, y, z + 0.078, 0.17, 0.12, 0.12, '#ecd9b0'); }
      PART.minaret(k, 0.26, 0.36, 0.13, 0.034, 0.5, '#e4cc9e'); k.g(dome(), 0.02, 0.5, 0.1, 0.085, 0.09, 0.085, '#d9bd88'); for (let i = 0; i < 5; i++) k.tree('olive', -0.7 + i * 0.34, 0.78, 0.5);
    },
    poplars: k => { // a high village by a cold stream, behind its windbreak
      PART.river(k, [[-0.95, 0.45], [-0.4, 0.55], [0.1, 0.42], [0.55, 0.52], [0.95, 0.4]], 0.17); for (let i = 0; i < 13; i++) k.tree('poplar', -0.9 + i * 0.15, 0.18 + Math.sin(i) * 0.05, 0.95);
      for (let i = 0; i < 9; i++) PART.house(k, -0.62 + (i % 5) * 0.3 + (i > 4 ? 0.12 : 0), 0, i > 4 ? -0.5 : -0.16, 0.22, 0.14, 0.18, i % 2 ? '#a69c8a' : '#b9ae98', (k.R() - 0.5) * 0.3); k.g(dome(), 0.75, 0, -0.62, 0.09, 0.12, 0.09, '#a69c8a'); PART.minaret(k, 0.5, 0, -0.8, 0.045, 0.75, '#a8745a');
    },
    gorge: k => { // a river that has cut its way down between two walls of rock
      for (const [v, x, z, w, h, d, c, r] of [[0, -0.66, -0.4, 0.55, 0.92, 0.6, ROCK2, 0], [2, 0.68, -0.36, 0.55, 0.8, 0.62, ROCK, 1], [3, -0.7, 0.34, 0.5, 0.56, 0.46, ROCK, 2], [1, 0.68, 0.38, 0.48, 0.46, 0.44, ROCK2, 3]]) { k.g(cliff(v), x, -0.02, z, w, h, d, c, r); if (z < 0) k.g(drift(v), x, -0.02, z, w, h, d, SNOW, r); }
      PART.river(k, [[0.06, -0.98], [-0.03, -0.5], [0.05, -0.1], [-0.04, 0.3], [0.05, 0.98]], 0.3); k.g(bridge('small', 0.6, 0.12, 0.26, 0.1, [[0, -0.05, 0.34, 0.26]]), 0, 0, 0.72, 1, 1, 1, LIME2); PART.stones(k, 12, 0, 0.1, 0.24, 0.85, 0.04); for (let i = 0; i < 8; i++) k.tree('conifer', (i % 2 ? 1 : -1) * (0.36 + k.R() * 0.6), 0.78 + k.R() * 0.18, 0.65);
    },
    gobekli: k => { // Göbekli Tepe: rings of carved T-shaped pillars, raised about 11,500 years ago
      k.g(mound(), 0, -0.02, 0, 1.0, 0.16, 0.8, '#b9a47c');
      const T1 = once('teepillar', () => { const s = new T.Shape(); s.moveTo(-0.5, 0); s.lineTo(0.5, 0); s.lineTo(0.5, 2.9); s.lineTo(1.15, 3.0); s.lineTo(1.1, 4); s.lineTo(-1.1, 4); s.lineTo(-1.15, 3.0); s.lineTo(-0.5, 2.9); s.closePath(); return slab(s, 0.42); });
      for (const [cx, cz, r] of [[-0.42, 0.08, 0.32], [0.38, -0.02, 0.36], [0.02, -0.46, 0.24]]) { k.g(turned('pit', [[1, 1], [0.97, 0], [0, 0]], 26), cx, 0.1, cz, r, 0.05, r, '#8f7a56'); for (let i = 0; i < 22; i++) { const a = i / 22 * 6.283; k.box(cx + Math.cos(a) * r, 0.1, cz + Math.sin(a) * r, 0.085, 0.07 + k.R() * 0.02, 0.05, i % 2 ? '#c8b48c' : '#b7a27a', -a + 1.571); } for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + 0.2; k.g(T1, cx + Math.cos(a) * r * 0.84, 0.1, cz + Math.sin(a) * r * 0.84, 0.042, 0.058, 0.05, '#e0d2ae', -a); } for (const q of [-1, 1]) k.g(T1, cx + q * r * 0.24, 0.1, cz, 0.05, 0.086, 0.06, '#ece0bf', 1.45); }
    },
    beehives: k => { // the mud-brick beehive houses of Harran
      for (let i = 0; i < 17; i++) { const x = -0.72 + (i % 6) * 0.28 + (i > 5 && i < 12 ? 0.14 : 0), z = -0.42 + Math.floor(i / 6) * 0.36; k.box(x, 0, z, 0.25, 0.09, 0.25, '#c9a878'); k.g(turned('hive', [[1, 0], [0.93, 0.25], [0.72, 0.6], [0.4, 0.88], [0.14, 1], [0.1, 1.06], [0, 1.06]], 14), x, 0.09, z, 0.12, 0.26, 0.12, i % 2 ? '#d2b283' : '#c4a06d'); if (i > 11) k.g(door(), x, 0, z + 0.12, 0.05, 0.05, 0.04, DARK); }
    },
    castlehill: k => { // a round castle on a hill built by four thousand years of people living in one place
      k.g(turned('tell', [[1, 0], [0.86, 0.3], [0.66, 0.86], [0.6, 1], [0, 1]], 26), 0, -0.02, 0, 0.84, 0.46, 0.74, '#a3977a'); const n = 10; for (let i = 0; i < n; i++) { const a = i / n * 6.283, b = (i + 1) / n * 6.283; PART.battlement(k, Math.cos(a) * 0.46, Math.sin(a) * 0.4, Math.cos(b) * 0.46, Math.sin(b) * 0.4, 0.42, 0.17, 0.06, LIME); PART.tower(k, Math.cos(a) * 0.46, 0.4, Math.sin(a) * 0.4, 0.066, 0.26, LIME2, null); }
      k.box(-0.05, 0.42, -0.05, 0.3, 0.16, 0.2, LIME); k.g(dome(), -0.05, 0.58, -0.05, 0.085, 0.09, 0.085, LEAD); for (let i = 0; i < 9; i++) { const a = 0.4 + i * 0.36; PART.house(k, Math.cos(a) * 0.98, 0, Math.sin(a) * 0.86, 0.17, 0.12, 0.14, i % 2 ? '#c9b99a' : '#b7a684', a); }
    },
    nemrut: k => { // the stone gods of Mount Nemrut, whose heads have come down and sit at their feet
      k.g(turned('scree', [[1, 0], [0.62, 0.42], [0.3, 0.76], [0, 1]], 30), 0, -0.02, -0.3, 0.92, 0.86, 0.7, '#a39c90'); k.g(turned('snowcap', [[0.42, 0], [0.3, 0.2], [0, 0.46]], 24), 0, 0.555, -0.3, 0.92, 0.7, 0.7, SNOW); k.box(0, -0.01, 0.42, 1.5, 0.09, 0.5, '#b7ac98'); k.box(0, 0.08, 0.27, 1.24, 0.06, 0.2, '#c6bba5');
      const head = (x, z, s, hat, r) => { k.g(once('head', () => { const g = new T.SphereGeometry(1, 14, 12), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i); p.setX(i, p.getX(i) * (y < 0 ? 0.92 + y * 0.16 : 0.95)); } return smooth(g); }), x, 0.08 + s * 1.1, z, s * 0.82, s * 1.12, s * 0.86, '#cfc4ae', r); k.box(x + Math.sin(r) * s * 0.84, 0.08 + s * 0.95, z + Math.cos(r) * s * 0.84, s * 0.2, s * 0.5, s * 0.24, '#c3b79f', r); for (const q of [-0.32, 0.32]) k.box(x + Math.cos(r) * q * s + Math.sin(r) * s * 0.78, 0.08 + s * 1.36, z - Math.sin(r) * q * s + Math.cos(r) * s * 0.78, s * 0.24, s * 0.09, s * 0.07, '#7f7666', r); k.box(x + Math.sin(r) * s * 0.7, 0.08 + s * 0.3, z + Math.cos(r) * s * 0.7, s * 0.8, s * 0.5, s * 0.3, '#b9ad96', r); if (hat) k.g(turned('hat', [[1, 0], [0.8, 0.45], [0.35, 0.92], [0, 1]], 14), x, 0.08 + s * 1.75, z, s * 0.76, s * 1.25, s * 0.76, '#c3b79f'); else k.g(turned('crown', [[0.9, 0], [1, 0.8], [0, 0.9]], 14), x, 0.08 + s * 1.85, z, s * 0.8, s * 0.6, s * 0.8, '#c3b79f'); };
      for (let i = 0; i < 5; i++) { const x = -0.48 + i * 0.24; k.box(x, 0.14, 0.2, 0.18, 0.13, 0.13, '#bdb29b'); k.box(x, 0.27, 0.165, 0.15, 0.15, 0.09, '#cabfa8'); k.box(x, 0.27, 0.13, 0.17, 0.2, 0.03, '#aaa08a'); head(x * 1.18 + (i % 2 ? 0.03 : -0.02), 0.5 + (i % 2) * 0.06, 0.1, i % 2 === 0, (k.R() - 0.5) * 0.5); }
    },
    apricots: k => { // apricots drying on the roofs and in the yards of Malatya
      for (let i = 0; i < 20; i++) k.tree('broad', -0.85 + (i % 5) * 0.2, -0.6 + Math.floor(i / 5) * 0.32, 0.5); for (let i = 0; i < 9; i++) { const x = 0.2 + (i % 3) * 0.28, z = -0.5 + Math.floor(i / 3) * 0.36; k.box(x, 0, z, 0.24, 0.02, 0.3, '#a58c62'); k.box(x, 0.02, z, 0.21, 0.012, 0.27, i % 2 ? '#d98a2e' : '#e29b3c'); } PART.house(k, 0.42, 0, 0.72, 0.3, 0.17, 0.2, '#c9b99a'); k.box(0.42, 0.19, 0.72, 0.24, 0.012, 0.15, '#e29b3c');
    },
    harput: k => { // Harput: a castle on the bare edge of the rock, over the plain
      k.g(cliff(2), 0, -0.02, -0.05, 0.86, 0.74, 0.6, ROCK); k.box(0, 0.46, -0.05, 0.92, 0.14, 0.44, ROCK2); const q = [[-0.5, 0.18], [0.04, 0.24], [0.5, 0.12], [0.44, -0.28], [-0.42, -0.3]]; q.forEach((a, i) => { const b = q[(i + 1) % 5]; PART.battlement(k, ...a, ...b, 0.54, 0.18, 0.07, '#9b8f7c'); PART.tower(k, a[0], 0.42, a[1], 0.085, 0.4, '#8c816f', null); });
      k.box(0.08, 0.56, -0.08, 0.26, 0.22, 0.2, '#a99d88'); PART.minaret(k, -0.72, 0, 0.62, 0.05, 0.66, '#a8745a'); for (let i = 0; i < 6; i++) PART.house(k, -0.45 + i * 0.24, 0, 0.72 + (i % 2) * 0.09, 0.18, 0.13, 0.14, i % 2 ? '#b9ae98' : '#a69c8a');
    },
    munzur: k => { // the springs of the Munzur, white as milk where they break out of the mountain
      PART.mount(k, 3, 0.62, -0.1, -0.4, 0.95, 1.05); for (const [x, h] of [[-0.42, 0.32], [-0.12, 0.42], [0.2, 0.36], [0.5, 0.26]]) { k.g(crag(1), x, -0.02, 0.0, 0.2, h * 1.05, 0.2, ROCK2, x * 7); k.g(once('fall', () => flat(new T.CylinderGeometry(0.7, 1, 1, 9, 1, false).translate(0, 0.5, 0))), x, 0, 0.17, 0.045, h * 0.86, 0.035, '#eaf5f7'); k.g(crag(0), x, -0.005, 0.24, 0.1, 0.05, 0.08, '#f4fafb'); }
      PART.river(k, [[-0.7, 0.36], [-0.2, 0.42], [0.35, 0.4], [0.7, 0.55], [1, 0.8]], 0.26, '#6fb6c4'); PART.stones(k, 14, 0, 0.42, 0.8, 0.2, 0.05); for (let i = 0; i < 10; i++) k.tree(i % 3 ? 'conifer' : 'poplar', -0.95 + i * 0.2, 0.72 + k.R() * 0.2, 0.66);
    },
    tarns: k => { // some of Bingöl's thousand lakes, with their floating islands of turf
      for (const [x, z, a, b] of [[-0.45, -0.25, 0.42, 0.3], [0.42, -0.38, 0.3, 0.22], [0.25, 0.32, 0.5, 0.32], [-0.6, 0.5, 0.24, 0.17]]) { k.g(shore(), x, -0.004, z, a * 1.12, 0.018, b * 1.14, '#8f9a72'); k.g(shore(), x, 0.002, z, a, 0.018, b, '#3f8ba3'); k.g(mound(), x + a * 0.2, 0.015, z - b * 0.1, a * 0.3, 0.035, b * 0.3, GRASS); }
      PART.stones(k, 18, 0, 0, 1, 0.8, 0.05); for (let i = 0; i < 5; i++) { k.g(turned('tent', [[1, 0], [0.55, 0.62], [0, 1]], 10), -0.05 + i * 0.13, 0, -0.02 + (i % 2) * 0.12, 0.06, 0.09, 0.06, i % 2 ? '#3a3631' : '#ddd5c4'); }
    },
    muratbridge: k => { // the many-arched Murat bridge, on the plain of Muş
      PART.river(k, [[0.06, -0.95], [0, -0.4], [-0.05, 0.1], [0.05, 0.5], [0, 0.95]], 0.95); const holes = [[0, -0.05, 0.27, 0.35]]; for (const q of [-1, 1]) for (let i = 1; i < 5; i++) holes.push([q * i * 0.225, -0.05, 0.17, 0.3 - i * 0.03]);
      k.g(bridge('murat', 2.2, 0.17, 0.4, 0.2, holes), 0, 0, 0, 1, 1, 1, TUFF2); k.g(bridge('murat2', 2.2, 0.2, 0.43, 0.03, holes.map(([x, y, w, h]) => [x, y, w * 1.12, h * 1.05])), 0, 0, 0.1, 1, 1, 1, TUFF); for (const q of [-1, 1]) for (let i = 0; i < 4; i++) k.g(turned('nose', [[1, 0], [1, 0.7], [0, 1]], 10), q * (0.13 + i * 0.225), -0.02, 0.13, 0.034, 0.17, 0.06, TUFF2);
      for (let i = 0; i < 10; i++) k.g(turned('tulip', [[0.2, 0], [1, 0.4], [0.8, 1], [0, 0.8]], 6), (i % 2 ? 1 : -1) * (0.7 + k.R() * 0.3), 0.02, (k.R() - 0.5) * 1.5, 0.022, 0.045, 0.022, '#b3293a'); k.tree('poplar', 0.85, -0.6, 0.8); k.tree('poplar', -0.9, 0.55, 0.8);
    },
    ahlat: k => { // the tomb towers of Ahlat, and its field of tall carved headstones
      PART.cone(k, -0.3, 0.08, -0.2, 0.2, 0.52, TUFF, '#8d5e4b', 12); k.box(-0.3, 0, -0.2, 0.46, 0.1, 0.46, TUFF2); PART.cone(k, 0.4, 0.06, -0.35, 0.15, 0.4, '#c08d74', '#9a6853', 12); k.box(0.4, 0, -0.35, 0.36, 0.08, 0.36, TUFF2); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; k.g(door(), -0.3 + Math.cos(a) * 0.2, 0.2, -0.2 + Math.sin(a) * 0.2, 0.05, 0.16, 0.04, i % 3 ? '#a06c56' : DARK, -a + 1.571); }
      const stone = once('headstone', () => slab(arch(new T.Shape(), 0, 0, 1, 3.4, 0.05), 0.3)); for (let i = 0; i < 34; i++) { const x = -0.85 + (i % 9) * 0.21 + (k.R() - 0.5) * 0.06, z = 0.2 + Math.floor(i / 9) * 0.19; k.g(stone, x, -0.01, z, 0.052, 0.045 + k.R() * 0.028, 0.06, i % 3 ? '#a8745f' : '#8f8378', (k.R() - 0.5) * 0.3, 0, (k.R() - 0.5) * 0.14); } for (let i = 0; i < 5; i++) k.g(crag(2), -0.8 + i * 0.4, -0.01, 0.05 + (i % 2) * 0.8, 0.09, 0.02, 0.06, SNOW, i);
    },
    crater: k => { // Nemrut Dağı above Lake Van: a volcano that has filled with two lakes
      const m = peak(5, 0.36, { crater: [0.42, 0.52], sharp: 0.85, ridges: 3.5 }); k.g(m.rock, 0, -0.02, 0, 1.15, 0.9, 1.0, '#77706a'); k.g(m.snow, 0, -0.02, 0, 1.15, 0.9, 1.0, SNOW); k.g(shore(), -0.05, 0.1, 0, 0.4, 0.025, 0.34, '#2f8fae'); k.g(shore(), 0.3, 0.115, 0.13, 0.12, 0.025, 0.1, '#63b59c');
    },
    tushpa: k => { // the long rock of Van, a king's citadel, with his words cut in its side
      k.g(once('longrock', () => { const g = new T.BoxGeometry(2, 1, 1, 26, 8, 12).translate(0, 0.5, 0), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), n = soft(x * 3.2, y * 2, z * 3) - 0.5, t = 1 - Math.pow(Math.abs(x), 6) * 0.35; p.setXYZ(i, x + n * 0.1, y * (0.9 + soft(x * 2.4, 5, z * 2) * 0.28) * t, z * (1 - y * 0.42) + n * 0.22); } return flat(g); }), 0, -0.02, -0.12, 1.02, 0.46, 0.52, '#a29378');
      for (let i = 0; i < 6; i++) PART.battlement(k, -0.86 + i * 0.28, -0.12 + (i % 2) * 0.05, -0.58 + i * 0.28, -0.12 + ((i + 1) % 2) * 0.05, 0.42, 0.13 + (i === 2 ? 0.08 : 0), 0.08, '#c0ad8a'); for (const x of [-0.86, -0.3, 0.26, 0.82]) PART.tower(k, x, 0.36, -0.1, 0.07, 0.28, '#b19e7b', null); PART.minaret(k, 0.44, 0.44, -0.12, 0.03, 0.3, '#c0ad8a');
      k.box(-0.24, 0.13, 0.13, 0.34, 0.17, 0.03, '#d9ccb0', 0, -0.2); for (let i = 0; i < 6; i++) k.box(-0.24, 0.145 + i * 0.024, 0.149 - i * 0.004, 0.29, 0.006, 0.006, '#7a6d55'); for (let i = 0; i < 6; i++) k.tree('poplar', -0.85 + i * 0.32, 0.42 + (i % 2) * 0.1, 0.55); PART.river(k, [[-1, 0.72], [-0.3, 0.68], [0.4, 0.74], [1, 0.7]], 0.13);
    },
    akdamar: k => { // the church of the Holy Cross on Akdamar island, 921, its walls carved with animals
      k.g(cliff(1), 0, -0.1, 0, 0.72, 0.3, 0.58, '#a39474'); k.g(mound(), 0, 0.05, 0, 0.55, 0.1, 0.42, '#8f9a66'); const y = 0.12, c = '#c98a6c', c2 = '#b57659', gable = once('gable', () => { const s = new T.Shape(); s.moveTo(-0.5, 0); s.lineTo(0.5, 0); s.lineTo(0.5, 1); s.lineTo(0, 1.5); s.lineTo(-0.5, 1); s.closePath(); return slab(s, 1); }), roof = once('roof', () => { const s = new T.Shape(); s.moveTo(-0.58, 0.94); s.lineTo(0, 1.52); s.lineTo(0.58, 0.94); s.lineTo(0.58, 1.02); s.lineTo(0, 1.62); s.lineTo(-0.58, 1.02); s.closePath(); return slab(s, 1.06); });
      for (const r of [0, 1.571]) { k.g(gable, 0, y, 0, 0.2, 0.22, 0.52, c, r); k.g(roof, 0, y, 0, 0.2, 0.22, 0.52, '#8c6a5c', r); } for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) k.box(a * 0.13, y, b * 0.13, 0.12, 0.2, 0.12, c2);
      PART.cone(k, 0, y + 0.26, 0, 0.13, 0.17, c, '#8c6a5c', 16); for (let i = 0; i < 8; i++) { const a = i * 0.785; k.box(Math.cos(a) * 0.131, y + 0.31, Math.sin(a) * 0.131, 0.022, 0.08, 0.012, DARK, -a + 1.571); } k.g(door(), 0, y, 0.255, 0.06, 0.06, 0.04, DARK); for (const q of [-0.07, 0.07]) k.box(q, y + 0.13, 0.262, 0.03, 0.03, 0.01, '#e2b092'); for (let i = 0; i < 7; i++) k.tree('broad', Math.cos(i) * 0.44, 0.08 + Math.sin(i) * 0.3, 0.42);
    },
    cilo: k => { // the Cilo peaks, which still keep their ice
      PART.mount(k, 1, 0.42, -0.3, -0.25, 0.85, 1.35); PART.mount(k, 2, 0.45, 0.5, -0.1, 0.7, 1.05, ROCK2); PART.mount(k, 4, 0.5, -0.85, 0.2, 0.5, 0.7, ROCK2); PART.mount(k, 6, 0.55, 0.15, 0.4, 0.5, 0.52); k.g(turned('tongue', [[1, 0], [0.7, 0.7], [0, 1]], 18), -0.1, 0, 0.3, 0.2, 0.05, 0.42, '#d5e8ef', 0.4); PART.stones(k, 12, 0, 0.7, 0.9, 0.2, 0.05); for (let i = 0; i < 5; i++) k.tree('conifer', -0.7 + i * 0.36, 0.85, 0.55);
    },
    ishakpasha: k => { // İshak Pasha palace, on its shelf above Doğubayazıt
      k.g(cliff(3), 0, -0.02, 0.0, 1.12, 0.37, 0.78, '#9c8a6c'); k.g(cliff(1), -0.35, -0.02, -0.68, 0.62, 0.86, 0.36, '#a59377'); k.g(cliff(2), 0.5, -0.02, -0.7, 0.55, 0.66, 0.34, '#94836a'); k.box(0, 0.1, 0.05, 1.3, 0.24, 0.6, '#a8956f'); const y = 0.34, c = '#d8b684', c2 = '#c9a472'; PART.battlement(k, -0.62, 0.32, 0.62, 0.32, y, 0.16, 0.06, c); PART.battlement(k, -0.62, -0.22, -0.62, 0.32, y, 0.2, 0.06, c2); PART.battlement(k, 0.62, 0.32, 0.62, -0.22, y, 0.2, 0.06, c2); PART.battlement(k, -0.62, -0.22, 0.62, -0.22, y, 0.22, 0.06, c2);
      k.g(pierced('portal', 0.24, 0.32, 0.1, [[0, -0.01, 0.1, 0.22]]), -0.42, y, 0.33, 1, 1, 1, '#e6c896'); k.box(0.0, y, -0.02, 0.5, 0.18, 0.24, c); for (let i = 0; i < 5; i++) k.box(-0.18 + i * 0.09, y + 0.07, 0.102, 0.03, 0.06, 0.006, DARK); k.box(0.36, y, 0.02, 0.26, 0.24, 0.26, '#e0c08e'); k.g(turned('octa', [[1, 0], [1, 1], [0, 1]], 8), 0.36, y + 0.24, 0.02, 0.115, 0.07, 0.115, c); k.g(dome(), 0.36, y + 0.31, 0.02, 0.112, 0.13, 0.112, '#8f8f8a');
      k.g(turned('min', [[1.25, 0], [1.25, 0.12], [1, 0.16], [0.9, 0.78], [1.45, 0.82], [1.45, 0.86], [0.8, 0.87], [0.76, 1], [0, 1]], 14), 0.18, y, 0.13, 0.036, 0.56, 0.036, '#e6c896'); for (let i = 1; i < 5; i++) k.g(hoop(), 0.18, y + i * 0.09, 0.13, 0.037, 0.03, 0.037, '#8a5a44'); k.g(mincap(), 0.18, y + 0.56, 0.13, 0.034, 0.09, 0.034, LEAD); k.box(0.42, y, -0.12, 0.14, 0.12, 0.1, c2); for (let i = 0; i < 4; i++) k.g(crag(1), -0.7 + i * 0.5, 0.0, 0.62, 0.14, 0.16, 0.12, '#a08e70', i);
    },
    ararat: k => { // Great Ararat and Little Ararat
      PART.mount(k, 7, 0.44, -0.22, -0.15, 1.15, 1.55, '#6f6d6c', { sharp: 1.12, ridges: 3.5 }); PART.mount(k, 9, 0.86, 0.95, 0.1, 0.55, 0.78, '#7b7672', { sharp: 1.2 }); for (let i = 0; i < 12; i++) k.tree('broad', -0.9 + i * 0.16, 0.92 + (i % 3) * 0.08, 0.48);
    },
    ani: k => { // Ani, the city of a thousand churches, on the edge of its gorge
      PART.battlement(k, -0.95, -0.52, -0.2, -0.6, 0, 0.26, 0.09, TUFF, '#d2a48c'); PART.battlement(k, 0.05, -0.6, 0.9, -0.5, 0, 0.24, 0.09, TUFF, '#d2a48c'); for (const [x, z] of [[-0.95, -0.52], [-0.58, -0.56], [-0.2, -0.6], [0.05, -0.6], [0.48, -0.55], [0.9, -0.5]]) PART.tower(k, x, 0, z, 0.1, 0.36, TUFF2, '#d2a48c');
      k.box(-0.38, 0, -0.02, 0.62, 0.36, 0.36, '#bb7f64'); k.g(once('nave', () => { const s = new T.Shape(); s.moveTo(-0.55, 0); s.lineTo(0, 0.42); s.lineTo(0.55, 0); s.closePath(); return slab(s, 1); }), -0.38, 0.36, -0.02, 0.36, 0.34, 0.64, '#7d584c', 1.571); k.g(turned('stump', [[1, 0], [1, 0.8], [0.8, 1], [0.72, 0.7], [0, 0.7]], 16), -0.38, 0.45, -0.02, 0.11, 0.13, 0.11, '#a96f57'); for (let i = 0; i < 5; i++) k.g(door(), -0.62 + i * 0.12, 0.02, 0.162, 0.055, i === 2 ? 0.14 : 0.18, 0.02, i === 2 ? DARK : '#99644e');
      PART.cone(k, 0.42, 0, 0.1, 0.17, 0.3, TUFF, '#7d584c', 6); PART.cone(k, 0.42, 0.2, 0.1, 0.105, 0.26, '#c48a70', '#7d584c', 12); PART.cone(k, 0.05, 0, 0.52, 0.09, 0.24, '#c48a70', '#7d584c', 12); PART.stones(k, 22, 0.1, 0.2, 0.9, 0.5, 0.035); PART.river(k, [[-1, 0.78], [-0.4, 0.86], [0.3, 0.8], [1, 0.88]], 0.14);
    },
    cragcastle: k => { // a castle that has the only level ground on its rock
      k.g(cliff(0), 0, -0.02, 0, 0.62, 0.95, 0.5, ROCK); k.g(cliff(2), -0.55, -0.02, 0.1, 0.42, 0.5, 0.4, ROCK2, 1); k.g(cliff(3), 0.56, -0.02, 0.05, 0.4, 0.42, 0.38, ROCK2, 2); k.box(0, 0.7, 0, 0.56, 0.12, 0.4, ROCK2); const q = [[-0.28, 0.18], [0.28, 0.18], [0.28, -0.18], [-0.28, -0.18]]; q.forEach((a, i) => PART.battlement(k, ...a, ...q[(i + 1) % 4], 0.78, 0.18, 0.06, '#8d857a')); PART.tower(k, -0.24, 0.72, 0.1, 0.1, 0.46, '#7f776c', null); PART.tower(k, 0.27, 0.72, 0.16, 0.07, 0.3, '#8d857a', null); k.box(0.06, 0.78, -0.02, 0.2, 0.22, 0.18, '#9b9388');
      PART.river(k, [[-1, 0.6], [-0.3, 0.72], [0.3, 0.66], [1, 0.76]], 0.18); for (let i = 0; i < 12; i++) k.tree('conifer', -0.95 + i * 0.17, 0.46 + (i % 2) * 0.46, 0.7); k.g(crag(1), 0.5, 0.33, -0.02, 0.24, 0.07, 0.2, SNOW); k.g(crag(1), -0.55, 0.4, 0.02, 0.24, 0.07, 0.2, SNOW, 2);
    },
    minarets: k => { // the Double Minaret college at Erzurum
      const y = 0; k.box(0, y, -0.12, 0.78, 0.32, 0.86, '#a89a86'); k.box(0, y + 0.32, -0.12, 0.52, 0.012, 0.6, '#5d564c'); k.g(pierced('front', 0.86, 0.36, 0.08, [[0, -0.01, 0.01, 0.01]]), 0, y, 0.34, 1, 1, 1, '#b9aa94'); k.g(pierced('portal2', 0.34, 0.52, 0.14, [[0, -0.01, 0.16, 0.36]]), 0, y, 0.37, 1, 1, 1, '#c9baa2'); k.box(0, y, 0.385, 0.17, 0.37, 0.02, DARK); for (const q of [-0.3, 0.3]) k.g(door(), q, 0.05, 0.38, 0.1, 0.13, 0.02, '#8d806c');
      for (const q of [-0.12, 0.12]) { k.g(fluted('flute', 1, 1, 12, false), q, 0.5, 0.36, 0.05, 0.52, 0.05, '#a5654c'); for (let i = 0; i < 4; i++) k.g(hoop(), q, 0.56 + i * 0.12, 0.36, 0.05, 0.018, 0.05, '#3f8f9a'); k.g(mincap(), q, 1.02, 0.36, 0.056, 0.07, 0.056, '#a5654c'); }
      PART.cone(k, 0, 0, -0.72, 0.2, 0.42, '#b9aa94', '#8d806c', 12); for (let i = 0; i < 7; i++) PART.house(k, (i % 2 ? 1 : -1) * (0.62 + (i % 3) * 0.1), 0, -0.55 + i * 0.2, 0.18, 0.13, 0.15, i % 2 ? '#9d9484' : '#8a857b'); for (const [x, z] of [[-0.25, 0.2], [0.25, -0.3]]) k.g(crag(2), x, 0.325, z, 0.12, 0.02, 0.14, SNOW, x);
    },
  };

  // ---------- the houses of the countryside, in place of the game's desert houses ----------
  // Highland houses: squared stone, small windows with pale lintels, flat earth roofs on poplar beams, and last winter's snow still on them.
  const HOUSE = (() => {
    const EARTH = '#8d8264', EARTH2 = '#7a7157', roofs = (k, x, y, z, w, d, col) => { k.box(x, y, z, w + 0.05, 0.035, d + 0.05, WOOD); k.box(x, y + 0.035, z, w + 0.035, 0.03, d + 0.035, col); for (let i = 0; i < 6; i++) k.box(x - w / 2 + (i + 0.5) / 6 * w, y - 0.004, z + d / 2 + 0.035, 0.028, 0.028, 0.06, '#54402e'); };
    const patch = (k, x, y, z, w, d, r = 0) => k.g(once('patch', () => { const n = 14, o = []; for (let i = 0; i < n; i++) { const at = j => { const a = j % n / n * 6.2832, q = 0.5 * (0.78 + noise(j % n, 3, 1) * 0.3); return [Math.cos(a) * q, 0, Math.sin(a) * q]; }, a = at(i), b = at(i + 1); o.push(...a, a[0] * 0.8, 1, a[2] * 0.8, b[0] * 0.8, 1, b[2] * 0.8, ...a, b[0] * 0.8, 1, b[2] * 0.8, ...b, a[0] * 0.8, 1, a[2] * 0.8, 0, 1.15, 0, b[0] * 0.8, 1, b[2] * 0.8); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(o, 3)); g.computeVertexNormals(); return g; }), x, y, z, w, 0.022, d, SNOW, r);
    const pane = (k, x, y, z, w = 0.07, h = 0.09) => { k.box(x, y, z, w, h, 0.012, DARK); k.box(x, y + h, z + 0.003, w + 0.035, 0.022, 0.02, PALE); k.box(x, y - 0.016, z + 0.003, w + 0.02, 0.016, 0.022, PALE); };
    const behind = (k, x, y, z, w = 0.06, h = 0.08) => { k.box(x, y, z, w, h, 0.012, DARK); k.box(x, y + h, z - 0.003, w + 0.035, 0.022, 0.02, PALE); };
    const opening = (k, x, z, w = 0.1, h = 0.18) => { k.g(door(), x, 0, z, w * 1.45, h * 0.86, 0.05, PALE); k.g(door(), x, 0, z + 0.008, w, h * 0.72, 0.05, '#4a3524'); };
    const logs = (k, x, z, r) => { for (let i = 0; i < 9; i++) { const row = i < 4 ? 0 : i < 7 ? 1 : 2, c = i < 4 ? i - 1.5 : i < 7 ? i - 5 : i - 7.5; k.g(once('log', () => flat(new T.CylinderGeometry(1, 1, 1, 7).rotateX(1.5708))), x + c * 0.036, 0.018 + row * 0.031, z, 0.018, 0.018, 0.13, i % 2 ? WOOD : '#84674a', r); } };
    const corners = (k, x, z, w, d, h, col) => { for (const a of [-1, 1]) for (let i = 0; i < 6; i++) k.box(x + a * (w / 2 - 0.02), (i + 0.12) / 6 * h, z + d / 2 - 0.02, i % 2 ? 0.05 : 0.075, h / 6 * 0.8, 0.05, col); };
    return {
      // two blocks at different heights, with a stair to the roof
      house: k => { k.box(-0.1, 0, 0, 0.56, 0.32, 0.42, '#8a8279'); corners(k, -0.1, 0, 0.56, 0.42, 0.32, '#a69d90'); roofs(k, -0.1, 0.32, 0, 0.56, 0.42, EARTH); k.box(0.31, 0, 0.03, 0.3, 0.21, 0.34, '#79726a'); roofs(k, 0.31, 0.21, 0.03, 0.3, 0.34, EARTH2); opening(k, -0.12, 0.2); behind(k, -0.24, 0.15, -0.214); behind(k, 0.04, 0.15, -0.214); pane(k, -0.29, 0.14, 0.214); pane(k, 0.06, 0.14, 0.214); pane(k, 0.31, 0.1, 0.204, 0.06, 0.07);
        for (let i = 0; i < 6; i++) k.box(-0.425, 0, 0.17 - i * 0.055, 0.1, 0.05 * (i + 1), 0.056, '#958c80'); patch(k, -0.17, 0.384, -0.04, 0.38, 0.32, 0.4); patch(k, 0.33, 0.274, -0.02, 0.26, 0.24, 1.2); k.box(0.02, 0.38, -0.12, 0.075, 0.12, 0.075, '#6f6961'); k.box(0.02, 0.5, -0.12, 0.095, 0.02, 0.095, PALE); logs(k, 0.28, 0.27, 0.1); },
      // a taller house of red-brown tuff with a wooden gallery over the door
      'house~2': k => { k.box(0, 0, 0, 0.5, 0.5, 0.42, '#a27a63'); corners(k, 0, 0, 0.5, 0.42, 0.5, '#b99680'); k.box(0, 0.25, 0, 0.515, 0.022, 0.435, PALE); roofs(k, 0, 0.5, 0, 0.5, 0.42, EARTH); opening(k, 0, 0.2, 0.11, 0.2); behind(k, -0.13, 0.33, -0.214); behind(k, 0.13, 0.33, -0.214); behind(k, 0.1, 0.1, -0.214); pane(k, -0.17, 0.09, 0.214); pane(k, 0.17, 0.09, 0.214); k.box(0, 0.27, 0.255, 0.27, 0.02, 0.12, WOOD); k.box(0, 0.4, 0.3, 0.27, 0.02, 0.02, WOOD); k.box(0, 0.47, 0.255, 0.3, 0.02, 0.14, '#54402e');
        for (let i = 0; i < 7; i++) k.box(-0.125 + i * 0.0417, 0.29, 0.306, i % 3 ? 0.01 : 0.018, i % 3 ? 0.11 : 0.18, 0.014, '#7d6147'); pane(k, -0.19, 0.33, 0.214, 0.055); pane(k, 0.19, 0.33, 0.214, 0.055); k.box(0, 0.29, 0.212, 0.09, 0.15, 0.01, DARK); patch(k, 0.04, 0.564, -0.03, 0.4, 0.33, 0.9); patch(k, 0, 0.489, 0.26, 0.24, 0.1); k.box(-0.34, 0, -0.02, 0.2, 0.17, 0.3, '#86807a'); roofs(k, -0.34, 0.17, -0.02, 0.2, 0.3, EARTH2); patch(k, -0.35, 0.233, -0.05, 0.17, 0.2, 2); logs(k, 0.34, 0.1, 0); },
      // a low cottage under a steep slate roof, snow lying on its cold side
      'house~3': k => { const gable = once('gable', () => { const q = new T.Shape(); q.moveTo(-0.5, 0); q.lineTo(0.5, 0); q.lineTo(0, 1); q.closePath(); return slab(q, 1); }); k.box(0, 0, 0, 0.44, 0.24, 0.56, '#8f887e'); k.g(gable, 0, 0.24, 0, 0.44, 0.2, 0.555, '#8f887e'); for (const a of [-1, 1]) { k.g(once('leaf', () => flat(new T.BoxGeometry(1, 1, 1))), a * 0.128, 0.328, 0, 0.345, 0.028, 0.65, '#59646e', 0, 0, a * -0.738); if (a < 0) k.g(once('leaf'), a * 0.115, 0.36, -0.03, 0.27, 0.022, 0.55, SNOW, 0, 0, a * -0.738); }
        k.box(0, 0.44, 0, 0.05, 0.026, 0.655, '#46505a'); opening(k, 0, 0.27, 0.1, 0.19); behind(k, 0, 0.1, -0.284); behind(k, 0, 0.29, -0.282, 0.045, 0.055); pane(k, -0.14, 0.11, 0.284, 0.055, 0.07); pane(k, 0.14, 0.11, 0.284, 0.055, 0.07); pane(k, 0, 0.29, 0.282, 0.045, 0.055); k.box(0.12, 0.3, -0.16, 0.08, 0.22, 0.08, '#78716a'); k.box(0.12, 0.52, -0.16, 0.1, 0.02, 0.1, PALE); for (let i = 0; i < 7; i++) k.box(0.36, 0, 0.27 - i * 0.09, 0.05, 0.075 + noise(i, 1, 1) * 0.025, 0.085, i % 2 ? '#86807a' : '#969086'); for (let i = 0; i < 2; i++) k.box(0.28 + i * 0.055, 0, 0.295, 0.055, 0.08, 0.05, '#8d867d'); },
    };
  })();
  // one shape with its colours in it, as the game's own models have, so that every copy is drawn together
  const cast = draw => { const P = [], C = [], N = [], m = new T.Matrix4(), q = new T.Quaternion(), e = new T.Euler(), c = new T.Color(); const g = (shape, x, y, z, w, h, d, col, r = 0, rx = 0, rz = 0) => { const o = shape.index ? shape.toNonIndexed() : shape.clone(); m.compose(new T.Vector3(x, y, z), q.setFromEuler(e.set(rx, r, rz)), new T.Vector3(w, h, d)); o.applyMatrix4(m); c.set(col).convertSRGBToLinear(); const p = o.attributes.position.array, n = o.attributes.normal.array; for (let i = 0; i < p.length; i += 3) { const v = 0.93 + 0.1 * Math.min(1, p[i + 1] * 3) + (noise(Math.round(x * 40), Math.round(y * 40), Math.round(z * 40)) - 0.5) * 0.08; P.push(p[i], p[i + 1], p[i + 2]); N.push(n[i], n[i + 1], n[i + 2]); C.push(c.r * v, c.g * v, c.b * v); } }; const unit = flat(new T.BoxGeometry(1, 1, 1).translate(0, 0.5, 0)); draw({ g, box: (x, y, z, w, h, d, col, r, rx) => g(unit, x, y, z, w, h, d, col, r, rx) }); const o = new T.BufferGeometry(); o.setAttribute('position', new T.Float32BufferAttribute(P, 3)); o.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); o.setAttribute('color', new T.Float32BufferAttribute(C, 3)); o.computeBoundingBox(); o.computeBoundingSphere(); return o; };
  if (typeof MODELS3D !== 'undefined' && MODELS3D.get) {
    const get = MODELS3D.get, versions = MODELS3D.versions, own = Object.keys(HOUSE).map(k => `${ID}-${k}`);
    for (const k in HOUSE) MODELS3D.geo[`${ID}-${k}`] = cast(HOUSE[k]);
    MODELS3D.versions = (id, piece) => id === ID && piece === 'house' ? own : versions(id, piece);
    MODELS3D.get = (key, s) => own.includes(key) ? { g: MODELS3D.geo[key], k: s * 0.72 } : get(key, s);
  }

  const base = { at: SIGHTS.at, meta: SIGHTS.meta, build: SIGHTS.build };
  SIGHTS.at = (map, name, biome) => map === ID ? AT[name] || null : base.at(map, name, biome);
  SIGHTS.meta = kind => typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID && META[kind] || base.meta(kind);
  SIGHTS.build = (kind, api, x, y, z, s, ry, R, seed) => {
    if (api.map !== ID || !DRAW[kind]) return base.build(kind, api, x, y, z, s, ry, R, seed);
    const { gb, geo } = api, c = Math.cos(ry), n = Math.sin(ry), at = (dx, dz) => [x + (dx * c + dz * n) * s, z + (-dx * n + dz * c) * s];
    const g = (shape, dx, dy, dz, w, h, d, col, r = 0, rx = 0, rz = 0) => { if (!w && !h) return; const [px, pz] = at(dx, dz); gb.add(shape, px, y + dy * s, pz, w * s, h * s, d * s, col, ry + r, 0, rx, rz, 0.04, seed); };
    DRAW[kind]({ g, R, box: (dx, dy, dz, w, h, d, col, r, rx) => g(geo.box, dx, dy, dz, w, h, d, col, r, rx), tree: (t, dx, dz, k) => { const [px, pz] = at(dx, dz); api.tree(t, px, y, pz, s * k, seed); } });
  };
  SIGHTS.drawn = { ...SIGHTS.drawn, [ID]: { DRAW: { ...DRAW, ...HOUSE }, META, AT } }; // for tests/close.mjs, which looks at each one close up
})();
