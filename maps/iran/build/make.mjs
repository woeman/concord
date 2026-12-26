// Joins the words to the grid and writes map.js.   node make.mjs words.mjs out.json ../map.js "first line of comment"
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
const [, , words, grid, out, note = ''] = process.argv;
const w = (await import(pathToFileURL(resolve(words)))).default, g = JSON.parse(readFileSync(grid));
const names = g.provinces.map(p => p.n), at = n => { const i = names.indexOf(n); if (i < 0) throw new Error('No province called ' + n); return i; };
for (const n of Object.keys(w.p)) at(n);
const m = {
  id: w.id, name: w.name, title: w.title, unit: w.unit, units: w.units, bots: w.bots, alt: w.alt, blurb: w.blurb, W: g.W, H: g.H, g: g.g, reg: w.reg,
  p: g.provinces.map(o => { const [r, pr, res, h, a, city] = w.p[o.n]; return { n: o.n, r, pr, res, h, c: '', a: a + ' · ' + city, lx: o.lx, ly: o.ly, adj: o.adj }; }),
  keys: w.keys.map(at), hl: w.hl,
  houses: w.houses.map(([name, cap, col, dk, blurb], i) => (at(cap), { id: w.id + i, name, cap, col, dk, blurb })),
  gens: w.gens, treas: w.treas, phil: w.phil,
  ev: { dis: [w.ev.dis[0], w.ev.dis[1].map(at)], ban: w.ev.ban, har: [w.ev.har[0], w.ev.har[1].map(at)], tra: [w.ev.tra[0], w.ev.tra[1].map(at)] },
  sea: w.sea.map(s => s.map(at)),
};
for (const [a, b] of m.sea) for (const [x, y] of [[a, b], [b, a]]) if (!m.p[x].adj.includes(y)) m.p[x].adj = [...m.p[x].adj, y].sort((i, j) => i - j);
const lines = Object.entries(m).map(([k, v]) => {
  const list = Array.isArray(v) && typeof v[0] === 'object' && v.length;
  return `  ${k}: ${list ? '[\n' + v.map(x => '    ' + JSON.stringify(x)).join(',\n') + ',\n  ]' : JSON.stringify(v)},`;
});
writeFileSync(out, `// ${note}\n// Written by build/make.mjs from build/words.mjs and build/settings.json: change those, not this file.\nMAPS.${m.id} = {\n${lines.join('\n')}\n};\n`);
console.log(out, m.p.length, 'provinces;', Object.entries(m.p.reduce((s, p) => (s[p.res] = (s[p.res] || 0) + 1, s), {})).join(' '));
