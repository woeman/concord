// The Israel map's frames and tiles, for ../../iran/build/ui.mjs:
//   node maps/iran/build/ui.mjs maps/israel/build/ui-design.mjs maps/israel/ui
// Drawn from finds of the Bronze and Iron Ages: the stone capitals with two great volutes springing from a triangle (Megiddo, Hazor,
// Samaria, Ramat Rahel), the little balustrade of such columns from Ramat Rahel, the lotus chains and curling palms of the Samaria and
// Megiddo ivories, pomegranates, almond blossom, olive sprays and the rosette stamped on Judah's jar handles.
// Ivory and olive bronze on a very dark pomegranate red.
import path from 'node:path';

const n = v => +v.toFixed(2), rad = a => a * Math.PI / 180;
// one volute of the capital: up the side of the triangle, over the top and round into its eye. q is 1 (right) or -1 (left)
const volute = (q, turns = 1.5, r0 = 10.4, r1 = 1.6) => { let d = `M${n(q * 7.2)} 13L${n(q * 2.1)} -1`; for (let i = 0; i <= 34; i++) { const t = i / 34, a = rad(188 + 360 * turns * t), r = r0 + (r1 - r0) * Math.pow(t, .86); d += `L${n(q * (12.4 + r * Math.cos(a)))} ${n(-1.4 + r * Math.sin(a))}`; } return d; };
const V = volute(1) + volute(-1), TRI = 'M0 1L5 13H-5Z', SHAFT = 'M-9.4 13.6H9.4V16.2H-9.4ZM-7.4 17.4H-3.1V29H-7.4ZM-2 17.4H2V29H-2ZM3.1 17.4H7.4V29H3.1Z', ABACUS = 'M-17-15.2H17L15-12.4H-15Z';
// almond blossom: five petals, each with a small notch
const PETAL = 'M0 0C-4.6-2.4-5-8.2-1.5-10L0-8.8L1.5-10C5-8.2 4.6-2.4 0 0Z';
// a pomegranate hanging down: round fruit, its crown of teeth below
const POM = 'M0-8C6-8 8.6-4 8.6 0C8.6 4.6 5.4 7.6 2.6 8.4L5 13L1.6 11.2L0 14L-1.6 11.2L-5 13L-2.6 8.4C-5.4 7.6-8.6 4.6-8.6 0C-8.6-4-6-8 0-8Z';
// a lotus flower, open upward, as in the ivory friezes
const LOTUS = 'M0-13C3-8.4 3.4-3 0 3C-3.4-3-3-8.4 0-13ZM-2 3.4C-6.6 0-8-5.6-6.6-10.8C-3.4-7.6-1.8-2.6-2 3.4ZM2 3.4C6.6 0 8-5.6 6.6-10.8C3.4-7.6 1.8-2.6 2 3.4ZM-3 4.6C-8.6 3.8-12.4 0-13-5.6C-8.4-4.4-4.4-.6-3 4.6ZM3 4.6C8.6 3.8 12.4 0 13-5.6C8.4-4.4 4.4-.6 3 4.6ZM-3.6 6H3.6L2.4 9H-2.4Z';
// strings of drawing code for the tools. o: ui-ornament.js (P fills, or strokes with a width), w: ui-worlds.js (F fills, L strokes)
const capO = w => `(P('${V}', ${w}) + P('${TRI}') + P('${ABACUS}') + P('${SHAFT}'))`, capW = w => `(L('${V}', ${w}) + F('${TRI}') + F('${ABACUS}') + F('${SHAFT}'))`;
const blossom = f => `([0,72,144,216,288].map(a => G('rotate(' + a + ')', ${f}('${PETAL}'))).join('') )`;
// an olive spray of length 84 along x: a bending stem, paired narrow leaves, a few fruits
const spray = 'taper(bez([[0,0],[24,10],[50,12],[84,4]]), t => 2.6 - 1.7 * t) + [[8,3,-34],[20,7,-30],[33,9,-26],[46,9,-22],[59,8,-18],[71,6,-14]].map(([x,y,a],i) => leaf(x,y,17-i,3.1,a) + leaf(x+4,y+1,15-i,3,46-i*3,-.35)).join("") + leaf(82,4,11,2.6,-6) + P("M27 15A3.2 4 0 1 0 27 23A3.2 4 0 1 0 27 15ZM53 15A3 3.8 0 1 0 53 22.6A3 3.8 0 1 0 53 15Z")';
// the edge of the view's corner: soft scallops that meet in small points
const edge = k => `M${n(320 * k)} ${n(9 * k)}` + [[300, 11, 268, 24, 252, 20], [240, 34, 208, 46, 190, 38], [180, 58, 158, 72, 138, 66], [134, 92, 116, 108, 98, 102], [98, 124, 82, 142, 62, 138], [64, 160, 50, 178, 34, 176], [34, 200, 22, 214, 9, 230]].map(c => 'C' + c.map(v => n(v * k)).join(' ')).join('');

