// Runs Vassalia's own rules without a page, with a Concord map added. Nothing in the game's folder is changed.
import { readFileSync, existsSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url)), concord = resolve(here, '../..');
export const GAME = [process.env.VASSALIA, join(concord, '../Anatolia'), join(concord, '../anatolia')].find(d => d && existsSync(join(d, 'js/maps.js')));
if (!GAME) throw new Error("Can't find Vassalia. Clone woeman/Anatolia beside concord, or set VASSALIA to its folder.");
const js = f => readFileSync(join(GAME, 'js', f), 'utf8');

/** node script.mjs [map file] [id]: Iran unless told otherwise */
export function asked() {
  const file = process.argv[2] || join(concord, 'maps/iran/map.js'), id = process.argv[3] || 'irn', look = join(dirname(file), 'look.js');
  return { id, map: readFileSync(file, 'utf8'), look: existsSync(look) ? readFileSync(look, 'utf8') : '' };
}
export const maps = extra => new Function(js('maps.js') + js('roster.js') + extra + ';return MAPS')();

const stubs = `const window = {}, document = { addEventListener(){}, querySelector(){ return null; } };
  const localStorage = { getItem(){ return null; }, setItem(){}, removeItem(){} };
  const $ = () => null, esc = s => String(s), toast = () => {}, pickTerr = () => {}, renderTabs = () => {}, SFX = { play(){} };
  const renderAll = () => {}, renderSetup = () => {}, paint = () => {}, centreOn = () => {}, resize = () => {}; let sideTab = null;`;
const seed = `const seeded = n => { let s = n >>> 0; RNG = () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };`;

/** The normal game, every seat a rival of the same skill: is each house worth playing? */
export function rivals({ map }) {
  return new Function(stubs + 'const myTurn = () => false;' + js('maps.js') + js('roster.js') + map + js('engine.js') + seed + `
    return (id, n, rounds = 20) => {
      seeded(n);
      // the rivals the game itself would pick for house n % 8, then everyone in a random order with a random council
      newGame({ map: id, fid: MAPS[id].houses[n % 8].id, rounds, diff: 'normal', rules: {} });
      const T = shuffle(TREAS.filter(x => !x.late)), C = shuffle(PHIL.filter(x => !x.late)), M = shuffle(MARSH.slice());
      newGame({ map: id, humans: shuffle(S.f.map(f => f.fid)).map((fid, i) => ({ fid, treas: T[i].k, ch: C[i].k, marsh: M[i].id })), rounds, diff: 'normal', rules: {} });
      S.f.forEach(f => { f.human = false; }); S.hi = -1;
      let guard = 0; const go = () => { beginTurn(); if (!S.over) while (botStep(S.turn) !== null) { } };
      go(); while (!S.over && guard++ < 5000 && nextTurn()) go();
      if (!S.over) throw new Error('Game ' + n + ' never finished');
      const rk = ranking();
      return { houses: S.f.map(f => f.fid), win: S.f[S.over.type === 'domination' ? S.over.fi : rk[0].i].fid, round: S.round, margin: rk[0].s.total - rk[1].s.total, kind: S.over.type };
    };`)();
}

/** The quick game, with the player doing what the Hint button says. fid: which house the player takes */
export function quick({ map, look }) {
  const files = ['chronicle.js', 'voices.js', 'easy-rules.js', 'hint.js'].map(js).join('\n');
  return new Function(stubs + 'const myTurn = () => true;' + js('maps.js') + js('roster.js') + map + js('engine.js') + files + look + seed + `
    const turn = fi => { let n = 0;
      for (let k = 0; k < 30; k++) { const h = HINT.pick(fi); if (h.end || h.p < 0) break; const p = h.p, v = S.pv[p]; let ok = false;
        if (v.o === -1) ok = tryAfford(fi, claimCost(fi)) && doClaim(fi, p);
        else if (v.o !== fi) { const a = P[p].adj.filter(q => S.pv[q].o === fi).sort((x, y) => ready(y) - ready(x))[0]; ok = a !== undefined && !!doAttack(fi, a, p); }
        else if (/market/.test(h.t)) ok = tryAfford(fi, marketCost(fi)) && doMarket(fi, p);
        else ok = tryAfford(fi, recruitCost(fi)) && doRecruit(fi, p);
        if (!ok) break; n++; }
      return n; };
    return (id, n, { house = 0, rounds, head } = {}) => {
      seeded(n); const C = council(id);
      newGame({ map: id, fid: MAPS[id].houses[house].id, treas: C.treas[0].k, marsh: C.marsh[0].id, chan: C.ch[0].k, rounds: rounds || EASY_RULES.rounds(id), diff: 'gentle', rules: Object.fromEntries(RULES.map(k => [k, false])) });
      S.easy = 1; EASY_RULES.setup(); const me = S.hi; EASY_RULES.headStart(head); let idle = 0, turns = 0; const lead = [];
      for (let g = 0; g < 400 && !S.over; g++) {
        const fi = S.turn; EASY_RULES.catchUp(fi); if (fi === me) EASY_RULES.crownTurn();
        beginTurn(); if (S.over) break; EASY_RULES.turnBegun(fi);
        if (fi === me) { turns++; if (!turn(me)) idle++; lead.push(ranking()[0].i); } else while (botStep(fi) !== null) { }
        if (S.over || !nextTurn()) break;
      }
      const rk = ranking();
      return { won: rk[0].i === me, win: S.f[rk[0].i].fid, houses: S.f.map(f => f.fid), margin: rk[0].s.total - rk[1].s.total, idle, turns, half: lead[lead.length >> 1] === rk[0].i, wiped: !S.f[me].alive, round: S.round };
    };`)();
}
