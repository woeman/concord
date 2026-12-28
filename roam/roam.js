// Simurgh over the six maps Concord has built. The land is each map's own grid.
import * as T from './three.module.min.js';

const SPEEDS = { 1: 1, 2: 2, 5: 5, 10: 10 };
const CRUISE = 22;
const MAPS_AT = [
  { id: 'irq', file: 'irq.js', place: 'Ur', land: 'Iraq', at: [-8, -52], glow: 0xffc27a },
  { id: 'tig', file: '../maps/tigris/map.js', place: 'Birkleyn', land: 'The Headwaters', at: [6, 236], glow: 0x9ad7ff },
  { id: 'sau', file: '../maps/saudi/map.js', place: 'Hegra', land: 'Saudi Arabia', at: [-236, -6], glow: 0xff8a4a },
  { id: 'irn', file: '../maps/iran/map.js', place: 'Susa', land: 'Iran', at: [236, 18], glow: 0x5ce1c8 },
  { id: 'bab', file: '../maps/babylon/map.js', place: 'Babylon', land: 'Babylon', at: [12, 86], glow: 0x6aa0ff },
  { id: 'ahw', file: '../maps/marshes/map.js', place: 'Qurna', land: 'The Marshes', at: [34, -198], glow: 0x8ad48a },
];
const REGION = {
  irq: { KUR: '#6d7a48', UP: '#c4a45a', CEN: '#b89252', SOU: '#7a8850' },
  tig: { TIG: '#8a7d62', PLA: '#c4ae74', EUP: '#9a8660', HIG: '#6e7c58', LAK: '#8a9070' },
  sau: { NOR: '#c46a3c', NAJ: '#d2a056', HEJ: '#c47848', SOU: '#8a7a48', EAS: '#d4b06a' },
  irn: { AZE: '#8a8a58', CAS: '#5f8a58', ALB: '#7a8458', ZAG: '#7d8454', KHO: '#c4a05c', PLA: '#c8a462', GUL: '#c49258' },
  bab: { CAN: '#c4a45c', INN: '#b89654', BRA: '#8a9450', OLD: '#c8aa68', TIG: '#7d8a50' },
  ahw: { GHA: '#c4a45c', EUP: '#b89a54', TIG: '#8a9454', HOR: '#5f7a48', QUR: '#6f8a4c', GUL: '#c4ae78' },
};
const FALLBACK = {
  irq: '#b89558', tig: '#9a8a68', sau: '#d0a058', irn: '#c2a45e', bab: '#c0a45c', ahw: '#8a9454',
};
const CELL = 0.46;

const $ = id => document.getElementById(id);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const say = (text, ms = 2200) => { const el = $('say'); el.hidden = !text; el.textContent = text || ''; clearTimeout(say.t); if (text) say.t = setTimeout(() => { el.hidden = true; }, ms); };

const decode = M => {
  const raw = atob(M.g), G = new Uint8Array(M.W * M.H);
  let n = 0;
  for (let i = 0; i < raw.length; i += 2) { const v = raw.charCodeAt(i), c = raw.charCodeAt(i + 1); for (let k = 0; k < c; k++) G[n++] = v; }
  return G;
};
const loadMap = async file => {
  const text = await fetch(new URL(file, import.meta.url)).then(r => { if (!r.ok) throw new Error(file); return r.text(); });
  const bag = {};
  new Function('MAPS', text)(bag);
  return Object.values(bag)[0];
};
const hex = h => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
const hash = (x, y) => { const v = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return v - Math.floor(v); };
const landAt = (M, grid, x, z) => {
  if (x < 0 || z < 0 || x >= M.W || z >= M.H) return 0;
  const v = grid[z * M.W + x];
  return !v || v === 255 ? 0 : v;
};
const BODIES = new WeakMap();
function bodyOf(M, grid) {
  if (BODIES.has(grid)) return BODIES.get(grid);
  const W = M.W, H = M.H, N = W * H, open = new Uint8Array(N), base = new Uint8Array(N), q = [];
  const push = (x, z) => {
    if (x < 0 || z < 0 || x >= W || z >= H) return;
    const i = z * W + x;
    if (open[i] || landAt(M, grid, x, z)) return;
    open[i] = 1; q.push(i);
  };
  for (let x = 0; x < W; x++) { push(x, 0); push(x, H - 1); }
  for (let z = 0; z < H; z++) { push(0, z); push(W - 1, z); }
  for (let n = 0; n < q.length; n++) {
    const i = q[n], x = i % W, z = (i / W) | 0;
    push(x + 1, z); push(x - 1, z); push(x, z + 1); push(x, z - 1);
  }
  for (let z = 0; z < H; z++) for (let x = 0; x < W; x++) {
    const i = z * W + x;
    if (landAt(M, grid, x, z) || (grid[i] === 0 && !open[i])) base[i] = 1;
  }
  const R = 2, dil = new Uint8Array(N);
  for (let z = 0; z < H; z++) for (let x = 0; x < W; x++) {
    if (grid[z * W + x] === 255) continue;
    let hit = 0;
    for (let dz = -R; dz <= R && !hit; dz++) for (let dx = -R; dx <= R; dx++) {
      const xx = x + dx, zz = z + dz;
      if (xx < 0 || zz < 0 || xx >= W || zz >= H) continue;
      if (base[zz * W + xx]) { hit = 1; break; }
    }
    dil[z * W + x] = hit;
  }
  const body = new Uint8Array(N);
  for (let z = 0; z < H; z++) for (let x = 0; x < W; x++) {
    const i = z * W + x;
    if (base[i]) { body[i] = 1; continue; }
    if (!dil[i]) continue;
    let ok = 1;
    for (let dz = -R; dz <= R && ok; dz++) for (let dx = -R; dx <= R; dx++) {
      const xx = x + dx, zz = z + dz;
      if (xx < 0 || zz < 0 || xx >= W || zz >= H) continue;
      if (grid[zz * W + xx] === 255) continue;
      if (!dil[zz * W + xx]) { ok = 0; break; }
    }
    body[i] = ok;
  }
  BODIES.set(grid, body);
  return body;
}
const bodyAt = (M, grid, x, z) => {
  if (x < 0 || z < 0 || x >= M.W || z >= M.H) return 0;
  return bodyOf(M, grid)[z * M.W + x];
};

function provinceColour(M, p) {
  const table = REGION[M.id] || {};
  return hex(table[p.r] || FALLBACK[M.id] || '#c2a45e');
}

function paint(M, grid) {
  const S = M.W > 200 ? 3 : 4, W = M.W * S, H = M.H * S, cv = document.createElement('canvas');
  cv.width = W; cv.height = H;
  const g = cv.getContext('2d'), im = g.createImageData(W, H), D = im.data;
  const cols = M.p.map(p => provinceColour(M, p));
  const marsh = M.id === 'ahw';
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const cx = (x / S) | 0, cy = (y / S) | 0, v = landAt(M, grid, cx, cy), o = (y * W + x) * 4;
    if (!bodyAt(M, grid, cx, cy)) { D[o] = 28; D[o + 1] = 62; D[o + 2] = 78; D[o + 3] = 255; continue; }
    if (!v) {
      const n = hash(x * 0.21, y * 0.19);
      let rim = 0;
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1], [2, 0], [-2, 0], [0, 2], [0, -2], [3, 0], [-3, 0], [0, 3], [0, -3]]) {
        if (!bodyAt(M, grid, cx + dx, cy + dy)) rim++;
      }
      const rgb = rim
        ? mix([214, 184, 128], [236, 214, 168], 0.35 + n * 0.4)
        : mix([28, 118, 132], [86, 176, 168], 0.35 + n * 0.4);
      D[o] = rgb[0]; D[o + 1] = rgb[1]; D[o + 2] = rgb[2]; D[o + 3] = 255;
      continue;
    }
    let shore = 0;
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1], [2, 0], [-2, 0], [0, 2], [0, -2]]) {
      if (!bodyAt(M, grid, cx + dx, cy + dy)) shore++;
    }
    const p = M.p[v - 1], base = cols[v - 1];
    const n = hash(x * 0.37, y * 0.41), m = hash(x * 0.11 + 9, y * 0.13);
    const h = rawHeight(M, grid, cx, cy);
    const hx = rawHeight(M, grid, cx + 1, cy) - rawHeight(M, grid, cx - 1, cy);
    const hz = rawHeight(M, grid, cx, cy + 1) - rawHeight(M, grid, cx, cy - 1);
    let rgb = mix(base, mix(base, [255, 236, 196], 0.18), n * 0.35);
    const avg = (rgb[0] + rgb[1] + rgb[2]) / 3;
    rgb = rgb.map(c => Math.max(0, Math.min(255, avg + (c - avg) * 1.48)));
    const shade = Math.max(0.48, Math.min(1.5, 0.84 + hx * 0.2 - hz * 0.12 + (h - 1.6) * 0.08));
    rgb = rgb.map(c => Math.min(255, c * shade));
    if (p.h && marsh) rgb = mix(rgb, [46, 92, 78], 0.42 + m * 0.12);
    else if (p.h && M.id === 'tig') rgb = mix(rgb, [232, 236, 240], 0.16 + m * 0.1);
    else if (p.h) rgb = mix(rgb, [214, 206, 190], 0.22 + m * 0.16);
    const edge = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([dx, dy]) => landAt(M, grid, cx + dx, cy + dy) !== v);
    if (edge) rgb = mix(rgb, rgb.map(c => c * 0.7), 0.35);
    if (shore) rgb = mix(rgb, [228, 204, 156], Math.min(0.62, shore * 0.1));
    const dream = hash(x * 0.04, y * 0.05);
    rgb = mix(rgb, [190 + dream * 40, 130 + dream * 50, 220 - dream * 20], 0.11);
    D[o] = rgb[0]; D[o + 1] = rgb[1]; D[o + 2] = rgb[2]; D[o + 3] = 255;
  }
  g.putImageData(im, 0, 0);
  const cover = document.createElement('canvas');
  cover.width = W; cover.height = H;
  const cg = cover.getContext('2d');
  cg.fillStyle = '#000';
  cg.fillRect(0, 0, W, H);
  cg.fillStyle = '#fff';
  cg.beginPath();
  for (let loop of coastLoops(M, grid)) {
    if (loop.length < 8) continue;
    loop = smoothCoast(loop);
    cg.moveTo(loop[0][0] * S, loop[0][1] * S);
    for (let i = 1; i < loop.length; i++) cg.lineTo(loop[i][0] * S, loop[i][1] * S);
    cg.closePath();
  }
  cg.fill('evenodd');
  const inside = cg.getImageData(0, 0, W, H).data;
  const drawn = g.getImageData(0, 0, W, H);
  const P = drawn.data;
  for (let i = 0; i < inside.length; i += 4) {
    if (inside[i] < 140) continue;
    if (P[i] > 36 || P[i + 1] > 70 || P[i + 2] > 90) continue;
    const n = hash(i * 0.01, i * 0.02);
    const shore = mix([196, 164, 112], [168, 138, 92], n);
    P[i] = shore[0]; P[i + 1] = shore[1]; P[i + 2] = shore[2];
  }
  g.putImageData(drawn, 0, 0);
  const soft = document.createElement('canvas');
  soft.width = W; soft.height = H;
  const sg = soft.getContext('2d');
  sg.filter = 'blur(1.35px)';
  sg.drawImage(cv, 0, 0);
  sg.filter = 'none';
  sg.lineJoin = 'round';
  sg.lineCap = 'round';
  sg.strokeStyle = '#e6d2a6';
  sg.lineWidth = Math.max(2.2, S * 0.85);
  sg.beginPath();
  for (let loop of coastLoops(M, grid)) {
    if (loop.length < 8) continue;
    loop = smoothCoast(loop);
    sg.moveTo(loop[0][0] * S, loop[0][1] * S);
    for (let i = 1; i < loop.length; i++) sg.lineTo(loop[i][0] * S, loop[i][1] * S);
    sg.closePath();
  }
  sg.stroke();
  const tex = new T.CanvasTexture(soft);
  tex.colorSpace = T.SRGBColorSpace;
  tex.anisotropy = 8;
  tex.needsUpdate = true;
  return tex;
}

