// Bot games on the Saudi Arabia map, played headlessly through Vassalia's own rules.
//   node tests/saudi/balance.mjs [full games per setting=200] [quick games=300]
// Needs the Vassalia repo beside this one, or its folder in ANATOLIA. Seeded, so every run gives the same numbers.
//   full   all houses are bots, 20 rounds, the normal rules. Does any house, or any seat in the turn order, win more than its share?
//   quick  ?easy=sau: you are the first house and do what the Hint says, or settle and build only. How often do you win?
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const V = process.env.ANATOLIA || path.join(ROOT, '..', 'Anatolia'), N = +(process.argv[2] ?? 200), Q = +(process.argv[3] ?? 300), MAP = process.env.MAP || 'sau';
const js = f => fs.readFileSync(path.join(V, 'js', f), 'utf8'), mine = f => fs.readFileSync(path.join(ROOT, 'maps/saudi', f), 'utf8');
const code = [js('maps.js'), js('roster.js'), mine('map.js'), js('engine.js'), js('chronicle.js'), js('voices.js'), js('easy-rules.js'), fs.existsSync(path.join(ROOT, 'maps/saudi/look.js')) ? mine('look.js') : '', process.env.TWEAK || '', js('hint.js')].join('\n');
const stubs = `const window = {}, document = { addEventListener(){}, querySelector(){ return null; } }, localStorage = { getItem(){ return null; }, setItem(){}, removeItem(){} };
  const $ = () => null, esc = s => String(s), toast = () => {}, myTurn = () => true, pickTerr = () => {}, renderTabs = () => {}, SFX = { play(){} };
  const renderAll = () => {}, renderSetup = () => {}, paint = () => {}, centreOn = () => {}, resize = () => {}; let sideTab = null;`;
const driver = `
  const seed = n => { let s = n >>> 0; RNG = () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const out = (extra = {}) => { const rk = ranking(), w = S.over && S.over.type === 'domination' ? S.over.fi : rk[0].i; return { win: S.f[w].name, seat: w, names: S.f.map(f => f.name), over: S.over && S.over.type, round: S.round, scores: S.f.map((f, i) => scoreOf(i).total), bad: S.pv.some(v => v.a < 0) || S.f.some(f => RES.some(r => f.res[r] < 0)), ...extra }; };
  // with fid, that house is always in the game (as when a player picks it), but a bot plays it
  function full(map, n, fid) {
    seed(n); newGame({ map, bots: MAPS[map].bots + 1, rounds: 20, diff: 'normal', ...(fid ? { humans: [{ fid, treas: '', marsh: '', ch: '', uid: 'x' }] } : {}) });
    if (fid) for (const f of S.f) f.human = false;
    advance(true); for (let g = 0; g < 5000 && !S.over; g++) advance(false);
    return out();
  }
  const POL = {
    hint(fi) { for (let k = 0; k < 30; k++) { const h = HINT.pick(fi); if (h.end || h.p < 0) break; const p = h.p, v = S.pv[p]; let ok;
      if (v.o === -1) ok = tryAfford(fi, claimCost(fi)) && doClaim(fi, p);
      else if (v.o !== fi) { const a = P[p].adj.filter(q => S.pv[q].o === fi).sort((x, y) => ready(y) - ready(x))[0]; ok = a !== undefined && !!doAttack(fi, a, p); }
      else if (/market/.test(h.t)) ok = tryAfford(fi, marketCost(fi)) && doMarket(fi, p); else ok = tryAfford(fi, recruitCost(fi)) && doRecruit(fi, p);
      if (!ok) break; } },
    build(fi) { const go = (list, cost, act) => { for (let k = 0; k < 20; k++) { const c = list().sort((a, b) => pips(S.pv[b].num) + (isKey(b) ? 6 : 0) - pips(S.pv[a].num) - (isKey(a) ? 6 : 0)); if (!c.length || !tryAfford(fi, cost(fi)) || !act(fi, c[0])) break; } };
      go(() => P.map((_, p) => p).filter(p => S.pv[p].o === -1 && adjOwned(fi, p)), claimCost, doClaim); go(() => ownList(fi).filter(p => !S.pv[p].mk), marketCost, doMarket); },
  };
  function quick(map, n, pol) {
    seed(n); const C = council(map);
    newGame({ map, fid: MAPS[map].houses[0].id, treas: C.treas[0].k, marsh: C.marsh[0].id, chan: C.ch[0].k, rounds: EASY_RULES.rounds(map), diff: 'gentle', rules: Object.fromEntries(RULES.map(k => [k, false])) });
    S.easy = 1; EASY_RULES.setup(); EASY_RULES.headStart(); const me = S.hi; let full = 0; const leads = [];
    for (let g = 0; g < 400 && !S.over; g++) {
      const fi = S.turn; EASY_RULES.catchUp(fi); if (fi === me) { EASY_RULES.crownTurn(); leads.push(leader()); }
      beginTurn(); if (S.over) break; EASY_RULES.turnBegun(fi);
      if (fi === me) POL[pol](me); else while (botStep(fi) !== null) { }
      if (!full && S.pv.every(v => v.o >= 0)) full = S.round;
      if (S.over || !nextTurn()) break;
    }
    return out({ full, leads });
  }
  return { full, quick, houses: MAPS };`;
