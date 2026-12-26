// Yew in the Middle East • the glazed brick, drawn in code: lions, bulls and dragons in low relief, rosettes and gold
// bands, laid over courses of blue brick. The animals follow the ones on the real gate and road in stance and colour;
// the drawing is our own. One picture is one face of a tower, at so many dots to the metre.
const { sin, cos, PI, floor, hypot, max, min, atan2 } = Math;
const hash = (a, b) => { const v = sin(a * 127.1 + b * 311.7) * 43758.5453; return v - floor(v); };

// A limb is a line of [x, y, half-width]: a smooth tapering shape through all of them.
function limb(x, pts) {
  const P = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const a = pts[max(0, i - 1)], b = pts[i], c = pts[i + 1], d = pts[min(pts.length - 1, i + 2)];
    for (let k = 0; k < 10; k++) { const t = k / 10; P.push(b.map((_, j) => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t))); }
  }
  P.push(pts.at(-1));
  const L = [], R = [];
  P.forEach(([px, py, w], i) => { const a = P[max(0, i - 1)], b = P[min(P.length - 1, i + 1)], t = atan2(b[1] - a[1], b[0] - a[0]) + PI / 2; L.push([px + cos(t) * w, py + sin(t) * w]); R.unshift([px - cos(t) * w, py - sin(t) * w]); });
  x.beginPath(); [...L, ...R].forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fill();
  for (const [px, py, w] of [P[0], P.at(-1)]) { x.beginPath(); x.arc(px, py, max(.1, w), 0, 7); x.fill(); }
}
const shape = (x, ...p) => { x.beginPath(); p.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fill(); };
const dot = (x, a, b, r) => { x.beginPath(); x.arc(a, b, r, 0, 7); x.fill(); };
const line = (x, w, ...p) => { x.lineWidth = w; x.lineCap = x.lineJoin = 'round'; x.beginPath(); p.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.stroke(); };

