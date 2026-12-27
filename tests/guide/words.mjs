// The guide must have plain words for everything that crosses, and for every place. Run after changing link/links.js.
//   node tests/guide/words.mjs
import fs from 'node:fs';
import { when, ALSO, TRY, LOOKS, HOUSES, gives, limit } from '../../guide/words.js';
import { PLACES } from '../../shell/places.js';
const at = f => new URL('../../' + f, import.meta.url), bad = [];
globalThis.window = { CONCORD: {} }; (0, eval)(fs.readFileSync(at('link/links.js'), 'utf8'));
(0, eval)(fs.readFileSync(at('link/guests.js'), 'utf8')); for (const g of Object.values(window.CONCORD.GUESTS)) if (!g.name || !g.does) bad.push('a guest has no words');
const rows = window.CONCORD.LINKS, slip = fs.readFileSync(at('link/slip.js'), 'utf8'), story = JSON.parse(fs.readFileSync(at('story/matches.json'), 'utf8')).matches;
for (const r of rows) {
  if (!when(r)) bad.push(`${r.id}: no words for "${r.on}" in ${r.from}`);
  try { const t = gives(r); if (!t || /undefined|NaN|=>/.test(t)) bad.push(`${r.id}: "${t}"`); else console.log(`${r.from.padEnd(9)} ${when(r)}  >  ${r.to}: ${t} (${limit(r)})`); } catch (e) { bad.push(`${r.id}: ${e.message}`); }
}
for (const r of [...rows, ...ALSO]) if (!slip.includes(`\n    ${r.art}: '`)) bad.push(`no drawing called ${r.art}`);
for (const t of TRY) if (!rows.some(r => r.id === t.link && r.from === t.in)) bad.push(`the opening sends ${t.link}, which is not a row`);
for (const p of PLACES) { if (!LOOKS[p.n]) bad.push(`${p.place} has no look`); if (!p.house && !HOUSES[p.map]) bad.push(`${p.place} has no house`); const s = story.find(m => m.n === p.n); if (!s?.open?.length || !s.idea) bad.push(`${p.place} has no story`); }
console.log(bad.length ? '\nMISSING\n' + bad.join('\n') : `\n${rows.length} rows and ${PLACES.length} places, all with words.`); process.exit(bad.length ? 1 : 0);
