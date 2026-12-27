// Bronze, cast and ground: a leaf-bladed spear, a socketed axe with a flared edge, a leaf-shaped sword with no guard.
const ASH = [.24, .165, .095], OAK = [.13, .085, .05], HIDE = [.12, .065, .035], BRONZE = [.42, .25, .10], { sin, cos, PI, max } = Math;
// A blade with a raised middle and two ground edges. rows: [height, half width, half thickness], point last; bend leans it sideways.
function blade(s, rows, dx = 0) {
  for (let r = 0; r + 1 < rows.length; r++) { const [y, w, t, o = 0] = rows[r], [y2, w2, t2, o2 = 0] = rows[r + 1];
    for (const f of [1, -1]) for (const e of [1, -1]) { const a = [dx + o, y, f * t], b = [dx + o + e * w, y, 0], c = [dx + o2 + e * w2, y2, 0], d = [dx + o2, y2, f * t2]; s.plate(BRONZE, ...(f * e > 0 ? [a, b, c, d] : [a, d, c, b])); } }
  return s;
}
const bind = (s, y0, y1, r) => { const n = Math.round((y1 - y0) / .013); for (let i = 0; i < n; i++) s.rod(y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + .8) / n, r, r, HIDE, 8); return s; };
const leaf = (s, y, long, wide) => blade(s, [0, .06, .14, .24, .36, .50, .66, .82, .93, 1].map(t => [y + long * t, max(.001, wide * (t < .24 ? .30 + .70 * sin(t / .24 * PI / 2) : cos((t - .24) / .76 * PI / 2) ** .8)), max(.001, .0085 * (1 - t * .8))]));
const spear = (s, down, up) => leaf(bind(s.rod(down, up, .017, .0145, ASH, 9).rod(up - .13, up - .01, .0215, .0185, BRONZE, 10).rod(up - .135, up - .122, .0245, .0245, BRONZE, 10).rod(up - .01, up + .06, .0185, .006, BRONZE, 10).rod(down - .07, down + .03, .002, .0195, BRONZE, 8), up - .24, up - .15, .0175), up - .005, .25, .034);
export const lance = s => spear(s, -.95, 1.12);
export const shortSpear = s => spear(s, -.95, .98);
export function axe(s) {
  s.rod(-.80, .76, .0185, .0165, OAK, 9).rod(.60, .735, .0265, .0245, BRONZE, 12).rod(.595, .608, .029, .029, BRONZE, 12).rod(.725, .738, .028, .028, BRONZE, 12); bind(s, .46, .585, .0185);
  // The head runs out along -x and flares to a curved edge; a stub on the back balances it.
  const H = [[-.020, .052, .015], [-.05, .036, .0125], [-.09, .034, .0100], [-.125, .046, .0075], [-.150, .066, .0045], [-.166, .080, .0008]], Y = .667;
  for (let i = 0; i + 1 < H.length; i++) { const [x, h, t] = H[i], [x2, h2, t2] = H[i + 1]; for (const f of [1, -1]) { const q = [[x, Y - h, f * t], [x, Y + h, f * t], [x2, Y + h2, f * t2], [x2, Y - h2, f * t2]]; s.plate(BRONZE, ...(f > 0 ? q : q.reverse())); } for (const e of [1, -1]) { const q = [[x, Y + e * h, t], [x, Y + e * h, -t], [x2, Y + e * h2, -t2], [x2, Y + e * h2, t2]]; s.plate(BRONZE, ...(e > 0 ? q : q.reverse())); } }
  for (let i = 0; i < 6; i++) { const a = -PI / 2 + PI * i / 6, b = a + PI / 6, X = -.166, P = v => [X - .020 * cos(v), Y + .080 * sin(v)]; for (const f of [1, -1]) s.plate(BRONZE, [X, Y, f * .0016], [...P(a), 0], [...P(b), 0]); }
  return s.bar(BRONZE, [.015, Y, 0], [.062, Y, 0], .015);
}
export function sword(s) {
  bind(s.rod(-.09, .085, .0125, .0125, OAK, 8), -.085, .08, .0145); s.rod(-.125, -.09, .008, .026, BRONZE, 12).rod(-.135, -.125, .002, .008, BRONZE, 12);
  blade(s, [[.075, .024, .013], [.10, .030, .012], [.13, .026, .0085]]);
  return blade(s, [[.12, .024, .008], [.22, .021, .0078], [.34, .023, .0074], [.46, .0275, .0068], [.55, .027, .0058], [.63, .019, .0042], [.685, .009, .0024], [.71, .001, .0006]]);
}