function coastMask(M, grid) {
  const S = M.W > 200 ? 3 : 4, W = M.W * S, H = M.H * S, cv = document.createElement('canvas');
  cv.width = W; cv.height = H;
  const g = cv.getContext('2d');
  g.fillStyle = '#000';
  g.fillRect(0, 0, W, H);
  g.fillStyle = '#fff';
  g.beginPath();
  for (let loop of coastLoops(M, grid)) {
    if (loop.length < 8) continue;
    loop = smoothCoast(loop);
    g.moveTo(loop[0][0] * S, loop[0][1] * S);
    for (let i = 1; i < loop.length; i++) g.lineTo(loop[i][0] * S, loop[i][1] * S);
    g.closePath();
  }
  g.fill('evenodd');
  const soft = document.createElement('canvas');
  soft.width = W; soft.height = H;
  const sg = soft.getContext('2d');
  sg.filter = 'blur(2.1px)';
  sg.drawImage(cv, 0, 0);
  const tex = new T.CanvasTexture(soft);
  tex.anisotropy = 4;
  tex.needsUpdate = true;
  return tex;
}

function rawHeight(M, grid, x, z) {
  const v = landAt(M, grid, x, z);
  if (!bodyAt(M, grid, x, z)) return -3.4;
  if (!v) return 0.18 + hash(x * 0.3, z * 0.3) * 0.08;
  const p = M.p[v - 1];
  const n = hash(x * 0.37, z * 0.41) * 0.55 + hash(x * 0.13, z * 0.17) * 0.85 + hash(x * 0.05, z * 0.06) * 0.7;
  let near = 0;
  for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1], [2, 0], [-2, 0], [0, 2], [0, -2], [4, 0], [-4, 0], [0, 4], [0, -4]]) {
    if (!bodyAt(M, grid, x + dx, z + dz)) near++;
  }
  const shore = Math.max(0, 1 - near / 12);
  const marsh = M.id === 'ahw' && p.h;
  const hill = p.h && M.id !== 'ahw';
  const rise = (marsh ? 1.2 : 2.05) + n * (hill ? 1.05 : 0.62) + (hill ? 4.8 + hash(x * 0.15, z * 0.15) * 1.3 : 0.7);
  return rise * (0.6 + 0.4 * shore);
}

function cornerLand(M, grid, x, z) {
  return bodyAt(M, grid, x - 1, z - 1) || bodyAt(M, grid, x, z - 1) || bodyAt(M, grid, x - 1, z) || bodyAt(M, grid, x, z);
}

function cornerHeight(M, grid, x, z) {
  let sum = 0, n = 0, hill = 0;
  for (const [dx, dz] of [[-1, -1], [0, -1], [-1, 0], [0, 0]]) {
    const v = landAt(M, grid, x + dx, z + dz);
    if (!bodyAt(M, grid, x + dx, z + dz)) continue;
    sum += rawHeight(M, grid, x + dx, z + dz);
    if (v && M.p[v - 1].h && M.id !== 'ahw') hill++;
    n++;
  }
  if (!n) return -2.6;
  return sum / n + (hill ? 0.45 : 0);
}

function placeLabel(text) {
  const cv = document.createElement('canvas');
  cv.width = 640; cv.height = 140;
  const g = cv.getContext('2d');
  g.clearRect(0, 0, 640, 140);
  g.font = '500 62px Cinzel, Palatino, serif';
  g.textAlign = 'center';
  g.textBaseline = 'middle';
  g.shadowColor = '#000c';
  g.shadowBlur = 16;
  g.fillStyle = '#f6ecd8';
  g.fillText(text, 320, 74);
  const tex = new T.CanvasTexture(cv);
  tex.colorSpace = T.SRGBColorSpace;
  const spr = new T.Sprite(new T.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, opacity: 0.92 }));
  spr.scale.set(28, 6.2, 1);
  return spr;
}

function island(M, grid, look) {
  const geo = new T.PlaneGeometry(M.W * CELL, M.H * CELL, M.W, M.H);
  geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position;
  const cols = M.W + 1, rows = M.H + 1;
  const raw = new Float32Array(cols * rows);
  const land = new Uint8Array(cols * rows);
  for (let i = 0; i < pos.count; i++) {
    const x = Math.round(pos.getX(i) / CELL + M.W / 2);
    const z = Math.round(pos.getZ(i) / CELL + M.H / 2);
    const id = z * cols + x;
    land[id] = cornerLand(M, grid, x, z) ? 1 : 0;
    raw[id] = land[id] ? cornerHeight(M, grid, x, z) : 0.28;
  }
  const smooth = new Float32Array(raw.length);
  for (let pass = 0; pass < 7; pass++) {
    for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
      const id = z * cols + x;
      if (!land[id]) { smooth[id] = 0.28; continue; }
      let sum = raw[id] * 2, n = 2;
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, -1], [1, -1], [-1, 1]]) {
        const xx = x + dx, zz = z + dz;
        if (xx < 0 || zz < 0 || xx >= cols || zz >= rows) continue;
        const other = zz * cols + xx;
        if (!land[other]) continue;
        sum += raw[other]; n++;
      }
      smooth[id] = sum / n;
    }
    raw.set(smooth);
  }
  const known = new Uint8Array(land);
  for (let pass = 0; pass < 3; pass++) {
    const next = new Float32Array(raw);
    const nextKnown = new Uint8Array(known);
    for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
      const id = z * cols + x;
      if (known[id]) continue;
      let sum = 0, n = 0;
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const xx = x + dx, zz = z + dz;
        if (xx < 0 || zz < 0 || xx >= cols || zz >= rows) continue;
        const other = zz * cols + xx;
        if (!known[other]) continue;
        sum += raw[other]; n++;
      }
      if (!n) continue;
      next[id] = sum / n;
      nextKnown[id] = 1;
    }
    raw.set(next);
    known.set(nextKnown);
  }
  for (let i = 0; i < raw.length; i++) if (!known[i]) raw[i] = 0.6;
  // Carry the shore height across the whole skirt. A drop past the cut reads as a folded lip.
  const held = new Uint8Array(land);
  for (let pass = 0; pass < cols + rows; pass++) {
    let grew = 0;
    const next = new Float32Array(raw);
    const nextHeld = new Uint8Array(held);
    for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
      const id = z * cols + x;
      if (held[id]) continue;
      let sum = 0, n = 0;
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const xx = x + dx, zz = z + dz;
        if (xx < 0 || zz < 0 || xx >= cols || zz >= rows) continue;
        const other = zz * cols + xx;
        if (!held[other]) continue;
        sum += raw[other]; n++;
      }
      if (!n) continue;
      next[id] = sum / n;
      nextHeld[id] = 1;
      grew++;
    }
    raw.set(next);
    held.set(nextHeld);
    if (!grew) break;
  }
  const coastDist = new Float32Array(raw.length);
  coastDist.fill(99);
  for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
    const id = z * cols + x;
    if (!land[id]) continue;
    for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const xx = x + dx, zz = z + dz;
      if (xx < 0 || zz < 0 || xx >= cols || zz >= rows || !land[zz * cols + xx]) { coastDist[id] = 0; break; }
    }
  }
  for (let pass = 0; pass < 4; pass++) {
    for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
      const id = z * cols + x;
      if (!land[id]) continue;
      let best = coastDist[id];
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const xx = x + dx, zz = z + dz;
        if (xx < 0 || zz < 0 || xx >= cols || zz >= rows) continue;
        best = Math.min(best, coastDist[zz * cols + xx] + 1);
      }
      coastDist[id] = best;
    }
  }
  const calmH = new Float32Array(raw);
  for (let pass = 0; pass < 8; pass++) {
    const next = new Float32Array(calmH);
    for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
      const id = z * cols + x;
      let sum = calmH[id], n = 1;
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const xx = x + dx, zz = z + dz;
        if (xx < 0 || zz < 0 || xx >= cols || zz >= rows) continue;
        sum += calmH[zz * cols + xx]; n++;
      }
      next[id] = sum / n;
    }
    calmH.set(next);
  }
  for (let i = 0; i < raw.length; i++) {
    if (!land[i]) { raw[i] = calmH[i]; continue; }
    const d = coastDist[i];
    if (d > 3) continue;
    const w = d <= 1 ? 1 : 1 - (d - 1) / 2;
    raw[i] = raw[i] * (1 - w) + calmH[i] * w;
  }
  // The alpha cut sits on the smoothed coast. A slope through that cut reads as a folded lip,
  // so the rim and everything outside it take the cliff-top height.
  shelfCoast(M, grid, raw, cols, rows);
  for (let i = 0; i < pos.count; i++) {
    const x = Math.round(pos.getX(i) / CELL + M.W / 2);
    const z = Math.round(pos.getZ(i) / CELL + M.H / 2);
    pos.setY(i, raw[z * cols + x]);
  }
  geo.computeVertexNormals();
  const painted = paint(M, grid);
  painted.generateMipmaps = false;
  painted.minFilter = T.LinearFilter;
  painted.magFilter = T.LinearFilter;
  const mask = coastMask(M, grid);
  mask.generateMipmaps = false;
  mask.minFilter = T.LinearFilter;
  mask.magFilter = T.LinearFilter;
  if (T.NoColorSpace) mask.colorSpace = T.NoColorSpace;
  liftRimNormals(geo, mask);
  const mat = new T.MeshStandardMaterial({
    map: painted, alphaMap: mask, roughness: 0.82, metalness: 0.03, envMapIntensity: 0.45,
    alphaTest: 0.46, side: T.FrontSide,
  });
  // Steep faces stretch a top-down map. Rock colour keeps those slopes from reading as smeared paint.
  mat.onBeforeCompile = shader => {
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vWorldN;')
      .replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\nvWorldN = normalize(mat3(modelMatrix) * objectNormal);');
    shader.fragmentShader = shader.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vWorldN;')
      .replace('#include <map_fragment>', `#include <map_fragment>
        float slope = smoothstep(0.16, 0.52, 1.0 - clamp(normalize(vWorldN).y, 0.0, 1.0));
        vec3 rock = mix(vec3(0.46, 0.32, 0.22), vec3(0.70, 0.56, 0.40), clamp(vWorldN.y * 0.5 + 0.5, 0.0, 1.0));
        diffuseColor.rgb = mix(diffuseColor.rgb, rock, slope * 0.78);`);
  };
  mat.customProgramCacheKey = () => 'isle-slope-rock';
  const mesh = new T.Mesh(geo, mat);
  mesh.receiveShadow = true;
  mesh.name = 'top';
  const under = new T.Mesh(geo, new T.MeshBasicMaterial({
    color: 0x3a281c, alphaMap: mask, alphaTest: 0.46, side: T.BackSide,
  }));
  under.position.y = -0.06;
  const group = new T.Group();
  group.add(mesh, under);
  group.add(cliffs(M, grid, raw, cols, look));
  group.add(foam(M, grid));
  const radius = Math.max(M.W, M.H) * CELL * 0.5;
  const glow = new T.Mesh(
    new T.CircleGeometry(radius, 56),
    new T.MeshBasicMaterial({ color: look.glow, transparent: true, opacity: 0.08, depthWrite: false, blending: T.AdditiveBlending })
  );
  glow.rotation.x = -Math.PI / 2;
  glow.position.y = -1.55;
  group.add(glow);
  const name = placeLabel(look.place);
  name.position.set(0, 28, 0);
  group.add(name);
  group.position.set(look.at[0], 0.2, look.at[1]);
  group.userData = { map: M, grid, look, glow, name, reach: radius + 18 };
  return group;
}

