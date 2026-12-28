// A trial: Agora's floor at another size. This is the one list of what has to change in Agora's own files for that. The simulated
// matches (trial/) and the page (open.js) both use it, so what is measured is what is seen. Nothing in Agora is edited: each
// change is made to the text of a file as it is loaded, and a change that no longer fits stops with an error.
//   cols × rows is the whole floor, half of it each side's. more: creatures a side may field beyond its level.
export const SIZES = { '7x8': [7, 8, 0], '8x8': [8, 8, 0], '9x8': [9, 8, 0], '7x10': [7, 10, 0], '9x10': [9, 10, 0], '7x8+1': [7, 8, 1], '7x8+2': [7, 8, 2], '9x8+1': [9, 8, 1], '9x8+2': [9, 8, 2], '9x10+2': [9, 10, 2] };
// the middle column first, then outward, right hand last: 7 gives 3 2 4 1 5 0 6, as Agora has it
const outward = n => Array.from({ length: n }, (_, i) => i).sort((a, b) => Math.abs(a - (n - 1) / 2) - Math.abs(b - (n - 1) / 2) || a - b);
export function changes(size) {
  const [C, R, more] = SIZES[size], H = R / 2, mid = (C - 1) / 2, list = JSON.stringify(outward(C));
  const all = {
    'js/sim.js': [['COLS = 7, ROWS = 8', `COLS = ${C}, ROWS = ${R}`]],
    'js/formation.js': [["v.side === 'A' ? 7 - v.r", `v.side === 'A' ? ${R - 1} - v.r`]],
    'modes/js/agora/layers.js': [['FLOOD_ROW = 5, FLOOD_COLS = [1, 3, 5]', `FLOOD_ROW = ${H + 1}, FLOOD_COLS = ${JSON.stringify([1, Math.floor(mid), C - 2])}`]],
    'modes/js/agora/rules.js': [
      ['for (const c of [3, 2, 4, 1, 5, 0, 6])', `for (const c of ${list})`],
      ['[HALF - 1, HALF, HALF + 1, HALF + 2, HALF + 3]', `${JSON.stringify(Array.from({ length: H + 1 }, (_, i) => H - 1 + i))}`],
      ...more ? [
        ['places(p) + w <= p.lvl', `places(p) + w <= p.lvl + ${more}`],
        ['after>p.lvl)', `after>p.lvl + ${more})`],
        ['(d.dragon ? 2 : 1) > p.lvl)', `(d.dragon ? 2 : 1) > p.lvl + ${more})`],
        ['used + w <= p.lvl;', `used + w <= p.lvl + ${more};`],
        ['Math.max(0, p.lvl - placesOf(units))', `Math.max(0, p.lvl + ${more} - placesOf(units))`],
        ['p.roster.length < p.lvl + 4', `p.roster.length < p.lvl + ${more + 4}`],
        ['p.roster.length < p.lvl)', `p.roster.length < p.lvl + ${more})`],
        ['p.roster.length > p.lvl + 4', `p.roster.length > p.lvl + ${more + 4}`],
      ] : [],
    ],
  };
  return size === '7x8' ? {} : all;
}
export function change(text, edits, file) {
  for (const [from, to] of edits) { if (text.split(from).length !== 2) throw Error(`Agora has changed: "${from}" is no longer once in ${file}`); text = text.replace(from, () => to); }
  return text;
}
