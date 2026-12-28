// Hatti's frames and tiles, for ../../iran/build/ui.mjs. Drawn from: the bronze sun discs of the royal graves at Alaca, the twisted
// band that Hittite seal cutters loved, the rounded battlements of a clay model tower, the parabolic gates, mountain gods and lightning.
import path from 'node:path';
const disc = '(P("M-9 0A9 9 0 1 0 9 0A9 9 0 1 0-9 0Z", 1.9) + P("M-8-4H8M-9 0H9M-8 4H8M-4-8V8M0-9V9M4-8V8", 1) + [-60, -30, 0, 30, 60].map(a => G("rotate(" + a + ")", P("M0-9V-13", 1.4) + C(0, -14.4, 1.7))).join(""))';
const discL = '(L("M-9 0A9 9 0 1 0 9 0A9 9 0 1 0-9 0Z", 1.9) + L("M-8-4H8M-9 0H9M-8 4H8M-4-8V8M0-9V9M4-8V8", 1) + [-60, -30, 0, 30, 60].map(a => G("rotate(" + a + ")", L("M0-9V-13", 1.4) + C(0, -14.4, 1.7))).join(""))';
// the corner of the view: a range of snow peaks with the storm behind it
const peaks = [[320, 0], [300, 16], [282, 10], [252, 44], [228, 32], [196, 70], [178, 60], [138, 104], [118, 98], [96, 138], [70, 142], [58, 178], [36, 180], [26, 214], [10, 218], [0, 236]];
const ridge = k => peaks.map(([x, y], i) => `${i ? 'L' : 'M'}${(x * k).toFixed(1)} ${(y * k).toFixed(1)}`).join('');
const twist = "[0, 1].map(j => L(Array.from({ length: 17 }, (_, i) => (i ? 'L' : 'M') + i * 10 + ' ' + (47 + 5 * Math.sin(i * Math.PI / 2 + j * Math.PI)).toFixed(1)).join(''), 1.5)).join('')";

export default {
  id: 'hat',
  motif: (fs, dir) => { const s = fs.readFileSync(path.join(dir, '../look.js'), 'utf8'), a = s.indexOf('const P = motifPath'), b = s.indexOf("if (typeof SKY !== 'undefined')"); if (a < 0 || b < a) throw new Error('look.js: motifs not found'); return `{ const ID = 'hat'; ${s.slice(a, b)} }`; },
  corner: `sym(arm(84, { h: 19 })) + taper(bez([[4, 4], [12, 13], [16, 18], [24, 24]]), t => 4 - 2 * t) + G('translate(36 36) rotate(135) scale(1.15)', ${disc})`,
  smallCorner: `sym(leaf(2, 3, 26, 4.2, 4)) + G('translate(12 12) rotate(135) scale(.6)', ${disc})`,
  canopy: `sprig + fan(4, 54, -90, -26, i => leaf(0, 0, 50 - i * 7, 10, 0, 0) + C(60 - i * 7, 0, 3)) + G('translate(98 -44) rotate(40) scale(1.5)', ${disc}) + C(58, -88, 3)`,
  crest: `G('translate(0 -9) scale(1.1)', ${disc})`,
  tile: `
    // a flat-woven rug of the plateau: stepped lozenges and sun discs in madder, indigo and undyed wool
    const p0 = '#6b2417', p1 = '#22394a', y = '#d0a04c', w = '#e6dcc2', t = '#4f8f7c', k = '#160d0a';
    const step = (X, Y, a, b, c) => { let o = ''; for (let i = -5; i <= 5; i++) { const n = 5 - Math.abs(i); o += R(X - (n * 2.6 + 1.3), Y + i * 4 - 2, n * 5.2 + 2.6, 4, n > 3 ? a : n > 1 ? a : b); if (n > 1) o += R(X - (n * 2.6 - 3.9), Y + i * 4 - 2, n * 5.2 - 7.8 + .01, 4, b); if (n > 3) o += R(X - 2.6, Y + i * 4 - 2, 5.2, 4, c); } return o; };
    const sun = (X, Y, s) => G(\`translate(\${X} \${Y}) scale(\${s})\`, C(0, 0, 9, y) + L('M-8-4H8M-9 0H9M-8 4H8M-4-8V8M0-9V9M4-8V8', 1, k) + [-60, -30, 0, 30, 60].map(a => G(\`rotate(\${a})\`, L('M0-9V-13', 1.6, y) + C(0, -14.4, 1.9, w))).join(''));
    let c = R(0, 0, 128, 128, p0) + R(0, 64, 128, 64, p1), h = R(0, 0, 128, 128, '#777');
    for (const Y of [0, 64]) { c += R(0, Y + 1, 128, 2.4, y) + R(0, Y + 5, 128, 1.4, w) + R(0, Y + 57.6, 128, 1.4, w) + R(0, Y + 61, 128, 2.4, y); for (let i = 0; i < 16; i++) c += R(i * 8, Y + 3.4, 4, 1.6, w); h += R(0, Y + 1, 128, 2.4, W) + R(0, Y + 61, 128, 2.4, W); }
    for (let i = 0; i < 4; i++) { const X = i * 32 + 16; c += i % 2 ? sun(X, 35, 1.05) : step(X, 32, w, t, y); c += i % 2 ? step(X, 96, y, p0, w) : sun(X, 99, 1.05); h += C(X, 33, 11, '#ddd') + C(X, 97, 11, '#ddd'); }
    for (let i = 0; i < 128; i += 2) c += R(i, 0, .7, 128, 'rgba(12,8,6,.24)');
    return [c, h];`,
  shapes: {
    top: `R(0, 0, 160, 72) + hang(40, () => F('M-20 71H20V76H12V82H6V90H-6V82H-12V76H-20Z') + F('M-3 88H3L0 102Z'))`,
    topO: `${twist} + hang(40, () => C(0, 80, 2.6)) + R(0, 37, 160, 1.6) + R(0, 57, 160, 1.6)`,
    ledge: `R(0, 40, 160, 92) + hang(40, () => F('M-15 42C-15 24-8 12 0 11C8 12 15 24 15 42Z'))`, // the rounded battlements of Hattusa
    ledgeO: `hang(40, () => C(0, 27, 3.2) + F('M20 52L24.5 57L20 62L15.5 57Z')) + R(0, 46, 160, 2)`,
    span: `F('${ridge(1)}L0 0Z')`,
    spanO: `L('${ridge(.84)}', 2) + L('${ridge(.66)}', 1.3) + C(54, 52, 33, W, 2) + G('translate(54 55) scale(1.75)', ${discL})`,
    tab: `F('M3 56V34C4 18 15 5 27 4C39 5 50 18 51 34V56Z')`,
    end: `F('M4 37L15 26V22H25V14H37V8H193V14H205V22H215V26L226 37L215 48V52H205V60H193V66H37V60H25V52H15V48Z')`,
  },
  // bronze dark, mid, light; the frame's enamel; jewel; cloth ground and thread
  colours: "('#74562c', '#cfa05c', '#f6dfb0', '#2a4152', '#6fc79e', '#0d141b', '#2b3f50')",
  metal: "(('#74562c', '#cfa05c', '#f6dfb0'), '#6fc79e', .95, .45, .05, '#7a2f1e')", // metal, jewel, relief, gloss, grain, End turn
  lamp: 'tear', jewels: '((54, 55, 6), (196, 70, 4), (26, 214, 4))',
  cut: 'np.minimum(np.hypot(X, Y) - 5, np.minimum(np.hypot(X - 9, Y) - 3.5, np.hypot(X, Y - 9) - 3.5))',
};
