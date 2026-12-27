// Bodies. Every man on foot but the archers is drawn here, on the bones of Yew's billman.
// Arms and hands. Yew's billman was cut down to a handful of triangles from the shoulder out, and his right fist went with
// his bill. These are drawn fresh on the same bones: a shoulder, an elbow, a wrist, and a hand that closes on what it holds.
import * as T from '../../../yew/three.module.min.js';
import { HERE } from '../data/index.js';

const { sin, cos, PI, max, min } = Math, V = (x, y, z) => new T.Vector3(x, y, z), GRIP = V(-.285, 1.044, -.344);
const ARMS = [
  { side: -1, clav: 4, up: 5, fore: 6, hand: 7, hold: 8, S: V(-.191, 1.409, 0), E: V(-.335, 1.121, -.003), W: V(-.296, 1.061, -.270) },
  { side: 1, clav: 9, up: 10, fore: 11, hand: 12, hold: 0, S: V(.191, 1.409, 0), E: V(.309, 1.114, .052), W: V(.303, .874, -.084) },
];
// How far down the tunic comes: longer on the cold river and in the king's court.
export const HEM = ({ shrine: .47, court: .42 })[HERE.id] || .52;
const smooth = (a, b, x) => { const u = max(0, min(1, (x - a) / (b - a))); return u * u * (3 - 2 * u); };

