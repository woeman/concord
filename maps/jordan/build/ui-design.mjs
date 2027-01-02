// Moab's frames, tiles and buttons, for ../../iran/build/ui.mjs. Drawn from things made in this land: the egg-crowned volute capitals
// of Ammon and Moab, the crow-step crenellation of Petra's tombs, the floor mosaics of Madaba (wave, guilloche and stepped borders,
// pomegranates), ears of wheat, and the round-topped outline of the Mesha Stone.
//   node maps/iran/build/ui.mjs maps/jordan/build/ui-design.mjs maps/jordan/ui /tmp/jor/frame/work
import path from 'node:path';

// ---------- the drawing hand: everything here is white on black, and the tools turn it into lit relief ----------
const n = v => +v.toFixed(2), W = '#fff', each = (k, f) => Array.from({ length: k }, (_, i) => f(i)).join('');
const F = (d, rule = '') => `<path d="${d}" fill="${W}"${rule && ` fill-rule="${rule}"`}/>`, L = (d, w) => `<path d="${d}" fill="none" stroke="${W}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const C = (x, y, r, w) => `<circle cx="${n(x)}" cy="${n(y)}" r="${n(r)}" ${w ? `fill="none" stroke="${W}" stroke-width="${w}"` : `fill="${W}"`}/>`, G = (t, s) => `<g transform="${t}">${s}</g>`;
const both = s => s + G('scale(-1 1)', s), diag = s => s + G('matrix(0 1 1 0 0 0)', s);
// a line that swells and thins, as a chisel cuts it
const taper = (pts, w) => { const a = [], b = []; pts.forEach(([x, y], i) => { const p = pts[Math.max(0, i - 1)], q = pts[Math.min(pts.length - 1, i + 1)], dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1, h = w(i / (pts.length - 1)) / 2; a.push([x - dy / l * h, y + dx / l * h]); b.unshift([x + dy / l * h, y - dx / l * h]); }); return F('M' + [...a, ...b].map(p => p.map(n).join(' ')).join('L') + 'Z'); };
const bez = (p, k = 20) => Array.from({ length: k + 1 }, (_, i) => { const t = i / k, u = 1 - t; return [0, 1].map(j => u * u * u * p[0][j] + 3 * u * u * t * p[1][j] + 3 * u * t * t * p[2][j] + t * t * t * p[3][j]); });
const coil = (x, y, r0, r1, a0, a1, k = 54) => Array.from({ length: k + 1 }, (_, i) => { const t = i / k, a = (a0 + (a1 - a0) * t) * Math.PI / 180, r = r0 + (r1 - r0) * t ** .9; return [x + r * Math.cos(a), y + r * Math.sin(a)]; });

// one scroll of the capital: it rises along the flank of the triangle, turns over and winds inward
const scroll = w => taper([...bez([[8.5, 19], [5.5, 12], [3.4, 6], [4.4, -1]], 14), ...coil(14, -1, 9.6, 2.2, 180, 180 + 590)], t => w * (1.12 - .52 * t)) + C(14, -1, 2.5);
const egg = (x, y, s, r = 0) => G(`translate(${n(x)} ${n(y)}) rotate(${r}) scale(${s})`, F('M0-5.4C3.7-5.4 4.7-1.6 4.3 1.2C3.9 4.2 1.9 5.9 0 5.9C-1.9 5.9-3.9 4.2-4.3 1.2C-4.7-1.6-3.7-5.4 0-5.4Z'));
// the whole volute capital: triangle, two scrolls, and a crown of eggs under a slab. 0,0 is its middle; about 50 wide and 42 high
const capital = both(scroll(3.5)) + F('M0 1L5.6 19H-5.6Z') + F('M-27-15.6H27V-12.6H-27Z') + each(5, i => egg((i - 2) * 10.2, -21.4, .92)) + F('M-29-30.6H29V-27.4H-29Z');
const volutes = both(scroll(3.7)) + F('M0 1L5.8 19H-5.8Z') + each(3, i => egg((i - 1) * 10.4, -17.4 + Math.abs(i - 1) * 2.2, 1, (i - 1) * 16));

// an ear of wheat lying along +x from 0,0
const grain = (x, y, a, l = 11, w = 2.9) => G(`translate(${n(x)} ${n(y)}) rotate(${a})`, F(`M0 0C${n(l * .2)} ${-w} ${n(l * .68)} ${n(-w * .9)} ${l} 0C${n(l * .68)} ${n(w * .9)} ${n(l * .2)} ${w} 0 0Z`));
const wheat = (stalk, k = 6, awn = 15) => L(`M0 0H${stalk + k * 6.4}`, 1.9) + each(k, i => [1, -1].map(q => grain(stalk + i * 6.4, q * .9, q * (31 - i * 1.6), 11.5 - i * .5) + (awn ? L(`M${n(stalk + i * 6.4 + 8.6)} ${n(q * 6)}l${awn} ${n(q * (4.8 - i * .5))}`, .95) : '')).join('')) + grain(stalk + k * 6.4 - 2, 0, 0, 12.5, 2.9) + (awn ? L(`M${n(stalk + k * 6.4 + 8)} 0h${awn + 2}`, .95) : '');
// a pomegranate split open, crown away from the stalk. It hangs or stands along +y, about 20 across
const pome = F('M0-10C7.4-10.4 11.2-5.2 10.6 1.2C10 7.4 5.2 10.6 2.6 11.2L5.4 16.4L1.7 14.6L0 18L-1.7 14.6L-5.4 16.4L-2.6 11.2C-5.2 10.6-10 7.4-10.6 1.2C-11.2-5.2-7.4-10.4 0-10Z M0-6.2C-4.6-3-4.6 4 0 7.6C4.6 4 4.6-3 0-6.2Z', 'evenodd') + C(0, -2.3, 1.45) + C(0, 1, 1.45) + C(0, 4.2, 1.2);
const leaf = (x, y, l, w, a) => G(`translate(${x} ${y}) rotate(${a})`, F(`M0 0C${n(l * .22)} ${-w} ${n(l * .68)} ${n(-w * .95)} ${l} ${n(-l * .08)}C${n(l * .72)} ${n(w * .55)} ${n(l * .3)} ${n(w * .75)} 0 0Z`));
const branch = L('M0 0C14-7 26-6 37 1', 2.5) + leaf(9, -4, 17, 4.2, -42) + leaf(20, -6, 17, 4, 24) + leaf(23, -5.4, 15, 3.8, -30) + G('translate(46 4) rotate(-62) scale(.86)', pome);
// crow-steps: k steps down and out from a middle, each w wide and h high
const steps = (k, w, h, top = w) => { let d = `M0 0H${n(top / 2)}`; for (let i = 1; i < k; i++) d += `v${h}h${w}`; d += `v${h}H0`; return d; };

// ---------- the floor of Madaba, set stone by stone: two strips, each a repeat of 128 ----------
// strip one is a quiet field of wine-dark stones between two courses of limestone: the frame's gold wave runs over it
// strip two is the guilloche, madder over ochre on basalt, with an eye of Dead Sea blue
function mosaic() {
  const N = 40, s = 128 / N, hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
  const ink = { b: '#19100f', k: '#2a1a19', w: '#4a211d', m: '#7d2c24', r: '#a4463a', l: '#cdb486', s: '#8d7448', t: '#3f8a88', o: '#b0843f' };
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const at = (x, y) => {
    if (y === 0 || y === 19) return 'b'; if (y === 1 || y === 18) return 'l'; if (y === 2 || y === 17) return 'b';
    if (y < 17) { const dx = Math.min(x % 10, 10 - x % 10), dy = Math.abs(y - 9.5); return dy < 5 && dx + dy < 2 ? 'm' : (x + y) % 2 ? 'w' : 'k'; }
    if (y === 20 || y === 39) return 'b'; if (y === 21 || y === 38) return 's'; if (y === 22 || y === 37) return 'b';
    const Y = y - 29.5, a = 4.15 * Math.sin((x + .5) * Math.PI / 10), d1 = Y - a, d2 = Y + a, over = Math.floor((x + 5) / 10) % 2; // which strand passes over, changing at every crossing
    const band = (d, c, e) => { const q = Math.abs(d) * (Math.abs(Y) > 3.3 ? 1 : .84); return q < .62 ? 'l' : q < 1.75 ? (d < 0 ? e : c) : q < 2.5 ? 'b' : ''; };
    const p = band(d1, 'm', 'r'), q = band(d2, 's', 'o'), first = over ? p : q, then = over ? q : p;
    return first || then || ((x % 10 === 4 || x % 10 === 5) && Math.abs(Y) < 1 ? 't' : 'k');
  };
  let c = `<rect width="128" height="128" fill="#0c0707"/>`, h = `<rect width="128" height="128" fill="#000"/>`;
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const base = hex(ink[at(x, y)]), j = rnd() - .5, col = mix(base, j > 0 ? [236, 214, 170] : [0, 0, 0], Math.abs(j) * .3).map(Math.round), o = () => n((rnd() - .5) * .5), X = x * s, Y = y * s, g = .32;
    const q = `M${n(X + g + o())} ${n(Y + g + o())}L${n(X + s - g + o())} ${n(Y + g + o())}L${n(X + s - g + o())} ${n(Y + s - g + o())}L${n(X + g + o())} ${n(Y + s - g + o())}Z`, v = Math.round(168 + rnd() * 70);
    c += `<path d="${q}" fill="rgb(${col})"/>`; h += `<path d="${q}" fill="rgb(${v},${v},${v})"/>`;
  }
  return [c, h];
}

// ---------- outlines ----------
const hang = (k, f) => each(160 / k + 2, i => G(`translate(${n((i - 1) * k)} 0)`, f(i)));
// the view's corner: three crow-steps at each end and a cove between, as on a tomb front seen from below
const stairs = 'H320V9H296V21H270V34H242V48H212C138 50 74 90 66 152V172H48V192H32V210H16V222H7V230H0Z';
const wave = 'M-3 9.6C6 9.6 6-.4 13.2-.4C18.4-.4 19.6 6.4 15 6.8C12.4 7 11.8 3.8 14 3.5', waves = y => hang(20, () => G(`translate(0 ${y})`, L(wave, 1.9)));
const js = s => JSON.stringify(s);

const metal = "'#7b5b30', '#c9a566', '#f3e4bd'"; // limestone gold: dark, middle, light

export default {
  id: 'jor',
  motif: (fs, dir) => { const s = fs.readFileSync(path.join(dir, '../dress.js'), 'utf8'), a = s.indexOf('const P = motifPath'), b = s.indexOf("if (typeof SKY !== 'undefined')"); if (a < 0 || b < a) throw new Error('dress.js: motifs not found'); return `{ const ID = 'jor'; ${s.slice(a, b)} }`; },
  // the large frame: a capital set across the corner with an ear of wheat along each side
  corner: js(G('translate(23 23) rotate(135) scale(.72)', capital) + diag(G('translate(43 6.6) rotate(1) scale(.72)', wheat(1, 5, 7)))),
  smallCorner: js(G('translate(12.4 12.4) rotate(135) scale(.5)', both(scroll(4)) + F('M0 1L6 19H-6Z') + egg(0, -18, 1.25))),
  // over a dialog: the medallion stands between the scrolls of a great capital, under its eggs, with wheat and pomegranates to each side
  canopy: js(taper([...bez([[10, 34], [58, 26], [63, -14], [57, -44]], 24), ...coil(82, -48, 25.5, 4, 189, 189 + 575, 76)], t => 10 * (1.05 - .55 * t)) + C(82, -48, 6)
    + [0, 1, 2].map(i => { const a = -90 + i * 15.5, r = a * Math.PI / 180; return egg(105 * Math.cos(r), 105 * Math.sin(r), 2.05, a + 90); }).join('')
    + L('M0-89C24-89 46-86 62-70', 4.4) + L('M0-122C26-122 46-116 64-103', 4.4) + G('translate(57 10) rotate(-1) scale(1.78)', wheat(5, 8, 12)) + G('translate(106 -33) rotate(-2) scale(1.5)', branch)),
  crest: js(G('translate(0 -13.4) scale(.62)', both(scroll(3.9)) + F('M0 1L6 19H-6Z') + egg(0, -17, 1.2))),
  tile: `return ${JSON.stringify(mosaic())};`,
  shapes: {
    // eggs and darts hang from the lintel, as on the crown of a capital
    top: js(F('M0 0H160V76H0Z') + hang(20, () => F('M-8.4 70H8.4V82C8.4 91.5 4 97 0 97C-4 97-8.4 91.5-8.4 82Z') + F('M7.4 70H12.6V80L10 93L7.4 80Z'))),
    topO: js(F('M0 60H160V61.5H0Z') + hang(20, () => G('translate(0 83) scale(1.02 1.34)', egg(0, 0, 1)) + C(10, 64.6, 1.35))),
    // crow-steps along the foot of the screen, with the mosaic's running wave under them
    ledge: js(F('M0 41H160V132H0Z') + hang(40, () => both(F(steps(5, 4, 7, 7.4) + 'Z').replace('M0 0', 'M0 7')))),
    ledgeO: js(hang(40, () => both(L('M0 15.4H2.6V22H6.6V29H10.6V36', 1.5)) + F('M0 24L3.2 29.6L0 35.2L-3.2 29.6Z')) + F('M0 46.2H160V47.8H0Z') + waves(52) + F('M0 64H160V65.4H0Z')),
    span: js(F('M0 0' + stairs)),
    spanO: js(L('M290 13H262V26H234V40H204C134 42 66 84 58 146V164H40V184H24V200', 1.7)
      + G('translate(50 50) rotate(135) scale(1.36)', capital) + diag(G('translate(128 20) rotate(-3) scale(1.12)', wheat(4, 9, 12)))),
    // the slab of the Mesha Stone: round head, straight sides, a foot
    tab: js(F('M4 56V49H7V22C7 10 16 3 27 3C38 3 47 10 47 22V49H50V56Z')),
    // End turn: a slab held at each end by two scrolls with a stone between
    end: js(F('M34 7H196C213 7 222 13 222 21.5C222 26 220 29 217 30.4C224.4 31 227.4 33.6 227.4 37C227.4 40.4 224.4 43 217 43.6C220 45 222 48 222 52.5C222 61 213 67 196 67H34C17 67 8 61 8 52.5C8 48 10 45 13 43.6C5.6 43 2.6 40.4 2.6 37C2.6 33.6 5.6 31 13 30.4C10 29 8 26 8 21.5C8 13 17 7 34 7Z')),
  },
  // the metal; the frame's enamel (madder wine); the jewel (Dead Sea blue); cloth ground and thread
  colours: `(${metal}, '#4b1a18', '#4fb3b0', '#170f10', '#3a2322')`,
  metal: `((${metal}), '#4fb3b0', 1.0, .2, .05, '#74221d')`, // metal, jewel, relief, gloss, grain, End turn
  plate: "('#9a7c4c', '#dcc99e', '#fff8e4')", // buttons are pale limestone in a gold rim
  lamp: 'box', jewels: '((43, 43, 4.4),)',
  cut: 'np.minimum(np.maximum(X - 4.6, Y - 9.2), np.maximum(X - 9.2, Y - 4.6))', // corners cut in two crow-steps
};
