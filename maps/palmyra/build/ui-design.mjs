// Palmyra's frames, tiles and buttons, for ../../iran/build/ui.mjs. Drawn from what the city carved and wove: the pearl-ringed
// roundels of its silks, vine scrolls and rosettes from the tower tombs, bead-and-reel, acanthus, the Great Colonnade with its
// statue brackets, the tablet with wing handles, the date palm, and the loaded camel that paid for it all. No writing.
// The apron is the crest turned over, and the frame's lower corners are its upper ones turned over: a camel and a palm must not hang
// by their feet. So run it twice, and take those two pictures from a second run with UPRIGHT=0, which puts a rosette in both places:
//   node maps/iran/build/ui.mjs maps/palmyra/build/ui-design.mjs maps/palmyra/ui; UPRIGHT=0 node ... /tmp/ui0; cp /tmp/ui0/{apron,frame}.webp maps/palmyra/ui
import path from 'node:path';
const upright = process.env.UPRIGHT !== '0';
const leaf5 = 'M0 0C-3-2-7-1-9-4C-7-5-7-6-10-9C-7-10-5-10-4.5-11C-5-14-3-17 0-20C3-17 5-14 4.5-11C5-10 7-10 10-9C7-6 7-5 9-4C7-1 3-2 0 0Z';
// a loaded dromedary walking to the right, feet at y = 0, about 62 wide and 58 high. Its load is a round silk bale
const camel = 'M-21-31C-23-25-22-20-24-14L-26-2L-28 0H-21.5L-20-13L-16-22L-15-13L-19-2L-20.5 0H-14L-11-13L-9.5-22C-4-20 4-20 9-22L10-12L8.5-2L7.5 0H13.5L14.5-12L16-20L18-12L20-2L19.5 0H25.5L24-3L22-14L22-25C26-26 30-29 32-34C34-40 33-45 35-48C38-47 42-47 44.5-48.5C45.5-50.5 43-52 40.5-52.5C39-55.5 35-56.5 32.5-54.5L31.5-57L30-53.5C27.5-50 28-45 26.5-41C25-37.5 22-36.5 19-37C17-38 16-39 14-39.5L-12-39.5C-16-38-20-36-21-31ZM-21-31C-25-29-26-25-26-20L-27.5-17L-26.5-22C-26-27-24-31-21-33Z';
const bale = 'M-15-35C-16-46-8-50 1-50C10-50 17-46 16-35C15-27 10-24 0-24C-9-24-14-27-15-35Z';
const load = 'M-11-49C-11-57-4-60 1-60C6-60 13-57 13-49Z';
// ropes and the edge of the bale are cut into the casting
const cut = '<path d="M-15-35C-16-27-14-24 0-24S17-27 16-35M-15-36C-6-33 7-33 16-36M-11-50.5C-5-48 7-48 13-50.5M-5-50C-8-42-8-32-6-25M7-50C10-42 10-32 8-25" fill="none" stroke="#000" stroke-width="1.5"/>';
const roundel = (x, y, r, n) => `C(${x}, ${y}, ${r}, W, ${(r * .07).toFixed(1)}) + rot(${x}, ${y}, ${n}, () => C(${x}, ${y - r * .84}, ${(r * .088).toFixed(2)})) + C(${x}, ${y}, ${(r * .68).toFixed(1)}, W, ${(r * .05).toFixed(1)})`;
const petals = (x, y, r, n, w = .3) => `rot(${x}, ${y}, ${n}, () => F('M${x} ${(y - r * .26).toFixed(1)}C${(x - r * w).toFixed(1)} ${(y - r * .5).toFixed(1)} ${(x - r * w * .9).toFixed(1)} ${(y - r * .96).toFixed(1)} ${x} ${(y - r).toFixed(1)}C${(x + r * w * .9).toFixed(1)} ${(y - r * .96).toFixed(1)} ${(x + r * w).toFixed(1)} ${(y - r * .5).toFixed(1)} ${x} ${(y - r * .26).toFixed(1)}Z'))`;
// the corner of the view is the haunch of a great arch: points along its curve
const arc = (k, t) => { const p = [[320, 12], [168, 15], [16, 100], [12, 230]], u = 1 - t, q = i => u ** 3 * p[0][i] + 3 * u * u * t * p[1][i] + 3 * u * t * t * p[2][i] + t ** 3 * p[3][i], d = i => 3 * u * u * (p[1][i] - p[0][i]) + 6 * u * t * (p[2][i] - p[1][i]) + 3 * t * t * (p[3][i] - p[2][i]), l = Math.hypot(d(0), d(1)); return [q(0) + d(1) / l * k, q(1) - d(0) / l * k]; };
const along = (k, a = 0, b = 1, n = 40) => 'M' + Array.from({ length: n + 1 }, (_, i) => arc(k, a + (b - a) * i / n).map(v => v.toFixed(1)).join(' ')).join('L');
const beads = (() => { // bead and reel, evenly spaced by length
  const S = []; let s = 0, p = arc(9, .02); for (let i = 1; i <= 800; i++) { const q = arc(9, .02 + .96 * i / 800); s += Math.hypot(q[0] - p[0], q[1] - p[1]); S.push([s, q, Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI]); p = q; }
  const n = Math.round(s / 13); return Array.from({ length: n }, (_, i) => { const [, q, a] = S.find(e => e[0] >= (i + .5) * s / n); return `G('translate(${q[0].toFixed(1)} ${q[1].toFixed(1)}) rotate(${a.toFixed(1)})', '<ellipse rx="3.7" ry="2.3" fill="#fff"/>' + R(-7.4, -2.4, 1.3, 4.8) + R(6.1, -2.4, 1.3, 4.8))`; }).join(' + ');
})();
// the scroll that runs along each arm of the spandrel: three turns, each closing on a leaf, a bunch or a rosette
const scroll = `L('M92 34C108 20 124 18 132 28C138 38 126 46 119 39C115 34 120 29 124 32M128 23C142 10 160 12 166 20C172 31 158 36 153 29C151 25 155 21 158 24M164 17C176 7 194 8 200 14C204 21 194 24 191 19M199 12C212 6 232 8 252 6', 3) + G('translate(105 23) rotate(-28) scale(.86)', F('${leaf5}')) + G('translate(146 13) rotate(18) scale(.72) translate(0 20)', F('${leaf5}')) + G('translate(136 35) rotate(150) scale(.6)', F('${leaf5}')) + G('translate(176 24) rotate(128) scale(.6)', F('${leaf5}')) + G('translate(212 9) rotate(100) scale(.56)', F('${leaf5}'))`;

