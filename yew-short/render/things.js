// Things people had: jars, sacks, baskets, ladders, mats, a boat of reeds. Each is built up from parts at true size.
import { V, curve } from './build.js';

const { sin, cos, abs, max, min, PI } = Math;
// ---------------------------------------------------------------- pots
const POTS = {
  store: [[.001, 0], [.13, 0], [.20, .06], [.30, .22], [.355, .42], [.36, .56], [.31, .72], [.215, .83], [.165, .87], [.158, .92], [.20, .955], [.215, .985], [.195, 1.0], [.15, .97], [.13, .90], [.001, .86]],
  jar: [[.001, 0], [.07, .005], [.10, .05], [.155, .17], [.18, .29], [.165, .40], [.105, .49], [.068, .53], [.064, .58], [.088, .615], [.082, .635], [.05, .61], [.04, .55], [.001, .53]],
  bowl: [[.001, 0], [.07, 0], [.08, .02], [.15, .08], [.19, .13], [.205, .15], [.19, .152], [.14, .10], [.06, .04], [.001, .035]],
};
export function pot(site, kind, x, y, z, s = 1, tone = 1, tilt = 0, yaw = 0) { site.of('clayjar').dye(tone, tone * .97, tone * .92).at(x, y, z, yaw, s, tilt).lathe(0, 0, 0, POTS[kind], 26, { crisp: .7 }); }
export function sack(site, x, y, z, s = 1, tone = 1, yaw = 0) {
  site.of('cloth').dye(.62 * tone, .50 * tone, .34 * tone).at(x, y, z, yaw, s).sheet(22, 14, (i, j) => { const a = i / 22 * 2 * PI, t = j / 14, r = (t < .82 ? .27 * (sin(min(1, t * 1.45 + .12) * PI / 2)) * (1 - .34 * max(0, t - .45)) : .20 - (t - .82) * .95) + (t > .92 ? (t - .92) * 1.5 : 0), k = 1 + .10 * sin(a * 3 + t * 4) + .05 * sin(a * 7 + t * 2) * t; return [V(cos(a) * r * k * 1.15, t * .62 - .05 * sin(a * 2) * t, sin(a) * r * k * .86), .62 + .4 * t]; }, { wrap: true, flip: true });
  site.of('reed').at(x, y, z, yaw, s).tube(Array.from({ length: 13 }, (_, i) => { const a = i / 12 * 2 * PI; return V(cos(a) * .092, .535, sin(a) * .07); }), .012, 6, { cap: false });
}
export function basket(site, x, y, z, s = 1, full = null, yaw = 0) {
  const m = site.of('mat', { double: true }).dye(.92, .86, .74).at(x, y, z, yaw, s); m.lathe(0, 0, 0, [[.001, .01], [.24, .01], [.285, .10], [.315, .24], [.33, .38]], 26, { crisp: .7 });
  site.of('reed').at(x, y, z, yaw, s).tube(Array.from({ length: 27 }, (_, i) => { const a = i / 26 * 2 * PI; return V(cos(a) * .333, .385, sin(a) * .333); }), .022, 7, { cap: false });
  for (const e of [-1, 1]) site.of('reed').at(x, y, z, yaw, s).tube(curve([[-.09, .37, e * .33], [-.07, .48, e * .345], [.07, .48, e * .345], [.09, .37, e * .33]], 10), .014, 6);
  if (full) { const g = site.of('clayjar').dye(...full).at(x, y, z, yaw, s); for (let i = 0; i < 90; i++) { const a = i * 2.4, r = .295 * ((i + .5) / 90) ** .5, k = .024 + .008 * sin(i * 5); g.lathe(cos(a) * r, .33 + .10 * (1 - (r / .3) ** 2), sin(a) * r, [[.001, -k], [k, 0], [.001, k]], 6, { crisp: -1 }); } }
}
// A post or beam of timber, a little out of true.
export function beam(site, a, b, r0, r1 = r0, sides = 9, tone = 1) { const p = a.isVector3 ? a : V(...a), q = b.isVector3 ? b : V(...b), n = 5, path = Array.from({ length: n + 1 }, (_, i) => p.clone().lerp(q, i / n).add(V(sin(i * 2.1 + p.x) * r0 * .16, 0, cos(i * 1.7 + p.z) * r0 * .16))); site.of('timber').dye(tone).tube(path, u => r0 + (r1 - r0) * u, sides); }
export function lashing(site, x, y, z, r, axis = 'y', turns = 5) { const n = turns * 14, path = Array.from({ length: n + 1 }, (_, i) => { const a = i / 14 * 2 * PI, h = (i / n - .5) * turns * .026, c = cos(a) * r, s = sin(a) * r; return axis === 'y' ? V(x + c, y + h, z + s) : axis === 'x' ? V(x + h, y + c, z + s) : V(x + c, y + s, z + h); }); site.of('reed').dye(.8, .68, .5).tube(path, .013, 5); }
export function plank(site, a, b, w, t, tone = 1) { const p = V(...a), q = V(...b), L = p.distanceTo(q), yaw = Math.atan2(q.x - p.x, q.z - p.z), pitch = -Math.asin((q.y - p.y) / L); site.of('timber').dye(tone).at(p.x, p.y, p.z, yaw, 1, pitch).box(0, 0, L / 2, w, t, L, { bevel: .012, foot: .8 }); }

