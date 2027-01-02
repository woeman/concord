// The picture behind Concord's first page: six drowned places standing in a ring, a storm turning over them, and one lamp,
// which is the player's. It keeps the same handles as the map it replaced (shell/relief.js), so the page asks for the same
// things: fit it to the free part of the page, light a game, look at a place, stop when a match begins.
// WebGL 2 with no library. Shapes come from build/sculpt.py, the painting is in paint.js, the weather of each place in WEATHER.
import * as G from './paint.js?v=east1';
import { EAST, leaves } from './east.js';

const HERE = new URL('./', import.meta.url);
// One entry for each place, in the order of the matches. far: how far back we stand. tall: the height of the eye. turn: how
// much the place is turned to us. mid: what the picture is centred on. home: where the lamp waits.
// top, low, glow: the storm, the sky under it, the break in it. sea, fog, key: the water, the haze, the last light and (from)
// where it comes from. fall: rain, snow or sand: [blown, falling, eddy, length]. drops: its colour.
const WEATHER = [
  { file: 'ur', kind: 0, far: 68, tall: 4.4, turn: .42, mid: [0, 7], home: [4, 6, 21], palms: [[-19, 20, 6.5], [-24, 12, 8.5], [25, 9, 7], [29, 2, 9], [-29, 3, 7.5]], reeds: 1,
    top: [0.014, 0.026, 0.056], low: [0.031, 0.053, 0.093], glow: [0.276, 0.134, 0.045], sea: [.010, .034, .058], fog: [0.014, 0.022, 0.036], key: [0.76, 0.4, 0.176], from: -.62, haze: 0.0048, wind: 1.35, fall: [7, 19, 0, 1.0], drops: [.55, .70, .95] },
  { file: 'shrine', kind: 1, far: 71, tall: 4.6, turn: .1, mid: [0, 10], home: [4, 5, 15], palms: [], reeds: .25,
    top: [0.032, 0.042, 0.054], low: [0.071, 0.093, 0.115], glow: [0.134, 0.179, 0.215], sea: [.012, .040, .050], fog: [0.039, 0.048, 0.059], key: [0.4, 0.528, 0.68], from: .5, haze: 0.0069, wind: 1.08, fall: [9, 4.2, .5, .07], drops: [1.1, 1.25, 1.45] },
  { file: 'treasury', kind: 2, far: 56, tall: 4.2, turn: -.32, mid: [0, 9], home: [1.5, 6, 15], palms: [], reeds: .15,
    top: [0.044, 0.018, 0.013], low: [0.105, 0.038, 0.021], glow: [0.424, 0.116, 0.027], sea: [.030, .022, .020], fog: [0.058, 0.023, 0.013], key: [0.96, 0.32, 0.112], from: .72, haze: 0.0058, wind: 1.55, fall: [21, 1.2, .8, .22], drops: [1.3, .62, .30] },
  { file: 'court', kind: 3, far: 60, tall: 4, turn: .36, mid: [-1, 9.5], home: [1, 7, 10], palms: [], reeds: .3,
    top: [0.027, 0.019, 0.05], low: [0.065, 0.043, 0.093], glow: [0.469, 0.205, 0.053], sea: [.006, .050, .056], fog: [0.028, 0.022, 0.042], key: [1., 0.528, 0.208], from: -.45, haze: 0.0047, wind: 1.28, fall: [6, 18, 0, .9], drops: [.75, .70, .95] },
  { file: 'ishtar', kind: 4, far: 56, tall: 4, turn: -.26, mid: [0, 9.5], home: [2, 6, 13], palms: [[-15, 11, 7.5], [-20, 14, 6], [18, 12, 8.5], [24, 9, 7], [-26, 6, 8]], reeds: .6,
    top: [0.01, 0.016, 0.068], low: [0.022, 0.034, 0.124], glow: [0.161, 0.098, 0.134], sea: [.006, .022, .072], fog: [0.01, 0.014, 0.044], key: [0.44, 0.4, 0.8], from: .58, haze: 0.0045, wind: 1.49, fall: [8, 20, 0, 1.1], drops: [.50, .62, 1.1] },
  { file: 'confluence', kind: 5, far: 54, tall: 3.6, turn: -.1, mid: [0, 5], home: [0, 5, 16], palms: [[-13, 6, 7], [-20, 4, 8.5], [18, 3, 7.5], [25, -2, 9], [12, -12, 9.5], [-6, -16, 9]], reeds: 2.2,
    top: [0.024, 0.037, 0.034], low: [0.062, 0.087, 0.073], glow: [0.179, 0.205, 0.134], sea: [.022, .048, .036], fog: [0.045, 0.062, 0.051], key: [0.496, 0.592, 0.4], from: -.3, haze: 0.0098, wind: 0.97, fall: [3, 12, 0, .5], drops: [.70, .95, .85] },
  ...EAST, // Dhiban, Palmyra, Megiddo: east.js
];
WEATHER.forEach((w, i) => { w.n ??= i + 1; w.fires ??= []; });
// The places stand in a ring, always 78 apart however many there are. slot: where in it a match's place is (Marib has none).
const ALL = WEATHER.length, R1 = 2 * Math.PI / ALL, RING = 39 / Math.sin(R1 / 2), slot = n => WEATHER.findIndex(w => w.n === n);
const lerp = (a, b, t) => a + (b - a) * t, mix = (a, b, t) => typeof a === 'number' ? lerp(a, b, t) : a.map((v, i) => lerp(v, b[i], t)), ease = t => t < .5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2, clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[r + 4] * b[c * 4 + 1] + a[r + 8] * b[c * 4 + 2] + a[r + 12] * b[c * 4 + 3]; return o; };
function invert(m) { // any 4 by 4
  const a = Array.from({ length: 4 }, (_, r) => [0, 1, 2, 3].map(c => m[c * 4 + r]).concat([0, 1, 2, 3].map(c => +(c === r))));
  for (let i = 0; i < 4; i++) { let p = i; for (let r = i + 1; r < 4; r++) if (Math.abs(a[r][i]) > Math.abs(a[p][i])) p = r; [a[i], a[p]] = [a[p], a[i]]; const d = a[i][i]; a[i] = a[i].map(v => v / d); for (let r = 0; r < 4; r++) if (r !== i) { const f = a[r][i]; a[r] = a[r].map((v, c) => v - f * a[i][c]); } }
  const o = new Float32Array(16); for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) o[c * 4 + r] = a[r][c + 4]; return o;
}
const seeded = s => () => (s = s * 16807 % 2147483647) / 2147483647;

