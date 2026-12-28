// Adds up ./out/. A fight counts here if it is against another keeper; "late" is from the fourth stage on, when the floor is fullest.
import { readdirSync, readFileSync } from 'node:fs';
const dir = new URL('./out/', import.meta.url), by = {}, order = ['7x8', '8x8', '9x8', '7x10', '9x10', '7x8+1', '7x8+2', '9x8+1', '9x8+2', '9x10+2'];
for (const f of readdirSync(dir)) { const m = /^(.+)-m(\d)-s/.exec(f), l = readFileSync(new URL(f, dir), 'utf8').split('\n').find(l => l.startsWith('DATA ')); if (!l) { console.log('no result:', f); continue; } const d = JSON.parse(l.slice(5)), o = by[m[1]] ||= { rows: [], ends: [], maps: {} }; o.rows.push(...d.rows.map(r => ({ ...r, map: +m[2] }))); o.ends.push(...d.ends); (o.maps[m[2]] ||= []).push(...d.ends); }
const avg = (l, f) => l.reduce((s, x) => s + f(x), 0) / (l.length || 1), pc = x => Math.round(100 * x) + '%';
const mid = (l, q) => l.map(x => x.t).sort((a, b) => a - b)[Math.floor(l.length * q)] ?? 0;
const table = order.filter(k => by[k]).map(k => { const { rows, ends, maps } = by[k], p = rows.filter(r => r.kind === 'pvp'), late = p.filter(r => r.round >= 14); return {
  size: k, games: ends.length, won: pc(avg(ends, e => e.won)), byMatch: Object.values(maps).map(m => Math.round(100 * avg(m, e => e.won))).join(' '), rounds: avg(ends, e => e.rounds).toFixed(1),
  fight: avg(p, r => r.t).toFixed(1), late: avg(late, r => r.t).toFixed(1), long: mid(late, .9).toFixed(0), draws: pc(avg(late, r => r.w === 'draw')), each: avg(late, r => (r.a + r.b) / 2).toFixed(1), full: pc(avg(late, r => (r.a + r.b) / 2 / r.squares)), alone: pc(1 - avg(late, r => r.beside / (r.a + r.b))),
  walking: pc(avg(late, r => r.idle / r.live)), first: avg(late, r => r.first ?? 0).toFixed(2), left: pc(avg(late.filter(r => r.w !== 'draw'), r => r.left)) }; });
console.table(table);
