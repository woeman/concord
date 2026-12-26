// Iran's frames and tiles, for ui.mjs. Drawn from: lustre star-and-cross tiles (Kashan), muqarnas, the arcade of the
// Si-o-se-pol bridge in Isfahan, the lobed title panels of Persian books, and the lotus of Persepolis.
import path from 'node:path';
const drop = '(P("M0 12C-9 10-10-1-3-7C1-10.5 7-10 7-6C7-3.4 3.6-3.6 3.8-5.6C9 0 9 11 0 12Z", 1.9) + P("M0 8C-3.6 5-3.6 1-.8-2.4C2.6 1 3 5 0 8Z"))'; // the boteh, or paisley
const half = [[320, 0], [288, 9], [254, 15], [221, 27], [189, 40], [158, 57], [130, 77], [104, 100], [81, 126], [61, 154], [42, 182], [22, 205], [0, 230]];
// a run of small hanging niches: each step bows in towards the corner and ends in a point
const niches = k => half.map(([x, y], i) => { if (!i) return `M${x * k} ${y * k}`; const [a, b] = half[i - 1], mx = (a + x) / 2, my = (b + y) / 2, l = Math.hypot(mx, my), q = (l - 17) / l; return `Q${(mx * q * k).toFixed(1)} ${(my * q * k).toFixed(1)} ${(x * k).toFixed(1)} ${(y * k).toFixed(1)}`; }).join('');

export default {
  id: 'irn',
  // the line ornaments already drawn in look.js
  motif: (fs, dir) => { const s = fs.readFileSync(path.join(dir, '../look.js'), 'utf8'), a = s.indexOf('const P = motifPath'), b = s.indexOf("if (typeof SKY !== 'undefined')"); if (a < 0 || b < a) throw new Error('look.js: motifs not found'); return `{ const ID = 'irn'; ${s.slice(a, b)} }`; },
  corner: `sym(arm(84, { h: 19 })) + taper(bez([[4, 4], [12, 13], [16, 18], [24, 24]]), t => 4 - 2 * t) + G('translate(35 35) rotate(-45) scale(1.15)', ${drop})`,
  smallCorner: `sym(leaf(2, 3, 26, 4.2, 4)) + G('translate(11.5 11.5) rotate(-45) scale(.62)', ${drop})`,
  canopy: `sprig + fan(4, 54, -90, -26, i => leaf(0, 0, 50 - i * 7, 10, 0, 0) + C(60 - i * 7, 0, 3)) + G('translate(98 -44) rotate(40) scale(1.5)', ${drop}) + C(58, -88, 3)`,
  crest: 'petal(0, -14, 13, 12, .24)',
  tile: `
    const b = '#123f86', t = '#168d97', w = '#efe9d6', y = '#e3a02c', k = '#0a2338';
    const st = (x, y0, r) => star(x, y0, r, r * .7654, 8), cr = (x, y0) => G(\`translate(\${x} \${y0})\`, rot(0, 0, 4, () => F('M0-5C-5-9-6-15 0-23C6-15 5-9 0-5Z', w) + F('M0-9C-2.2-12-2.4-15 0-18.5C2.4-15 2.2-12 0-9Z', b)) + C(0, 0, 4.2, y) + C(0, 0, 1.8, k));
    const at = [[32, 32], [96, 32], [32, 96], [96, 96]], x0 = [[0, 0], [64, 0], [0, 64], [64, 64]];
    const s = (x, y0) => F(st(x, y0, 30.6), b) + L(st(x, y0, 26.6), 1.1, y) + rot(x, y0, 8, () => \`<ellipse cx="\${x}" cy="\${y0 - 14}" rx="3.9" ry="7.4" fill="\${w}"/>\` + C(x, y0 - 14.5, 1.9, t)) + C(x, y0, 5.6, y) + C(x, y0, 2.4, k);
    return [R(0, 0, 128, 128, k) + wrap(R(0, 0, 128, 128, t) + at.map(p => F(st(...p, 32.2), k)).join('')) + wrap(x0.map(p => cr(...p)).join('')) + at.map(p => s(...p)).join(''),
      R(0, 0, 128, 128, '#ccc') + at.map(p => F(st(...p, 32.4), '#000') + F(st(...p, 30.6), W)).join('')];`,
  shapes: {
    top: `R(0, 0, 160, 72) + hang(40, () => F('M-20 71H20V76C16 76 13.5 79 13.5 84C10 84 7.5 87 7 92C4 93 1.5 97 0 106C-1.5 97-4 93-7 92C-7.5 87-10 84-13.5 84C-13.5 79-16 76-20 76Z'))`,
    topO: `hang(40, () => F('M0 76C-4 80-4 85 0 90C4 85 4 80 0 76Z') + C(20, 66, 2.2)) + R(0, 60, 160, 1.6)`,
    ledge: `R(0, 43, 160, 89) + '<mask id="ir"><rect width="160" height="60" fill="#fff"/>' + hang(32, () => F('M-10.5 46V27C-10.5 20-5 17 0 11C5 17 10.5 20 10.5 27V46Z', '#000')) + '</mask><g mask="url(#ir)">' + R(0, 4, 160, 42) + '</g>'`,
    ledgeO: `R(0, 4, 160, 1.8) + R(0, 49, 160, 2) + hang(32, () => L('M-10.5 44V27C-10.5 20-5 17 0 11C5 17 10.5 20 10.5 27V44', 1.3) + C(16, 13, 2.2) + F('M16 56L20 60L16 64L12 60Z'))`,
    span: `F('${niches(1)}L0 0Z')`,
    spanO: `L('${niches(.8)}', 2) + L('${niches(.62)}', 1.4) + C(54, 52, 33, W, 2) + rot(54, 52, 12, () => F('M54 52C49 42 49 31 54 24C59 31 59 42 54 52Z') + C(54, 15, 2)) + C(54, 52, 6)`,
    tab: `F('M3 56V25C3 17 11 13 18 9C23 6 26 4 27 1C28 4 31 6 36 9C43 13 51 17 51 25V56Z')`,
    end: `F('M4 37C10 34 13 31 14 26C19 26 23 22 23 17C28 17 32 13 33 8H197C198 13 202 17 207 17C207 22 211 26 216 26C217 31 220 34 226 37C220 40 217 43 216 48C211 48 207 52 207 57C202 57 198 61 197 66H33C32 61 28 57 23 57C23 52 19 48 14 48C13 43 10 40 4 37Z')`,
  },
  // gold dark, mid, light; the frame's enamel; jewel; cloth ground and thread
  colours: "('#80591c', '#dcae58', '#ffe2a2', '#0e5f7c', '#2cc0bd', '#04161d', '#124a5a')",
  metal: "(('#80591c', '#dcae58', '#ffe2a2'), '#c0303a', .9, .55, .03, '#9a2231')", // metal, jewel, relief, gloss, grain, End turn
  lamp: 'tear', jewels: '((54, 52, 6), (221, 22, 4), (18, 200, 4))',
  cut: 'np.minimum(np.hypot(X, Y) - 5, np.minimum(np.hypot(X - 9, Y) - 3.5, np.hypot(X, Y - 9) - 3.5))',
};