export default {
  id: 'syr',
  motif: (fs, dir) => { const s = fs.readFileSync(path.join(dir, 'art-part.js'), 'utf8'), a = s.indexOf('const P = motifPath'), b = s.indexOf('// The city from the desert'); if (a < 0 || b < a) throw new Error('art-part.js: motifs not found'); return `{ const ID = 'syr'; ${s.slice(a, b)}${upright ? '' : 'MOTIFS[ID].emblem = C(32, 32, 30, .9, false, 1.1) + pearls(32, 32, 25.4, 20, 1.9) + C(32, 32, 20.6, .6, false, .9) + bloom(32, 32, 17.5, 10);'} }`; },
  // a palmette in the corner: seven fronds spread from two volutes, a pearl at the end of each
  corner: `[[45, 50, 5.6], [23.5, 45, 4.9], [66.5, 45, 4.9]].map(([a, l, w]) => G('rotate('+a+')', P('M11 0C'+(l*.4)+' '+(-w)+' '+(l*.86)+' '+(-w*.9)+' '+l+' 0C'+(l*.86)+' '+(w*.9)+' '+(l*.4)+' '+w+' 11 0Z') + C(l + 4.2, 0, 1.9))).join('') + P('M0 0H15A15 15 0 0 1 0 15Z') + sym(taper([...bez([[14, 3], [40, 2], [52, 18], [66, 14]], 20), ...spiral(66, 8.4, 5.6, 1, 90, -250, 26)], t => 1.4 + 2.8 * Math.sin(Math.PI * Math.min(1, t * 1.1 + .05))) + leaf(70, 3, 20, 3.2, 2) + C(93, 3.4, 1.7))`,
  smallCorner: `[[45, 20, 3.2], [20, 18, 2.6], [70, 18, 2.6]].map(([a, l, w]) => G('rotate('+a+')', P('M5 0C'+(l*.4)+' '+(-w)+' '+(l*.86)+' '+(-w*.9)+' '+l+' 0C'+(l*.86)+' '+(w*.9)+' '+(l*.4)+' '+w+' 5 0Z'))).join('') + P('M0 0H7A7 7 0 0 1 0 7Z') + sym(leaf(8, 1, 17, 1.9, 3))`,
  // palm fronds arch over the medallion; a loaded camel walks in from either side
  canopy: `[[-90, 78], [-65.5, 74], [-42, 58]].map(([a, l]) => G('rotate('+a+') translate(49 0)', taper([[0, 0], [l * .5, 0], [l, 0]], t => 4.6 - 3.4 * t) + Array.from({ length: 11 }, (_, i) => { const x = 7 + i * (l - 9) / 10.5, k = (l * .3) * (.55 + .5 * Math.sin(Math.PI * Math.min(1, i / 11 + .22))) * (1 - i * .035); return [1, -1].map(q => G('translate('+x+' 0) scale(1 '+q+') rotate('+(52 - i * 2.6)+')', P('M-1.6 0C'+(k*.3)+' -2.9 '+(k*.75)+' -2.2 '+k+' .6C'+(k*.7)+' 1.6 '+(k*.3)+' 1.7 -1.6 0Z'))).join(''); }).join(''))).join('') +
    [[46, -84], [51, -90], [55, -82], [84, -58], [90, -62], [91, -54]].map(p => C(...p, 3.1)).join('') +
    G('translate(112 6) scale(-.98 .98)', P('${camel}') + P('${bale}') + P('${load}') + '${cut}') +
    P('M50 8H206V15H50Z') + P('M58 20H196', 2.4) + [0,1,2,3,4,5,6,7,8,9].map(i => C(62 + i * 14.6, 26, 2.5)).join('') +
    G('translate(146 5) scale(1 -1)', arm(58, { h: 15, r: 9 })) + G('translate(170 6)', P('M-1.4 0L-.8-44H1.4L2.2 0Z') + [-172, -140, -108, -72, -40, -8].map(a => G('translate(.4 -44) rotate('+a+')', P('M0 0C5-5 15-5 21 2C15 0 7 3 0 0Z'))).join('') + C(-5, -38, 2.4) + C(6, -38, 2.4))`,
  crest: upright ? `G('translate(-2 -1) scale(.53)', P('${camel}') + P('${bale}') + P('${load}') + '${cut}')` : `petal(0, -14, 13.5, 10, .2)`,
  // woven silk, purple on purple: pearl roundels with a rosette, a four-petalled flower between them, one thread of dull gold
  tile: `
    const g = '#26132d', p = '#3c2146', q = '#4b2b56', o = '#7a5433';
    const big = (x, y, a, b, c) => C(x, y, 30, a) + rot(x, y, 20, () => C(x, y - 26, 2.5, c)) + C(x, y, 21.6, b) + C(x, y, 21.6, c, 1) + rot(x, y, 8, () => F('M'+x+' '+(y-5)+'C'+(x-6.5)+' '+(y-9)+' '+(x-6)+' '+(y-18.5)+' '+x+' '+(y-19.5)+'C'+(x+6)+' '+(y-18.5)+' '+(x+6.5)+' '+(y-9)+' '+x+' '+(y-5)+'Z', a)) + C(x, y, 3.6, c);
    const small = (x, y, a, c) => rot(x, y, 4, () => F('M'+x+' '+(y-3)+'C'+(x-7)+' '+(y-8)+' '+(x-4)+' '+(y-14)+' '+x+' '+(y-21)+'C'+(x+4)+' '+(y-14)+' '+(x+7)+' '+(y-8)+' '+x+' '+(y-3)+'Z', a) + C(x + 9, y - 9, 1.8, c), 0) + C(x, y, 2.4, c);
    const draw = (a, b, c, d) => wrap([[32, 32], [96, 96]].map(([x, y]) => big(x, y, a, b, c)).join('') + [[96, 32], [32, 96]].map(([x, y]) => small(x, y, d, c)).join(''));
    return [R(0, 0, 128, 128, g) + draw(p, g, o, q), R(0, 0, 128, 128, '#777') + draw('#a4a4a4', '#777', W, '#aaa')];`,
  shapes: {
    // the lintel: an entablature with bead and reel under it, then a row of acanthus leaves hanging from it
    top: `R(0, 0, 160, 72) + hang(32, () => F('M-16 71H16V75C13 75 12 78 12 82C12 92 6 97 0 105C-6 97-12 92-12 82C-12 78-13 75-16 75Z') + F('M13 74H19L16 90Z'))`,
    topO: `hang(32, () => L('M0 77V98M0 84C-4 83-6 80-6.5 77M0 91C-5 90-8 86-8.5 82M0 84C4 83 6 80 6.5 77M0 91C5 90 8 86 8.5 82', 1.5)) + hang(16, () => '<ellipse cx="4" cy="62.4" rx="4.6" ry="2.5" fill="#fff"/>' + R(10.6, 59.8, 1.5, 5.2) + R(13.4, 59.8, 1.5, 5.2))`,
    // the parapet is the Great Colonnade: columns with leafy heads and statue brackets, open between, a lintel on top
    ledge: `R(0, 42, 160, 90) + R(0, 1, 160, 7) + hang(40, () => R(-5.6, 12, 11.2, 32) + F('M-12.5 7H12.5V10L9.4 11.6C9 15 6 17 5.6 20H-5.6C-6 17-9 15-9.4 11.6L-12.5 10Z') + F('M-10.5 43V39.6H-8V36.6H8V39.6H10.5V43Z'))`,
    ledgeO: `R(0, 3, 160, 1.8) + R(0, 46, 160, 1.8) + hang(40, () => F('M-10.4 7.6H10.4L8 11.4C7.2 15 4.4 16.6 4 19H-4C-4.4 16.6-7.2 15-8 11.4Z') + R(-3.5, 19.8, 7, 17) + R(-6.6, 37.6, 13.2, 3.4)) + hang(16, () => '<ellipse cx="4" cy="54" rx="4.4" ry="2.4" fill="#fff"/>' + R(10.5, 51.6, 1.4, 4.8) + R(13.3, 51.6, 1.4, 4.8)) + R(0, 60.4, 160, 1.4)`,
    span: `F('M0 0H320V12C168 15 16 100 12 230H0Z')`,
    spanO: `L('${along(17, .03, .97)}', 1.7) + ${beads} + ${roundel(47, 45, 35, 22)} + ${petals(47, 45, 21, 10)} + ${scroll} + G('matrix(0 1 1 0 0 0)', G('translate(0 -2) scale(.8 .74)', ${scroll}))`,
    // a small shrine front: gable and posts
    tab: `F('M4 56V23H1.6V17.6L27 3L52.4 17.6V23H50V56Z')`,
    // the tablet with wing handles that stood over every tomb door
    end: `F('M30 8H200V22L226 9V65L200 52V66H30V52L4 65V9L30 22Z')`,
  },
  colours: "('#8a5a26', '#d9a64e', '#f6dfa6', '#4a2056', '#37b5ac', '#1b0d20', '#3f2249')",
  metal: "(('#8a5a26', '#d9a64e', '#f6dfa6'), '#37b5ac', .8, .34, .022, '#14706d')",
  lamp: 'globe', jewels: '((47, 45, 6),)',
  cut: 'np.hypot(X - 3.5, Y - 3.5) - 6',
};