const COASTS = new WeakMap();
function blurBody(M, grid) {
  const W = M.W, H = M.H, body = bodyOf(M, grid);
  let src = new Float32Array(W * H);
  for (let i = 0; i < src.length; i++) src[i] = body[i];
  const tmp = new Float32Array(W * H), R = 2;
  for (let pass = 0; pass < 4; pass++) {
    for (let z = 0; z < H; z++) for (let x = 0; x < W; x++) {
      let sum = 0, n = 0;
      for (let dx = -R; dx <= R; dx++) {
        const xx = x + dx;
        if (xx < 0 || xx >= W) continue;
        const w = R + 1 - Math.abs(dx);
        sum += src[z * W + xx] * w; n += w;
      }
      tmp[z * W + x] = sum / n;
    }
    for (let z = 0; z < H; z++) for (let x = 0; x < W; x++) {
      let sum = 0, n = 0;
      for (let dz = -R; dz <= R; dz++) {
        const zz = z + dz;
        if (zz < 0 || zz >= H) continue;
        const w = R + 1 - Math.abs(dz);
        sum += tmp[zz * W + x] * w; n += w;
      }
      src[z * W + x] = sum / n;
    }
  }
  return src;
}

function coastLoops(M, grid) {
  if (COASTS.has(grid)) return COASTS.get(grid);
  const field = blurBody(M, grid), W = M.W, H = M.H, iso = 0.48;
  const at = (x, z) => (x < 0 || z < 0 || x >= W || z >= H) ? 0 : field[z * W + x];
  const lerp = (a, b, va, vb) => {
    const t = (iso - va) / ((vb - va) || 1e-6);
    return a + (b - a) * Math.max(0, Math.min(1, t));
  };
  const segs = [];
  for (let z = -1; z < H; z++) for (let x = -1; x < W; x++) {
    const v0 = at(x, z), v1 = at(x + 1, z), v2 = at(x + 1, z + 1), v3 = at(x, z + 1);
    let c = 0;
    if (v0 >= iso) c |= 1;
    if (v1 >= iso) c |= 2;
    if (v2 >= iso) c |= 4;
    if (v3 >= iso) c |= 8;
    if (!c || c === 15) continue;
    const x0 = x + 0.5, z0 = z + 0.5;
    const top = [lerp(x0, x0 + 1, v0, v1), z0];
    const right = [x0 + 1, lerp(z0, z0 + 1, v1, v2)];
    const bot = [lerp(x0, x0 + 1, v3, v2), z0 + 1];
    const left = [x0, lerp(z0, z0 + 1, v0, v3)];
    const mid = (v0 + v1 + v2 + v3) / 4;
    const pair = (a, b) => segs.push([a, b]);
    if (c === 1) pair(left, top);
    else if (c === 2) pair(top, right);
    else if (c === 3) pair(left, right);
    else if (c === 4) pair(right, bot);
    else if (c === 5) {
      if (mid >= iso) { pair(left, bot); pair(top, right); }
      else { pair(left, top); pair(right, bot); }
    } else if (c === 6) pair(top, bot);
    else if (c === 7) pair(left, bot);
    else if (c === 8) pair(bot, left);
    else if (c === 9) pair(top, bot);
    else if (c === 10) {
      if (mid >= iso) { pair(left, top); pair(right, bot); }
      else { pair(top, right); pair(bot, left); }
    } else if (c === 11) pair(right, bot);
    else if (c === 12) pair(right, left);
    else if (c === 13) pair(top, right);
    else if (c === 14) pair(left, top);
  }
  const key = p => p[0].toFixed(3) + ',' + p[1].toFixed(3);
  const adj = new Map();
  const link = (a, b) => {
    const k = key(a);
    if (!adj.has(k)) adj.set(k, []);
    adj.get(k).push(b);
  };
  for (const [a, b] of segs) { link(a, b); link(b, a); }
  const used = new Set();
  const edge = (a, b) => {
    const ka = key(a), kb = key(b);
    return ka < kb ? ka + '>' + kb : kb + '>' + ka;
  };
  const loops = [];
  for (const [a, b] of segs) {
    if (used.has(edge(a, b))) continue;
    const loop = [a];
    let prev = a, cur = b, guard = 0, closed = false;
    used.add(edge(a, b));
    while (guard++ < segs.length + 3) {
      loop.push(cur);
      if (key(cur) === key(loop[0]) && loop.length > 3) { closed = true; break; }
      const opts = adj.get(key(cur)) || [];
      let next = null;
      for (const cand of opts) {
        if (key(cand) === key(prev) || used.has(edge(cur, cand))) continue;
        next = cand; break;
      }
      if (!next) break;
      used.add(edge(cur, next));
      prev = cur; cur = next;
    }
    if (closed && loop.length > 8) { loop.pop(); loops.push(loop); }
  }
  COASTS.set(grid, loops);
  return loops;
}

function smoothCoast(loop) {
  loop = chaikin(chaikin(loop));
  for (let pass = 0; pass < 3; pass++) {
    loop = loop.map((a, i) => {
      const p = loop[(i - 1 + loop.length) % loop.length], b = loop[(i + 1) % loop.length];
      return [p[0] * 0.25 + a[0] * 0.5 + b[0] * 0.25, p[1] * 0.25 + a[1] * 0.5 + b[1] * 0.25];
    });
  }
  return resample(loop, Math.max(180, Math.round(loop.length / 5)));
}

function resample(loop, count) {
  const n = loop.length, seg = new Float64Array(n);
  let total = 0;
  for (let i = 0; i < n; i++) {
    const a = loop[i], b = loop[(i + 1) % n];
    seg[i] = Math.hypot(b[0] - a[0], b[1] - a[1]);
    total += seg[i];
  }
  if (total < 1e-6) return loop;
  const out = [], step = total / count;
  let i = 0, walked = 0;
  for (let k = 0; k < count; k++) {
    const target = k * step;
    while (i < n - 1 && walked + seg[i] < target) { walked += seg[i]; i++; }
    const a = loop[i], b = loop[(i + 1) % n];
    const t = seg[i] ? (target - walked) / seg[i] : 0;
    out.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]);
  }
  return out;
}

function chaikin(loop) {
  const out = [];
  for (let i = 0; i < loop.length; i++) {
    const a = loop[i], b = loop[(i + 1) % loop.length];
    out.push([a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25]);
    out.push([a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]);
  }
  return out;
}

function insideCoast(loops, x, z) {
  let hit = false;
  for (const loop of loops) {
    for (let i = 0, j = loop.length - 1; i < loop.length; j = i++) {
      const zi = loop[i][1], zj = loop[j][1];
      if ((zi > z) === (zj > z)) continue;
      const xi = loop[i][0], xj = loop[j][0];
      if (x < (xj - xi) * (z - zi) / ((zj - zi) || 1e-9) + xi) hit = !hit;
    }
  }
  return hit;
}

function shelfCoast(M, grid, raw, cols, rows) {
  const frames = coastFrame(M, grid, raw, cols);
  if (!frames.length) return;
  const loops = frames.map(f => f.loop);
  const rim = new Float32Array(raw.length);
  const dist = new Float32Array(raw.length);
  const band = new Uint8Array(raw.length);
  for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
    const id = z * cols + x;
    let best = Infinity, wsum = 0, hsum = 0;
    for (const frame of frames) {
      for (let i = 0; i < frame.loop.length; i++) {
        const dx = frame.loop[i][0] - x, dz = frame.loop[i][1] - z;
        const d2 = dx * dx + dz * dz;
        if (d2 < best) best = d2;
        if (d2 > 20) continue;
        const w = 1 / (d2 + 0.2);
        wsum += w;
        hsum += w * frame.ys[i];
      }
    }
    dist[id] = Math.sqrt(best);
    rim[id] = wsum ? hsum / wsum : raw[id];
    if (!insideCoast(loops, x + 0.01, z + 0.01) || dist[id] < 7) band[id] = 1;
  }
  for (let pass = 0; pass < 14; pass++) {
    const next = new Float32Array(rim);
    for (let z = 0; z < rows; z++) for (let x = 0; x < cols; x++) {
      const id = z * cols + x;
      if (!band[id]) continue;
      let sum = rim[id], n = 1;
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const xx = x + dx, zz = z + dz;
        if (xx < 0 || zz < 0 || xx >= cols || zz >= rows) continue;
        const other = zz * cols + xx;
        if (!band[other]) continue;
        sum += rim[other]; n++;
      }
      next[id] = sum / n;
    }
    rim.set(next);
  }
  for (let i = 0; i < raw.length; i++) {
    if (!band[i]) continue;
    let w = 1;
    if (dist[i] > 2.6 && insideCoast(loops, (i % cols) + 0.01, ((i / cols) | 0) + 0.01)) {
      w = Math.max(0, 1 - (dist[i] - 2.6) / 4.4);
      w = w * w * (3 - 2 * w);
    }
    raw[i] = raw[i] * (1 - w) + rim[i] * w;
  }
}

function liftRimNormals(geo, mask) {
  const canvas = mask.image;
  const pix = canvas.getContext('2d').getImageData(0, 0, canvas.width, canvas.height).data;
  const uv = geo.attributes.uv, nor = geo.attributes.normal;
  const alphaAt = (u, v) => {
    const x = Math.max(0, Math.min(canvas.width - 1, Math.round(u * (canvas.width - 1))));
    const y = Math.max(0, Math.min(canvas.height - 1, Math.round((1 - v) * (canvas.height - 1))));
    return pix[(y * canvas.width + x) * 4];
  };
  for (let i = 0; i < nor.count; i++) {
    const a = alphaAt(uv.getX(i), uv.getY(i));
    if (a >= 246) continue;
    const t = a <= 36 ? 1 : (246 - a) / 210;
    const nx = nor.getX(i) * (1 - t);
    const ny = nor.getY(i) * (1 - t) + t;
    const nz = nor.getZ(i) * (1 - t);
    const len = Math.hypot(nx, ny, nz) || 1;
    nor.setXYZ(i, nx / len, ny / len, nz / len);
  }
  nor.needsUpdate = true;
}