// Each animal stands in a box 100 wide and 66 high, walking to the right.
const BEASTS = {
  lion(x, C) {
    x.fillStyle = C.far;
    limb(x, [[27, 34, 6], [33, 44, 3.6], [29, 53, 2.6], [31, 61, 2.4], [37, 63, 2]]);
    limb(x, [[68, 36, 5], [65, 47, 3.4], [61, 56, 2.6], [59, 62, 2.4], [64, 63.4, 1.9]]);
    x.fillStyle = C.body;
    limb(x, [[18, 25, 2.2], [9, 28, 1.7], [5, 37, 1.5], [6, 46, 1.4], [3, 52, 1.5]]);
    limb(x, [[22, 28, 8.6], [35, 28, 8.6], [50, 29, 8.8], [64, 28, 10.4], [71, 26, 10]]);
    limb(x, [[21, 31, 8], [18, 42, 4.6], [12, 51, 2.9], [10, 60, 2.7], [16, 63, 2.1]]);
    limb(x, [[70, 33, 7], [74, 45, 4.4], [77, 54, 3], [80, 61, 2.8], [87, 63, 2.1]]);
    x.fillStyle = C.mane;
    limb(x, [[60, 24, 8], [68, 23, 12], [76, 20, 11.5], [80, 18, 9]]); limb(x, [[68, 33, 8], [74, 34, 6], [77, 38, 3]]);
    for (let i = 0; i < 8; i++) limb(x, [[62 + i * 2.2, 12 + (i % 2), 1.6], [58 + i * 2.4, 9.6 + (i % 2) * 1.6, .5]]);
    limb(x, [[4, 50, 2.6], [2.6, 56, 2.4], [4, 60, .8]]);
    x.fillStyle = C.body;
    limb(x, [[80, 17, 6.6], [87, 18, 4.8], [92, 18.6, 3.6]]); limb(x, [[82, 23, 3.6], [88, 26, 2.3], [91.4, 27, 1.6]]);
    dot(x, 76, 11.4, 2.5);
    x.fillStyle = x.strokeStyle = C.ink; limb(x, [[84, 22.4, .5], [89, 22.8, 1.7], [93.4, 23.2, 1.3]]); dot(x, 85.6, 15.6, 1); dot(x, 95, 17, 1.1);
    line(x, .7, [21, 36], [25, 31], [24, 25]); line(x, .7, [68, 38], [73, 33], [72, 27]); for (let i = 0; i < 4; i++) line(x, .5, [35 + i * 6, 34.4], [38 + i * 6, 35.4]);
    x.strokeStyle = C.lines; for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) line(x, .55, [60 + i * 3.3 + j, 15 + j * 5], [58.4 + i * 3.3 + j, 18 + j * 5]);
    x.fillStyle = C.white; shape(x, [88, 21.4], [89, 21.4], [88.6, 23]); shape(x, [91, 21.6], [92, 21.8], [91.5, 23.2]);
  },
  bull(x, C) {
    x.fillStyle = C.far;
    limb(x, [[25, 36, 5], [28, 46, 3], [26, 55, 2], [28, 61.5, 2]]); limb(x, [[66, 38, 4.4], [62, 48, 2.7], [61, 56, 1.9], [62, 61.5, 2]]);
    x.fillStyle = C.body;
    limb(x, [[15, 23, 1.6], [9, 29, 1.2], [8, 40, 1], [7, 49, 1]]);
    limb(x, [[20, 28, 9], [35, 30, 9.4], [50, 30, 10], [64, 27, 11.4], [73, 22, 9.4], [80, 17, 6.4]]);
    limb(x, [[19, 33, 7.6], [17, 45, 3.7], [12, 54, 2.2], [13, 61.5, 2.2]]); limb(x, [[69, 36, 6.4], [74, 47, 3.3], [77, 55, 2.1], [79, 61.5, 2.2]]);
    limb(x, [[81, 15, 6], [87, 20, 4.4], [92, 25, 3.2]]);
    x.fillStyle = C.mane; limb(x, [[7, 47, 1.6], [6, 53, 2.4], [7, 58, .8]]);
    limb(x, [[56, 17.4, 1.6], [66, 13.6, 2.4], [76, 9.6, 2.6], [83, 9, 2.4]]); limb(x, [[80, 24, 2.4], [76, 31, 3], [71, 38, 2.6]]);
    for (const [a, b] of [[62, 61.6], [28, 61.6], [13, 61.6], [79, 61.6]]) shape(x, [a - 2.4, b - 1.4], [a + 2.2, b - 1.4], [a + 3.6, b + 2.4], [a - 2.6, b + 2.4]);
    for (let i = 0; i < 9; i++) dot(x, 60 + i * 2.6, 17 - i * .8 + (i % 2) * 2.2, 1.2);
    x.fillStyle = C.gold; limb(x, [[84, 9, 1.8], [89, 4.6, 1.5], [95, 3, 1], [97.6, 5.6, .3]]);
    x.fillStyle = C.body; limb(x, [[79, 11, 1.6], [74.6, 13, 1.5], [72.6, 15.6, .6]]);
    x.fillStyle = x.strokeStyle = C.ink; dot(x, 85.4, 15.6, 1); dot(x, 93, 24.6, .8); line(x, .6, [89, 26.4], [93, 27.4]); line(x, .7, [20, 38], [25, 32], [24, 26]); line(x, .7, [66, 39], [71, 33], [69, 27]);
  },
  dragon(x, C) {
    // Mushussu: a scaled body, a snake's neck and head with a horn, a lion's paws before and an eagle's claws behind.
    x.fillStyle = C.far;
    limb(x, [[29, 38, 4.4], [33, 47, 2.4], [29, 55, 1.6], [31, 61, 1.6]]); limb(x, [[63, 38, 4], [60, 48, 2.6], [58, 57, 2], [58, 61.6, 2], [63, 63, 1.6]]);
    x.fillStyle = C.gold; for (const [a, b] of [[31, 61.4]]) for (const d of [-.5, .1, .7]) limb(x, [[a, b, 1.1], [a + 4 * cos(d), b + 2.4 * max(0, sin(d)) + 1, .5]]);
    x.fillStyle = C.body;
    limb(x, [[22, 30, 3], [13, 28, 2.4], [7, 20, 1.9], [7, 10, 1.4], [11, 4, .9], [14, 4.6, .4]]);
    limb(x, [[23, 32, 6.6], [36, 32.6, 6.4], [50, 32.6, 6.6], [64, 31, 7.6]]);
    limb(x, [[64, 29, 7], [72, 24, 5], [76, 16, 3.6], [78, 9, 3.2]]);
    limb(x, [[22, 35, 6], [21, 45, 3], [15, 53, 1.8], [16, 61, 1.8]]); limb(x, [[66, 35, 5.4], [71, 46, 3.3], [74, 55, 2.3], [76, 61.4, 2.3], [82.6, 63, 1.8]]);
    limb(x, [[78, 8, 3.5], [85, 9.6, 2.6], [91, 11.4, 1.8]]); limb(x, [[80, 11.6, 1.8], [86, 13.8, 1.2]]);
    x.fillStyle = C.gold; for (const d of [-.5, .1, .7]) limb(x, [[16, 61.4, 1.2], [16 + 4.4 * cos(d), 62.4 + 2 * max(0, sin(d)), .5]]);
    limb(x, [[79, 5.4, 1.1], [80.4, .8, .9], [83.4, -2, .4]]); limb(x, [[75.6, 6, 1.4], [73, 2.6, 1], [73.6, -.6, .4]]);
    limb(x, [[92, 12, .5], [97, 11, .4], [99, 12.6, .2]]); limb(x, [[92, 12, .5], [97, 14, .4], [98, 16, .2]]);
    for (let i = 0; i < 7; i++) limb(x, [[72.6 - i * .6 + (i > 3 ? -(i - 3) * 1.4 : 0), 8 + i * 3, 1.2], [69.4 - i * .6 + (i > 3 ? -(i - 3) * 1.4 : 0), 8.8 + i * 3, .4]]);
    x.strokeStyle = C.lines;      // scales
    for (let i = 0; i < 17; i++) for (let j = 0; j < 4; j++) { x.lineWidth = .5; x.beginPath(); x.arc(20 + i * 2.8 + (j % 2) * 1.4, 28.4 + j * 2.6, 1.5, .2, PI - .2); x.stroke(); }
    for (let i = 0; i < 8; i++) line(x, .6, [70 + i * .9, 25 - i * 2.4], [74.6 + i * .7, 26 - i * 2.4]);
    x.fillStyle = C.ink; dot(x, 82.4, 7.6, .9); line(x, .7, [21, 39], [25, 35], [24, 30]);
  },
};
const CREAM = { body: '#e9dcbd', far: '#bda983', mane: '#c98a2c', gold: '#e0a83a', ink: '#1d1c33', lines: '#a8894f', white: '#fbf4e2' };
const OCHRE = { body: '#d99a3a', far: '#a56d24', mane: '#1e5f74', gold: '#f0c765', ink: '#17182c', lines: '#8f5d1d', white: '#fbf4e2' };
const COATS = { lion: [CREAM, { ...CREAM, body: '#dfa646', far: '#a8742b', mane: '#e7dcc0', lines: '#9b7433' }], bull: [OCHRE, { ...OCHRE, body: '#ece0c4', far: '#b9a680', mane: '#2b6d86' }], dragon: [{ ...CREAM, mane: '#d39a35' }, CREAM] };