const G = new Function(stubs + code + driver)();
const pc = x => (100 * x).toFixed(0).padStart(3) + '%';
let fail = 0;
function table(rs) {
  const seats = rs[0].names.length, H = {}; for (const r of rs) for (const n of r.names) { (H[n] ??= [0, 0])[0]++; if (r.win === n) H[n][1]++; }
  for (const h of G.houses[MAP].houses) { const [p, w] = H[h.name] || [0, 0]; console.log(`  ${h.name.padEnd(16)} ${String(w).padStart(4)} of ${String(p).padStart(4)}  ${p ? pc(w / p) : '  -'}`); }
  return { seats, rates: Object.values(H).filter(([p]) => p >= 30).map(([p, w]) => w / p) };
}
if (N) {
  const rs = Array.from({ length: N }, (_, i) => G.full(MAP, 1000 + i * 7919)), t = table(rs);
  console.log(`full: ${N} games, ${t.seats} houses each, fair share ${pc(1 / t.seats)}, spread ${pc(Math.min(...t.rates))} to ${pc(Math.max(...t.rates))}`);
  console.log(`  by seat: ${Array.from({ length: t.seats }, (_, s) => pc(rs.filter(r => r.seat === s).length / N)).join(' ')}   ended by conquest: ${pc(rs.filter(r => r.over === 'domination').length / N)}   average rounds: ${(rs.reduce((a, r) => a + r.round, 0) / N).toFixed(1)}`);
  if (rs.some(r => r.bad || !r.over)) { console.log('  BROKEN GAMES'); fail = 1; }
}
if (N) { // as if you picked each house in turn: is any of the eight a bad choice?
  const M = Math.max(60, Math.round(N / 2)), r8 = G.houses[MAP].houses.map(h => { let w = 0; for (let i = 0; i < M; i++) { const r = G.full(MAP, 5000 + i * 104729, h.id); if (r.win === h.name) w++; } return [h.name, w / M]; });
  console.log(`picked, ${M} games each: ` + r8.map(([n, x]) => `${n} ${pc(x).trim()}`).join(', '));
}
if (Q) for (const pol of ['hint', 'build']) {
  const rs = Array.from({ length: Q }, (_, i) => G.quick(MAP, 1000 + i * 7919, pol)), me = rs.filter(r => r.seat === 0).length / Q, gap = rs.map(r => { const s = [...r.scores].sort((a, b) => b - a); return s[0] - s[1]; });
  console.log(`quick, ${pol}: you win ${pc(me)}   close finish (2 points or less) ${pc(gap.filter(g => g <= 2).length / Q)}   blowout (8 or more) ${pc(gap.filter(g => g >= 8).length / Q)}   lead at half-time changed later ${pc(rs.filter(r => r.leads[r.leads.length >> 1] !== r.seat).length / Q)}   land all taken in round ${(rs.reduce((a, r) => a + (r.full || r.round), 0) / Q).toFixed(1)}`);
  if (pol === 'hint') table(rs);
  if (rs.some(r => r.bad || !r.over)) { console.log('  BROKEN GAMES'); fail = 1; }
}
process.exit(fail);