function coastFrame(M, grid, raw, cols) {
  const frames = [];
  for (let loop of coastLoops(M, grid)) {
    if (loop.length < 8) continue;
    loop = smoothCoast(loop);
    const n = loop.length;
    const heightAt = (gx, gz) => {
      const x = Math.max(0, Math.min(M.W, gx)), z = Math.max(0, Math.min(M.H, gz));
      const x0 = Math.floor(x), z0 = Math.floor(z), x1 = Math.min(M.W, x0 + 1), z1 = Math.min(M.H, z0 + 1);
      const tx = x - x0, tz = z - z0;
      const h = (xx, zz) => raw[zz * cols + xx];
      return (h(x0, z0) * (1 - tx) + h(x1, z0) * tx) * (1 - tz) + (h(x0, z1) * (1 - tx) + h(x1, z1) * tx) * tz;
    };
    const ys = new Float32Array(n);
    for (let i = 0; i < n; i++) ys[i] = heightAt(loop[i][0], loop[i][1]);
    for (let pass = 0; pass < 28; pass++) {
      const next = new Float32Array(n);
      for (let i = 0; i < n; i++) next[i] = (ys[(i - 1 + n) % n] + ys[i] * 2 + ys[(i + 1) % n]) / 4;
      ys.set(next);
    }
    for (let pass = 0; pass < 8; pass++) {
      const next = new Float32Array(n);
      for (let i = 0; i < n; i++) {
        const prev = ys[(i - 1 + n) % n], cur = ys[i], nxt = ys[(i + 1) % n];
        next[i] = Math.max(prev - 0.16, Math.min(prev + 0.16, cur));
        next[i] = Math.max(nxt - 0.16, Math.min(nxt + 0.16, next[i]));
      }
      ys.set(next);
    }
    const nx = new Float32Array(n), nz = new Float32Array(n);
    const wet = (gx, gz) => !bodyAt(M, grid, Math.round(gx), Math.round(gz));
    for (let i = 0; i < n; i++) {
      const a = loop[i], b = loop[(i + 1) % n], p = loop[(i - 1 + n) % n];
      const tx = b[0] - p[0], tz = b[1] - p[1];
      const len = Math.hypot(tx, tz) || 1;
      let ox = tz / len, oz = -tx / len;
      const outWet = wet(a[0] + ox * 1.15, a[1] + oz * 1.15);
      const inWet = wet(a[0] - ox * 1.15, a[1] - oz * 1.15);
      if (!outWet && inWet) { ox = -ox; oz = -oz; }
      else if (outWet === inWet && i) {
        const agree = ox * nx[i - 1] + oz * nz[i - 1];
        if (agree < 0) { ox = -ox; oz = -oz; }
      }
      nx[i] = ox; nz[i] = oz;
    }
    for (let pass = 0; pass < 14; pass++) {
      const sx = new Float32Array(n), sz = new Float32Array(n);
      for (let i = 0; i < n; i++) {
        const x = nx[(i - 1 + n) % n] + nx[i] * 2 + nx[(i + 1) % n];
        const z = nz[(i - 1 + n) % n] + nz[i] * 2 + nz[(i + 1) % n];
        const len = Math.hypot(x, z) || 1;
        sx[i] = x / len; sz[i] = z / len;
      }
      nx.set(sx); nz.set(sz);
    }
    frames.push({ loop, ys, nx, nz });
  }
  return frames;
}

function cliffs(M, grid, raw, cols, look) {
  const pos = [], col = [], idx = [];
  const tint = new T.Color(look.glow);
  const stone = (y, lip) => {
    const t = Math.max(0, Math.min(1, (y + 2.2) / 7.4));
    const strata = 0.5 + 0.5 * Math.sin(y * 2.1);
    const deep = mix([0.34, 0.22, 0.16], [0.56, 0.38, 0.24], t);
    const face = mix(deep, [0.74, 0.56, 0.36], Math.pow(t, 1.1));
    const banded = mix(face, [0.4, 0.22, 0.18], strata * 0.22);
    const shown = lip ? mix(banded, [tint.r, tint.g * 0.7, tint.b * 0.45], 0.18) : banded;
    const c = new T.Color();
    c.setRGB(shown[0], shown[1], shown[2], T.SRGBColorSpace);
    return [c.r, c.g, c.b];
  };
  const push = (x, y, z, lip) => {
    const i = pos.length / 3;
    pos.push(x, y, z);
    const rgb = stone(y, lip);
    col.push(rgb[0], rgb[1], rgb[2]);
    return i;
  };
  for (const { loop, ys, nx, nz } of coastFrame(M, grid, raw, cols)) {
    const n = loop.length;
    const rings = [[], [], [], []];
    for (let i = 0; i < n; i++) {
      const a = loop[i];
      const y = Math.max(0.85, ys[i]);
      const wx = (a[0] - M.W / 2) * CELL, wz = (a[1] - M.H / 2) * CELL;
      const profile = [
        [-0.04, y - 0.02, true],
        [0.08, y - 0.42, true],
        [0.16, 0.12, false],
        [0.28, -3.15, false],
      ];
      for (let r = 0; r < profile.length; r++) {
        const [out, yy, lip] = profile[r];
        rings[r].push(push(wx + nx[i] * out, yy, wz + nz[i] * out, lip));
      }
    }
    for (let r = 0; r < rings.length - 1; r++) for (let i = 0; i < n; i++) {
      const j = (i + 1) % n;
      idx.push(rings[r][i], rings[r + 1][i], rings[r][j], rings[r][j], rings[r + 1][i], rings[r + 1][j]);
    }
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3));
  geo.setAttribute('color', new T.Float32BufferAttribute(col, 3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  return new T.Mesh(geo, new T.MeshStandardMaterial({
    vertexColors: true, roughness: 0.9, metalness: 0.02, side: T.DoubleSide,
  }));
}

function foam(M, grid) {
  const pos = [], idx = [];
  const dummy = new Float32Array((M.W + 1) * (M.H + 1));
  for (const { loop, nx, nz } of coastFrame(M, grid, dummy, M.W + 1)) {
    const n = loop.length, base = pos.length / 3;
    for (let i = 0; i < n; i++) {
      const a = loop[i];
      const wx = (a[0] - M.W / 2) * CELL, wz = (a[1] - M.H / 2) * CELL;
      pos.push(wx + nx[i] * 0.15, -1.42, wz + nz[i] * 0.15);
      pos.push(wx + nx[i] * 1.35, -1.62, wz + nz[i] * 1.35);
    }
    for (let i = 0; i < n; i++) {
      const j = (i + 1) % n;
      const a = base + i * 2, b = base + j * 2;
      idx.push(a, b, b + 1, a, b + 1, a + 1);
    }
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3));
  geo.setIndex(idx);
  return new T.Mesh(geo, new T.MeshBasicMaterial({
    color: 0xe7fbff, transparent: true, opacity: 0.42, depthWrite: false, side: T.DoubleSide,
  }));
}

function jewel(color, extra = {}) {
  return new T.MeshStandardMaterial({
    color, roughness: 0.34, metalness: 0.28, side: T.DoubleSide,
    emissive: color, emissiveIntensity: 0.14,
    ...extra,
  });
}

function mergePainted(parts, map) {
  const pos = [], col = [], nor = [], uv = [];
  for (const part of parts) {
    const geo = part.geo.index ? part.geo.toNonIndexed() : part.geo;
    if (!geo.attributes.normal) geo.computeVertexNormals();
    const p = geo.attributes.position, n = geo.attributes.normal, t = geo.attributes.uv;
    const tint = new T.Color(part.hue);
    for (let i = 0; i < p.count; i++) {
      pos.push(p.getX(i), p.getY(i), p.getZ(i));
      nor.push(n.getX(i), n.getY(i), n.getZ(i));
      col.push(tint.r, tint.g, tint.b);
      uv.push(t ? t.getX(i) : 0.5, t ? t.getY(i) : 0.5);
    }
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3));
  geo.setAttribute('normal', new T.Float32BufferAttribute(nor, 3));
  geo.setAttribute('color', new T.Float32BufferAttribute(col, 3));
  geo.setAttribute('uv', new T.Float32BufferAttribute(uv, 2));
  return new T.Mesh(geo, jewel(0xffffff, {
    vertexColors: true, map: map || featherTex(), roughness: 0.38, metalness: 0.18,
    emissive: 0x3a2410, emissiveIntensity: 0.06,
  }));
}

function placeFeather(len, wide, hue, x, y, z, rx, ry, rz) {
  const geo = featherGeo(len, wide);
  geo.rotateX(-Math.PI / 2);
  const obj = new T.Object3D();
  obj.position.set(x, y, z);
  obj.rotation.set(rx, ry, rz);
  obj.updateMatrix();
  geo.applyMatrix4(obj.matrix);
  return { geo, hue };
}

let FEATHER_TEX = null;
function featherTex() {
  if (FEATHER_TEX) return FEATHER_TEX;
  const cv = document.createElement('canvas');
  cv.width = 256; cv.height = 512;
  const g = cv.getContext('2d');
  const grd = g.createLinearGradient(0, 0, 0, 512);
  grd.addColorStop(0, '#fff6e4');
  grd.addColorStop(0.35, '#f0d2a0');
  grd.addColorStop(0.75, '#d8a468');
  grd.addColorStop(1, '#b87840');
  g.fillStyle = grd;
  g.fillRect(0, 0, 256, 512);
  g.strokeStyle = '#6a3e22aa';
  g.lineWidth = 4;
  g.beginPath(); g.moveTo(128, 8); g.lineTo(128, 500); g.stroke();
  g.strokeStyle = '#fff4d8cc';
  g.lineWidth = 1.6;
  g.beginPath(); g.moveTo(128, 8); g.lineTo(128, 500); g.stroke();
  for (let y = 16; y < 500; y += 5) {
    const span = 22 + (y / 512) * 86;
    g.strokeStyle = y % 10 === 0 ? '#ffffff55' : '#7a4a2840';
    g.lineWidth = 1.2;
    g.beginPath(); g.moveTo(128, y); g.quadraticCurveTo(128 - span * 0.5, y + 7, 128 - span, y + 14); g.stroke();
    g.beginPath(); g.moveTo(128, y); g.quadraticCurveTo(128 + span * 0.5, y + 7, 128 + span, y + 14); g.stroke();
  }
  FEATHER_TEX = new T.CanvasTexture(cv);
  FEATHER_TEX.colorSpace = T.SRGBColorSpace;
  FEATHER_TEX.anisotropy = 8;
  return FEATHER_TEX;
}

