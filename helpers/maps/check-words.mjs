// Is a map's words file complete, and does it fit its board? Needs only Node, no game and no downloads.
//   node helpers/maps/check-words.mjs <words.mjs> helpers/maps/boards/<id>.json
// It checks shape and length. It can't check history, and it doesn't replace tests/iran/check.mjs or balance.mjs.
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
const [, , words, board] = process.argv, bad = [], note = [];
const w = (await import(pathToFileURL(resolve(words)))).default, g = JSON.parse(readFileSync(board)), lands = g.provinces.map(p => p.n);
const no = (ok, t) => { if (!ok) bad.push(t); }, long = (s, n, t) => no(typeof s === 'string' && s.trim() && s.length <= n, `${t}: ${!s ? 'empty' : s.length + ' characters, the most is ' + n}`);
const known = (n, t) => no(lands.includes(n), `${t}: no land called "${n}"`);
no(/^[a-z]{3}$/.test(w.id || ''), 'id must be three small letters'); for (const k of ['name', 'title', 'unit', 'units', 'alt', 'hl']) long(w[k], 40, k); long(w.blurb, 110, 'blurb'); no(w.bots === 3, 'bots should be 3');
for (const n of lands) if (!w.p?.[n]) bad.push(`${n}: missing from p`);
const pay = { F: 0, M: 0, G: 0 }; let high = 0;
for (const [n, v] of Object.entries(w.p || {})) {
  known(n, 'p'); const [r, pr, res, h, local, today] = v;
  no(w.reg?.[r], `${n}: no region "${r}"`); long(pr, 16, `${n}, known for`); no(res in pay, `${n}: pays "${res}", not F, M or G`); pay[res]++; no(h === 0 || h === 1, `${n}: highland must be 0 or 1`); high += h; long(local, 40, `${n}, local name`); long(today, 40, `${n}, where it is today`);
}
for (const r in w.reg || {}) no(Object.values(w.p).some(v => v[0] === r), `region ${r} has no lands`);
no(w.keys?.length === 3 && new Set(w.keys).size === 3, 'there must be three key lands'); w.keys?.forEach(n => known(n, 'keys'));
no(w.houses?.length === 8, 'there must be eight houses'); no(new Set(w.houses?.map(h => h[1])).size === 8, 'two houses share a capital');
const rgb = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
w.houses?.forEach(([n, cap, col, dk, blurb], i) => { long(n, 20, 'house name'); known(cap, n); for (const c of [col, dk]) no(/^#[0-9a-f]{6}$/i.test(c), `${n}: "${c}" is not a colour like #9a3fc4`); long(blurb, 125, `${n}, its sentence`);
  for (const o of w.houses.slice(i + 1)) if (Math.hypot(...rgb(col).map((v, k) => v - rgb(o[2])[k])) < 60) note.push(`${n} and ${o[0]} have colours that are hard to tell apart`); });
const ids = { gens: 'alex belisarius alp mehmed pincer momentum castle plunder', treas: 'smith keynes tax ricardo interest malthus catchup granary hayek friedman', phil: 'hobbes codifier locke machiavelli confucius virtue khaldun concord mill rousseau' };
for (const k in ids) { no(w[k]?.map(x => x[0]).sort().join() === ids[k].split(' ').sort().join(), `${k} must hold each of these once: ${ids[k]}`); w[k]?.forEach(x => { long(x[1], 30, `${k}, name`); long(x[2], 145, x[1]); if (k !== 'gens') { long(x[3], 26, `${x[1]}, idea`); no(typeof x[4] === 'string' && x[4].length <= 13, `${x[1]}: the short name is over 13 characters`); no(x[5] === 0 || x[5] === 1, `${x[1]}: the last item must be 0 or 1`); } }); }
const e = w.ev || {}; for (const k of ['dis', 'har', 'tra']) { long(e[k]?.[0], 70, `event ${k}`); no(e[k]?.[1]?.length >= 3, `event ${k} needs at least three lands`); e[k]?.[1]?.forEach(n => known(n, 'event ' + k)); } long(e.ban, 70, 'event ban');
no(Array.isArray(w.sea), 'sea must be a list, and may be empty'); w.sea?.flat().forEach(n => known(n, 'sea'));
for (const k in pay) if (pay[k] < 7) note.push(`only ${pay[k]} lands pay ${k}`); if (pay.F < Math.max(pay.M, pay.G)) note.push('fewer lands pay food than anything else'); if (high > 11) note.push(`${high} highlands is a lot; other maps have 6 to 9`);
if (JSON.stringify(w).includes('TODO')) bad.push('there is still a TODO in the file');
console.log(`${lands.length} lands. Pays: food ${pay.F}, materials ${pay.M}, gold ${pay.G}. Highlands ${high}.`); note.forEach(t => console.log('Look at: ' + t)); console.log(bad.length ? bad.map(t => 'FIX: ' + t).join('\n') : 'The words are complete and fit the board.'); process.exit(bad.length ? 1 : 0);
