// The headwaters' frames and tiles, for ../../iran/build/ui.mjs. Drawn from: the walls of Diyarbakır, black basalt laid with bands of
// white limestone; the notched, interlocking stones of Artuqid arches; the merlons of its towers; six-pointed knotwork; and snow.
import path from 'node:path';
const flake = "rot(0, 0, 6, () => P('M0 0V-12M0-6.6L-3.4-10M0-6.6L3.4-10', 1.9))";
// the corner of the view: an arch cut from interlocking stones, stepping away from the corner
const steps = [[320, 0], [300, 0], [300, 12], [262, 12], [262, 28], [222, 28], [222, 46], [184, 46], [184, 68], [148, 68], [148, 94], [116, 94], [116, 122], [86, 122], [86, 152], [58, 152], [58, 184], [32, 184], [32, 212], [12, 212], [12, 230], [0, 230]];
const line = k => 'M' + steps.map(([x, y]) => `${(x * k).toFixed(1)} ${(y * k).toFixed(1)}`).join('L');

export default {
  id: 'tig',
  motif: (fs, dir) => { const s = fs.readFileSync(path.join(dir, '../look.js'), 'utf8'), a = s.indexOf('const P = motifPath'), b = s.indexOf("if (typeof SKY !== 'undefined')"); if (a < 0 || b < a) throw new Error('look.js: motifs not found'); return `{ const ID = 'tig'; ${s.slice(a, b)} }`; },
  corner: `sym(P('M0 0H74V6H60V13H46V20H32V27H20V20H12V8H0Z') + P('M64 1V11M50 8V18M36 15V25', 1.6)) + G('translate(39 39) scale(1.25)', ${flake})`,
  smallCorner: `sym(P('M0 0H26V3.4H19V7H12V10.4H0Z')) + G('translate(15.5 15.5) scale(.6)', ${flake})`,
  canopy: `sprig + Array.from({ length: 5 }, (_, i) => P('M' + (18 + i * 26) + ' ' + (-30 + i * 6) + 'v-20h5v5h5v-5h5v5h5v-5h5v26Z')).join('') + G('translate(60 -74) scale(1.2)', ${flake}) + C(98, -58, 3)`,
  crest: `G('translate(0 -14) scale(1.25)', ${flake})`,
  tile: `
    // courses of basalt, bound every fourth course by a band of limestone cut into interlocking stones
    const k = '#14181c', b = ['#383d43', '#41464c', '#30353a', '#4a4f55'], w = '#cfc9ba', w2 = '#e0dbcd', d = '#8e3038';
    let c = R(0, 0, 128, 128, k), h = R(0, 0, 128, 128, '#000');
    [[0, 0, [30, 42, 26, 30]], [22, 0, [44, 28, 38, 18]], [44, 0, [24, 36, 40, 28]]].forEach(([y, o, ws], r) => { let x = r * -9; for (let i = 0; i < 9 && x < 140; i++) { const q = ws[i % 4]; c += R(x + .8, y + .8, q - 1.6, 20.4, b[(i % 4 + r) % 4], 1.4); h += R(x + 1, y + 1, q - 2, 20, '#8a8a8a', 2); for (let j = 0; j < 4; j++) c += C(x + 3 + rnd() * (q - 6), y + 3 + rnd() * 16, .5 + rnd() * .7, '#1f2327'); x += q; } });
    const joggle = X => 'M' + X + ' 66.8H' + (X + 32) + 'V78L' + (X + 27) + ' 83L' + (X + 32) + ' 88V101.2H' + X + 'V88L' + (X - 5) + ' 83L' + X + ' 78Z';
    for (let i = -1; i < 5; i++) { c += F(joggle(i * 32), i % 2 ? w : '#2b3035') + L(joggle(i * 32), 1.5, k); h += F(joggle(i * 32), i % 2 ? '#fff' : '#999') + L(joggle(i * 32), 1.6, '#000'); }
    for (let i = 0; i < 4; i++) { const X = i * 32 + 16; c += F(star(X, 84, 8, 4.6, 6), i % 2 ? w : d) + C(X, 84, 1.8, i % 2 ? '#2b3035' : w2); h += F(star(X, 84, 8, 4.6, 6), i % 2 ? '#fff' : '#ddd'); }
    { let x = -12; const ws = [40, 26, 34, 28]; for (let i = 0; i < 6; i++) { const q = ws[i % 4]; c += R(x + .8, 103, q - 1.6, 24.2, b[(i % 4 + 2) % 4], 1.4); h += R(x + 1, 103.4, q - 2, 23.4, '#8a8a8a', 2); x += q; } }
    return [c, h];`,
  shapes: {
    top: `R(0, 0, 160, 72) + hang(32, () => F('M-16 71H16V78H11V86H6V94L0 101L-6 94V86H-11V78H-16Z'))`,
    topO: `hang(32, () => F(star(0, 82, 5.6, 3.2, 6))) + R(0, 60, 160, 1.6)`,
    ledge: `R(0, 40, 160, 92) + hang(40, () => F('M-14 42V14H-9V20H-4V14H4V20H9V14H14V42Z'))`,
    ledgeO: `hang(40, () => R(-1.6, 26, 3.2, 10) + F(star(20, 57, 5, 2.9, 6))) + R(0, 46, 160, 2)`,
    span: `F('${line(1)}L0 0Z')`,
    spanO: `L('${line(.86)}', 2) + [[40, 40, 26], [98, 28, 13], [28, 98, 13], [150, 20, 8], [20, 150, 8]].map(([x, y, r]) => F(star(x, y, r, r * .58, 6)) + C(x, y, r * 1.22, W, 1.6)).join('')`,
    tab: `F('M3 56V14H10V20H17V8H23V14H31V8H37V20H44V14H51V56Z')`,
    end: `F('M4 30H12V20H22V10H208V20H218V30H226V44H218V54H208V64H22V54H12V44H4Z')`,
  },
  // silver dark, mid, light; the frame's enamel; jewel; cloth ground and thread
  colours: "('#4d5c67', '#b0bec8', '#f4fafc', '#27485d', '#8ed3e6', '#0c1116', '#1d2c38')",
  metal: "(('#4d5c67', '#b0bec8', '#f4fafc'), '#7fcbe2', .95, .5, .05, '#2b5d78')", // metal, jewel, relief, gloss, grain, End turn
  lamp: 'box', jewels: '((40, 40, 7), (98, 28, 4), (28, 98, 4))',
  cut: 'np.minimum(np.maximum(X, Y) - 5, np.maximum(X - 5, Y - 5) + 4)',
};