// ---------------------------------------------------------------- a boat of reeds, twelve metres long, high at both ends
// Built the way the clay models and the seals show them: three thick bundles bound together and skinned with bitumen.
export function reedBoat(site, x, y, z, yaw, s = 1, { house = true, load = 1, mast = true } = {}) {
  const L = 6.2, rise = t => .10 + 2.15 * abs(t) ** 4.2, beamAt = t => 1.42 * (1 - abs(t) ** 2.6) ** .62 + .05, deep = t => .74 * (1 - abs(t) ** 2.2) + .10, X = t => t * L * (1 - .10 * abs(t) ** 3), at = m => m.at(x, y, z, yaw, s);
  const hull = (inside) => (i, j) => { const t = i / 60 * 2 - 1, a = (j / 20) * PI, b = beamAt(t) * (inside ? .82 : 1), d = deep(t) * (inside ? .62 : 1), y0 = rise(t) + .52 * (1 - .4 * abs(t)); return [V(X(t), y0 - sin(a) ** .8 * d, cos(a) * b), inside ? .5 + .35 * abs(cos(a)) : .62 + .38 * abs(cos(a))]; };
  at(site.of('pitch')).sheet(60, 20, hull(false), { flip: true }); at(site.of('mat')).dye(.7, .62, .5).sheet(60, 20, hull(true), { flip: false });
  // the rolls along the top of each side, meeting in a tied and curled horn at each end
  for (const e of [-1, 1]) { const path = Array.from({ length: 49 }, (_, i) => { const t = i / 48 * 2 - 1; return V(X(t), rise(t) + .56 * (1 - .4 * abs(t)), e * beamAt(t) * .94); }); at(site.of('reed')).tube(path, u => .125 * (1 - .45 * abs(u * 2 - 1) ** 3), 12, {}); for (let k = 0; k < 23; k++) { const p = path[2 + k * 2]; if (p) at(site.of('pitch')).tube(Array.from({ length: 11 }, (_, i) => { const a = i / 10 * 2 * PI, r = .137 * (1 - .4 * abs((2 + k * 2) / 48 * 2 - 1) ** 3); return p.clone().add(V(0, cos(a) * r, sin(a) * r)); }), .014, 5, { cap: false }); } }
  for (const e of [-1, 1]) { const p = e * X(1); at(site.of('reed')).tube(curve([[p * .90, 1.62, 0], [p * .985, 2.35, 0], [p * 1.0, 2.95, 0], [p * .955, 3.30, 0], [p * .90, 3.22, 0], [p * .905, 3.02, 0]], 22), u => .17 * (1 - .62 * u), 12); for (let k = 0; k < 4; k++) at(site.of('pitch')).tube(Array.from({ length: 13 }, (_, i) => { const a = i / 12 * 2 * PI, r = .172 - k * .016; return V(p * (.955 + k * .013) + sin(a) * .02, 2.02 + k * .26, 0).add(V(cos(a) * r, 0, sin(a) * r)); }), .016, 5, { cap: false }); }
  // deck of split palm, laid across
  for (let i = 0; i < 38; i++) { const t = (i + .5) / 38 * 1.5 - .75, w = beamAt(t) * 1.66; at(site.of('timber')).dye(.86 + .3 * ((i * 7) % 5) / 5).box(X(t), rise(t) + .30, 0, .225, .05, w, { bevel: .012 }); }
  if (house) { // an arched house of matting on bent ribs
    const c = -1.15, l = 2.5, arch = (a, k, r = 1) => V(c + k, .38 + sin(a) * 1.46 * r, cos(a) * 1.02 * r);
    at(site.of('mat', { double: true })).dye(1.02, .95, .80).sheet(12, 24, (i, j) => [arch(j / 24 * PI, (i / 12 - .5) * l).add(V(0, .018 * sin(i * 2.1 + j), 0)), .74 + .3 * sin(j / 24 * PI)]);
    for (let k = 0; k <= 5; k++) at(site.of('reed')).tube(Array.from({ length: 21 }, (_, i) => arch(i / 20 * PI, (k / 5 - .5) * l, 1.03)), .045, 8); for (const a of [.35, .8, 1.25, PI / 2, PI - 1.25, PI - .8, PI - .35]) at(site.of('reed')).tube([arch(a, -l / 2 - .1, 1.06), arch(a, l / 2 + .1, 1.06)], .028, 7);
  }
  if (mast) { const m = [[1.35, .3, -.55], [1.35, 6.4, 0]], q = [[1.35, .3, .55], [1.35, 6.4, 0]]; for (const [a, b] of [m, q]) at(site.of('timber')).tube([V(...a), V(...a).lerp(V(...b), .5), V(...b)], u => .085 - .03 * u, 10);
    at(site.of('timber')).tube([V(1.42, 5.7, -2.3), V(1.42, 5.82, 0), V(1.42, 5.7, 2.3)], u => .055 - .02 * abs(u * 2 - 1), 8);
    at(site.of('cloth')).dye(.80, .70, .52).sheet(40, 12, (i, j) => { const u = i / 40, a = j / 12 * 2 * PI, r = .13 + .05 * abs(sin(u * 15.7)) + .015 * sin(a * 5 + i); return [V(1.46 + cos(a) * r, 5.60 - .10 * abs(u * 2 - 1) - .06 + sin(a) * r * 1.15, (u - .5) * 4.3), .72 + .3 * (sin(a) * .5 + .5)]; }, { wrap: false, flip: true }); for (let k = 0; k < 8; k++) { const u = (k + .5) / 8; at(site.of('reed')).tube(Array.from({ length: 13 }, (_, i) => { const a = i / 12 * 2 * PI; return V(1.46 + cos(a) * .155, 5.55 - .10 * abs(u * 2 - 1) + sin(a) * .17, (u - .5) * 4.3); }), .012, 5, { cap: false }); }
    for (const [ex, ey, ez] of [[5.6, 2.2, 0], [-5.4, 2.2, 0], [1.3, .6, 1.38], [1.3, .6, -1.38]]) at(site.of('reed')).dye(.75, .62, .45).tube([V(1.35, 6.3, 0), V((1.35 + ex) / 2, (6.3 + ey) / 2 - .12, ez / 2), V(ex, ey, ez)], .014, 5); }
  // the steering oar
  at(site.of('timber')).tube([V(-3.6, 2.7, .7), V(-4.9, .9, 1.25), V(-5.7, -.25, 1.6)], .045, 8); at(site.of('timber')).sheet(6, 10, (i, j) => { const u = i / 6 - .5, t = j / 10; return [V(-5.5 - t * .85, .02 - t * 1.05, 1.5 + t * .36).add(V(u * .36 * sin(min(1, t * 1.6 + .1) * PI / 2), u * -.28, 0)), 1]; }); at(site.of('timber')).sheet(6, 10, (i, j) => { const u = i / 6 - .5, t = j / 10; return [V(-5.5 - t * .85, .035 - t * 1.05, 1.5 + t * .36).add(V(u * .36 * sin(min(1, t * 1.6 + .1) * PI / 2), u * -.28, 0)), 1]; }, { flip: true });
  if (load) { const c = cos(yaw), k = sin(yaw), put = (a, h, b) => [x + (a * c + b * k) * s, y + h * s, z + (-a * k + b * c) * s]; [[.5, .7], [.55, -.6], [1.0, -.1], [2.0, .5], [2.05, -.45], [2.6, .1]].slice(0, 2 + load * 4).forEach(([a, b], i) => { if (i % 3 === 2) sack(site, ...put(a, .36, b), s, .9 + i * .03, i); else pot(site, 'store', ...put(a, .36, b), s * .82, .86 + i * .05, 0, i); }); basket(site, ...put(3.1, .42, .35), s * .9, [.62, .44, .2]); sack(site, ...put(3.3, .5, -.3), s * .9, 1, 1); }
}

