// Turns data.mjs and Natural Earth's province borders into ../map.js.
//   git clone --depth 1 https://github.com/nvkelso/natural-earth-vector      (public domain)
//   node maps/saudi/build/build.mjs path/to/ne_10m_admin_1_states_provinces.geojson path/to/ne_10m_admin_0_countries.geojson
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { PROVINCES, REGIONS, LAND, FIXES, TOWNS, SANCTUARIES, KEYS, MAP } from './data.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const [a1, a0] = process.argv.slice(2);
if (!a1 || !a0) throw new Error('usage: node build.mjs <admin_1.geojson> <admin_0.geojson>');
const read = f => JSON.parse(fs.readFileSync(f, 'utf8')).features;

const W = 214, MARGIN = 12, NORTH = 20, HOLY = 3.1; // cells across, cells of margin (more to the north, where the neighbours are land), radius of a sanctuary in cells
const BOX = { w: 34.45, e: 55.75, s: 16.25, n: 32.2 }, K = Math.cos((BOX.s + BOX.n) / 2 * Math.PI / 180);
const cell = (BOX.e - BOX.w) * K / (W - 2 * MARGIN), H = Math.ceil((BOX.n - BOX.s) / cell) + MARGIN + NORTH;
const toXY = ([lon, lat]) => [(lon - BOX.w) * K / cell + MARGIN, (BOX.n - lat) / cell + NORTH];

// ---------- even-odd fill of polygons, sampled at cell centres ----------
const ringsOf = g => (g.type === 'Polygon' ? [g.coordinates] : g.coordinates).flat();
function fill(rings, put) {
  const R = rings.map(r => r.map(toXY));
  for (let y = 0; y < H; y++) {
    const yc = y + 0.5, xs = [];
    for (const r of R) for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
      const [x1, y1] = r[i], [x2, y2] = r[j];
      if ((y1 > yc) !== (y2 > yc)) xs.push(x1 + (yc - y1) / (y2 - y1) * (x2 - x1));
    }
    xs.sort((a, b) => a - b);
    for (let k = 0; k + 1 < xs.length; k += 2) for (let x = Math.max(0, Math.ceil(xs[k] - 0.5)); x < Math.min(W, xs[k + 1] - 0.5); x++) put(y * W + x);
  }
}

const SEA = 0, OUT = 255;
const land = new Uint8Array(W * H), prov = new Array(W * H).fill(null), G = new Uint8Array(W * H).fill(SEA);
for (const f of read(a0)) if (f.properties.ADM0_A3 !== 'SAU') fill(ringsOf(f.geometry), k => { land[k] = 1; });
for (const f of read(a1)) if (f.properties.adm0_a3 === 'SAU') {
  if (!PROVINCES[f.properties.iso_3166_2]) throw new Error('unexpected province ' + f.properties.iso_3166_2);
  fill(ringsOf(f.geometry), k => { prov[k] = f.properties.iso_3166_2; });
}

const lonlat = k => [(k % W + 0.5 - MARGIN) * cell / K + BOX.w, BOX.n - (Math.floor(k / W) + 0.5 - NORTH) * cell];
for (const f of FIXES) { let n = 0; for (let k = 0; k < prov.length; k++) if (prov[k] === f.from) { const [lo, la] = lonlat(k); if (lo > f.box[0] && la > f.box[1] && lo < f.box[2] && la < f.box[3]) { prov[k] = f.to; n++; } } console.log(`fixed ${n} cells: ${f.why}`); }
for (const [n, lo, la, want] of TOWNS) {
  const [x, y] = toXY([lo, la]).map(Math.floor), near = []; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) near.push(prov[(y + dy) * W + x + dx]);
  if (!near.includes(want)) console.log(`WRONG: ${n} should be in ${PROVINCES[want]}, the border data says ${PROVINCES[near[4]] || 'nowhere'}`);
}

// ---------- split each province between its territories ----------
// A little smooth wobble keeps our own lines from looking ruled.
const wob = (x, y, s) => Math.sin(x * 0.21 + s) * 1.3 + Math.sin(y * 0.17 + s * 2.3) * 1.3 + Math.sin((x + y) * 0.43 + s * 1.7) * 0.6;
const seats = LAND.map(p => p.seats.map(toXY));
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  const k = y * W + x; if (land[k]) G[k] = OUT;
  if (!prov[k]) continue;
  const px = x + 0.5 + wob(x, y, 1), py = y + 0.5 + wob(y, x, 4); let best = -1, bd = 1e9;
  LAND.forEach((p, i) => { if (p.in === prov[k]) for (const [sx, sy] of seats[i]) { const d = (px - sx) ** 2 + (py - sy) ** 2; if (d < bd) { bd = d; best = i; } } });
  G[k] = best + 1;
}
const nb = k => { const x = k % W, y = (k - x) / W, r = []; if (x) r.push(k - 1); if (x < W - 1) r.push(k + 1); if (y) r.push(k - W); if (y < H - 1) r.push(k + W); return r; };

// hairline gaps between neighbours' coastlines and ours are not sea: a sea cell with land close on both sides becomes land
for (let pass = 0; pass < 2; pass++) for (let k = 0; k < G.length; k++) if (G[k] === SEA) { const n = nb(k).map(q => G[q]); if (n.filter(v => v !== SEA).length >= 3) G[k] = n.includes(OUT) ? OUT : n.find(v => v !== SEA); }