// Draws one animal, raised a little from the wall, its light from above. at the left foot corner; w is its length.
export function beast(x, kind, left, foot, w, turned = false, coat = 0) {
  const k = w / 100, W = Math.ceil(w * 1.1), H = Math.ceil(w * .78), make = colours => {
    const c = document.createElement('canvas'); c.width = W; c.height = H; const y = c.getContext('2d');
    if (turned) { y.translate(W, 0); y.scale(-1, 1); } y.translate(w * .05, w * .08); y.scale(k, k); BEASTS[kind](y, colours); return c;
  };
  const flat = v => ({ body: v, far: v, mane: v, gold: v, ink: v, lines: v, white: v }), dark = make(flat('#060c2c')), pale = make(flat('#f6efdc')), own = make(COATS[kind][coat]), X = left - w * .05, Y = foot - w * .08 - w * .64;
  x.save(); x.globalAlpha = .55; for (const d of [1.6, 1]) x.drawImage(dark, X + d * k, Y + 1.5 * d * k); x.globalAlpha = .8; x.drawImage(pale, X - .35 * k, Y - .5 * k); x.globalAlpha = 1; x.drawImage(own, X, Y);
  // Each brick was fired on its own, and no two came out alike.
  x.restore();
}
export function rosette(x, cx, cy, r) {
  x.fillStyle = '#f3ead2'; for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * PI; x.save(); x.translate(cx, cy); x.rotate(a); x.beginPath(); x.ellipse(r * .62, 0, r * .38, r * .17, 0, 0, 7); x.fill(); x.restore(); }
  x.fillStyle = '#e2a93b'; dot(x, cx, cy, r * .3); x.fillStyle = '#6b4313'; dot(x, cx, cy, r * .1);
}

