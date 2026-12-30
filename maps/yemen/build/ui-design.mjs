// Sheba's bronze fittings and grapevine relief. Rebuild with maps/iran/build/ui.mjs.
// Design and visual sources: helpers/inbox/maps/yemen-4-look.md, at the design commit in NOTES.md.
import path from 'node:path';
const bronze = "('#58371F', '#AC763D', '#E0BA79')";
const ibex = `P("M-4-3Q0-5 4-3L2 5L0 10L-2 5Z", 1.4) + [1,-1].map(q => G("scale("+q+" 1)",P("M.65-4C2-15 11-17 16-4Q9-13 4-3Z M4-1Q5-4 10-4Q8-1 4-1Z M1 0L3-1L2 1Z"))).join("")`;
const foliate = `P("M0 0C-5-8 0-12 3-12L5-8Q8-15 15-15L14-10L20-9Q18-2 11-2L14 2Q7 7 0 0Z")`;
const twig = `P("M5 14C17 5 28 4 37 12S54 18 62 11S74 6 83 8M20 8C28 5 38 13 30 21M42 15C51 19 46 27 41 22C39 20 41 18 42 19",2.3) +
  G("translate(51 15) scale(.66)",${foliate}) + G("translate(18 10) rotate(97) scale(.54)",${foliate}) +
  C(28,21,3.1) + C(34.8,21,3.1) + C(31.4,27,3.1)`;
const bigVine = `L("M43 69C68 19 92 15 127 35C145 47 166 44 182 30S206 10 223 18S253 36 291 14M108 28C130 35 122 60 113 60S98 46 108 45M153 41Q179 43 183 23M190 25Q221 38 235 11",4.6) +
  G("translate(181 25) rotate(25) scale(.89)",${foliate.replace('P(', 'F(')}) +
  G("translate(74 33) rotate(107) scale(1.35)",${foliate.replace('P(', 'F(')}) +
  G("translate(228 21) rotate(27) scale(.64)",${foliate.replace('P(', 'F(')}) +
  C(86,48,6.3) + C(99.5,48,6.3) + C(92.75,60,6.3)`;

export default {
  id: 'yem',
  motif: (fs, dir) => {
    const src = fs.readFileSync(path.join(dir, '../look.js'), 'utf8');
    const start = src.indexOf('const P = motifPath'), end = src.indexOf("if (typeof SKY !== 'undefined')");
    if (start < 0 || end <= start || !src.slice(start, end).includes('const ibex')) throw new Error('Missing Sheba motifs in look.js');
    return `{ const ID = 'yem'; ${src.slice(start,end)} }`;
  },
  corner: `sym(${twig}) + P('M6 17L17 6L28 17L17 28Z',2.5) + P('M11 17L17 11L23 17L17 23Z')`,
  smallCorner: `G('scale(.36)',sym(${twig})) + P('M2 7L7 2L12 7L7 12Z',1.5)`,
  canopy: `G('translate(31 -30) scale(2 -2)',${twig}) + G('translate(59 -98) rotate(9) scale(1.92)',${ibex}) + G('translate(84 -86) rotate(13) scale(1.5)',${twig}) + P('M0-87C26-149 70-127 98-92S155-40 221-52',3.3)`,
  crest: `G('translate(0 -15) scale(1.15)',${ibex})`,
  tile: `
    // A 128 x 128 tile. Wrap all eight cells, including the halves crossing the outside edges.
    const bunch = (x, y, c) => G('translate('+x+' '+y+')',
      L('M0-32L32 0L0 32L-32 0Z',2.4,c) + F('M0-27L5-32L0-37L-5-32Z',c) +
      L('M0-20Q3-15 0-7C-8-20-21-4-13 3C-7 7-5 1-9 0M0-7C8-20 21-4 13 3C7 7 5 1 9 0',1.7,c) +
      C(-4,-2,3.4,c) + C(4,-2,3.4,c) + C(0,5,3.4,c) +
      F('M0 23Q0 11 9 10L9 13L15 12Q11 20 0 23M0 23Q0 11-9 10L-9 13L-15 12Q-11 20 0 23',c));
    const weave = col => wrap(each(8, i => bunch((i%2)*64 + (Math.floor(i/2)%2)*32, Math.floor(i/2)*32, col)));
    return [R(0,0,128,128,'#102729') + weave('#142C2D'), R(0,0,128,128,'#737373') + weave('#929292')];
  `,
  shapes: {
    top: "R(0,0,160,96)",
    topO: "R(0,59,160,1.8) + R(0,91,160,1.1) + hang(40, () => G('translate(0 82.6) scale(.72)', F('M-4-3Q0-5 4-3L2 5L0 10L-2 5Z') + [1,-1].map(q => G('scale('+q+' 1)',F('M.65-4C2-15 11-17 16-4Q9-13 4-3Z M4-1Q5-4 10-4Q8-1 4-1Z'))).join('')) + L('M13 88L20 81L27 88M16 89L20 85L24 89',1.85) + F('M17 63L20 60L23 63L20 66Z'))",
    ledge: "R(0,40,160,92) + hang(40, () => F('M-20 43V33L-16 29H-10V24L0 13L10 24V29H16L20 33V43Z'))",
    ledgeO: "hang(40, () => L('M-16 39L0 23L16 39M-10 39L0 30L10 39',2.5)+C(0,39,1.7)) + R(0,45,160,1.4)",
    span: "F('M0 0H320V11Q285 10 280 33H221Q201 33 196 53H158Q133 53 123 72H98Q68 72 68 102V127Q47 136 47 157V180Q25 180 25 210V230H0Z')",
    spanO: `L("M8 213V8H285 M18 39L38 19L58 39L38 59Z",3.3) + ${bigVine} + G("matrix(0 .69 .86 0 2 11)",${bigVine})`,
    tab: "F('M3 56V23H9V16H15L27 4L39 16H45V23H51V56Z')",
    end: "F('M3 37L14 26H22V18L32 8H198L208 18V26H216L227 37L216 48H208V56L198 66H32L22 56V48H14Z')",
  },
  colours: `(${bronze.slice(1,-1)}, '#102729', '#42B9B0', '#102729', '#173032')`,
  metal: `(${bronze}, '#42B9B0', .78, .42, .021, '#164847')`,
  lamp: 'tear', jewels: '((38,39,10),)', cut: '(X + Y - 9) * .70710678',
};
