// The glazed brick walls of the gate and its street, drawn once and used by the 3D models, the frames and the cards.
//   node walls.mjs <folder>      writes tower.png, front.png, street.png and inner.png  (needs Playwright's Chromium)
import { LION, BULL, DRAGON, beast, STYLE, RELIEF } from './beasts.mjs';
import { createRequire } from 'node:module'; import { execSync } from 'node:child_process'; import { mkdirSync } from 'node:fs';
const require = createRequire(import.meta.url); let pw; try { pw = require('playwright'); } catch { pw = require(execSync('npm root -g').toString().trim() + '/playwright'); }
const rnd = k => { const v = Math.sin(k * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };
const LC = ['#f1e3bd', '#d9962e', '#7c4a1c'], LC2 = ['#e3a63c', '#a8432a', '#6b3a14'], BC = ['#e0a23a', '#2f9ab4', '#6b4414'], BC2 = ['#f0e2c0', '#2f7fae', '#7a5a34'], DC = ['#efe2c0', '#d79a35', '#86602c'], DC2 = ['#e8dcbc', '#3aa5a5', '#7a6030'];
// courses of brick: every brick its own fired blue
function bricks(w, h, bw, bh, base, seed = 1) {
  let s = `<rect width="${w}" height="${h}" fill="#10275e"/>`;
  for (let y = 0, r = 0; y < h; y += bh, r++) for (let x = r % 2 ? -bw / 2 : 0, i = 0; x < w; x += bw, i++) { const q = rnd(seed + r * 57 + i * 13), c = base[Math.floor(rnd(seed + r * 31 + i * 7) * base.length)]; s += `<rect x="${x + .8}" y="${y + .8}" width="${bw - 1.6}" height="${bh - 1.6}" fill="${c}"/><rect x="${x + .8}" y="${y + .8}" width="${bw - 1.6}" height="${bh * .28}" fill="#fff" opacity="${.05 + q * .1}"/>`; }
  return s;
}
const BLUE = ['#1c4ba6', '#184294', '#2157b4', '#143a86', '#1a469e', '#2660c0', '#13367c'];
const rosette = (x, y, r) => `<g transform="translate(${x} ${y})">${Array.from({ length: 12 }, (_, i) => `<ellipse cy="${-r * .62}" rx="${r * .17}" ry="${r * .36}" transform="rotate(${i * 30})" fill="#f4ead0"/>`).join('')}<circle r="${r * .3}" fill="#e2a83c"/></g>`;
// a border: gold and black lines, rosettes, gold and black again
const border = (w, y, h, n) => { const r = h * .27; return `<g><rect y="${y}" width="${w}" height="${h}" fill="#173f92"/>${[[0, .07, '#e0a63e'], [.07, .06, '#1c1a1c'], [.13, .05, '#f1e6ca'], [.82, .05, '#f1e6ca'], [.87, .06, '#1c1a1c'], [.93, .07, '#e0a63e']].map(([a, b, c]) => `<rect y="${y + a * h}" width="${w}" height="${b * h}" fill="${c}"/>`).join('')}${Array.from({ length: n }, (_, i) => rosette((i + .5) * w / n, y + h / 2, r)).join('')}</g>`; };
const rows = (w, list, bw, n) => list.map(([y, kind], j) => Array.from({ length: n }, (_, i) => { const x = (i + .5) * w / n - bw / 2, b = kind === 'bull' ? [BULL, i % 2 ? BC2 : BC] : kind === 'lion' ? [LION, i % 2 ? LC2 : LC] : [DRAGON, i % 2 ? DC2 : DC]; return beast(b[0], x, y, bw, b[1], false); }).join('')).join('');
const palmette = (x, y, h) => `<g transform="translate(${x} ${y})"><path d="M-5 0V${-h}H5V0Z" fill="#e2b04a"/><path d="M0 ${-h}C-26 ${-h - 6} -26 ${-h - 30} -13 ${-h - 34}C-20 ${-h - 18} -8 ${-h - 12} 0 ${-h - 10}C8 ${-h - 12} 20 ${-h - 18} 13 ${-h - 34}C26 ${-h - 30} 26 ${-h - 6} 0 ${-h}Z" fill="#f0e4c4"/><path d="M0 ${-h - 8}V${-h - 40}" stroke="#e2b04a" stroke-width="7" stroke-linecap="round"/></g>`;
const PICS = {
  tower: [512, 1536, w => bricks(w, 1536, 42, 17, BLUE) + `<g filter="url(#relief)">${rows(w, [[210, 'bull'], [440, 'dragon'], [670, 'bull'], [900, 'dragon'], [1130, 'bull']], 200, 2)}</g>` + border(w, 40, 78, 7) + border(w, 1390, 78, 7)],
  front: [1024, 1024, w => bricks(w, 1024, 42, 17, BLUE, 9) + `<g filter="url(#relief)">${rows(w, [[130, 'dragon'], [330, 'bull'], [560, 'dragon'], [790, 'bull']], 196, 4)}</g>` + border(w, 24, 74, 14)],
  street: [2048, 512, w => bricks(w, 512, 42, 17, BLUE, 5) + `<g filter="url(#relief)">${rows(w, [[165, 'lion']], 330, 5)}</g>` + border(w, 26, 72, 26) + border(w, 420, 72, 26)],
  inner: [1024, 512, w => bricks(w, 512, 42, 17, BLUE, 3) + `<g filter="url(#relief)">${Array.from({ length: 7 }, (_, i) => palmette((i + .5) * w / 7, 410, 200)).join('')}</g>` + border(w, 24, 66, 13) + border(w, 424, 66, 13)],
};
const out = process.argv[2]; mkdirSync(out, { recursive: true }); const b = await pw.chromium.launch(), p = await b.newPage();
for (const [n, [w, h, f]] of Object.entries(PICS)) { await p.setViewportSize({ width: w, height: h }); await p.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" style="display:block">${STYLE}<defs>${RELIEF}</defs>${f(w)}</svg>`); await p.screenshot({ path: `${out}/${n}.png` }); }
await b.close();