export function limbs(fine) {
  const p = [], ix = [], id = [], w = [], col = [], part = [];
  // A tube through points: each is [point, half width, half depth, [joint, weight, joint], tone]. `wide` is the way the width runs.
  const tube = (rows, wide, sides, tone = 1) => {
    const start = p.length / 3, n = rows.length;
    rows.forEach(([c, a, b, [j0, k, j1]], r) => {
      const dir = (rows[min(n - 1, r + 1)][0]).clone().sub(rows[max(0, r - 1)][0]).normalize(), u = wide.clone().addScaledVector(dir, -wide.dot(dir)).normalize(), v = dir.clone().cross(u);
      for (let i = 0; i < sides; i++) { const t = i / sides * 2 * PI; const q = c.clone().addScaledVector(u, cos(t) * a).addScaledVector(v, sin(t) * b); p.push(q.x, q.y, q.z); id.push(j0, j1, 0, 0); const e = Math.round(k * 255); w.push(e, 255 - e, 0, 0); const f = tone * (rows[r][4] || 1); col.push(.34 * f, .19 * f, .118 * f); part.push(0); }
    });
    for (let r = 0; r + 1 < n; r++) for (let i = 0; i < sides; i++) { const a = start + r * sides + i, b = start + r * sides + (i + 1) % sides; ix.push(a, b, b + sides, a, b + sides, a + sides); }
    for (const [r, flip] of [[0, 1], [n - 1, 0]]) { const o = start + r * sides; for (let i = 1; i + 1 < sides; i++) flip ? ix.push(o, o + i + 1, o + i) : ix.push(o, o + i, o + i + 1); }
  };
  const round = fine ? 12 : 6, slim = fine ? 7 : 4;
  for (const A of ARMS) {
    const { S, E, W, side } = A, at = (a, b, t, out = 0, back = 0) => a.clone().lerp(b, t).add(V(side * out, 0, back)), arm = [];
    const inner = S.clone().add(V(-side * .062, .006, 0));
    arm.push([inner, .034, .046, [3, 1, A.up]], [S.clone().add(V(-side * .022, .014, 0)), .050, .056, [3, .8, A.up]], [S.clone().add(V(side * .008, .004, 0)), .059, .061, [A.up, .65, 3]]);
    for (const [t, a, b, o] of fine ? [[.14, .061, .062, .010], [.28, .057, .058, .008], [.44, .051, .054, .003], [.60, .047, .053, 0], [.76, .043, .048, 0], [.88, .040, .044, 0]] : [[.2, .060, .061, .009], [.5, .049, .054, .002], [.85, .041, .045, 0]]) arm.push([at(S, E, t, o), a, b, [A.up, 1 - .22 * smooth(.7, 1, t), A.fore]]);
    arm.push([at(S, E, 1, 0, .006), .041, .045, [A.up, .5, A.fore], .9]);
    for (const [t, a, b] of fine ? [[.10, .045, .046], [.24, .047, .046], [.40, .044, .042], [.58, .037, .036], [.76, .031, .029], [.90, .029, .024], [1, .029, .022]] : [[.22, .047, .046], [.55, .038, .037], [.95, .030, .024]]) arm.push([at(E, W, t), a, b, [A.fore, t < .5 ? .78 + .22 * smooth(0, .3, t) : 1 - .5 * smooth(.75, 1, t), t < .5 ? A.up : A.hand]]);
    tube(arm, V(0, 0, 1), round);
    const tip = [A.hand, 1, A.hand];
    if (A.hold) {      // closed on a shaft that stands along y at GRIP
      const d = GRIP.clone().sub(W).setY(0).normalize(), out = V(d.z, 0, -d.x); if (out.x > 0) out.negate();
      const hold = [A.hold, 1, A.hold], P = (a, o, y) => GRIP.clone().addScaledVector(d, a).addScaledVector(out, o).add(V(0, y, 0));
      tube([[W.clone().addScaledVector(d, -.012), .022, .029, [A.hand, 1, A.hold]], [P(-.052, .012, .008), .017, .035, [A.hand, .5, A.hold]], [P(-.026, .024, .002), .016, .041, hold], [P(.004, .030, 0), .014, .043, hold], [P(.024, .026, 0), .011, .041, hold], [P(.032, .020, 0), .004, .036, hold]], out, fine ? 10 : 6, .97);
      const curl = (y, r, from, to, k, wide, drop = 0) => { const n = fine ? 7 : 3, rows = []; for (let i = 0; i <= n; i++) { const a = from + (to - from) * i / n, knuckle = 1 + (fine && (i === 2 || i === 5) ? .10 : 0); rows.push([P(sin(a) * wide, cos(a) * wide, y + drop * i / n), k * r * knuckle * (i === n ? .55 : 1), k * r * knuckle * (i === n ? .55 : 1), hold, i === n ? 1.12 : 1]); } tube(rows, V(0, 1, 0), slim); };
      if (fine) for (const [y, r] of [[.031, .0100], [.0105, .0106], [-.0105, .0102], [-.030, .0088]]) curl(y, r, .55, 4.1, 1, .0285); else curl(0, .021, .55, 3.9, 1, .029);
      curl(.040, .0112, -.9, -3.2, 1, .031, -.018);
    } else {           // hanging open, the fingers half bent
      const d = W.clone().sub(E).normalize(), fwd = V(0, .15, -1); fwd.addScaledVector(d, -fwd.dot(d)).normalize(); const palm = d.clone().cross(fwd).normalize(); if (palm.x > 0) palm.negate();
      const P = (a, f, i) => W.clone().addScaledVector(d, a).addScaledVector(fwd, f).addScaledVector(palm, i);
      tube([[P(-.012, 0, 0), .029, .021, tip], [P(.018, .002, 0), .033, .019, tip], [P(.050, .003, .002), .040, .016, tip], [P(.078, .002, .004), .041, .013, tip], [P(.090, .001, .006), .038, .008, tip]], fwd, fine ? 10 : 6, .97);
      const finger = (f, r, long, bend) => { const n = fine ? 6 : 3, rows = []; let a = .074, i = .003, t = .15; for (let k = 0; k <= n; k++) { rows.push([P(a, f * (1 - .06 * k / n), i), r * (k === n ? .55 : 1 - .03 * k), r * (k === n ? .55 : 1 - .03 * k), tip, k === n ? 1.12 : 1]); a += cos(t) * long / n; i += sin(t) * long / n; t += bend / n; } tube(rows, fwd, slim); };
      if (fine) for (const [f, r, l] of [[.030, .0096, .074], [.0105, .0102, .082], [-.0095, .0098, .076], [-.028, .0084, .060]]) finger(f, r, l, 1.35); else finger(0, .026, .07, 1.2);
      const T0 = [[.012, .026, .004], [.034, .042, .010], [.056, .050, .018], [.076, .050, .026]].map((q, k) => [P(...q), [.0135, .0125, .0110, .0065][k], [.0135, .0125, .0110, .0065][k], tip]); tube(T0, palm, slim);
    }
  }
  // Bare legs, down into the feet the model already has.
  for (const [s, thigh, shin, foot, kz, az] of [[-1, 15, 16, 17, -.057, -.063], [1, 18, 19, 20, .009, .063]]) {
    const H = V(s * .098, .90, .008), K = V(s * .121, .497, kz), F = V(s * .163, .092, az), rows = [];
    for (const [t, a, b, back] of fine ? [[.45, .072, .076, .004], [.62, .068, .073, .002], [.80, .061, .065, 0], [.93, .055, .056, -.004]] : [[.4, .078, .084, 0], [.85, .058, .062, 0]]) rows.push([H.clone().lerp(K, t).add(V(0, 0, back)), a, b, [thigh, t > .9 ? .75 : 1, shin]]);
    rows.push([K.clone().add(V(0, 0, -.006)), .053, .056, [thigh, .5, shin], 1.04]);
    for (const [t, a, b, back] of fine ? [[.08, .050, .052, .002], [.20, .053, .057, .012], [.34, .053, .058, .016], [.50, .045, .049, .012], [.68, .036, .040, .006], [.84, .031, .036, .002], [.96, .033, .040, 0], [1.06, .034, .044, -.006]] : [[.28, .053, .058, .014], [.65, .038, .042, .006], [1.04, .033, .042, 0]]) rows.push([K.clone().lerp(F, t).add(V(0, 0, back)), a, b, [shin, t > .8 ? .6 : 1, foot]]);
    tube(rows, V(1, 0, 0), round);
  }
  // A sleeveless tunic, neck to knee, belted, in folds that swing with the thighs.
  const hem = HEM, sides = fine ? 56 : 16, ROWS = [[1.505, .080, .082], [1.480, .128, .094], [1.455, .176, .106], [1.425, .194, .116], [1.37, .186, .126], [1.29, .178, .130], [1.19, .167, .121], [1.09, .157, .111], [1.01, .152, .107], [.965, .153, .108], [.90, .170, .124], [.80, .189, .142], [.68, .203, .158], [.58, .212, .169], [hem, .220, .178]].filter((_, i) => fine || ![1, 4, 6, 8, 10, 12].includes(i));
  const start = p.length / 3;
  ROWS.forEach(([y, a, b], r) => { for (let i = 0; i < sides; i++) {
    const t = i / sides * 2 * PI, c = cos(t), n = sin(t), loose = smooth(.99, .62, y), drape = smooth(1.02, 1.2, y) * smooth(1.46, 1.36, y), fold = fine ? .040 * loose * (sin(t * 13 + .6 * sin(t * 3)) * .7 + .3 * sin(t * 21 + 1)) + .022 * drape * sin(t * 7 + y * 9) + .012 * smooth(1.08, 1.0, y) * smooth(.90, .97, y) * sin(t * 26) : 0;
    const x = Math.sign(c) * Math.abs(c) ** .86 * a * (1 + fold), z = Math.sign(n) * Math.abs(n) ** .9 * b * (1 + fold) - .006 * drape; p.push(x, y + (r === ROWS.length - 1 && fine ? .008 * sin(t * 5 + 1) : 0), z);
    const f = .50 + (fine ? 5.2 * fold : 0) - .10 * smooth(.95, 1.02, y) * smooth(1.08, 1.02, y); col.push(f, f, f); part.push(1);
    let j, k; if (y > 1.32) { j = [3, 2, 0]; k = [1, 0, 0]; } else if (y > 1.10) { const u = smooth(1.10, 1.32, y); j = [3, 2, 0]; k = [u, 1 - u, 0]; } else if (y > .92) { const u = smooth(.96, 1.10, y); j = [2, 1, 0]; k = [u, 1 - u, 0]; } else { const u = smooth(.94, .66, y), s = smooth(-.09, .09, x); j = [1, 18, 15]; k = [1 - u, u * s, u * (1 - s)]; }
    const e = k.map(v => Math.round(v * 255)); e[0] = 255 - e[1] - e[2]; id.push(...j, 0); w.push(...e, 0);
  } });
  for (let r = 0; r + 1 < ROWS.length; r++) for (let i = 0; i < sides; i++) { const a = start + r * sides + i, b = start + r * sides + (i + 1) % sides; ix.push(a, b, b + sides, a, b + sides, a + sides); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('paint', new T.Float32BufferAttribute(col, 3)); g.setAttribute('part', new T.Float32BufferAttribute(part, 1)); g.setIndex(ix); g.computeVertexNormals();
  g.setAttribute('jointId', new T.BufferAttribute(new Uint8Array(id), 4)); g.setAttribute('influence', new T.BufferAttribute(new Uint8Array(w), 4, true)); g.boundingSphere = new T.Sphere(V(0, 1.2, 0), 2.3);
  return g;
}

// Leaves a crowd's bodies nothing but their feet.
export function unman(g) {
  const J = g.attributes.jointId, W = g.attributes.influence, P = g.attributes.position, from = g.index.array, keep = [], out = [];
  const foot = v => { let k = 0; for (let i = 1; i < 4; i++) if (W.array[4 * v + i] > W.array[4 * v + k]) k = i; return P.getY(v) < .165 && [16, 17, 19, 20].includes(J.array[4 * v + k]); };
  for (const part of g.groups.length ? g.groups : [{ start: 0, count: from.length, materialIndex: 0 }]) { const start = keep.length;
    for (let k = part.start; k < part.start + part.count; k += 3) if (foot(from[k]) && foot(from[k + 1]) && foot(from[k + 2])) keep.push(from[k], from[k + 1], from[k + 2]);
    out.push([start, keep.length - start, part.materialIndex]); }
  g.setIndex(keep); if (g.groups.length) { g.clearGroups(); for (const q of out) g.addGroup(...q); }
}
// Turned shafts, jars and sacks take the light as one round surface; edges sharper than this stay sharp.
export function soften(g, crease = .62) {
  const P = g.attributes.position, N = g.attributes.normal, at = new Map(), old = N.array.slice(), key = i => `${Math.round(P.getX(i) * 4e3)},${Math.round(P.getY(i) * 4e3)},${Math.round(P.getZ(i) * 4e3)}`;
  for (let i = 0; i < P.count; i++) { const k = key(i); if (!at.has(k)) at.set(k, []); at.get(k).push(i); }
  for (const list of at.values()) for (const i of list) { let x = 0, y = 0, z = 0; const [a, b, c] = [old[3 * i], old[3 * i + 1], old[3 * i + 2]]; for (const j of list) if (a * old[3 * j] + b * old[3 * j + 1] + c * old[3 * j + 2] > crease) { x += old[3 * j]; y += old[3 * j + 1]; z += old[3 * j + 2]; } const l = Math.hypot(x, y, z) || 1; N.setXYZ(i, x / l, y / l, z / l); }
}