// specks: every territory keeps its main body and any island of 3 cells or more; smaller scraps join a neighbour or sink
function bodies(v) {
  const seen = new Set(), out = [];
  for (let k = 0; k < G.length; k++) if (G[k] === v && !seen.has(k)) { const q = [k]; seen.add(k); for (let i = 0; i < q.length; i++) for (const m of nb(q[i])) if (G[m] === v && !seen.has(m)) { seen.add(m); q.push(m); } out.push(q); }
  return out.sort((a, b) => b.length - a.length);
}
LAND.forEach((p, i) => bodies(i + 1).slice(1).forEach(b => {
  const around = b.flatMap(nb).map(k => G[k]).filter(v => v !== i + 1 && v !== SEA && v !== OUT);
  if (around.length) b.forEach(k => { G[k] = around[0]; }); else if (b.length < 3) b.forEach(k => { G[k] = SEA; });
}));

// the sanctuaries
const holy = SANCTUARIES.map(s => { const [cx, cy] = toXY(s.at); for (let k = 0; k < G.length; k++) if (Math.hypot(k % W + 0.5 - cx, Math.floor(k / W) + 0.5 - cy) <= HOLY && G[k] !== SEA) G[k] = OUT; return { n: s.n, x: Math.round(cx), y: Math.round(cy) }; });

// ---------- labels and neighbours ----------
const adj = LAND.map(() => new Map());
for (let k = 0; k < G.length; k++) for (const m of [k + 1, k + W]) {
  if (m >= G.length || (m === k + 1 && m % W === 0)) continue;
  const a = G[k], b = G[m]; if (a === b || !a || !b || a === OUT || b === OUT) continue;
  adj[a - 1].set(b - 1, (adj[a - 1].get(b - 1) || 0) + 1); adj[b - 1].set(a - 1, (adj[b - 1].get(a - 1) || 0) + 1);
}
const p = LAND.map((t, i) => {
  // the label stands on the cell furthest from any edge, leaning towards the real town
  const body = bodies(i + 1)[0], mine = new Set(body), depth = new Map(); let q = body.filter(k => nb(k).length < 4 || nb(k).some(m => !mine.has(m))); q.forEach(k => depth.set(k, 1));
  for (let j = 0; j < q.length; j++) for (const m of nb(q[j])) if (mine.has(m) && !depth.has(m)) { depth.set(m, depth.get(q[j]) + 1); q.push(m); }
  const [sx, sy] = seats[i][0], val = k => Math.min(depth.get(k), 9) - Math.hypot(k % W - sx, Math.floor(k / W) - sy) * 0.22;
  const at = body.reduce((a, b) => (val(b) > val(a) ? b : a));
  return { n: t.n, r: t.r, pr: t.pr, res: t.res, h: t.h, c: '', a: `${t.a} · ${PROVINCES[t.in]}${/Province/.test(PROVINCES[t.in]) ? '' : ' Province'}`, lx: at % W, ly: Math.floor(at / W), adj: [...adj[i].keys()].sort((a, b) => a - b) };
});

// Vassalia rounds a corner by a quarter of the line beside it, so where long straight lines meet it bites a hole in the ground.
// At the eastern corner, where Al Ahsa, Rub al Khali and the Emirates meet, one step in each line keeps the bite too small to see.
{ const A = LAND.findIndex(t => t.n === 'Al Ahsa') + 1, R = LAND.findIndex(t => t.n === 'Rub al Khali') + 1; let y = 0; while (!G.subarray(y * W, y * W + W).includes(R)) y++;
  for (const d of [2, 6]) { const row = G.subarray((y + d) * W, (y + d + 1) * W); row[row.lastIndexOf(R)] = OUT; if (row[row.indexOf(R) - 1] === A) row[row.indexOf(R)] = A; } }

const bytes = []; for (let k = 0; k < G.length;) { let n = 1; while (n < 255 && k + n < G.length && G[k + n] === G[k]) n++; bytes.push(G[k], n); k += n; }
const { houses, gens, treas, phil, ev, ...head } = MAP;
const map = { ...head, W, H, g: Buffer.from(bytes).toString('base64'), reg: REGIONS, p, keys: KEYS.map(n => LAND.findIndex(t => t.n === n)), houses: houses.map((h, i) => ({ id: 'sau' + i, ...h })), gens, treas, phil, ev, sea: [] };

const rows = Object.entries(map).map(([k, v]) => (['p', 'houses', 'gens', 'treas', 'phil'].includes(k) ? `  ${k}: [\n${v.map(x => '    ' + JSON.stringify(x)).join(',\n')}\n  ]` : `  ${k}: ${JSON.stringify(v)}`));
fs.writeFileSync(path.join(HERE, '..', 'map.js'), `// Saudi Arabia for Vassalia. Made by build/build.mjs from build/data.mjs: change those, not this.
// Province borders: Natural Earth 10m (public domain). Lines inside a province are ours. See SOURCES.md.
// Runs in Vassalia's page after js/roster.js and before js/engine.js. The format is in docs/MAPS.md.
MAPS.sau = {
${rows.join(',\n')}
};
// where the two holy cities stand: drawn by look.js, outside the game
MAPS.sau.sanctuaries = ${JSON.stringify(holy)};
`);

LAND.forEach((t, i) => console.log(String(i).padStart(2), t.n.padEnd(16), String(G.filter(v => v === i + 1).length).padStart(5), 'cells ', [...adj[i]].map(([j, n]) => `${LAND[j].n}${n < 4 ? `(${n}!)` : ''}`).join(', ')));
console.log(`${W} x ${H}`, KEYS, holy);