export function makeFlood(canvas, { lit = {}, calm = false, order = ['vassalia', 'agora', 'yew'], places = [], first = 1, onlamp = null } = {}) {
  const gl = canvas.getContext('webgl2', { antialias: false, alpha: false, depth: false, powerPreference: 'high-performance' });
  if (!gl) return null;
  const deepColour = gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'); gl.getExtension('OES_texture_float_linear'); const hurry = gl.getExtension('KHR_parallel_shader_compile');
  // ================================================================ programs, compiled side by side where the browser can
  const progs = {};
  function program(name, vs, fs) {
    const p = gl.createProgram(), s = [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].map(([t, src]) => { const o = gl.createShader(t); gl.shaderSource(o, src); gl.compileShader(o); gl.attachShader(p, o); return o; });
    gl.linkProgram(p); progs[name] = { p, s, u: null, name };
  }
  function ready(name, wait) {
    const q = progs[name]; if (!q) return null; if (q.u) return q;
    if (!wait && hurry && !gl.getProgramParameter(q.p, hurry.COMPLETION_STATUS_KHR)) return null;
    if (!gl.getProgramParameter(q.p, gl.LINK_STATUS)) throw Error(name + ': ' + (q.s.map(o => gl.getShaderInfoLog(o)).join('') || gl.getProgramInfoLog(q.p)));
    q.u = {}; for (let i = 0, n = gl.getProgramParameter(q.p, gl.ACTIVE_UNIFORMS); i < n; i++) { const k = gl.getActiveUniform(q.p, i).name.replace('[0]', ''); q.u[k] = gl.getUniformLocation(q.p, k); } return q;
  }
  for (const [n, v, f] of [['sky', G.skyVS, G.skyFS], ['sea', G.seaVS, G.seaFS], ['fire', G.fireVS, G.fireFS], ['bowl', G.bowlVS, G.bowlFS], ['rain', G.rainVS, G.rainFS], ['reed', G.reedVS, G.reedFS], ['palm', G.palmVS, G.palmFS], ['leaf', G.leafVS, G.leafFS], ['bolt', G.boltVS, G.boltFS], ['blur', G.quadVS, G.blurFS], ['lens', G.quadVS, G.lensFS]]) program(n, v, f);

  // ================================================================ textures and shapes
  const texture = (target, set, min = gl.LINEAR, wrap = gl.CLAMP_TO_EDGE) => { const t = gl.createTexture(); gl.bindTexture(target, t); set?.(); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, min], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, wrap], [gl.TEXTURE_WRAP_T, wrap], ...target === gl.TEXTURE_3D ? [[gl.TEXTURE_WRAP_R, wrap]] : []]) gl.texParameteri(target, k, v); return t; };
  const bind = (unit, target, t) => { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(target, t); };
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  const grey = new Uint8Array([128, 128, 128, 128]), blank3 = texture(gl.TEXTURE_3D, () => gl.texImage3D(gl.TEXTURE_3D, 0, gl.R8, 1, 1, 1, 0, gl.RED, gl.UNSIGNED_BYTE, new Uint8Array([255])));
  let grain = texture(gl.TEXTURE_2D, () => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, grey)), beasts = texture(gl.TEXTURE_2D, () => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4))), mesha = beasts;
  const image = async f => createImageBitmap(await (await fetch(new URL(f, HERE))).blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }) /* not decode(): a page out of sight waits for ever on that */;
  const flat = (i) => { const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0); return x.getImageData(0, 0, c.width, c.height).data; };
  const mips = (n, data, fmt, inner, w, h_ = w) => texture(gl.TEXTURE_2D, () => { gl.texImage2D(gl.TEXTURE_2D, 0, inner, w, h_, 0, fmt, gl.UNSIGNED_BYTE, data); gl.generateMipmap(gl.TEXTURE_2D); const a = gl.getExtension('EXT_texture_filter_anisotropic'); if (a) gl.texParameteri(gl.TEXTURE_2D, a.TEXTURE_MAX_ANISOTROPY_EXT, 4); }, gl.LINEAR_MIPMAP_LINEAR, gl.REPEAT);
  const painted = Promise.all([
    // Retain the original three channels for the sea, weather and vegetation. The unused
    // alpha channel carries the generated damp clay material; no extra GPU sampler or pass.
    Promise.all([image('grain.webp'), image('stone-grain.webp').catch(() => null)]).then(([i, stone]) => {
      const d = flat(i), n = 512, m = stone?.width === n && stone?.height === n ? flat(stone) : null, o = new Uint8Array(n * n * 4);
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
        const p = (y * n + x) * 4;
        for (let k = 0; k < 3; k++) o[p + k] = d[((y + (k >> 1) * n) * 2 * n + x + (k & 1) * n) * 4];
        o[p + 3] = m ? m[p] : 128;
      }
      grain = mips(0, o, gl.RGBA, gl.RGBA8, n); stone?.close(); i.close();
    }),
    image('mesha.webp').then(i => { const d = flat(i), n = i.width * i.height, o = new Uint8Array(n); for (let k = 0; k < n; k++) o[k] = d[k * 4]; mesha = mips(0, o, gl.RED, gl.R8, i.width, i.height); }).catch(() => {}), // the writing at Dhiban
    image('beasts.webp').then(i => { const d = flat(i), o = new Uint8Array(512 * 512); for (let k = 0; k < o.length; k++) o[k] = d[k * 4]; beasts = mips(0, o, gl.RED, gl.R8, 512); }),
  ]);
  const buffer = (data, type = gl.ARRAY_BUFFER) => { const b = gl.createBuffer(); gl.bindBuffer(type, b); gl.bufferData(type, data, gl.STATIC_DRAW); return b; };
  function shape(parts, index) { // parts: [location, buffer data, size, type, normalised, once for each copy]
    const v = gl.createVertexArray(); gl.bindVertexArray(v); for (const [loc, data, n, type = gl.FLOAT, norm = false, each = 0] of parts) { buffer(data); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, n, type, norm, 0, 0); gl.vertexAttribDivisor(loc, each); }
    if (index) buffer(index, gl.ELEMENT_ARRAY_BUFFER); gl.bindVertexArray(null); return v;
  }
  async function carve(file) { // the other half of build/sculpt.py
    const r = await fetch(new URL(file + '.bin', HERE)); if (!r.ok) throw Error(file); let raw = new Uint8Array(await r.arrayBuffer());
    if (raw[0] === 31) raw = new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); // some servers open it on the way
    const n = new DataView(raw.buffer).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(raw.subarray(4, 4 + n))), V = h.v; let at = 4 + n; const take = k => raw.subarray(at, at += k);
    const P = new Int16Array(V * 4), N = new Int8Array(V * 4), A = new Uint8Array(N.buffer);
    for (let k = 0; k < 3; k++) { const b = take(V * 2); let s = 0; for (let i = 0; i < V; i++) { s += (b[i] | b[i + V] << 8) << 16 >> 16; P[i * 4 + k] = s; } }
    for (let k = 0; k < 3; k++) { const b = take(V); for (let i = 0; i < V; i++) A[i * 4 + k] = b[i]; }
    { const b = take(V); for (let i = 0; i < V; i++) N[i * 4 + 3] = b[i] >> 1; }
    const I = V > 65535 ? new Uint32Array(h.i) : new Uint16Array(h.i), b = take(h.i * 4); for (let i = 0, s = 0; i < h.i; i++) { s += b[i] | b[i + h.i] << 8 | b[i + 2 * h.i] << 16 | b[i + 3 * h.i] << 24; I[i] = s; }
    const [X, Y, Z] = h.size, F = new Uint8Array(take(X * Y * Z)); for (let i = 0; i < F.length; i++) if (i % X) F[i] += F[i - 1];
    return { h, P, N, I, F };
  }
  const things = {}; // what has been carved so far
  let lost = false;
  async function fetchThing(file, kind) {
    if (things[file]) return things[file].wait; const t = things[file] = { kind, seen: 0 }; program('stone' + kind, G.stoneVS, G.stoneFS(kind));
    return t.wait = carve(file).then(o => { if (lost) return; const [X, Y, Z] = o.h.size, b = o.h.box;
      Object.assign(t, { S: o.h.s, box: b, F: o.F, size: o.h.size, n: o.h.i, type: o.I instanceof Uint32Array ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT, vao: shape([[0, o.P, 4, gl.SHORT, true], [1, o.N, 4, gl.BYTE, true]], o.I), field: texture(gl.TEXTURE_3D, () => gl.texImage3D(gl.TEXTURE_3D, 0, gl.R8, X, Y, Z, 0, gl.RED, gl.UNSIGNED_BYTE, o.F)) }); if (still) once(); }).catch(() => { delete things[file]; });
  }
  // the sea: rings round the eye, close together near it
  const sea = (() => { const X = 150, Y = 210, v = [], i = []; for (let y = 0; y <= Y; y++) for (let x = 0; x <= X; x++) v.push(x / X, y / Y); for (let y = 0; y < Y; y++) for (let x = 0; x < X; x++) { const k = y * (X + 1) + x; i.push(k, k + 1, k + X + 1, k + 1, k + X + 2, k + X + 1); } return { v: shape([[0, new Float32Array(v), 2]], new Uint32Array(i)), n: i.length }; })();
  const strip = (nx, ny) => { const v = [], i = []; for (let y = 0; y <= ny; y++) for (let x = 0; x <= nx; x++) v.push(x / nx, y / ny); for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) { const k = y * (nx + 1) + x; i.push(k, k + 1, k + nx + 1, k + 1, k + nx + 2, k + nx + 1); } return [new Float32Array(v), new Uint16Array(i), i.length]; };
  const world = (i, [x, y, z]) => { const a = i * R1, t = a + WEATHER[i].turn, c = Math.cos(t), s = Math.sin(t); return [Math.sin(a) * RING + x * c + z * s, y, Math.cos(a) * RING - x * s + z * c]; };
  const model = i => { const [x, , z] = world(i, [0, 0, 0]), t = i * R1 + WEATHER[i].turn, c = Math.cos(t), s = Math.sin(t); return new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, x, 0, z, 1]); };
  const MODEL = WEATHER.map((_, i) => model(i)), BACK = MODEL.map(invert), MID = new Float32Array([1, 0, 0, 0, 0, .86, 0, 0, 0, 0, 1, 0, 0, -3, 0, 1]);
  // reeds and palms, planted once for each place
  const green = WEATHER.map((w, i) => {
    const r = seeded(77 + i * 31), b = [], c = [], a = i * R1, eye = [Math.sin(a) * (RING + w.far), Math.cos(a) * (RING + w.far)], side = [Math.cos(a), -Math.sin(a)], into = [-Math.sin(a), -Math.cos(a)];
    const put = (x, z, h, plume) => { b.push(x, -1.6, z, h + 1.6); c.push(.25 + r() * .75, .055 + r() * .05, r(), plume ? 1 : 0); };
    const clump = (cx, cz, n, spread, h) => { for (let k = 0; k < n; k++) { const q = Math.sqrt(r()) * spread, t = r() * 6.283; put(cx + Math.cos(t) * q, cz + Math.sin(t) * q, h * (.55 + .6 * r()), r() < .22); } };
    // one bank of them close to us on the right, so the picture has a near edge
    for (const [s, d, n, sp, h] of [[10.4, 17, 120, 1.7, 3.7], [14.5, 23, 110, 2.4, 3.9], [-17, 30, 60, 2.4, 3.1]]) clump(eye[0] + side[0] * s + into[0] * d, eye[1] + side[1] * s + into[1] * d, Math.round(n * Math.min(1, w.reeds + .1)), sp, h);
    for (let k = 0; k < 26 * w.reeds; k++) { const s = (r() < .5 ? -1 : 1) * (9 + r() * 24), z = 4 + r() * 24, [x, , y] = world(i, [s, 0, z]); clump(x, y, 26, 1.1 + r() * 1.6, 2.4 + r() * 1.7); }
    const pb = [], pc = []; for (const [x, z, h] of w.palms) { const [px, , pz] = world(i, [x, 0, z]), lean = .4 + r(); pb.push(px, h, pz, h + 3); pc.push(lean, 0, 0, 1); const n = 24; for (let k = 0; k < n; k++) { pb.push(px, h, pz, 0); pc.push(k * 2.4 + r() * .3, .95 - 1.15 * k / n + r() * .12, 2.3 + r() * .8, 0); } }
    const R = strip(1, 7), Q = strip(9, 4), K = strip(1, 1), lf = w.trees && leaves(w.trees, p => world(i, p), r);
    return { leaf: lf && { v: shape([[0, K[0], 2], [1, lf[0], 4, gl.FLOAT, false, 1], [2, lf[1], 4, gl.FLOAT, false, 1]], K[1]), n: K[2], k: lf[0].length / 4 },  reed: { v: shape([[0, R[0], 2], [1, new Float32Array(b), 4, gl.FLOAT, false, 1], [2, new Float32Array(c), 4, gl.FLOAT, false, 1]], R[1]), n: R[2], k: b.length / 4 }, palm: pb.length && { v: shape([[0, Q[0], 2], [1, new Float32Array(pb), 4, gl.FLOAT, false, 1], [2, new Float32Array(pc), 4, gl.FLOAT, false, 1]], Q[1]), n: Q[2], k: pb.length / 4 } };
  });
  const bowl = (() => { // a small clay bowl, turned on a wheel: its outside, its lip, its inside, and the pinched spout for the wick
    const prof = [[0, -.12], [.30, -.10], [.52, .02], [.63, .18], [.66, .30], [.62, .335], [.57, .30], [.50, .16], [.32, .06], [0, .03]], n = 36, P = [], N = [], I = [];
    prof.forEach(([r, y], j) => { const a = prof[Math.max(0, j - 1)], b = prof[Math.min(prof.length - 1, j + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); for (let k = 0; k <= n; k++) { const t = k / n * Math.PI * 2, sp = 1 + .42 * Math.exp(-((Math.atan2(Math.sin(t), Math.cos(t)) / .30) ** 2)) * Math.min(1, r / .5); P.push(Math.cos(t) * r * sp, y + (sp - 1) * .16, Math.sin(t) * r * sp); N.push(Math.cos(t) * dy / l, -dx / l, Math.sin(t) * dy / l); } });
    for (let j = 0; j < prof.length - 1; j++) for (let k = 0; k < n; k++) { const q = j * (n + 1) + k; I.push(q, q + n + 1, q + 1, q + 1, q + n + 1, q + n + 2); } return { v: shape([[0, new Float32Array(P), 3], [1, new Float32Array(N), 3]], new Uint16Array(I)), n: I.length };
  })();
  const DROPS = 1500, rain = (() => { const r = seeded(5), d = new Float32Array(DROPS * 4).map(() => r()); return shape([[0, d, 4, gl.FLOAT, false, 1]]); })(), none = gl.createVertexArray();
  const boltBuf = gl.createBuffer(), boltV = gl.createVertexArray(); gl.bindVertexArray(boltV); gl.bindBuffer(gl.ARRAY_BUFFER, boltBuf); gl.bufferData(gl.ARRAY_BUFFER, 4096 * 16, gl.DYNAMIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 0, 0); gl.bindVertexArray(null); let boltN = 0;

  // ================================================================ the pictures it is painted through
  let W = 0, H = 0, w = 0, h = 0, scale = 1, quality = 1, B = null;
  const target = (tw, th, { depth = false, multi = 0, half = true } = {}) => {
    const f = gl.createFramebuffer(), fmt = half && deepColour ? gl.RGBA16F : gl.RGBA8, bits = [f]; let tex = null; gl.bindFramebuffer(gl.FRAMEBUFFER, f);
    if (multi) { const c = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, c); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, multi, fmt, tw, th); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, c); bits.push(c); }
    else { tex = texture(gl.TEXTURE_2D, () => gl.texImage2D(gl.TEXTURE_2D, 0, fmt, tw, th, 0, gl.RGBA, fmt === gl.RGBA8 ? gl.UNSIGNED_BYTE : gl.HALF_FLOAT, null)); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0); }
    if (depth) { const d = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, d); multi ? gl.renderbufferStorageMultisample(gl.RENDERBUFFER, multi, gl.DEPTH_COMPONENT24, tw, th) : gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, tw, th); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, d); bits.push(d); }
    return { f, tex, w: tw, h: th, free() { gl.deleteFramebuffer(f); if (tex) gl.deleteTexture(tex); bits.slice(1).forEach(x => gl.deleteRenderbuffer(x)); } };
  };
  function build() {
    if (B) for (const t of Object.values(B)) t.free();
    scale = Math.min(devicePixelRatio || 1, 1.5, Math.sqrt(1.75e6 / Math.max(1, W * H))) * quality; w = Math.max(2, Math.round(W * scale)); h = Math.max(2, Math.round(H * scale)); canvas.width = w; canvas.height = h;
    const m = Math.min(4, gl.getParameter(gl.MAX_SAMPLES)), q = k => [Math.max(2, w >> k), Math.max(2, h >> k)];
    B = { main: target(w, h, { depth: true, multi: quality > .6 ? m : 2 }), pic: target(w, h), mirror: target(...q(quality > .6 ? 1 : 2), { depth: true }), a1: target(...q(2)), a2: target(...q(2)), b1: target(...q(4)), b2: target(...q(4)) };
  }

  // ================================================================ where we are, and what the weather is doing
  const idx = at => { let n = 0, d = 1e9; for (const p of places) { const i = slot(p.n), q = Math.hypot(p.at[0] - at[0], p.at[1] - at[1]); if (i >= 0 && q < d) { d = q; n = i; } } return n; };
  const at0 = Math.max(0, slot(first)), st = { turn: at0, from: at0, to: at0, t0: -1e9, near: 0, nearTo: 0, cx: .5, cy: .5, sx: 0, sy: 0, wide: 1, open: calm ? 1 : 0 };
  let odd = false, now = 0, still = false, raf = 0, last = 0, aimed = null, lamp = null, lampTo = null, lastAim = -1e9, busy = 0, count = 0, sum = 0, born = null;
  const want = { ...lit }, glow = Object.fromEntries(order.map(g => [g, lit[g] ? 1 : 0])), flash = { at: 6, x: [0, 0, 0], k: 0, big: false };
  const onTitle = () => canvas.parentElement?.id === 'title' && !canvas.parentElement.hidden;
  const wrap = k => ((k % ALL) + ALL) % ALL, nearest = () => wrap(Math.round(st.turn));
  function weather() { const a = wrap(Math.floor(st.turn)), b = (a + 1) % ALL, t = st.turn - Math.floor(st.turn), k = t * t * (3 - 2 * t), p = WEATHER[a], q = WEATHER[b], o = {}; for (const x of ['far', 'tall', 'top', 'low', 'glow', 'sea', 'fog', 'key', 'haze', 'wind', 'fall', 'drops', 'mid', 'from']) o[x] = mix(p[x], q[x], k); return o; }
  let cam = null;
  function rig() {
    const o = weather(), a = st.turn * R1, tall = H > W * 1.05, moving = clamp(1 - Math.abs((now - st.t0) / 3.2 * 2 - 1), 0, 1);
    const far = o.far * (tall ? 1.32 : 1) * lerp(1, .74, st.near) * lerp(1, 1.13, moving) * (1 + .30 * (1 - st.open)), T = now, bob = still ? 0 : 1, sn = Math.sin(a), cs = Math.cos(a), rad = RING + far, slide = Math.sin(T * .11) * .9 * bob;
    const base = [sn * rad + cs * slide, 0, cs * rad - sn * slide], eye = [base[0], o.tall + (Math.sin(T * .62) * .26 + Math.sin(T * .37 + 1) * .20) * bob + moving * 1.2, base[2]];
    const mid = [sn * RING, o.mid[1] * lerp(1, .92, st.near), cs * RING], f = mid.map((v, i) => v - eye[i]), l = Math.hypot(...f); f.forEach((_, i) => { f[i] /= l; });
    const roll = (Math.sin(T * .47) * .010 + Math.sin(T * .29 + 2) * .007) * bob; let r = [-f[2], 0, f[0]]; const rl = Math.hypot(...r); r = r.map(v => v / rl); let u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]];
    const c = Math.cos(roll), s = Math.sin(roll), r2 = r.map((v, i) => v * c + u[i] * s); u = u.map((v, i) => v * c - r[i] * s); r = r2;
    const V = [r[0], u[0], -f[0], 0, r[1], u[1], -f[1], 0, r[2], u[2], -f[2], 0, -(r[0] * eye[0] + r[1] * eye[1] + r[2] * eye[2]), -(u[0] * eye[0] + u[1] * eye[1] + u[2] * eye[2]), f[0] * eye[0] + f[1] * eye[1] + f[2] * eye[2], 1];
    const fy = 1 / Math.tan(.5 * (tall ? .80 : .60) / Math.min(1.15, Math.max(.72, st.wide))), n = .4, z = 1100, P = [fy * H / W, 0, 0, 0, 0, fy, 0, 0, -st.sx, -st.sy, (z + n) / (n - z), -1, 0, 0, 2 * z * n / (n - z), 0];
    // the bowls float at a set place in the picture, so they never hide behind words
    const flatF = [-sn, 0, -cs], flatR = [cs, 0, -sn], span = tall ? .62 : 1, bw = [[-7, 32], [-.6, 29], [6, 33]].map(([x, z], i) => { const d = z * lerp(1, .76, st.near); const q = x * span + Math.sin(T * .21 + i * 2.1) * .25 * bob, e = d + Math.sin(T * .17 + i) * .3 * bob; return [base[0] + flatR[0] * q + flatF[0] * e, 0, base[2] + flatR[2] * q + flatF[2] * e]; });
    const VP = mul(P, V); return { o, base, eye, VP, IV: invert(VP), f, r, u, look: [flatF[0], flatF[2]], bw, a };
  }
  const swell = p => { let y = 0; const w_ = cam.o.wind; for (const [i, [x, z, L, A]] of [[.80, .60, 43, .46], [.26, .97, 27, .30], [.98, -.17, 17, .19], [-.42, .91, 11, .115], [.71, -.70, 7.1, .065], [-.9, .43, 4.7, .036]].entries()) { const k = 6.2832 / L; y += A * w_ * Math.sin(k * (x * p[0] + z * p[2] - Math.sqrt(9.8 / k) * .62 * now) + i * 1.7); } return y; };
  const project = p => { const m = cam.VP, q = [0, 1, 3].map(r => m[r] * p[0] + m[r + 4] * p[1] + m[r + 8] * p[2] + m[r + 12]); return [(q[0] / q[2] * .5 + .5) * W, (.5 - q[1] / q[2] * .5) * H]; };
  // How far the stone is from a point in the world, from the same small field the shaders use.
  function dist(i, p) {
    const t = things[WEATHER[i].file]; if (!t?.F) return 9; const m = BACK[i], q = [0, 1, 2].map(r => m[r] * p[0] + m[r + 4] * p[1] + m[r + 8] * p[2] + m[r + 12]), g = q.map((v, k) => (v - t.box[k * 2]) / (t.box[k * 2 + 1] - t.box[k * 2]) * t.size[k] - .5);
    if (g.some((v, k) => v < 0 || v > t.size[k] - 1.01)) return 5; const [x, y, z] = g.map(Math.floor), [a, b, c] = [g[0] - x, g[1] - y, g[2] - z], [X, Y] = t.size, F = (i_, j, k) => t.F[(z + k) * X * Y + (y + j) * X + x + i_];
    return lerp(lerp(lerp(F(0, 0, 0), F(1, 0, 0), a), lerp(F(0, 1, 0), F(1, 1, 0), a), b), lerp(lerp(F(0, 0, 1), F(1, 0, 1), a), lerp(F(0, 1, 1), F(1, 1, 1), a), b), c) / 255 * 8 - 2;
  }
  // The lamp hangs a little in front of whatever the pointer is on: stone, or open water.
  function under(x, y) {
    const m = cam.IV, n = [x / W * 2 - 1, 1 - y / H * 2, 1, 1], q = [0, 1, 2, 3].map(r => m[r] * n[0] + m[r + 4] * n[1] + m[r + 8] * n[2] + m[r + 12]), d = [0, 1, 2].map(k => q[k] / q[3] - cam.eye[k]), l = Math.hypot(...d); d.forEach((_, k) => { d[k] /= l; });
    const i = nearest(); let t = 9; const top = cam.o.far * 1.25; for (let k = 0; k < 60 && t < top; k++) { const p = d.map((v, j) => cam.eye[j] + v * t), s = Math.min(dist(i, p), (p[1] - .2) / Math.max(.05, -d[1])); if (s < .15) break; t += Math.max(.2, s * .9); }
    t = Math.max(7, Math.min(t, top) - 4.4);
    // In the title, keep the light on the cursor's ray even near the water.
    // Shortening the ray retains its screen position; lifting y alone does not.
    if (onTitle() && d[1] < 0) t = Math.max(.5, Math.min(t, (cam.eye[1] - 1.9) / -d[1]));
    const p = d.map((v, j) => cam.eye[j] + v * t); if (!onTitle()) p[1] = Math.max(p[1], 1.9); return p;
  }
  // ---- lightning: one slow swell of light with a flutter in it, never a strobe
  function strike(big) {
    const a = st.turn * R1 + Math.PI + (big ? 0 : (Math.random() - .5) * 1.15), r = big ? 95 : 120 + Math.random() * 160, e = [cam.eye[0] + Math.sin(a) * (RING + r), 0, cam.eye[2] + Math.cos(a) * (RING + r)]; Object.assign(flash, { x: [e[0], 95, e[2]], k: 1, start: now, big, at: now + (big ? 13 : 8) + Math.random() * 9 }); const pts = [];
    const run = (p, q, k, deep) => { let line = [p, q]; for (let s = Math.hypot(...p.map((v, i) => v - q[i])) * .13; s > .6; s *= .52) line = line.flatMap((v, i) => i ? [line[i - 1].map((c, j) => (c + v[j]) / 2 + (Math.random() - .5) * s * 1.7), v] : [v]); for (const v of line) pts.push([...v, -k], [...v, k]); pts.push([...line.at(-1), 1e-6], [...line.at(-1), 1e-6]); if (deep) for (let i = 0; i < 4; i++) { const v = line[Math.floor(line.length * (.15 + Math.random() * .6))]; pts.push([...v, 1e-6], [...v, 1e-6]); run(v, [v[0] + (Math.random() - .5) * 60, v[1] * (.25 + Math.random() * .4), v[2] + (Math.random() - .5) * 40], k * .4, 0); } };
    if (!big) {
      if (onTitle()) {
        // A distant stepped leader and irregular abortive branches. Start/end padding
        // degenerates the strip between strands, preventing a triangular web.
        const fractal = (p, q, jag) => {
          let line = [p,q];
          for (let level=0;level<5;level++) {
            const amp=jag*2**(-level*.72);
            line=line.flatMap((v,i)=>i?[[...v].map((c,j)=>(line[i-1][j]+c)*.5+(Math.random()-.5)*amp*(j===1?.28:1)),v]:[v]);
          }
          return line;
        };
        const strand = (line,power,taper) => {
          const start=[...line[0],1e-6],end=[...line.at(-1),1e-6];
          pts.push(start,start);
          const n=line.length-1;
          line.forEach((v,i)=>{
            const strength=power*(.88+.12*Math.sin(i*1.7))*lerp(1,taper,(i/n)**1.4);
            pts.push([...v,-strength],[...v,strength]);
          });
          pts.push(end,end);
        };
        const trunk=fractal([e[0]+(Math.random()-.5)*64,105,e[2]+(Math.random()-.5)*22],[e[0],2,e[2]],23);
        strand(trunk,.90,.38);
        for(let j=0;j<5;j++){
          const ix=4+j*5+Math.floor(Math.random()*3), at=trunk[ix];
          const sign=j%2===0?1:-1, end=[at[0]+sign*(13+Math.random()*28),at[1]*(.3+Math.random()*.42),at[2]+(Math.random()-.5)*26];
          const fork=fractal(at,end,12);strand(fork,.33+Math.random()*.10,.06);
          if(j<3){const f=fork[12];strand(fractal(f,[f[0]+sign*(8+Math.random()*12),f[1]*.56,f[2]+9],6),.14,.035);}
        }
      } else run([e[0] + (Math.random() - .5) * 50, 120, e[2]], e, 1, 1);
      boltN = Math.min(4096, pts.length); gl.bindBuffer(gl.ARRAY_BUFFER, boltBuf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, new Float32Array(pts.slice(0, 4096).flat())); } else boltN = 0;
  }
  const shine = t => t < 0 ? 0 : t < .09 ? t / .09 : t < .26 ? 1 - (t - .09) * 3.2 : t < .36 ? .456 + (t - .26) * 3.4 : .8 * Math.exp(-(t - .36) * 3.4);

  // ================================================================ one picture
  function move(dt) {
    const p = clamp((now - st.t0) / 3.2, 0, 1); st.turn = lerp(st.from, st.to, still ? 1 : ease(p)); if (p >= 1 && !still || still) { const k = Math.floor(st.to / ALL) * ALL; if (k) { st.to -= k; st.from -= k; st.turn -= k; } }
    const s = k => still ? 1 : 1 - Math.exp(-dt * k); st.near += (st.nearTo - st.near) * s(1.7); st.sx += (st.cx * 2 - 1 - st.sx) * s(3); st.sy += (1 - st.cy * 2 - st.sy) * s(3); st.wide += (st.w - st.wide) * s(3); if (born !== null) st.open += (1 - st.open) * s(.8);
    for (const g of order) glow[g] += ((want[g] ? 1 : 0) - glow[g]) * s(want[g] ? 2.2 : 3.5);
    for (const t of Object.values(things)) if (t.vao) t.seen += (1 - t.seen) * s(1.1);
    cam = rig(); const i = nearest(), hold = WEATHER[i].home, w0 = world(i, hold), idle = !aimed || (!onTitle() && now - lastAim > 7), T = now;
    lampTo = idle ? (still || onTitle() ? w0 : [w0[0] + Math.sin(T * .23) * 5 * cam.r[0], w0[1] + Math.sin(T * .31) * 1.6, w0[2] + Math.sin(T * .23) * 5 * cam.r[2]]) : under(...aimed); if (!lamp) lamp = [...lampTo];
    const k = onTitle() ? 1 : s(idle ? 1.3 : 5.5); lamp = lamp.map((v, j) => v + (lampTo[j] - v) * k);
    if (!still && now > flash.at && st.open > .6) strike(things.deep?.vao && count++ % 3 === 1);
  }
  let texUnits = false;
  function common(q, flip = 1) {
    const u = q.u, o = cam.o, set3 = (k, v) => u[k] && gl.uniform3fv(u[k], v), a = cam.a + Math.PI + o.from, kd = [Math.sin(a) * .93, .36, Math.cos(a) * .93]; gl.useProgram(q.p);
    if (u.VP) gl.uniformMatrix4fv(u.VP, false, cam.VP); if (u.IV) gl.uniformMatrix4fv(u.IV, false, cam.IV); set3('eye', cam.eye); if (u.T) gl.uniform1f(u.T, now); if (u.flip) gl.uniform1f(u.flip, flip); if (u.px) gl.uniform2f(u.px, 2 / w, 2 / h);
    set3('cTop', o.top); set3('cLow', o.low); set3('cGlow', o.glow); set3('cSea', o.sea); set3('cFog', o.fog); set3('cKey', o.key); set3('keyDir', kd); const f = now - (flash.start ?? -99); if (u.bolt) gl.uniform4f(u.bolt, ...flash.x, still ? 0 : shine(f) * (flash.big ? 1.35 : 1) * (onTitle() ? .76 : 1));
    set3('lamp', lamp); if (u.lampOn) gl.uniform1f(u.lampOn, st.open * lerp(1, .74, st.near) * (still || onTitle() ? 1 : .94 + .035 * Math.sin(now * 7.3) + .03 * Math.sin(now * 11.7 + 1))); if (u.haze) gl.uniform1f(u.haze, o.haze); if (u.wind) gl.uniform1f(u.wind, o.wind);
    if (u.bowls) gl.uniform4fv(u.bowls, cam.bw.flatMap((p, i) => [p[0], swell(p) + (onTitle() ? .38 : .75), p[2], glow[order[i]] * (onTitle() ? .62+.045*Math.sin(now*6.7+i*2)+.035*Math.sin(now*13.1+i) : .93 + .07 * Math.sin(now * 8 + i * 2))]));
    if (u.titleLook) gl.uniform1f(u.titleLook, onTitle() ? 1 : 0);
    if (u.urNight) gl.uniform1f(u.urNight, onTitle() ? 1 - clamp(Math.abs(st.turn - Math.round(st.turn / ALL) * ALL), 0, 1) : 0);
    if (u.grain) gl.uniform1i(u.grain, 0); return u;
  }
  // Is any of this place in the picture? Nine places are carved, and only the three or four in view are drawn.
  const seen = i => { const c = world(i, [0, 8, 0]), m = cam.VP, q = [0, 3].map(r => m[r] * c[0] + m[r + 4] * c[1] + m[r + 8] * c[2] + m[r + 12]), k = Math.hypot(m[0], m[4], m[8]); return q[1] > -42 && Math.abs(q[0]) < Math.max(0, q[1]) + 42 * Math.hypot(1, k); };
  const flare = k => .84 + .09 * Math.sin(now * 7.1 + k * 2.3) + .07 * Math.sin(now * 12.3 + k * 5.1);
  const camps = i => { const o = new Float32Array(12); (WEATHER[i]?.fires || []).forEach(([x, y, z, s], k) => o.set([...world(i, [x, y + .5 * s, z]), s * flare(k)], k * 4)); return o; };
  function stones(flip) {
    const here = nearest(), off = i => Math.min(wrap(i - here), wrap(here - i)), all = WEATHER.map((o, i) => [i, o.file, MODEL[i]]).sort((a, b) => off(a[0]) - off(b[0])); /* the nearest first: what it hides is then never painted */ if (things.deep?.vao && flip > 0 || things.deep?.vao && flash.big) all.push([ALL, 'deep', MID]);
    for (const [i, file, M] of all) {
      const t = things[file]; if (!t?.vao) continue; if (flip < 0 && i !== here && i < ALL) continue; if (i < ALL && !seen(i)) continue; const q = ready('stone' + t.kind); if (!q) continue; if (i === ALL) { const c = Math.cos(cam.a), s = Math.sin(cam.a), k = 1.12, x = -25, z = -26; M.set([c * k, 0, -s * k, 0, 0, k, 0, 0, s * k, 0, c * k, 0, c * x + s * z, -5, -s * x + c * z, 1]); } const u = common(q, flip);
      let sink = (1 - t.seen) * 7; if (i === ALL) { const f = now - (flash.start ?? -99); if (!flash.big || f > 4) continue; }
      gl.uniformMatrix4fv(u.M, false, M); gl.uniform1f(u.S, t.S); gl.uniform1f(u.sink, sink); const on = i === here && u.field;
      if (u.near) gl.uniform1f(u.near, on ? 1 : 0); bind(1, gl.TEXTURE_3D, on ? t.field : blank3); if (u.field) gl.uniform1i(u.field, 1); if (u.beasts) { bind(2, gl.TEXTURE_2D, t.kind === 7 ? mesha : beasts); gl.uniform1i(u.beasts, 2); }
      if (u.f0) { gl.uniform3f(u.f0, t.box[0], t.box[2], t.box[4]); gl.uniform3f(u.f1, t.box[1], t.box[3], t.box[5]); } if (u.lampL && i < ALL) { const m = BACK[i]; gl.uniform3fv(u.lampL, [0, 1, 2].map(r => m[r] * lamp[0] + m[r + 4] * lamp[1] + m[r + 8] * lamp[2] + m[r + 12])); }
      if (u.camp) gl.uniform4fv(u.camp, camps(i));
      gl.bindVertexArray(t.vao); gl.drawElements(gl.TRIANGLES, t.n, t.type, 0);
    }
  }
  function growing(flip) { // reeds and palms of the places in sight
    const here = nearest(), turning = Math.abs(st.turn - Math.round(st.turn)) > .02; gl.disable(gl.CULL_FACE);
    for (const k of ['palm', 'leaf', 'reed']) { const q = ready(k); if (!q || flip < 0 && (k === 'leaf' || k === 'reed' && quality < .7)) continue; common(q, flip); for (let i = 0; i < ALL; i++) { if (i !== here && !(turning && Math.min(Math.abs(i - st.turn), ALL - Math.abs(i - st.turn)) < 1)) continue; const g = green[i][k]; if (!g || !g.k) continue; gl.bindVertexArray(g.v); gl.drawElementsInstanced(gl.TRIANGLES, g.n, gl.UNSIGNED_SHORT, 0, g.k); } } gl.enable(gl.CULL_FACE);
  }
  function backdrop(flip, fine) { const q = ready('sky'); if (!q) return; const u = common(q, flip); if (u.fine) gl.uniform1f(u.fine, fine); gl.depthFunc(gl.LEQUAL); gl.depthMask(false); gl.disable(gl.CULL_FACE); gl.bindVertexArray(none); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.enable(gl.CULL_FACE); gl.depthMask(true); }
  function bowls(flip) { const q = ready('bowl'); if (!q) return; const u = common(q, flip); gl.disable(gl.CULL_FACE); gl.bindVertexArray(bowl.v); cam.bw.forEach((p, i) => { gl.uniform4f(u.at, p[0], swell(p) + .04, p[2], [.6, 2.4, 4.4][i] + cam.a + Math.sin(now * .13 + i) * .5); gl.uniform1f(u.lit, glow[order[i]]); gl.drawElements(gl.TRIANGLES, bowl.n, gl.UNSIGNED_SHORT, 0); }); gl.enable(gl.CULL_FACE); }
  function fires(flip) {
    const q = ready('fire'); if (!q) return; const u = common(q, flip), one = (p, sx, sy, kind, seed, amt) => { gl.uniform4f(u.at, ...p, seed); gl.uniform3f(u.size, sx, sy, kind); gl.uniform1f(u.amt, amt); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }; gl.bindVertexArray(none);
    cam.bw.forEach((p, i) => {
      const k=glow[order[i]]; if(k<.02)return; const y=swell(p);
      if(onTitle()){
        const windF=1+.07*Math.sin(now*4.1+i)+.045*Math.sin(now*11.7+i*3);
        // A low oil flame stays seated on the clay lip, no enormous glow sprite.
        one([p[0],y+.34,p[2]],.62,.57,0,0,k*.13);
        one([p[0],y+.36,p[2]],.27,.27*windF,1,i+1.3,k*.65);
      }else{
        one([p[0], y + .62, p[2]], 1.5, 1.5, 0, 0, k * .8);
        one([p[0], y + .60, p[2]], .62, .62 * (.5 + .5 * k), 1, i + 1.3, k);
      }
    });
    if (flip > 0 || quality > .6) for (const i of [Math.floor(st.turn), Math.ceil(st.turn)].map(wrap).filter((v, k, a) => a.indexOf(v) === k)) WEATHER[i].fires.forEach(([x, y, z, s], k) => { const p = world(i, [x, y, z]), f = flare(k) * (things[WEATHER[i].file]?.seen || 0); one([p[0], p[1] + .5 * s, p[2]], 3.2 * s, 3.2 * s, 0, 0, f * .55); if (flip > 0) for (const [dx, m] of [[0, 1], [.34, .7]]) one([p[0] + dx * s * cam.r[0], p[1] + .62 * s * m, p[2] + dx * s * cam.r[2]], .62 * s * m, .98 * s * m, 1, k * 3.1 + dx * 9 + 2, f * .8); });
    one(lamp, 3.4, 3.4, 0, 0, st.open * .9); if (!onTitle()) one([lamp[0], lamp[1] + .1, lamp[2]], .52, .60, 1, 7.7, st.open);
  }
  function draw() {
    if (!W || !B || !cam) return; gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.depthMask(true); gl.disable(gl.BLEND); bind(0, gl.TEXTURE_2D, grain);
    // what the water will show, drawn upside down
    gl.bindFramebuffer(gl.FRAMEBUFFER, B.mirror.f); gl.viewport(0, 0, B.mirror.w, B.mirror.h); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.frontFace(gl.CW); stones(-1); growing(-1); bowls(-1); gl.frontFace(gl.CCW); backdrop(-1, 0); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false); fires(-1); gl.disable(gl.BLEND); gl.depthMask(true);
    gl.bindFramebuffer(gl.FRAMEBUFFER, B.main.f); gl.viewport(0, 0, w, h); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); stones(1); growing(1); bowls(1);
    const q = ready('sea'), t = things[WEATHER[nearest()].file]; if (q) { const u = common(q); gl.uniform3fv(u.rig, cam.base); gl.uniform2fv(u.look, cam.look); gl.uniform2f(u.res, w, h); bind(1, gl.TEXTURE_3D, t?.field || blank3); gl.uniform1i(u.field, 1); bind(3, gl.TEXTURE_2D, B.mirror.tex); gl.uniform1i(u.mirror, 3); gl.uniform1f(u.near, t?.field ? 1 : 0); if (t?.field) { gl.uniform3f(u.f0, t.box[0], t.box[2], t.box[4]); gl.uniform3f(u.f1, t.box[1], t.box[3], t.box[5]); } gl.uniformMatrix4fv(u.I, false, BACK[nearest()]); gl.disable(gl.CULL_FACE); gl.bindVertexArray(sea.v); gl.drawElements(gl.TRIANGLES, sea.n, gl.UNSIGNED_INT, 0); gl.enable(gl.CULL_FACE); }
    backdrop(1, quality > .7 ? 1 : 0);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false); gl.disable(gl.CULL_FACE); const f = now - (flash.start ?? -99);
    if (boltN && f < .8 && !still) { const b = ready('bolt'); if (b) { common(b); gl.bindVertexArray(boltV); gl.drawArrays(gl.TRIANGLE_STRIP, 0, boltN); } } fires(1);
    const rn = ready('rain'); if (rn) { const u = common(rn); gl.uniform4fv(u.fall, cam.o.fall); gl.uniform3fv(u.tint, cam.o.drops); gl.bindVertexArray(rain); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, quality > .7 ? DROPS : DROPS >> 1); }
    gl.disable(gl.BLEND); gl.depthMask(true); gl.disable(gl.DEPTH_TEST); gl.bindVertexArray(none);
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, B.main.f); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, B.pic.f); gl.blitFramebuffer(0, 0, w, h, 0, 0, w, h, gl.COLOR_BUFFER_BIT, gl.NEAREST); gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, [gl.COLOR_ATTACHMENT0, gl.DEPTH_ATTACHMENT]);
    const bl = ready('blur'), ln = ready('lens'); if (!bl || !ln) return; const soften = (from, to, x, y, cut = 0) => { gl.bindFramebuffer(gl.FRAMEBUFFER, to.f); gl.viewport(0, 0, to.w, to.h); gl.useProgram(bl.p); bind(3, gl.TEXTURE_2D, from.tex); gl.uniform1i(bl.u.a, 3); gl.uniform3f(bl.u.d, x / from.w, y / from.h, cut); gl.drawArrays(gl.TRIANGLES, 0, 3); };
    soften(B.pic, B.a1, 1, 1, .85); soften(B.a1, B.a2, 1.4, 0); soften(B.a2, B.a1, 0, 1.4); soften(B.a1, B.b1, 1, 1, .0001); soften(B.b1, B.b2, 1.5, 0); soften(B.b2, B.b1, 0, 1.5);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, w, h); gl.useProgram(ln.p); const u = ln.u; for (const [k, t_, n] of [['a', B.pic, 3], ['b1', B.a1, 4], ['b2', B.b1, 5]]) { bind(n, gl.TEXTURE_2D, t_.tex); gl.uniform1i(u[k], n); } gl.uniform1f(u.T, still ? 0 : now % 7); gl.uniform1f(u.open, clamp(st.open * 1.15, 0, 1)); gl.uniform1f(u.titleLook, onTitle() ? 1 : 0); gl.uniform2f(u.px, 1 / w, 1 / h); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.activeTexture(gl.TEXTURE0);
  }
  // A machine that can't keep up is given a smaller picture. It is asked only while the page is in view and has settled.
  function pace(ms) { sum += ms; if (++busy < 45) return; const m = sum / busy; busy = sum = 0; if (m > 27 && quality > .45) { quality = Math.max(.45, quality * (m > 45 ? .68 : .82)); build(); } }
  // One that can't manage four pictures a second is given a still, painted again only when something is chosen.
  let slow = 0, later = 0; function settle() { cancelAnimationFrame(raf); raf = 0; still = true; st.open = 1; quality = .7; build(); once(); onlamp?.(...(onTitle() && aimed ? aimed : project(lamp))); }
  function loop(t) { raf = requestAnimationFrame(loop); const ms = last ? t - last : 33; const rest = now - lastAim > 25 && now - st.t0 > 25; if (ms < (rest ? 30 : 15)) return; last = t; // half the pictures once nobody has moved for a while
    if (ms > 250 && !document.hidden && document.hasFocus()) { if (++slow > 5) return settle(); } else slow = 0;
    const dt = Math.min(.05, ms / 1000); now += dt; move(dt); draw(); if (onlamp && (odd = !odd)) onlamp(...(onTitle() && aimed ? aimed : project(lamp))); if (!rest && ms < 250 && now > 4 && !document.hidden) pace(ms); }
  const once = () => { if (!W) return; for (const k of Object.keys(progs)) ready(k, true); move(0); draw(); };
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; cancelAnimationFrame(raf); });
  // The place you are looking at comes first, then the ones beside it, then the rest.
  const f0 = at0; const begin = painted.then(() => { born = now; }).then(() => fetchThing(WEATHER[f0].file, WEATHER[f0].kind)).then(async () => { if (still) { st.open = 1; once(); } for (let k = 2; k <= ALL; k++) { const d = k % 2 ? ALL - (k >> 1) : k >> 1; while (!B && !still) await new Promise(ok => setTimeout(ok, 1500)); const o = WEATHER[(f0 + d) % ALL]; await fetchThing(o.file, o.kind); } await fetchThing('deep', 6); }).catch(() => {});
  still = calm; if (still) begin.then(() => { if (cam) onlamp?.(...(onTitle() && aimed ? aimed : project(lamp))); });

  const api = {
    // `free` is the part of the page with nothing on it, in CSS pixels. The place is kept in the middle of it.
    fit(free) { const cw = innerWidth, ch = innerHeight; st.cx = (free.x + free.w / 2) / cw; st.cy = (free.y + free.h * .54) / ch; st.w = clamp(free.w / free.h / 1.12, .72, 1.12); if (!W) { st.sx = st.cx * 2 - 1; st.sy = 1 - st.cy * 2; st.wide = st.w; } },
    size() { const r = canvas.getBoundingClientRect(); if (!r.width) return; W = r.width; H = r.height; st.w ??= 1; build(); if (still) once(); else { move(0); draw(); } },
    go(n) { const i = slot(n); if (i < 0 || i === wrap(Math.round(st.to))) return; let d = (i - st.turn) % ALL; if (d > ALL / 2) d -= ALL; if (d < -ALL / 2) d += ALL; st.from = st.turn; st.to = Math.round(st.turn + d); if (st.to < 0) { st.to += ALL; st.from += ALL; st.turn += ALL; } st.t0 = now; lastAim = -1e9; fetchThing(WEATHER[i].file, WEATHER[i].kind); if (still) once(); },
    light(o) { Object.assign(want, o); if (still) once(); },
    aim(x, y) { if (!Number.isFinite(x) || !Number.isFinite(y)) return; aimed = [x, y]; lastAim = now;
      if (onTitle()) onlamp?.(x, y); // DOM glint follows the actual event, not a smoothed projection.
      if (still && cam && !later) later = requestAnimationFrame(() => { later = 0; once(); onlamp?.(...(onTitle() && aimed ? aimed : project(lamp))); });
    },
    restLamp() { aimed = null; lastAim = -1e9; if (cam && still && !later) later = requestAnimationFrame(() => { later = 0; once(); onlamp?.(...project(lamp)); }); },
    close(o) { st.nearTo = o ? 1 : 0; if (o?.at) api.go(WEATHER[idx(o.at)].n); if (still) once(); },
    // where a place, or a game's own bowl, is on the page just now
    spot(at) { if (!cam) return [innerWidth / 2, innerHeight / 2]; if (typeof at === 'string') { const p = cam.bw[order.indexOf(at)]; return project([p[0], .9, p[2]]); } const i = idx(at); return project(world(i, [0, WEATHER[i].mid[1], 0])); },
    start() { cancelAnimationFrame(raf); last = 0; if (!B) api.size(); if (still) once(); else raf = requestAnimationFrame(loop); }, stop() { cancelAnimationFrame(raf); cancelAnimationFrame(later); later = 0; raf = 0; if (B) { for (const t of Object.values(B)) t.free(); B = null; canvas.width = canvas.height = 1; } }, // the match gets the whole graphics card
    // for tests and for taking pictures: set the clock, then paint one picture
    async still(t, { flashAt = null, big = false } = {}) { cancelAnimationFrame(raf); await begin; for (const k of Object.keys(progs)) ready(k, true); st.open = 1; for (const x of Object.values(things)) x.seen = 1; const dt = t - now; now = t; move(Math.max(.001, dt)); if (flashAt !== null) { strike(big); flash.start = now - flashAt; } flash.at = now + 99; draw(); },
    time(n = 30, q = quality) { if (q !== quality) { quality = q; build(); } const px = new Uint8Array(4), t0 = performance.now(); for (let i = 0; i < n; i++) { now += .016; move(.016); draw(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); } return (performance.now() - t0) / n; }, // the cost of one picture, waiting for the card each time
    get info() { return { quality, w, h, turn: st.turn, things: Object.keys(things).filter(k => things[k].vao) }; }, begin,
  };
  return api;
}
