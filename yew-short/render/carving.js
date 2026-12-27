// Kings cut into rock. A figure is drawn once in greys, each grey a height, and the stone is raised to match, so the
// light finds every fold and every wedge of the writing. The figures are ours, after the way Assyrian kings are shown
// on such panels: cap, beard, fringed robe, one hand raised to the signs of the gods. None is a copy of a real one.
import { V } from './build.js';
import * as T from '../../../yew/three.module.min.js';

const { PI, sin, cos, floor, max, min, abs } = Math, W = 300, H = 500, kept = new Map();
// Any picture in greys, pressed into stone. draw(g, w, h, grey) paints it; the numbers are how high each part stands.
export function press(mason, name, px, draw, w, h, deep, { cols = 60, rows = 60, soft = 1.1 } = {}) {
  if (!kept.has(name)) { const [a, b] = px, c = document.createElement('canvas'); c.width = a; c.height = b; const g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, a, b); draw(g, a, b, v => { g.fillStyle = g.strokeStyle = `rgb(${v},${v},${v})`; }); const e = document.createElement('canvas'); e.width = a; e.height = b; const q = e.getContext('2d', { willReadFrequently: true }); q.filter = `blur(${soft}px)`; q.drawImage(c, 0, 0); kept.set(name, [q.getImageData(0, 0, a, b).data, a, b]); }
  const [d, a, b] = kept.get(name), at = (u, v) => d[(min(b - 1, floor((1 - v) * b)) * a + min(a - 1, floor(u * a))) * 4] / 255;
  return mason.sheet(cols, rows, (i, j) => { const u = i / cols, v = j / rows, y = at(u, v), rim = i && j && i < cols && j < rows ? 1 : 0; return [V((u - .5) * w, v * h, rim * y * deep - .02), .62 + .42 * y]; });
}
// The same for glazed brick, where the picture has its own colours. draw paints on nothing; what it covers stands out.
// Hands back the picture itself, for stuff's pic, so that close up it is as sharp as it was painted.
export function glazed(mason, name, px, draw, w, h, deep, { cols = 40, rows = 60, fine = 4 } = {}) {
  if (!kept.has(name)) { const [a, b] = px, c = document.createElement('canvas'); c.width = a; c.height = b; const g = c.getContext('2d', { willReadFrequently: true }); draw(g, a, b); const e = document.createElement('canvas'); e.width = a; e.height = b; const q = e.getContext('2d', { willReadFrequently: true }); q.filter = 'blur(1.6px)'; q.drawImage(c, 0, 0); kept.set(name, [g.getImageData(0, 0, a, b).data, q.getImageData(0, 0, a, b).data, a, b]); }
  const [, f, a, b] = kept.get(name);
  mason.sheet(cols, rows, (i, j) => { const u = i / cols, v = j / rows, k = (min(b - 1, floor((1 - v) * b)) * a + min(a - 1, floor(u * a))) * 4, on = f[k + 3] / 255, l = (f[k] + f[k + 1] + f[k + 2]) / 765; return [V((u - .5) * w, v * h, (i && j && i < cols && j < rows ? on * (.75 + .4 * l) : 0) * deep), 1]; });
  const s = document.createElement('canvas'); s.width = a * fine; s.height = b * fine; const g = s.getContext('2d'); g.fillStyle = 'rgb(43,134,141)'; g.fillRect(0, 0, s.width, s.height); g.scale(fine, fine); draw(g, a, b);
  const map = new T.CanvasTexture(s); map.colorSpace = T.SRGBColorSpace; map.anisotropy = 8; return { name, map, w, h };
}
export function kingHeights(kind = 0) {
  if (kept.has(kind)) return kept.get(kind);
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true }), rnd = (i => () => { i = (i * 16807) % 2147483647; return i / 2147483647; })(77 + kind * 31);
  const grey = v => { g.fillStyle = g.strokeStyle = `rgb(${v},${v},${v})`; }, shape = (v, ...p) => { grey(v); g.beginPath(); p.forEach((q, i) => (q.length === 2 ? (i ? g.lineTo(...q) : g.moveTo(...q)) : q.length === 4 ? g.quadraticCurveTo(...q) : g.bezierCurveTo(...q))); g.closePath(); g.fill(); }, line = (v, w, ...p) => { grey(v); g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); p.forEach((q, i) => (q.length === 2 ? (i ? g.lineTo(...q) : g.moveTo(...q)) : g.quadraticCurveTo(...q))); g.stroke(); }, dot = (v, x, y, r) => { grey(v); g.beginPath(); g.arc(x, y, r, 0, 2 * PI); g.fill(); };
  // the face of the rock, and the sunk panel with its round head
  g.fillStyle = 'rgb(210,210,210)'; g.fillRect(0, 0, W, H); shape(60, [26, 478], [26, 120], [26, 22, 150, 22], [274, 22, 274, 120], [274, 478]);
  // robe: under-skirt to the ankle, then the shawl wound over it, each hem fringed
  shape(150, [104, 452], [112, 300], [112, 232], [178, 232], [190, 300], [200, 452]); shape(174, [100, 420], [106, 300], [108, 228], [184, 226], [192, 300], [172, 372], [140, 412]);
  for (let i = 0; i < 9; i++) line(132, 1.6, [112 + i * 8.6, 250 + i * 3], [104 + i * 9.6, 408 - i * 6]);
  for (let i = 0; i < 26; i++) line(196, 1.8, [106 + i * 3.7, 440], [105 + i * 3.8, 456]); line(196, 3, [104, 438], [200, 438]);
  for (let i = 0; i < 24; i++) { const u = i / 23, x = 102 + 90 * u, y = 420 - 118 * u ** 1.6; line(204, 1.8, [x, y - 4], [x + 5, y + 11]); } line(206, 3, [100, 416], [160, 392, 192, 300]);
  // feet in sandals
  shape(168, [112, 466], [112, 452], [134, 452], [150, 462], [152, 468]); shape(168, [160, 466], [160, 452], [182, 452], [200, 462], [202, 468]); line(120, 1.5, [112, 463], [150, 465]); line(120, 1.5, [160, 463], [200, 465]);
  // chest and belt
  shape(182, [106, 238], [100, 178], [112, 150, 140, 148], [182, 150, 188, 180], [184, 238]); for (const y of [224, 230, 236]) line(y === 230 ? 210 : 150, 3, [107, y], [184, y - 1]); for (const [x, s] of [[122, -1], [130, -1]]) { line(214, 5, [x, 214], [x + 6, 262]); dot(222, x, 212, 4.5); }
  for (let i = 0; i < 7; i++) line(156, 1.5, [112 + i * 11, 164 + (i % 2) * 2], [108 + i * 12, 218]);
  // the arm at his belt, holding a mace
  shape(206, [104, 168], [96, 206], [104, 232], [146, 236], [150, 222], [120, 214], [124, 176]); line(214, 5, [140, 180], [156, 286]); dot(224, 138, 172, 9); dot(216, 148, 229, 9);
  // the arm raised, the hand pointing
  shape(210, [166, 162], [184, 158], [214, 178], [232, 140], [246, 146], [226, 200], [214, 204], [172, 190]); shape(214, [230, 144], [232, 122], [240, 116], [248, 124], [247, 146]); line(216, 5, [238, 120], [246, 100]); line(176, 1.4, [236, 128], [246, 130]); for (const [x, y] of [[226, 160], [222, 168]]) line(228, 4, [x - 7, y - 4], [x + 8, y + 4]);
  // head: beard in rows of curls, hair on the neck, face, the tall cap with its point and hanging bands
  shape(200, [118, 140], [104, 150], [98, 132], [106, 96], [128, 90], [132, 140]); shape(206, [138, 122], [164, 122], [168, 150], [164, 186], [150, 194], [136, 186], [132, 150]);
  for (let y = 0; y < 8; y++) for (let x = 0; x < 5; x++) dot(y % 3 === 2 ? 178 : 226, 139 + x * 6.2 + (y % 2) * 2, 134 + y * 7.2, 2.6); for (let y = 0; y < 6; y++) for (let x = 0; x < 4; x++) dot(222, 105 + x * 6 + (y % 2) * 2, 102 + y * 7.4, 2.7);
  shape(198, [128, 88], [160, 88], [163, 100], [173, 112], [165, 116], [167, 122], [163, 126], [158, 134], [136, 134], [126, 110]); line(232, 3, [146, 99], [154, 96, 162, 99]); shape(230, [148, 106], [155, 101], [161, 105], [155, 109]); dot(170, 156, 105, 1.6); line(150, 1.6, [156, 122], [165, 122]); shape(214, [134, 100], [141, 98], [142, 112], [135, 114]);
  shape(216, [112, 90], [118, 56], [146, 54], [160, 90]); shape(222, [126, 56], [131, 34], [137, 56]); for (const [y, v] of [[88, 236], [80, 190], [68, 236]]) line(v, 4, [114 + (90 - y) * .16, y], [158 - (90 - y) * .4, y]); for (let i = 0; i < 6; i++) dot(188, 119 + i * 7, 74, 2.2); for (const x of [106, 112]) line(218, 4, [x + 8, 92], [x - 6, 128, x - 8, 172]);
  // the signs of the gods, over his hand
  const star = (x, y, r) => { for (let i = 0; i < 8; i++) shape(190, [x, y], [x + cos(i * PI / 4 - .16) * r * .5, y + sin(i * PI / 4 - .16) * r * .5], [x + cos(i * PI / 4) * r, y + sin(i * PI / 4) * r], [x + cos(i * PI / 4 + .16) * r * .5, y + sin(i * PI / 4 + .16) * r * .5]); dot(206, x, y, r * .3); };
  star(182, 60, 14); dot(190, 212, 76, 12); dot(60, 216, 71, 11); shape(190, [74, 78], [44, 70], [48, 82], [74, 90], [100, 82], [102, 70]); dot(208, 74, 80, 7.5); for (let i = -4; i <= 4; i++) if (i) line(120, 1, [74 + i * 6, 76], [74 + i * 6.6, 87]);
  // the writing. It runs straight across the robe, as it did, in rows ruled with a line.
  for (let row = 0; row < 13; row++) { const y = 262 + row * 14.6; const skip = row > 10 ? 60 : 0; g.globalAlpha = .9; line(row % 1 ? 90 : 84, .8, [36, y + 6.4], [264, y + 6.4]); for (let x = 38 + skip; x < 262; x += 5 + rnd() * 4.5) { if (rnd() < .10) { x += 3; continue; } const on = g.getImageData(floor(x), floor(y), 1, 1).data[0], v = max(12, on - 62), t = rnd(); if (t < .42) shape(v, [x - 1.9, y - 5], [x + 1.9, y - 5], [x + .4, y + 5], [x - .4, y + 5]); else if (t < .8) shape(v, [x - 2, y - 2], [x - 2, y + 2], [x + 6, y + .4], [x + 6, y - .4]); else shape(v, [x - 2.6, y], [x + 1.6, y - 3.6], [x + .4, y], [x + 1.6, y + 3.6]); } g.globalAlpha = 1; }
  // weather: chips along the edges, a crack
  if (kind) { const x = 60 + rnd() * 160; line(28, 2.2, [x, 40], [x + 24, 130], [x + 8, 210], [x + 40, 330], [x + 26, 478]); for (let i = 0; i < 26; i++) dot(70 + rnd() * 60, 30 + rnd() * 240, 60 + rnd() * 400, 1.5 + rnd() * 5); }
  // Rounded over: a small blur, then a wider one mixed in, so that edges are soft and bodies swell.
  const read = px => { const e = document.createElement('canvas'); e.width = W; e.height = H; const q = e.getContext('2d', { willReadFrequently: true }); q.filter = `blur(${px}px)`; q.drawImage(c, 0, 0); return q.getImageData(0, 0, W, H).data; }, a = read(.9), d = read(5), out = new Float32Array(W * H), dim = new Float32Array(W * H);
  for (let i = 0; i < W * H; i++) { out[i] = (a[i * 4] * .72 + d[i * 4] * .28) / 255; dim[i] = max(.42, min(1.12, .92 + (a[i * 4] - d[i * 4]) / 95)); }
  const got = { at: (u, v) => { const k = min(H - 1, floor((1 - v) * H)) * W + min(W - 1, floor(u * W)); return [out[k], dim[k]]; } }; kept.set(kind, got); return got;
}
// Raises one on a mason already set at(...) the middle of its foot, looking along +z. The rock's own face is at z = 0.
export function king(mason, w = 2.7, h = 4.5, deep = .22, kind = 0, fine = 1) {
  const k = kingHeights(kind), cols = floor(150 * fine), rows = floor(250 * fine);
  return mason.sheet(cols, rows, (i, j) => { const u = i / cols, v = j / rows, [y, s] = k.at(u, v), rim = min(1, min(u, 1 - u, v * 1.6, (1 - v) * 1.6) * 26); return [V((u - .5) * w, v * h, (y - .82) * deep * 1.25 - (1 - rim) * .10), s]; });
}
void abs;
