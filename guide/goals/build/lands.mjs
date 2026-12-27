// The six lands as Vassalia holds them, written out for maps.py: node lands.mjs <folder>
import vm from 'node:vm'; import fs from 'node:fs'; import { PLACES } from '../../../shell/places.js';
const out = process.argv[2], up = new URL('../../../', import.meta.url), read = f => fs.readFileSync(new URL(f, up), 'utf8'), c = vm.createContext({});
vm.runInContext(read('../Anatolia/js/maps.js') + ['iran', 'saudi', 'tigris', 'babylon', 'marshes'].map(d => '\n;' + read(`maps/${d}/map.js`)).join('') + ';globalThis.M=MAPS', c);
const lists = f => { const t = read(f), i = t.indexOf('const RIVERS = [') + 15; return vm.runInNewContext(t.slice(i, t.indexOf('\n  ];', i) + 4)); };
for (const p of PLACES) {
  const m = c.M[p.map], at = n => m.p.findIndex(q => q.n === n), me = m.houses.find(h => h.name === p.house) || m.houses[0];
  // your house, and the two rivals whose seats stand furthest from yours and each other
  const seat = h => m.p[at(h.cap)], far = (a, b) => Math.hypot(a.lx - b.lx, a.ly - b.ly), rest = m.houses.filter(h => h !== me).sort((a, b) => far(seat(b), seat(me)) - far(seat(a), seat(me)));
  const one = rest[0], two = rest.slice(1).sort((a, b) => Math.min(far(seat(b), seat(me)), far(seat(b), seat(one))) - Math.min(far(seat(a), seat(me)), far(seat(a), seat(one))))[0];
  let rivers = [];
  if (p.map === 'irq') { const q = m.p, xy = b => ([lon, lat]) => [b[0] + (lon - 38.79) / 9.78 * (b[1] - b[0]), b[2] + (37.385 - lat) / 8.325 * (b[3] - b[2])], g = Buffer.from(m.g, 'base64'); let k = 0; const b = [1e9, 0, 1e9, 0]; for (let i = 0; i < g.length; i += 2) for (let n = g[i + 1]; n--; k++) if (g[i]) { const x = k % m.W, y = k / m.W | 0; b[0] = Math.min(b[0], x); b[1] = Math.max(b[1], x + 1); b[2] = Math.min(b[2], y); b[3] = Math.max(b[3], y + 1); } rivers = lists('maps/iraq/look.js').slice(0, 6).map(r => ({ w: r.w, at: r.at.map(xy(b)) })); }
  if (p.map === 'tig') rivers = lists('maps/tigris/look.js').map(r => ({ raw: r }));
  fs.writeFileSync(`${out}/land-${p.n}.json`, JSON.stringify({ n: p.n, W: m.W, H: m.H, g: m.g, wide: .80, tall: .66, mid: .42, adj: m.p.map(q => q.adj), keys: m.keys, seats: [me, one, two].map(h => at(h.cap)), rivers }));
}