export default {
  id: 'isr',
  motif: (fs, dir) => { // the line ornaments live with the rest of the dress
    for (const f of ['../dress.js', '../look.js']) { const p = path.join(dir, f); if (!fs.existsSync(p)) continue; const s = fs.readFileSync(p, 'utf8'), a = s.indexOf('const P = motifPath'), b = s.indexOf("if (typeof SKY !== 'undefined')"); if (a > 0 && b > a) return `{ const ID = 'isr'; ${s.slice(a, b)} }`; }
    throw new Error('the motifs were not found in dress.js or look.js');
  },
  corner: `sym(G('translate(15 3) scale(.86)', ${spray})) + G('translate(34 34) rotate(135) scale(1.12)', ${capO(2.7)} + G('translate(0 -24.6) scale(.66)', ${blossom('P')}))`,
  smallCorner: `sym(leaf(8, 2.6, 21, 3.2, 4) + leaf(12, 3, 11, 2.6, 34)) + G('translate(11.5 11.5) rotate(135) scale(.5)', ${capO(3.1)})`,
  canopy: `G('translate(98 -24) scale(2.35)', P('${volute(1).replace(/^M[^L]*L[^L]*L/, 'M-24 15C-12 16 -3 12 ')}', 3) + leaf(-9, 11, 17, 3, -74, -.3))
    + [[-90,46,14],[-61,38,12.6],[-36,27,10]].map(([a, l, w]) => G('rotate(' + a + ') translate(48 0)', P('M0 0C' + l * .3 + ' ' + -w * .7 + ' ' + l * .78 + ' ' + -w + ' ' + l + ' 0C' + l * .78 + ' ' + w + ' ' + l * .3 + ' ' + w * .7 + ' 0 0Z'))).join('') + G('translate(0 -109) scale(1.3)', ${blossom('P')})
    + G('translate(76 5) rotate(-11) scale(1.3)', ${spray}) + taper(bez([[112,-48],[126,-62],[152,-66],[166,-48]]), t => 3.4 - 1.4 * t) + G('translate(168 -35) rotate(-10) scale(1.1)', P('${POM}')) + leaf(128,-58,22,4.4,-56) + leaf(144,-62,24,4.2,-26)`,
  crest: `G('translate(0 -17) scale(.98)', ${capO(2.7)})`,
  tile: `
    // half a tile of dark pomegranate cloth with a faint rosette, half a register of carved ivory: lotus and volute capitals in a chain
    const g0 = '#2a0c17', g1 = '#341220', lo = '#3a1322', iv = '#a8946f', iv2 = '#c0ad86', dk = '#1b070e', bz = '#8a7440', gr = '#8ba370', pk = '#c98f8b';
    const ros = (X, Y, r, c) => rot(X, Y, 8, () => \`<ellipse cx="\${X}" cy="\${n(Y - r * .6)}" rx="\${n(r * .21)}" ry="\${n(r * .36)}" fill="\${c}"/>\`) + C(X, Y, r * .17, c) + C(X, Y, r * 1.14, c, 1);
    const cap = (X, Y, s, c, c2) => G(\`translate(\${X} \${Y}) scale(\${s})\`, L('${V}', 3, c) + F('${TRI}', c2) + F('${ABACUS}', c) + F('${SHAFT}', c));
    const lot = (X, Y, s, c) => G(\`translate(\${X} \${Y}) scale(\${s})\`, F('${LOTUS}', c));
    let c = R(0, 0, 128, 128, g0) + R(0, 66, 128, 60, dk), h = R(0, 0, 128, 128, '#5c5c5c') + R(0, 66, 128, 60, '#333');
    c += ros(32, 33, 13, g1) + ros(96, 33, 13, g1) + [0, 64, 128].map(X => F(\`M\${X} 20L\${X + 7} 33L\${X} 46L\${X - 7} 33Z\`, g1)).join('');
    for (const [Y, H, a, v] of [[62, 1.6, bz, '#aaa'], [65, 3, iv, '#eee'], [122.6, 3, iv, '#eee'], [127, 1.6, bz, '#aaa']]) { c += R(0, Y, 128, H, a); h += R(0, Y, 128, H, v); }
    for (const X of [0, 64, 128]) { c += lot(X, 99, 1.35, iv); h += lot(X, 99, 1.35, W); }
    for (const X of [32, 96]) { c += cap(X, 92, .94, iv, iv2); h += cap(X, 92, .94, W, W); }
    const ch = 'M0 112Q16 124 32 112Q48 124 64 112Q80 124 96 112Q112 124 128 112'; c += L(ch, 1.8, bz); h += L(ch, 1.8, '#bbb');
    for (const X of [16, 48, 80, 112]) { c += C(X, 117.4, 2, gr) + C(X, 76, 1.6, pk); h += C(X, 117.4, 2, W) + C(X, 76, 1.6, '#bbb'); }
    // wear: fine cracks along the grain of the tusk
    for (let i = 0; i < 26; i++) { const X = rnd() * 128, Y = 68 + rnd() * 50; c += L(\`M\${n(X)} \${n(Y)}l\${n(3 + rnd() * 7)} \${n(rnd() * 1.6 - .8)}\`, .5, 'rgba(50,20,16,.42)'); }
    return [c, h];`,
  shapes: {
    top: `R(0, 0, 160, 72) + hang(40, () => F('M-20 71H20C19 80 12 85 7 86C6 92 4 95 0 97C-4 95-6 92-7 86C-12 85-19 80-20 71Z')) + hang(40, () => G('translate(20 88) scale(.84)', F('M-1-20H1V-6H-1Z') + F('${POM}')))`,
    topO: `hang(40, () => G('translate(0 84) scale(.82 -.82)', F('${LOTUS}')) + G('translate(20 88) scale(.62)', F('${POM}'))) + R(0, 60, 160, 1.5)`,
    // the balustrade: short columns whose capitals touch, under a rail
    ledge: `R(0, 40, 160, 92) + R(0, 0, 160, 4.6) + hang(40, () => C(10.6, 14.6, 9.6) + C(-10.6, 14.6, 9.6) + F('M-8 4H8V24H-8Z') + R(-7.6, 22, 15.2, 20) + R(-7.4, 37, 14.8, 4))`,
    ledgeO: `hang(40, () => G('translate(0 15.8) scale(.86)', ${capW(2.5)}) + C(20, 52, 1.7)) + hang(20, () => F('M10 47.4L13.4 52L10 56.6L6.6 52Z')) + R(0, 44.6, 160, 1.5) + R(0, 58.6, 160, 1.3)`,
    span: `F('${edge(1)}H0V0H320Z')`,
    spanO: `G('translate(62 60) rotate(135) scale(1.78)', ${capW(2.9)})
      + [0, 1].map(m => { // an almond branch in flower along the top, an olive branch down the side
        const s = L('M112 20C146 34 176 10 214 15S276 12 304 7', 3) + L('M150 24C158 34 168 38 176 37M206 14C214 22 222 25 231 24', 1.8)
          + [[128,24,-38],[141,25,40],[170,18,-34],[190,14,38],[228,15,-30],[246,13,30],[262,11,-26],[278,10,22]].map(([x, y, a]) => G('translate(' + x + ' ' + y + ') rotate(' + a + ') scale(' + (m ? 1 : .6) + ')', F('M0 0C5-4.4 14-4 20 0C14 3.4 5 3.4 0 0Z'))).join('')
          + (m ? [[160,34],[214,27],[184,27],[252,21]].map(([x, y]) => C(x, y, 3.8)).join('') : [[154,24,1],[182,36,.86],[206,15,.9],[236,24,.72],[258,11,.66],[284,9,.5]].map(([x, y, s]) => G('translate(' + x + ' ' + y + ') rotate(' + x + ') scale(' + s + ')', ${blossom('F')})).join(''));
        return m ? G('matrix(0 .7 .92 0 1 6)', s) : s; }).join('')`,
    tab: `F('M3 56V25H8C8 13 16 4 27 4C38 4 46 13 46 25H51V56Z')`, // a round-topped standing stone with two shoulders
    end: `F('M4 37C10 35 14 31 13 26C12 18 18 13 25 15C28 16 31 12 34 8H196C199 12 202 16 205 15C212 13 218 18 217 26C216 31 220 35 226 37C220 39 216 43 217 48C218 56 212 61 205 59C202 58 199 62 196 66H34C31 62 28 58 25 59C18 61 12 56 13 48C14 43 10 39 4 37Z')`,
  },
  // olive bronze dark, mid, light; the frame's enamel; jewel; cloth ground and thread
  colours: "('#6e5b2e', '#c9b27a', '#f2e7c6', '#47142a', '#a9c48a', '#1a080f', '#3c1624')",
  // the map view is edged in worn ivory: metal, jewel, relief, gloss, grain, End turn
  metal: "(('#786847', '#dacba4', '#f9f2e1'), '#a9c48a', .9, .16, .07, '#561829')",
  lamp: 'tear', jewels: '((20, 18, 5.6),)', plate: "('#8c7a52', '#ddcfa9', '#f8f1de')",
  cut: 'np.minimum(np.hypot(X, Y) - 7, np.maximum(X, Y) - 6)',
};