// Blue brick, course on course. Lapis, cobalt, and here and there one that came out nearly green or nearly black.
export function glazedBrick(x, w, h, px) {
  const bh = .115 * px, bw = .34 * px;
  x.fillStyle = '#0c1a4d'; x.fillRect(0, 0, w, h);
  for (let j = 0; j * bh < h; j++) for (let i = -1; i * bw < w; i++) {
    const n = hash(i, j), m = hash(j, i + 40), v = .74 + .46 * n, odd = m > .955, g = m < .06;
    x.fillStyle = `rgb(${(odd ? 14 : g ? 24 : 26) * v | 0},${(odd ? 34 : g ? 92 : 62) * v | 0},${(odd ? 96 : g ? 142 : 158) * v | 0})`;
    x.fillRect(i * bw + (j % 2) * bw / 2 + .4, h - (j + 1) * bh + .4, bw - .8, bh - .8);
    if (n > .7) { x.fillStyle = 'rgba(150,190,255,.12)'; x.fillRect(i * bw + (j % 2) * bw / 2 + 1, h - (j + 1) * bh + .6, bw - 2, bh * .3); }
  }
}
// The joints of the courses run through the animals too.
export function joints(x, w, h, px, a = .3) {
  const bh = .115 * px, bw = .34 * px;
  x.fillStyle = `rgba(8,12,40,${a})`; for (let j = 0; j * bh < h; j++) { x.fillRect(0, h - j * bh - .5, w, 1); for (let i = 0; i * bw < w + bw; i++) x.fillRect(i * bw + (j % 2) * bw / 2 - .4, h - (j + 1) * bh, .9, bh); }
  for (let k = 0; k < w * h / 900; k++) { const v = hash(k, 3); x.fillStyle = v < .5 ? 'rgba(4,8,30,.16)' : 'rgba(255,240,210,.10)'; const j = floor(hash(k, 1) * h / bh), i = floor(hash(k, 2) * w / bw); x.fillRect(i * bw + (j % 2) * bw / 2, h - (j + 1) * bh, bw, bh); }
}
// Where each course of animals stands, in metres above the road.
export const ROWS = { lion: 2.5, bull: 6.9, dragon: 11.3, top: 15.4 };
// One face: w by h metres. turned: the animals walk to the left. half: only what fits beside the arch.
export function face(w, h, px, { turned = false, each = 1, skip = null } = {}) {
  const c = document.createElement('canvas'); c.width = Math.round(w * px); c.height = Math.round(h * px);
  const x = c.getContext('2d'), Y = m => c.height - m * px;
  glazedBrick(x, c.width, c.height, px);
  const band = (y, tall = .74) => {
    x.fillStyle = '#d99f34'; x.fillRect(0, Y(y + tall), c.width, .09 * px); x.fillRect(0, Y(y + .09), c.width, .09 * px); x.fillStyle = '#f3ead2'; x.fillRect(0, Y(y + tall + .07), c.width, .05 * px);
    x.fillStyle = '#0e1f5c'; x.fillRect(0, Y(y + tall - .09), c.width, (tall - .18) * px);
    const n = Math.max(1, Math.round(w / .86)); for (let i = 0; i < n; i++) rosette(x, (i + .5) * c.width / n, Y(y + tall / 2), .25 * px);
  };
  band(1.0); for (const y of [5.6, 10, 14.4]) if (y < h - 1) band(y);
  if (h > 17) band(h - 1.7);
  const long = Math.min(4.1, w * .9 / each);
  ['lion', 'bull', 'dragon'].forEach((k, j) => { if (ROWS[k] > h - 2) return; for (let i = 0; i < each; i++) { const at = (i + .5) * w / each - long / 2; if (skip && skip(at + long / 2, ROWS[k])) continue; beast(x, k, at * px, Y(ROWS[k]), long * px, turned, (i + j) % 2); } });
  joints(x, c.width, c.height, px);
  return c;
}