let WING_TEX = null;
function wingTex() {
  if (WING_TEX) return WING_TEX;
  const cv = document.createElement('canvas');
  cv.width = 1024; cv.height = 512;
  const g = cv.getContext('2d');
  const grd = g.createLinearGradient(0, 0, 1024, 0);
  grd.addColorStop(0, '#f7e2b0');
  grd.addColorStop(0.4, '#e8b86a');
  grd.addColorStop(0.75, '#d49262');
  grd.addColorStop(1, '#c98478');
  g.fillStyle = grd;
  g.fillRect(0, 0, 1024, 512);
  const rows = [
    { y: 8, h: 78, n: 24, hue: ['#fbe8c0', '#f0cc90', '#e8b878', '#f3d7a4'] },
    { y: 70, h: 92, n: 22, hue: ['#f4d4a0', '#e8b070', '#7ec8c0', '#dca070'] },
    { y: 148, h: 108, n: 20, hue: ['#efc890', '#e0a060', '#e8a0b4', '#d49870'] },
    { y: 240, h: 128, n: 18, hue: ['#e8c078', '#d8a058', '#c9a8e0', '#c88868'] },
    { y: 348, h: 156, n: 16, hue: ['#f0c878', '#7ec8c4', '#e090b0', '#d8b070', '#f0d090'] },
  ];
  for (const row of rows) {
    for (let i = 0; i < row.n; i++) {
      const x = 16 + i * (1000 / row.n) + (row.y % 2) * 8;
      const w = 1000 / row.n * 0.72;
      g.fillStyle = row.hue[i % row.hue.length];
      g.beginPath();
      g.moveTo(x, row.y);
      g.quadraticCurveTo(x + w * 0.55, row.y + row.h * 0.35, x + w * 0.42, row.y + row.h);
      g.quadraticCurveTo(x + w * 0.2, row.y + row.h * 1.08, x, row.y + row.h * 0.92);
      g.quadraticCurveTo(x - w * 0.15, row.y + row.h * 0.4, x, row.y);
      g.fill();
      g.strokeStyle = '#6a3a1888';
      g.lineWidth = 1.6;
      g.stroke();
      g.strokeStyle = '#fff8e0aa';
      g.lineWidth = 1.5;
      g.beginPath(); g.moveTo(x + w * 0.18, row.y + 6); g.lineTo(x + w * 0.2, row.y + row.h * 0.86); g.stroke();
    }
  }
  const sheen = g.createLinearGradient(0, 0, 1024, 512);
  sheen.addColorStop(0, '#ffffff22');
  sheen.addColorStop(0.5, '#7ad7c818');
  sheen.addColorStop(1, '#ff8ad418');
  g.fillStyle = sheen;
  g.fillRect(0, 0, 1024, 512);
  WING_TEX = new T.CanvasTexture(cv);
  WING_TEX.colorSpace = T.SRGBColorSpace;
  WING_TEX.anisotropy = 8;
  return WING_TEX;
}

function featherGeo(len, wide) {
  const s = new T.Shape();
  s.moveTo(0, 0);
  s.bezierCurveTo(wide, len * 0.16, wide * 0.62, len * 0.58, wide * 0.12, len * 0.94);
  s.quadraticCurveTo(0, len * 1.04, -wide * 0.12, len * 0.94);
  s.bezierCurveTo(-wide * 0.62, len * 0.58, -wide, len * 0.16, 0, 0);
  const geo = new T.ShapeGeometry(s, 8);
  geo.computeBoundingBox();
  const bb = geo.boundingBox, uv = geo.attributes.uv, pos = geo.attributes.position;
  for (let i = 0; i < uv.count; i++) {
    const x = pos.getX(i), y = pos.getY(i);
    uv.setXY(i, (x - bb.min.x) / (bb.max.x - bb.min.x || 1), (y - bb.min.y) / (bb.max.y - bb.min.y || 1));
    const u = Math.max(0, Math.min(1, (y - bb.min.y) / (bb.max.y - bb.min.y || 1)));
    pos.setZ(i, Math.sin(u * Math.PI) * wide * 0.42 - Math.abs(x) * 0.04);
  }
  geo.computeVertexNormals();
  return geo;
}

function wingPoint(side, u, v) {
  const span = 0.22 + u * 4.55;
  const chord = 1.86 * (1 - u * 0.58) + 0.38;
  const sweep = u * u * 1.28;
  const arch = Math.sin(u * Math.PI) * 0.34 - u * u * 0.1;
  const camber = Math.sin(v * Math.PI) * 0.18 * (1 - u * 0.35);
  return {
    x: side * span,
    y: arch + camber - v * 0.04,
    z: 0.7 - sweep - v * chord,
    chord,
  };
}

function wingFoil(side, drop) {
  const NU = 36, NV = 12;
  const pos = [], uv = [], idx = [];
  for (let i = 0; i <= NU; i++) {
    const u = i / NU;
    for (let j = 0; j <= NV; j++) {
      const v = j / NV;
      const p = wingPoint(side, u, v);
      const thick = (1 - v) * 0.16 * (1 - u * 0.45);
      const scallop = v > 0.82 ? Math.sin(u * Math.PI * 14) * 0.07 * ((v - 0.82) / 0.18) : 0;
      pos.push(p.x, p.y - drop + (drop ? -thick : thick) - scallop * 0.15, p.z - scallop);
      uv.push(side > 0 ? u : 1 - u, 1 - v);
    }
  }
  for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) {
    const a = i * (NV + 1) + j, b = a + NV + 1;
    if (side > 0) idx.push(a, b, a + 1, b, b + 1, a + 1);
    else idx.push(a, a + 1, b, b, a + 1, b + 1);
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3));
  geo.setAttribute('uv', new T.Float32BufferAttribute(uv, 2));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  return geo;
}

function leadingEdge(side) {
  const pts = [];
  for (let i = 0; i <= 16; i++) {
    const p = wingPoint(side, i / 16, 0.02);
    pts.push(new T.Vector3(p.x, p.y + 0.02, p.z + 0.04));
  }
  const curve = new T.CatmullRomCurve3(pts);
  return new T.TubeGeometry(curve, 24, 0.055, 8, false);
}

function makeWing(side) {
  const wing = new T.Group();
  wing.position.set(0.26 * side, 0.1, 0.02);
  const skin = jewel(0xf3cc8a, {
    map: wingTex(), roughness: 0.36, metalness: 0.18, emissive: 0x6a3c14, emissiveIntensity: 0.12,
  });
  wing.add(new T.Mesh(wingFoil(side, 0), skin));
  wing.add(new T.Mesh(wingFoil(side, 0.12), jewel(0xffe6bc, {
    map: wingTex(), roughness: 0.48, metalness: 0.08, emissive: 0xd4a060, emissiveIntensity: 0.2,
  })));
  wing.add(new T.Mesh(leadingEdge(side), jewel(0xffe7b8, { roughness: 0.22, metalness: 0.46, emissive: 0xffc878, emissiveIntensity: 0.22 })));
  const plumage = [];
  const hues = [0xf6d48a, 0x7ed4cc, 0xf0a8c4, 0xe8c078, 0xc9b0ee, 0xffe6b8, 0x8ad8e4];
  for (let row = 0; row < 3; row++) for (let i = 0; i < 11; i++) {
    const u = 0.1 + i * 0.075;
    const v = 0.2 + row * 0.16;
    const p = wingPoint(side, u, v);
    plumage.push(placeFeather(
      0.42 + row * 0.12, 0.12, hues[(i + row) % hues.length],
      p.x, p.y + 0.06, p.z,
      -0.08, side * (0.08 + row * 0.04), side * 0.02
    ));
  }
  for (let i = 0; i < 14; i++) {
    const u = 0.05 + i * 0.048;
    const p = wingPoint(side, u, 0.98);
    plumage.push(placeFeather(
      1.05 + (1 - u) * 0.22, 0.15, hues[i % hues.length],
      p.x, p.y + 0.01, p.z + 0.04,
      0.12, side * (0.18 + u * 0.16), side * 0.03
    ));
  }
  for (let i = 0; i < 8; i++) {
    const u = 0.7 + i * 0.038;
    const p = wingPoint(side, Math.min(0.99, u), 0.8);
    plumage.push(placeFeather(
      1.45 + i * 0.08, 0.14, hues[(i + 2) % hues.length],
      p.x, p.y + 0.02, p.z + 0.02,
      0.04, side * (0.42 + i * 0.05), side * 0.06
    ));
  }
  wing.add(mergePainted(plumage));
  return wing;
}

function hookedBeak() {
  const curve = new T.CatmullRomCurve3([
    new T.Vector3(0, 0.02, 0),
    new T.Vector3(0, -0.01, 0.2),
    new T.Vector3(0, -0.08, 0.38),
    new T.Vector3(0, -0.18, 0.48),
  ]);
  const pos = [], nor = [], uv = [], idx = [];
  const segs = 14, rad = 8;
  for (let i = 0; i <= segs; i++) {
    const t = i / segs;
    const p = curve.getPoint(t);
    const tangent = curve.getTangent(t).normalize();
    const side = new T.Vector3(1, 0, 0);
    const up = new T.Vector3().crossVectors(side, tangent).normalize();
    const r = 0.075 * (1 - t) + 0.012;
    for (let k = 0; k <= rad; k++) {
      const a = (k / rad) * Math.PI * 2;
      const nx = Math.cos(a), ny = Math.sin(a);
      pos.push(p.x + nx * r, p.y + up.y * ny * r * 0.72, p.z + up.z * ny * r * 0.72);
      nor.push(nx, ny, 0);
      uv.push(k / rad, t);
    }
  }
  for (let i = 0; i < segs; i++) for (let k = 0; k < rad; k++) {
    const a = i * (rad + 1) + k, b = a + rad + 1;
    idx.push(a, b, a + 1, b, b + 1, a + 1);
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3));
  geo.setAttribute('normal', new T.Float32BufferAttribute(nor, 3));
  geo.setAttribute('uv', new T.Float32BufferAttribute(uv, 2));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  return geo;
}