// ---------------------------------------------------------------- a house of mud brick
// Thick walls that lean in a little, a low parapet, palm beams showing through under the roof, a deep doorway.
export function house(site, r, x, y, z, w, d, h, yaw, tone = 1, { plaster = false, door = 1, shade = false } = {}) {
  const wall = plaster ? 'plaster' : 'mudbrick', at = m => m.at(x, y, z, yaw), T = tone, W = w / 2, D = d / 2, dw = .62, dh = 2.05;
  at(site.of(wall)).dye(T);
  // The front is built round its doorway, so the doorway is a real hole.
  const f = door * D, dx = r(-.22, .22) * w, side = (a, b, up0, up1) => at(site.of(wall)).dye(T).box((a + b) / 2, up0, f - door * .25, b - a, up1 - up0, .5, { bevel: .03, foot: up0 ? 1 : .66 });
  side(-W, dx - dw, 0, h); side(dx + dw, W, 0, h); side(dx - dw, dx + dw, dh, h); at(site.of('timber')).dye(.8).box(dx, dh - .16, f - door * .16, dw * 2 + .7, .17, .42, { bevel: .02 });
  at(site.of('basalt')).dye(.5).box(dx, 0, f - door * .40, dw * 2 + .1, dh, .12, { bevel: 0 });
  at(site.of(wall)).dye(T).box(0, 0, -door * .18, w - .02, h, d - .36, { bevel: .05, batter: .012, foot: .66 });
  for (const [a, b, ww, dd] of [[0, D - .16, w, .34], [0, -D + .16, w, .34], [W - .16, 0, .34, d - .6], [-W + .16, 0, .34, d - .6]]) at(site.of(wall)).dye(T * 1.03).box(a, h - .02, b, ww, .62 + r(-.05, .05), dd, { bevel: .07, foot: .9 });
  for (let k = -W + .6; k < W - .4; k += r(.7, .95)) { const b = at(site.of('timber')).dye(r(.7, 1)); b.tube([V(k, h - .34, f - door * .3), V(k, h - .32, f + door * r(.24, .42))], .075, 7); }
  for (const k of [-1, 1]) { const a = dx + k * r(.24, .32) * w; if (abs(a) < W - .5 && abs(a - dx) > dw + .4) { at(site.of('basalt')).dye(.5).box(a, h * .62, f + door * .004, .42, .5, .05, { bevel: 0 }); at(site.of('timber')).dye(.8).box(a, h * .62 - .07, f + door * .03, .62, .08, .14, { bevel: .015 }); for (const q of [-.1, .1]) at(site.of('timber')).dye(.7).box(a + q, h * .62, f + door * .03, .045, .5, .05, { bevel: .005 }); } }
  // Roofs are lived on: an upper room, jars, a mat of dates drying, a hatch with the ladder standing out of it.
  if (!shade && r() < .5) { const uw = w * r(.36, .5), ud = d * r(.42, .58), ux = (r() < .5 ? -1 : 1) * (W - uw / 2 - .05), uz = -door * (D - ud / 2 - .05), uh = r(2.1, 2.6); at(site.of(wall)).dye(T * .98).box(ux, h - .02, uz, uw, uh, ud, { bevel: .07, batter: .014, foot: .8 }); at(site.of('basalt')).dye(.5).box(ux - Math.sign(ux) * uw * .1, h, uz + door * (ud / 2 + .01), .8, 1.7, .08, { bevel: 0 }); for (let k = -uw / 2 + .4; k < uw / 2 - .2; k += .75) at(site.of('timber')).dye(.85).tube([V(ux + k, h + uh - .26, uz + door * ud * .4), V(ux + k, h + uh - .24, uz + door * (ud / 2 + .3))], .06, 6); }
  const c = Math.cos(yaw), s = Math.sin(yaw), roof = (a, b) => [x + a * c + b * s, y + h, z - a * s + b * c];
  for (let k = r() < .7 ? Math.floor(r(2, 5)) : 0; k > 0; k--) pot(site, Object.keys(POTS)[Math.floor(r(0, Object.keys(POTS).length - .01))], ...roof(r(-.36, .36) * w, door * r(.02, .32) * d), r(.45, .85));
  if (r() < .4) at(site.of('mat', { double: true })).dye(r(.8, 1.1)).sheet(4, 3, (i, j) => [V(r(-.02, .02) + (i / 4 - .5) * 2.4 - w * .12, h + .04, door * d * .12 + (j / 3 - .5) * 1.6), 1]);
  if (shade) { const a = r(-.1, .1) * w, b = r(-.1, .1) * d, u = w * .30, v = d * .28; for (const i of [-1, 1]) for (const j of [-1, 1]) at(site.of('timber')).tube([V(a + i * u, h, b + j * v), V(a + i * u, h + 2.05 + j * .12, b + j * v)], .055, 7); at(site.of('mat', { double: true })).sheet(8, 8, (i, j) => [V(a + (i / 4 - 1) * (u + .3), h + 2.12 + (j / 4 - 1) * .12 - .10 * sin(i / 8 * PI) * sin(j / 8 * PI), b + (j / 4 - 1) * (v + .3)), 1]); }
}
// Stepped battlements along a line, each cut from one flat shape.
export function merlons(site, kind, x0, z0, x1, z1, y, { gap = 2.2, s = 1, deep = .5, tone = 1, steps = 3 } = {}) {
  const L = Math.hypot(x1 - x0, z1 - z0), n = max(1, Math.round(L / gap)), yaw = -Math.atan2(z1 - z0, x1 - x0), out = []; for (let i = 0; i < steps; i++) out.push([.78 * s * (1 - i / steps), i * .42 * s], [.78 * s * (1 - i / steps), (i + 1) * .42 * s]); const shape = [...out, ...out.map(([a, b]) => [-a, b]).reverse()];
  for (let i = 0; i < n; i++) { const u = (i + .5) / n; site.of(kind).dye(tone).at(x0 + (x1 - x0) * u, y, z0 + (z1 - z0) * u, yaw).slab(shape, deep / 2, deep, { back: true }); }
}
