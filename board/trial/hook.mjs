// Agora at SIZE, for node: node --import ./hook.mjs …/Agora/tools/playtest-saga.mjs --map 1. Also counts what happens in each of the player's fights.
import { registerHooks } from 'node:module';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { changes, change, SIZES } from '../size.js';
const size = process.env.SIZE || '7x8', agora = new URL('../../../Agora/', import.meta.url).href, more = SIZES[size][2], [C, R] = SIZES[size];
const edits = Object.fromEntries(Object.entries(changes(size)).map(([f, e]) => [agora + 'bestiary/' + f, e]));
// the sensible player of Agora's own tool fields one more too, and its fights are counted
edits[agora + 'tools/playtest-saga.mjs'] = [
  ...more ? [['pick = team(all, me.lvl)', `pick = team(all, me.lvl + ${more})`], ['traitCounts(team(own(), me.lvl))', `traitCounts(team(own(), me.lvl + ${more}))`], ['own().length < me.lvl + 1', `own().length < me.lvl + ${more + 1}`]] : [],
  ['const end = R.finishFight(G);', 'globalThis.WATCH?.(F, G); const end = R.finishFight(G);'],
  ['won += !!G.over?.won;', 'globalThis.ENDED?.(G); won += !!G.over?.won;'],
];
registerHooks({ load(url, ctx, next) { const e = edits[url]; return e ? { format: 'module', shortCircuit: true, source: change(readFileSync(fileURLToPath(url), 'utf8'), e, url.slice(agora.length)) } : next(url, ctx); } });

const cheb = (a, b) => Math.max(Math.abs(a.c - b.c), Math.abs(a.r - b.r)), rows = [], ends = [];
globalThis.WATCH = (F, G) => {
  const B = F.B, side = s => B.units.filter(u => u.side === s), a = side('A').length, b = side('B').length, step = B.step, st = G.act || Math.max(1, Math.ceil((G.round - 3) / 5) + 1);
  const x = { kind: F.kind, round: G.round, st, a, b, squares: C * R / 2, t: 0, first: null, idle: 0, live: 0, beside: B.units.filter(u => B.units.some(v => v !== u && v.side === u.side && cheb(u, v) === 1)).length };
  const hp0 = B.units.reduce((s, u) => s + u.hp, 0);
  B.step = dt => { step(dt); let any = false;
    for (const u of B.units) if (u.alive) { x.live += dt; if (!B.units.some(v => v.alive && v.side !== u.side && cheb(u, v) <= Math.max(1, u.range))) x.idle += dt; if (u.dealt) any = true; }
    if (any && x.first == null) x.first = B.t; };
  let n = 0; while (!B.over && n++ < 2000) B.step(.05); if (!B.over) { B.over = true; B.winner = 'draw'; } // as rules.js runs a fight out
  x.t = B.t; x.w = B.winner; const w = B.winner === 'draw' ? [] : side(B.winner); x.left = w.length ? w.filter(u => u.alive).length / w.length : 0;
  rows.push(x);
};
globalThis.ENDED = G => ends.push({ won: !!G.over?.won, place: G.over?.place || 4, rounds: G.round });
process.on('exit', () => rows.length && console.log('DATA ' + JSON.stringify({ size, rows, ends })));
