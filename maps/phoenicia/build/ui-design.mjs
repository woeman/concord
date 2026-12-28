// Phoenicia's frames and tiles, for ../../iran/build/ui.mjs. Drawn from: the spiny murex shell the purple came from, the curling
// palmettes of Phoenician ivories, the stepped battlements of the coast's temples, waves, and purple cloth.
import path from 'node:path';
const shell = '(P("M0 13C-1 8-7 6-7.4 0C-7.8-5-3.6-8 0-12C3.6-8 7.8-5 7.4 0C7 6 1 8 0 13Z", 1.9) + P("M-6-3.4C-2-1.6 2-1.6 6-3.4M-7 1.6L-11 .4M7 1.6L11 .4M-6.6-3.4L-10.4-6.4M6.6-3.4L10.4-6.4", 1.4) + P("M0 8C-2.4 5-2.2 2 0 .6C2.2 2 2.4 5 0 8Z"))';
// the corner of the view: a line of breaking waves, rolling in from the corner
const crests = [[320, 0], [268, 20], [214, 38], [166, 64], [124, 96], [88, 136], [54, 178], [26, 214], [0, 230]];
const waves = k => crests.map(([x, y], i) => { if (!i) return `M${x * k} ${y * k}`; const [a, b] = crests[i - 1], mx = (a + x) / 2, my = (b + y) / 2, l = Math.hypot(mx, my), q = (l + 17) / l; return `Q${(mx * q * k).toFixed(1)} ${(my * q * k).toFixed(1)} ${(x * k).toFixed(1)} ${(y * k).toFixed(1)}`; }).join('');

export default {
  id: 'phe',
  motif: (fs, dir) => { const s = fs.readFileSync(path.join(dir, '../look.js'), 'utf8'), a = s.indexOf('const P = motifPath'), b = s.indexOf("if (typeof SKY !== 'undefined')"); if (a < 0 || b < a) throw new Error('look.js: motifs not found'); return `{ const ID = 'phe'; ${s.slice(a, b)} }`; },
  corner: `sym(arm(84, { h: 19 })) + taper(bez([[4, 4], [12, 13], [16, 18], [24, 24]]), t => 4 - 2 * t) + G('translate(35 35) rotate(-45) scale(1.2)', ${shell})`,
  smallCorner: `sym(leaf(2, 3, 26, 4.2, 4)) + G('translate(12 12) rotate(-45) scale(.62)', ${shell})`,
  canopy: `sprig + fan(4, 54, -90, -26, i => leaf(0, 0, 50 - i * 7, 10, 0, 0) + C(60 - i * 7, 0, 3)) + G('translate(98 -44) rotate(40) scale(1.5)', ${shell}) + C(58, -88, 3)`,
  crest: `G('translate(0 -13) scale(1.15)', ${shell})`,
  tile: `
    // purple cloth: bands of palmettes and shells between gold selvedges
    const p0 = '#3f1452', p1 = '#6a2384', y = '#e2b552', w = '#efe6d2', t = '#2f8fa0', k = '#1a0824';
    const pal = (X, Y, s) => G(\`translate(\${X} \${Y}) scale(\${s})\`, [-52, -26, 0, 26, 52].map((a, i) => G(\`rotate(\${a})\`, F('M0 0C-4-6-3.5-14 0-19C3.5-14 4-6 0 0Z', i % 2 ? t : w))).join('') + L('M-2 2C-8 5-13 1-12-4M2 2C8 5 13 1 12-4', 2, y) + C(0, 1, 3, y));
    const sh = (X, Y, s) => G(\`translate(\${X} \${Y}) scale(\${s})\`, F('M0 13C-1 8-7 6-7.4 0C-7.8-5-3.6-8 0-12C3.6-8 7.8-5 7.4 0C7 6 1 8 0 13Z', y) + L('M-6-3.4C-2-1.6 2-1.6 6-3.4M-7 1.6L-11 .4M7 1.6L11 .4', 1.4, k) + F('M0 8C-2.4 5-2.2 2 0 .6C2.2 2 2.4 5 0 8Z', p0));
    let c = R(0, 0, 128, 128, p0) + R(0, 64, 128, 64, p1), h = R(0, 0, 128, 128, '#777');
    for (const Y of [0, 64]) { c += R(0, Y + 1, 128, 2.4, y) + R(0, Y + 5, 128, 1.2, w) + R(0, Y + 58.4, 128, 1.2, w) + R(0, Y + 61, 128, 2.4, y); h += R(0, Y + 1, 128, 2.4, W) + R(0, Y + 61, 128, 2.4, W); }
    for (let i = 0; i < 4; i++) { const X = i * 32 + 16; c += i % 2 ? sh(X, 32, 1.15) : pal(X, 43, 1.1); c += i % 2 ? pal(X, 107, 1.1) : sh(X, 96, 1.15); h += C(X, 33, 11, '#ddd') + C(X, 97, 11, '#ddd'); }
    for (let i = 0; i < 128; i += 2) c += R(i, 0, .7, 128, 'rgba(20,4,30,.22)');
    return [c, h];`,
  shapes: {
    top: `R(0, 0, 160, 72) + hang(40, () => F('M-20 71H20C20 82 12 90 0 90C-12 90-20 82-20 71Z') + F('M-3 88H3L0 102Z'))`,
    topO: `hang(40, () => L('M-14 74C-13 82-7 85 0 85C7 85 13 82 14 74', 1.3) + C(0, 78, 2.4) + C(20, 66, 2.2)) + R(0, 60, 160, 1.6)`,
    ledge: `R(0, 40, 160, 92) + hang(40, () => F('M-15 42V26H-10V19H-5V11H5V19H10V26H15V42Z'))`,
    ledgeO: `hang(40, () => C(0, 26, 3.4) + F('M20 52L24.5 57L20 62L15.5 57Z')) + R(0, 46, 160, 2)`,
    span: `F('${waves(1)}L0 0Z')`,
    spanO: `L('${waves(.84)}', 2) + L('${waves(.68)}', 1.4) + C(54, 52, 33, W, 2) + G('translate(54 52) scale(2.1)', ${shell.replace(/P\(/g, 'L(')})`,
    tab: `F('M3 56V26H9V19H15V12H21V4H33V12H39V19H45V26H51V56Z')`,
    end: `F('M4 37C10 33 14 28 15 22H25V14H37V8H193V14H205V22H215C216 28 220 33 226 37C220 41 216 46 215 52H205V60H193V66H37V60H25V52H15C14 46 10 41 4 37Z')`,
  },
  // gold dark, mid, light; the frame's enamel; jewel; cloth ground and thread
  colours: "('#86662c', '#deb868', '#fff0be', '#4f1a66', '#5cc6cc', '#12071b', '#3c1b52')",
  metal: "(('#86662c', '#deb868', '#fff0be'), '#5cc6cc', .9, .55, .03, '#6a2384')", // metal, jewel, relief, gloss, grain, End turn
  lamp: 'tear', jewels: '((54, 52, 6), (214, 38, 4), (26, 214, 4))',
  cut: 'np.minimum(np.hypot(X, Y) - 5, np.minimum(np.hypot(X - 9, Y) - 3.5, np.hypot(X, Y - 9) - 3.5))',
};