function simurgh() {
  const bird = new T.Group();
  const gold = jewel(0xf0c06a, { roughness: 0.38, metalness: 0.22, emissive: 0x8a5420, emissiveIntensity: 0.18 });
  const cream = jewel(0xfff0d4, { roughness: 0.4, metalness: 0.08, emissive: 0xffe2b0, emissiveIntensity: 0.12 });
  const profile = [
    [0.03, -1.42], [0.18, -1.16], [0.4, -0.82], [0.62, -0.36], [0.74, 0.06],
    [0.7, 0.4], [0.52, 0.72], [0.32, 0.98], [0.15, 1.16], [0.04, 1.24],
  ];
  const body = new T.Mesh(new T.LatheGeometry(profile.map(([r, y]) => new T.Vector2(r, y)), 36), gold);
  body.rotation.x = Math.PI / 2;
  bird.add(body);
  const breast = new T.Mesh(new T.SphereGeometry(0.5, 22, 16), cream);
  breast.scale.set(0.96, 0.78, 1.2);
  breast.position.set(0, -0.22, 0.2);
  bird.add(breast);
  const mantle = [];
  const mantleHues = [0xf6d48a, 0xe8b45c, 0x7ed4cc, 0xf0a8c4, 0xffe6b8, 0xc9b0ee];
  for (let row = 0; row < 8; row++) for (let i = 0; i < 15; i++) {
    const u = i / 14;
    mantle.push(placeFeather(
      0.62 + row * 0.06, 0.16, mantleHues[(i + row) % mantleHues.length],
      (u - 0.5) * (0.98 - row * 0.03), 0.58 - row * 0.02, 0.58 - row * 0.2,
      -0.08, (u - 0.5) * 0.35, (u - 0.5) * 0.7
    ));
  }
  for (let row = 0; row < 5; row++) for (let i = 0; i < 9; i++) {
    const a = (i / 8) * Math.PI - Math.PI / 2;
    mantle.push(placeFeather(
      0.34 + row * 0.04, 0.1, mantleHues[(i + row + 2) % mantleHues.length],
      Math.sin(a) * (0.5 - row * 0.03), -0.18 - row * 0.04, 0.28 - row * 0.2,
      0.7, a * 0.4, Math.sin(a) * 0.3
    ));
  }
  bird.add(mergePainted(mantle));
  const neckCurve = new T.CatmullRomCurve3([
    new T.Vector3(0, 0.18, 0.74),
    new T.Vector3(0, 0.46, 1.04),
    new T.Vector3(0, 0.74, 1.26),
    new T.Vector3(0, 0.94, 1.42),
  ]);
  const neckPos = [], neckIdx = [];
  const neckSegs = 18, neckRad = 14;
  for (let i = 0; i <= neckSegs; i++) {
    const t = i / neckSegs;
    const p = neckCurve.getPoint(t);
    const tangent = neckCurve.getTangent(t).normalize();
    const side = new T.Vector3(1, 0, 0);
    const up = new T.Vector3().crossVectors(side, tangent).normalize();
    const r = 0.22 * (1 - t) + 0.12;
    for (let k = 0; k <= neckRad; k++) {
      const a = (k / neckRad) * Math.PI * 2;
      neckPos.push(p.x + Math.cos(a) * r, p.y + up.y * Math.sin(a) * r * 0.9, p.z + up.z * Math.sin(a) * r * 0.9);
    }
  }
  for (let i = 0; i < neckSegs; i++) for (let k = 0; k < neckRad; k++) {
    const a = i * (neckRad + 1) + k, b = a + neckRad + 1;
    neckIdx.push(a, b, a + 1, b, b + 1, a + 1);
  }
  const neckGeo = new T.BufferGeometry();
  neckGeo.setAttribute('position', new T.Float32BufferAttribute(neckPos, 3));
  neckGeo.setIndex(neckIdx);
  neckGeo.computeVertexNormals();
  bird.add(new T.Mesh(neckGeo, gold));
  const ruff = [];
  for (let i = 0; i < 14; i++) {
    const u = i / 13;
    ruff.push(placeFeather(0.36, 0.11, i % 2 ? 0xffe6bc : 0xf0c878, (u - 0.5) * 0.48, 0.2, 0.64, -0.8, 0, (u - 0.5) * 0.55));
  }
  bird.add(mergePainted(ruff));
  const head = new T.Mesh(new T.SphereGeometry(0.26, 22, 16), gold);
  head.scale.set(0.9, 0.84, 1.32);
  head.position.set(0, 1.0, 1.56);
  bird.add(head);
  const cheek = new T.Mesh(new T.SphereGeometry(0.18, 16, 12), cream);
  cheek.scale.set(1.22, 0.74, 0.98);
  cheek.position.set(0, 0.92, 1.62);
  bird.add(cheek);
  const nape = [];
  for (let i = 0; i < 9; i++) {
    const d = i - 4;
    nape.push(placeFeather(0.48, 0.1, i % 2 ? 0xf0c06a : 0xffe0a4, d * 0.05, 0.02, 0.02, 0.35, 0, d * 0.14));
  }
  const napeGroup = mergePainted(nape);
  napeGroup.position.set(0, 1.04, 1.42);
  bird.add(napeGroup);
  const beak = new T.Mesh(hookedBeak(), jewel(0xffe2a4, { roughness: 0.22, metalness: 0.48, emissive: 0xffc878, emissiveIntensity: 0.18 }));
  beak.position.set(0, 0.96, 1.76);
  bird.add(beak);
  const eyeM = new T.MeshStandardMaterial({ color: 0x140e0a, roughness: 0.1, metalness: 0.2, emissive: 0x3a2810, emissiveIntensity: 0.25 });
  const irisM = new T.MeshStandardMaterial({ color: 0xffc44a, roughness: 0.16, metalness: 0.35, emissive: 0xffb020, emissiveIntensity: 0.55 });
  for (const s of [-1, 1]) {
    const iris = new T.Mesh(new T.SphereGeometry(0.052, 12, 10), irisM);
    iris.position.set(0.17 * s, 1.02, 1.66);
    bird.add(iris);
    const eye = new T.Mesh(new T.SphereGeometry(0.028, 10, 8), eyeM);
    eye.position.set(0.198 * s, 1.02, 1.69);
    bird.add(eye);
  }
  const crest = new T.Group();
  crest.position.set(0, 1.18, 1.4);
  const crestHues = [0xf6d48a, 0x7ad8d0, 0xf0a0c0, 0xffe0a8, 0xc9b0ee, 0xf0d0a0, 0x8ad8e0, 0xf2b070, 0x9ad8e0, 0xe8c090, 0xd8a0e8];
  const crestParts = [];
  for (let i = 0; i < 13; i++) {
    const d = i - 6;
    crestParts.push(placeFeather(
      1.7 + (6 - Math.abs(d)) * 0.16, 0.24, crestHues[i % crestHues.length],
      d * 0.03, 0, 0.02,
      1.38, d * 0.15, 0
    ));
  }
  crest.add(mergePainted(crestParts));
  bird.add(crest);
  const wings = [makeWing(-1), makeWing(1)];
  bird.add(wings[0], wings[1]);
  const tail = new T.Group();
  tail.position.set(0, 0.0, -1.22);
  const tailHues = [0xf0c878, 0x7ed4cc, 0xffe0a4, 0xf0a8c4, 0xc9b0ee, 0xe0b070];
  const tailParts = [];
  for (let i = 0; i < 19; i++) {
    const mid = 9, d = Math.abs(i - mid);
    const len = 3.35 - d * 0.05;
    const yaw = (i - mid) * 0.125;
    const layer = (i % 2) * 0.035;
    tailParts.push(placeFeather(len, 0.28, tailHues[i % tailHues.length], 0, layer, 0, -0.18, yaw, (i - mid) * 0.01));
    if (d < 8) {
      const eye = new T.CircleGeometry(0.17, 18);
      const ring = new T.CircleGeometry(0.11, 16);
      const pupil = new T.CircleGeometry(0.05, 12);
      const spark = new T.CircleGeometry(0.022, 10);
      const holder = new T.Object3D();
      holder.position.set(Math.sin(yaw) * len * 0.8, 0.07 + layer, -Math.cos(yaw) * len * 0.8);
      holder.rotation.set(-Math.PI / 2 - 0.2, yaw, 0);
      holder.updateMatrix();
      eye.applyMatrix4(holder.matrix);
      ring.applyMatrix4(holder.matrix);
      pupil.applyMatrix4(holder.matrix);
      spark.applyMatrix4(holder.matrix);
      tailParts.push({ geo: eye, hue: i % 2 ? 0x2ec4d4 : 0xe060b0 });
      tailParts.push({ geo: ring, hue: 0xffe08a });
      tailParts.push({ geo: pupil, hue: 0x1a1028 });
      tailParts.push({ geo: spark, hue: 0xfff6d8 });
    }
  }
  tail.add(mergePainted(tailParts));
  bird.add(tail);
  const aura = new T.PointLight(0xffe0b8, 1.8, 22, 2);
  aura.position.set(0, 0.45, 0.2);
  bird.add(aura);
  bird.userData = { wings, tail, crest };
  bird.scale.setScalar(1.18);
  return bird;
}

function skyDome() {
  const mat = new T.ShaderMaterial({
    side: T.BackSide, depthWrite: false,
    uniforms: { uTime: { value: 0 }, uWarp: { value: 0 } },
    vertexShader: `varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `
      varying vec3 vP; uniform float uTime; uniform float uWarp;
      float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
      void main(){
        vec3 n = normalize(vP);
        float h = n.y * 0.5 + 0.5;
        vec3 zen = mix(vec3(0.04,0.02,0.12), vec3(0.22,0.06,0.34), 0.5 + 0.5*sin(uTime*0.05));
        vec3 hor = mix(vec3(0.98,0.52,0.38), vec3(0.38,0.7,0.95), 0.5 + 0.5*sin(uTime*0.04 + 1.1));
        vec3 mid = mix(vec3(0.62,0.22,0.62), vec3(0.18,0.4,0.7), 0.5 + 0.5*sin(uTime*0.035 + 2.0));
        vec3 col = mix(hor, mid, smoothstep(0.0, 0.36, h));
        col = mix(col, zen, smoothstep(0.3, 0.94, h));
        float band = sin(n.x*6.0 + uTime*0.28) * sin(n.z*4.5 - uTime*0.22);
        col += vec3(0.5,0.14,0.62) * smoothstep(0.05, 0.95, band) * (0.22 + uWarp*0.35);
        float aurora = sin(n.x*3.4 + n.y*8.0 + uTime*0.32) * cos(n.z*2.6 - uTime*0.2);
        col += vec3(0.16,0.9,0.72) * smoothstep(0.02, 1.0, aurora) * (0.46 + uWarp*0.3) * smoothstep(0.02, 0.8, h);
        col += vec3(0.95,0.38,0.72) * smoothstep(0.12, 1.0, sin(n.y*8.0 + n.x*2.4 + uTime*0.18)) * 0.28;
        vec3 sunDir = normalize(vec3(-0.4, 0.22, 0.62));
        float sun = pow(max(dot(n, sunDir), 0.0), 680.0);
        col += vec3(1.0, 0.9, 0.7) * sun * 0.85;
        col += vec3(1.0, 0.62, 0.38) * pow(max(dot(n, sunDir), 0.0), 28.0) * 0.12;
        col += vec3(0.72, 0.38, 0.85) * pow(max(dot(n, sunDir), 0.0), 6.0) * (0.05 + uWarp * 0.08);
        vec2 starUv = vec2(atan(n.z, n.x), n.y) * vec2(220.0, 140.0);
        vec2 starCell = floor(starUv);
        vec2 starF = fract(starUv) - 0.5;
        float stars = step(0.985, hash(starCell)) * smoothstep(0.22, 0.0, length(starF));
        col += stars * (0.55 + 0.35*sin(uTime*2.2 + starCell.x)) * smoothstep(0.18, 0.82, h);
        gl_FragColor = vec4(col, 1.0);
      }`,
  });
  return new T.Mesh(new T.SphereGeometry(900, 40, 24), mat);
}

function sea() {
  const mat = new T.ShaderMaterial({
    transparent: true,
    uniforms: { uTime: { value: 0 }, uWarp: { value: 0 }, uCam: { value: new T.Vector3() } },
    vertexShader: `
      varying vec2 vUv; varying vec3 vW; varying vec3 vN; uniform float uTime;
      void main(){
        vUv = uv;
        vec3 p = position;
        float wave = sin(p.x*0.028 + uTime*0.46) * 0.72 + cos(p.y*0.023 - uTime*0.34) * 0.54;
        wave += sin((p.x+p.y)*0.014 - uTime*0.2) * 0.38;
        wave += sin(p.x*0.061 - p.y*0.047 + uTime*0.7) * 0.16;
        p.z += wave;
        float dx = cos(p.x*0.028 + uTime*0.46) * 0.028 * 0.72 + cos((p.x+p.y)*0.014 - uTime*0.2) * 0.014 * 0.38 + cos(p.x*0.061 - p.y*0.047 + uTime*0.7) * 0.061 * 0.16;
        float dy = -sin(p.y*0.023 - uTime*0.34) * 0.023 * 0.54 + cos((p.x+p.y)*0.014 - uTime*0.2) * 0.014 * 0.38 - cos(p.x*0.061 - p.y*0.047 + uTime*0.7) * 0.047 * 0.16;
        vN = normalize(vec3(-dx, 1.0, -dy));
        vec4 w = modelMatrix * vec4(p, 1.0);
        vW = w.xyz;
        gl_Position = projectionMatrix * viewMatrix * w;
      }`,
    fragmentShader: `
      varying vec2 vUv; varying vec3 vW; varying vec3 vN;
      uniform float uTime; uniform float uWarp; uniform vec3 uCam;
      float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
      float noise(vec2 p){
        vec2 i = floor(p), f = fract(p);
        f = f*f*(3.0-2.0*f);
        float a = hash(i), b = hash(i+vec2(1.0,0.0)), c = hash(i+vec2(0.0,1.0)), d = hash(i+vec2(1.0,1.0));
        return mix(mix(a,b,f.x), mix(c,d,f.x), f.y);
      }
      float fbm(vec2 p){
        float v = 0.0, a = 0.5;
        for (int i = 0; i < 3; i++) { v += a * noise(p); p = p*2.07 + 13.7; a *= 0.5; }
        return v;
      }
      void main(){
        vec2 uv = vW.xz * 0.028;
        float drift = fbm(uv + vec2(uTime*0.035, -uTime*0.022));
        float swell = fbm(uv*1.8 + drift*1.6 + vec2(-uTime*0.03, uTime*0.024));
        float ribbon = fbm(uv*3.4 + vec2(uTime*0.05, -uTime*0.03) + swell);
        float lace = smoothstep(0.42, 0.78, ribbon) * smoothstep(0.92, 0.55, ribbon);
        vec3 deep = vec3(0.05,0.14,0.32), teal = vec3(0.08,0.52,0.58), rose = vec3(0.72,0.24,0.62), gold = vec3(0.92,0.62,0.32), violet = vec3(0.36,0.16,0.58);
        vec3 col = mix(deep, teal, 0.34 + 0.52*swell);
        col = mix(col, violet, 0.16 + 0.26*drift);
        col = mix(col, rose, 0.12 + 0.32*lace + uWarp*0.18);
        col = mix(col, gold, 0.05 + 0.16*smoothstep(0.55, 0.9, swell));
        vec3 view = normalize(uCam - vW);
        float fres = pow(1.0 - max(dot(view, normalize(vN)), 0.0), 2.4);
        col = mix(col, vec3(0.7,0.42,0.82), fres * 0.55);
        vec3 sun = normalize(vec3(-0.4, 0.42, 0.62));
        vec3 halfv = normalize(sun + view);
        float spec = pow(max(dot(normalize(vN), halfv), 0.0), 64.0);
        col += vec3(1.0, 0.88, 0.66) * spec * 0.22;
        float path = pow(max(dot(reflect(-view, normalize(vN)), sun), 0.0), 72.0);
        col += vec3(1.0, 0.72, 0.42) * path * 0.05;
        float glint = smoothstep(0.7, 0.94, fbm(vW.xz*0.11 + vec2(uTime*0.09, -uTime*0.06)));
        col += vec3(0.85, 0.95, 1.0) * glint * 0.16;
        float dist = length(vUv - 0.5);
        col = mix(col, vec3(0.46, 0.28, 0.58), smoothstep(0.36, 0.5, dist));
        float alpha = 0.98 * (1.0 - smoothstep(0.46, 0.5, dist));
        gl_FragColor = vec4(col, alpha);
      }`,
  });
  const mesh = new T.Mesh(new T.PlaneGeometry(1800, 1800, 64, 64), mat);
  mesh.rotation.x = -Math.PI / 2;
  mesh.position.y = -1.9;
  return mesh;
}

function moteTex() {
  const cv = document.createElement('canvas');
  cv.width = 64; cv.height = 64;
  const g = cv.getContext('2d');
  const grd = g.createRadialGradient(32, 32, 0, 32, 32, 30);
  grd.addColorStop(0, '#fff8e8');
  grd.addColorStop(0.35, '#ffe0a8aa');
  grd.addColorStop(1, '#ffe0a800');
  g.fillStyle = grd;
  g.fillRect(0, 0, 64, 64);
  const tex = new T.CanvasTexture(cv);
  tex.colorSpace = T.SRGBColorSpace;
  return tex;
}

function motes() {
  const N = 160, pos = new Float32Array(N * 3), col = new Float32Array(N * 3);
  const hues = [[1, 0.86, 0.55], [0.55, 0.95, 0.9], [1, 0.62, 0.82], [0.78, 0.7, 1]];
  for (let i = 0; i < N; i++) {
    pos[i * 3] = (hash(i, 1) - 0.5) * 38;
    pos[i * 3 + 1] = (hash(i, 2) - 0.45) * 14;
    pos[i * 3 + 2] = (hash(i, 3) - 0.5) * 38;
    col.set(hues[i % hues.length], i * 3);
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute('position', new T.BufferAttribute(pos, 3));
  geo.setAttribute('color', new T.BufferAttribute(col, 3));
  const pts = new T.Points(geo, new T.PointsMaterial({
    size: 0.34, map: moteTex(), vertexColors: true, transparent: true, opacity: 0.7,
    depthWrite: false, blending: T.AdditiveBlending, sizeAttenuation: true,
  }));
  pts.userData = { N };
  return pts;
}

function streaks() {
  const N = 140, pos = new Float32Array(N * 6), col = new Float32Array(N * 6);
  const hues = [[1, 0.82, 0.55], [0.72, 0.9, 1], [1, 0.55, 0.78], [0.62, 1, 0.86]];
  for (let i = 0; i < N; i++) {
    const h = hues[i % hues.length];
    for (let k = 0; k < 2; k++) col.set(h, (i * 2 + k) * 3);
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute('position', new T.BufferAttribute(pos, 3));
  geo.setAttribute('color', new T.BufferAttribute(col, 3));
  const lines = new T.LineSegments(geo, new T.LineBasicMaterial({
    vertexColors: true, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false,
  }));
  lines.userData = { N };
  return lines;
}

async function boot() {
  const canvas = $('sky');
  const renderer = new T.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance', preserveDrawingBuffer: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.25));
  renderer.setSize(innerWidth, innerHeight);
  renderer.outputColorSpace = T.SRGBColorSpace;
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.02;

  const scene = new T.Scene();
  scene.fog = new T.FogExp2(0x4a3568, 0.00072);
  const camera = new T.PerspectiveCamera(58, innerWidth / innerHeight, 0.1, 2400);
  const sky = skyDome(); scene.add(sky);
  const water = sea(); scene.add(water);
  scene.add(new T.HemisphereLight(0xffe4c8, 0x2a2048, 1.2));
  const sun = new T.DirectionalLight(0xffe2bc, 1.85);
  sun.position.set(-40, 70, 20);
  scene.add(sun);
  const rim = new T.DirectionalLight(0x8ad8ff, 0.55);
  rim.position.set(30, 18, -40);
  scene.add(rim);
  const fill = new T.DirectionalLight(0xffd0e8, 0.55);
  fill.position.set(8, -8, 18);
  scene.add(fill);
  try {
    const pmrem = new T.PMREMGenerator(renderer);
    const env = new T.Scene();
    env.add(skyDome());
    scene.environment = pmrem.fromScene(env, 0.04).texture;
  } catch (e) { /* lights still carry the bird */ }

  const islands = [];
  for (const look of MAPS_AT) {
    const M = await loadMap(look.file);
    const grid = decode(M);
    const isle = island(M, grid, look);
    scene.add(isle);
    islands.push(isle);
  }

  const bird = simurgh();
  scene.add(bird);
  const warpLines = streaks();
  scene.add(warpLines);
  const dust = motes();
  scene.add(dust);

  const state = {
    yaw: Math.PI, pitch: -0.12, roll: 0, lift: 0,
    speed: 1, flying: false,
    trick: null, trickT: 0,
    keys: new Set(),
    pos: new T.Vector3(-8, 30, -126),
  };
  state.yaw = 0;
  bird.position.copy(state.pos);

  const setSpeed = n => {
    state.speed = SPEEDS[n] ? n : 1;
    for (const b of $('speeds').children) b.setAttribute('aria-pressed', String(+b.dataset.speed === state.speed));
    document.body.classList.toggle('fast', state.speed >= 5);
    document.body.classList.toggle('warp', state.speed >= 10);
    say(state.speed === 1 ? 'Cruise' : state.speed + '× hyperspeed');
  };
  const startTrick = kind => {
    if (!state.flying || state.trick) return;
    state.trick = kind;
    state.trickT = 0;
    say({ loop: 'Loop', left: 'Barrel roll', right: 'Barrel roll', leaf: 'Falling leaf' }[kind]);
  };

  const take = () => {
    state.flying = true;
    $('veil').hidden = true;
    $('hud').hidden = false;
    canvas.focus?.();
  };
  $('take').onclick = take;
  let dragging = false, dragged = false;
  canvas.addEventListener('pointerdown', e => {
    if (!state.flying) return;
    dragging = true;
    dragged = false;
    canvas.setPointerCapture?.(e.pointerId);
  });
  canvas.addEventListener('pointerup', () => {
    if (!state.flying) return;
    const locked = document.pointerLockElement === canvas;
    dragging = false;
    if (!dragged && !locked) canvas.requestPointerLock?.();
  });
  canvas.addEventListener('pointercancel', () => { dragging = false; });
  $('speeds').onclick = e => { const n = +e.target.dataset.speed; if (n) setSpeed(n); };

  addEventListener('keydown', e => {
    if (e.repeat) return;
    state.keys.add(e.code);
    if (e.code === 'Digit1' || e.code === 'Numpad1') setSpeed(1);
    if (e.code === 'Digit2' || e.code === 'Numpad2') setSpeed(state.speed === 2 ? 1 : 2);
    if (e.code === 'Digit5' || e.code === 'Numpad5') setSpeed(state.speed === 5 ? 1 : 5);
    if (e.code === 'Digit0' || e.code === 'Numpad0') setSpeed(state.speed === 10 ? 1 : 10);
    if (e.code === 'KeyZ') startTrick('loop');
    if (e.code === 'KeyX') startTrick('left');
    if (e.code === 'KeyC') startTrick('right');
    if (e.code === 'KeyV') startTrick('leaf');
  });
  addEventListener('keyup', e => state.keys.delete(e.code));
  addEventListener('mousemove', e => {
    if (!state.flying) return;
    const locked = document.pointerLockElement === canvas;
    if (!locked && !dragging) return;
    if (Math.abs(e.movementX) + Math.abs(e.movementY) > 2) dragged = true;
    state.yaw -= e.movementX * 0.0022;
    state.pitch -= e.movementY * 0.0018;
    state.pitch = Math.max(-1.15, Math.min(1.05, state.pitch));
  });
  addEventListener('resize', () => {
    camera.aspect = innerWidth / innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(innerWidth, innerHeight);
  });

  const clock = new T.Clock();
  const forward = new T.Vector3(), up = new T.Vector3(0, 1, 0);
  const camPos = new T.Vector3(), lookAt = new T.Vector3(), right = new T.Vector3();
  const trickDur = { loop: 3.1, left: 2.3, right: 2.3, leaf: 3.0 };
  const birdUp = new T.Vector3();

  function nearest() {
    let best = islands[0], d = Infinity;
    for (const isle of islands) {
      const dx = state.pos.x - isle.position.x, dz = state.pos.z - isle.position.z;
      const n = dx * dx + dz * dz;
      if (n < d) { d = n; best = isle; }
    }
    return best;
  }

  function tick() {
    const raw = clock.getDelta();
    const dt = Math.min(0.25, raw);
    const t = clock.elapsedTime;
    sky.material.uniforms.uTime.value = t;
    water.material.uniforms.uTime.value = t;
    water.material.uniforms.uCam.value.copy(camera.position);
    const warp = state.speed >= 10 ? 1 : state.speed >= 5 ? 0.45 : state.speed >= 2 ? 0.15 : 0;
    sky.material.uniforms.uWarp.value = warp;
    water.material.uniforms.uWarp.value = warp;

    if (!state.flying && !calm) {
      state.pos.x = -8 + Math.sin(t * 0.12) * 2.4;
      state.pos.z = -126 + Math.cos(t * 0.12) * 2.4;
      state.pos.y = 30 + Math.sin(t * 0.4) * 0.45;
    }

    if (state.flying) {
      if (state.keys.has('KeyA') || state.keys.has('ArrowLeft')) state.yaw += 1.3 * dt;
      if (state.keys.has('KeyD') || state.keys.has('ArrowRight')) state.yaw -= 1.3 * dt;
      if (state.keys.has('KeyW') || state.keys.has('ArrowUp')) state.pitch += 0.9 * dt;
      if (state.keys.has('KeyS') || state.keys.has('ArrowDown')) state.pitch -= 0.9 * dt;
      else if (!state.trick) state.pitch += (0.02 - state.pitch) * Math.min(1, dt * 0.7);
      state.pitch = Math.max(-1.15, Math.min(1.05, state.pitch));
    }

    let trickPitch = 0, trickRoll = 0, trickYaw = 0, trickLift = 0;
    if (state.trick) {
      state.trickT += Math.min(0.5, raw);
      const u = Math.min(1, state.trickT / trickDur[state.trick]);
      const s = Math.sin(u * Math.PI);
      if (state.trick === 'loop') { trickPitch = u * Math.PI * 2; trickLift = Math.sin(u * Math.PI) * 11; }
      if (state.trick === 'left') trickRoll = -u * Math.PI * 2;
      if (state.trick === 'right') trickRoll = u * Math.PI * 2;
      if (state.trick === 'leaf') {
        trickRoll = Math.sin(u * Math.PI) * Math.PI;
        trickPitch = u < 0.45 ? -u * 1.6 : -0.72 + (u - 0.45) * 1.7;
        trickYaw = s * 0.7;
        trickLift = -Math.sin(u * Math.PI) * 5.2;
      }
      if (u >= 1) { state.trick = null; trickPitch = 0; trickRoll = 0; trickYaw = 0; trickLift = 0; }
    }
    state.lift += (trickLift - state.lift) * Math.min(1, dt * 8);

    const bank = T.MathUtils.clamp((state.keys.has('KeyA') || state.keys.has('ArrowLeft') ? 0.45 : 0) + (state.keys.has('KeyD') || state.keys.has('ArrowRight') ? -0.45 : 0), -0.6, 0.6);
    if (state.trick === 'left' || state.trick === 'right' || state.trick === 'leaf') state.roll = trickRoll;
    else {
      state.roll = Math.atan2(Math.sin(state.roll), Math.cos(state.roll));
      state.roll += (bank - state.roll) * Math.min(1, dt * 8);
    }

    const cy = Math.cos(state.yaw + trickYaw), sy = Math.sin(state.yaw + trickYaw);
    const cp = Math.cos(state.pitch), sp = Math.sin(state.pitch);
    forward.set(sy * cp, sp, cy * cp).normalize();

    const pace = CRUISE * state.speed * (state.flying ? 1 : 0);
    state.pos.addScaledVector(forward, pace * dt);
    state.pos.y = Math.max(16, Math.min(92, state.pos.y));
    const far = Math.hypot(state.pos.x, state.pos.z);
    if (far > 520) {
      state.yaw = Math.atan2(-state.pos.x, -state.pos.z);
      state.pos.x *= 520 / far;
      state.pos.z *= 520 / far;
    }
    sky.position.copy(state.pos);
    water.position.x = state.pos.x;
    water.position.z = state.pos.z;
    warpLines.position.copy(state.pos);

    bird.position.copy(state.pos);
    bird.position.y += state.lift;
    bird.rotation.set(0, 0, 0);
    bird.rotateY(state.yaw + trickYaw);
    bird.rotateX(-state.pitch - trickPitch);
    bird.rotateZ(state.roll);

    const flap = Math.sin(t * (calm ? 3.4 : 5.4 + state.speed * 0.45)) * (0.22 + state.speed * 0.012);
    bird.userData.wings[0].rotation.z = 0.06 + flap;
    bird.userData.wings[1].rotation.z = -0.06 - flap;
    bird.userData.wings[0].rotation.x = flap * 0.12;
    bird.userData.wings[1].rotation.x = flap * 0.12;
    bird.userData.tail.rotation.x = -0.06 + Math.sin(t * 2.1) * 0.04;
    bird.userData.crest.rotation.x = Math.sin(t * 2.6) * 0.05;

    const hereNow = nearest();
    const awayNow = Math.hypot(state.pos.x - hereNow.position.x, state.pos.z - hereNow.position.z);
    const near = Math.max(0, Math.min(1, 1 - (awayNow - hereNow.userData.reach * 0.45) / (hereNow.userData.reach * 1.05)));
    const back = (state.trick ? 16.8 : 15.6 + near * 3.4) + Math.min(1.6, (state.speed - 1) * 0.1);
    const high = (state.trick ? 5.6 : 5.6 + near * 2.6) + Math.min(0.6, (state.speed - 1) * 0.04);
    right.crossVectors(forward, up).normalize();
    if (state.trick === 'loop' || state.trick === 'leaf') {
      camPos.copy(state.pos).addScaledVector(right, 11.4).addScaledVector(up, 4.4).addScaledVector(forward, -12.2);
    } else if (state.trick === 'left' || state.trick === 'right') {
      camPos.copy(state.pos).addScaledVector(right, state.trick === 'left' ? -8.2 : 8.2).addScaledVector(up, 3.6).addScaledVector(forward, -13.4);
    } else {
      camPos.copy(state.pos).addScaledVector(forward, -back).addScaledVector(up, high);
    }
    camPos.y += state.lift * 0.55;
    if (!state.flying) {
      camPos.set(state.pos.x, state.pos.y + 5.6, state.pos.z - 21.5);
      camera.position.copy(camPos);
      lookAt.copy(state.pos).addScaledVector(forward, 7.2);
      lookAt.y -= 0.35;
      camera.up.set(0, 1, 0);
      camera.lookAt(lookAt);
    } else {
      if (state.speed >= 5 || state.trick) camera.position.copy(camPos);
      else camera.position.lerp(camPos, 1 - Math.pow(0.0008, dt));
      camera.position.y = Math.max(camera.position.y, 8.5);
      if (state.trick) {
        lookAt.copy(state.pos);
        lookAt.y += state.lift;
        birdUp.set(0, 1, 0).applyQuaternion(bird.quaternion);
        camera.up.copy(birdUp);
      } else {
        lookAt.copy(state.pos).addScaledVector(forward, 14 - near * 1.2);
        lookAt.y += state.lift - (9.2 + near * 2.4);
        camera.up.set(0, 1, 0);
      }
      camera.lookAt(lookAt);
    }
    camera.fov += ((56 + (state.speed - 1) * 1.7) - camera.fov) * Math.min(1, dt * 3);
    camera.updateProjectionMatrix();

    const lp = warpLines.geometry.attributes.position;
    const show = state.flying ? Math.max(0, (state.speed - 1) / 9) : 0;
    warpLines.material.opacity = show * 0.38;
    if (show > 0.02) {
      for (let i = 0; i < warpLines.userData.N; i++) {
        const a = hash(i, 2) * Math.PI * 2;
        const rad = 6 + hash(i, 3) * 16;
        const along = ((t * (14 + state.speed * 6) + i * 1.7) % 52) - 12;
        const x = Math.cos(a) * rad, y = Math.sin(a) * rad * 0.5;
        lp.setXYZ(i * 2, x, y, -along);
        lp.setXYZ(i * 2 + 1, x * 1.01, y * 1.01, -along - 1.6 - state.speed * 0.22);
      }
      lp.needsUpdate = true;
      warpLines.quaternion.copy(camera.quaternion);
    }

    for (const isle of islands) {
      isle.userData.glow.material.opacity = 0.05 + 0.03 * Math.sin(t * 1.3 + isle.position.x);
      const dx = state.pos.x - isle.position.x, dz = state.pos.z - isle.position.z;
      isle.userData.name.material.opacity = Math.hypot(dx, dz) < 110 ? 0.92 : 0.42;
    }

    const here = nearest();
    const away = Math.hypot(state.pos.x - here.position.x, state.pos.z - here.position.z);
    const over = away < here.userData.reach;
    $('where').querySelector('b').textContent = over ? here.userData.look.place : 'Open sea';
    $('where').querySelector('span').textContent = over ? here.userData.map.name : 'Toward ' + here.userData.look.place;
    canvas.dataset.speed = String(state.speed);
    canvas.dataset.trick = state.trick || '';
    canvas.dataset.roll = state.roll.toFixed(2);
    canvas.dataset.pitch = (state.pitch + trickPitch).toFixed(2);
    canvas.dataset.lift = state.lift.toFixed(2);
    canvas.dataset.flying = state.flying ? '1' : '0';
    canvas.dataset.yaw = state.yaw.toFixed(3);
    canvas.dataset.x = state.pos.x.toFixed(1);
    canvas.dataset.z = state.pos.z.toFixed(1);
    canvas.dataset.place = here.userData.look.place;
    canvas.dataset.over = over ? '1' : '0';

    dust.position.copy(state.pos);
    dust.rotation.y = t * 0.05;

    renderer.render(scene, camera);
    requestAnimationFrame(tick);
  }

  camera.position.set(-8, 35.6, -147);
  camera.lookAt(-8, 28.4, -110);
  tick();
}

boot().catch(err => {
  $('veil').hidden = false;
  $('veil').querySelector('.lede').textContent = 'The maps could not be opened. ' + err.message;
});
