// Runs Agora in Node with the ten origins in place. LANDS: origins the shop opens, or 'match' for the plan in origins.js. LIST: which champions.
import {registerHooks} from 'node:module';
import fs from 'node:fs';
const A = p => new URL('../../../../Agora/bestiary/' + p, import.meta.url).href, T = p => new URL('../' + p, import.meta.url).href;
// JOIN: 0 is Agora as it is, live is today's three homelands with the new classes, and anything else the ten origins
const J = process.env.JOIN, swap = J === '0' ? {} : {[A('js/data.js')]: T('data.js'), [A('js/sim.js')]: T('battle.js'), ...J === 'live' ? {} : {[A('modes/js/agora/rules.js')]: T('rules.js')}};
// origins/trial/play.mjs plays the matches; ALSO is asked at the end of each one for what only this trial counts
registerHooks({load(u, c, n) { const r = n(u, c); return u.endsWith('/origins/trial/play.mjs') ? {...r, source: String(r.source).replace('function measure(G){', 'function measure(G){globalThis.ALSO?.(G,M,R);')} : r; }, resolve(s, c, n) { if (s === 'three') return n(A('js/vendor/three.module.min.js'), c); const r = n(s, c); return swap[r.url] && !s.endsWith('?own') ? {...r, url: swap[r.url]} : r; }});
const {OPEN, ORIGINS, PAIRS} = await import('../origins.js'), {join} = await import('../join.js');
if (process.env.V) for (const [k, o] of Object.entries(JSON.parse(process.env.V))) Object.assign(ORIGINS[k] || PAIRS.find(p => p.id === k), o); // try other numbers
const at = process.argv.indexOf('--home'), home = at > 0 ? +process.argv[at + 1] : 1, want = process.env.LANDS || 'all';
export const list = JSON.parse(fs.readFileSync(process.env.LIST || new URL('../list.json', import.meta.url)));
export const open = want === 'all' ? Object.keys(ORIGINS) : want === 'match' ? OPEN[home] : want.split(',');
// NEW: saga, saga2 and so on: the new champions that are live, and the shop that match would draw, by DRAW. TOUGH: match 1 as match1.js makes it
if (process.env.NEW) { globalThis.location = {search: '?mode=' + process.env.NEW + '&seed=' + process.env.DRAW}; if (process.env.LATER) await later(+process.env.LATER); await import('../../newcomers.js'); if (process.env.FAIR !== '0') { const F = await import('../../fair.mjs'), { SAGA_FOES } = await import('../../../../Agora/bestiary/modes/js/agora/layers.js'); if (process.env.DROPS) F.FIRST.drops = +process.env.DROPS; if (process.env.MORE) for (const n of [2, 3, 4, 5, 6]) SAGA_FOES[n].drops *= +process.env.MORE / F.MORE; } }
// LATER: this many of the champions still to come, in an order of their own for each DRAW, with the numbers list.json and bodies.js give them
async function later(n) {
  const {finished} = await import('../../finished.js'), {byId} = await import('../../../../Agora/bestiary/js/data.js'), {fill} = await import('../bodies.js'), mix = x => { let h = +process.env.DRAW; for (const c of x.id) h = (h * 31 + c.charCodeAt()) % 1000003; return h; };
  const rest = list.filter(c => !byId[c.id] && !finished.some(f => f.id === c.id)).sort((a, b) => mix(a) - mix(b)).slice(0, n); for (const c of rest) { const {realm, ...d} = fill(c); finished.unshift({id: c.id, data: {...d, realm: realm === 'persia' ? 'persia' : realm}}); }
}
// SHARED: match 1's rivals as the shared cast of Iraq (thread 'Plan shared rivals for match 1'), the two who hold land with all the health that land can cost them gone from the start
if (process.env.SHARED) Object.defineProperty(Object.prototype, 'foes', {configurable: true, set(v) {
  Object.defineProperty(this, 'foes', {value: v, writable: true, enumerable: true, configurable: true}); if (!this.setup?.saga || !this.players?.[3] || (this.setup.sagaMap || 1) !== 1) return;
  const M = 'mesopotamia', P = 'persia', A = 'arabia', r = this.seed || 0, one = [[M, 'guardian'], [P, 'beast']], two = [[M, 'serpent'], [P, 'winged']], more = [[M, 'beast'], [A, 'trickster'], [A, 'winged']], pair = r % 2 ? one : two, cast = [...pair, [...more, ...r % 2 ? two : one][(r >> 1) % 5]];
  cast.forEach(([realm, kind], i) => { Object.assign(this.players[i + 1], {realm, kind}); if (i < 2) this.players[i + 1].hp -= 10; });
}});
if (J !== '0' && J !== 'live') join(list, open);

if (J !== '0') {
  const {traitCounts, tierOf} = await import('../../../../Agora/bestiary/js/sim.js'), {pairsLit} = await import('../battle.js'), {CLASSES} = await import('../classes.js');
  globalThis.ALSO = (G, M, R) => {
    M.pairs ??= {}; M.gold ??= 0; M.rank ??= {}; M.seen ??= {}; M.names ??= {}; M.cls ??= {}; M.clsAt ??= {};
    const rank = G.players.slice().sort((a, b) => b.hp - a.hp);
    for (const p of G.players) {
      const me = p === R.you(G), field = me ? p.board : R.fieldOf ? R.fieldOf(p) : p.roster.slice().sort((a, b) => b.star - a.star).slice(0, p.lvl), n = traitCounts(field);
      if (me) { for (const k in CLASSES) { const t = tierOf(k, n[k] || 0); if (t) { M.cls[k] = (M.cls[k] || 0) + 1; M.clsAt[t] = (M.clsAt[t] || 0) + 1; } } for (const x of pairsLit(n)) M.pairs[x.id] = (M.pairs[x.id] || 0) + 1; M.gold += p.traded || 0; for (const u of field) M.names[u.cid] = (M.names[u.cid] || 0) + 1; continue; }
      for (const k in ORIGINS) if (n[k] && tierOf(k, n[k]) > 1) { M.seen[k] = (M.seen[k] || 0) + 1; M.rank[k] = (M.rank[k] || 0) + (rank.filter(q => q !== R.you(G)).indexOf(p) + 1); } // rivals only: every rival plays the same way, so who leads says whose bonus is strong
    }
  };
}
if (J === '0') { // Agora as it is: how many of its own six kinds and ten roles a match lights, to compare
  const {KINDS, ROLES} = await import('../../../../Agora/bestiary/js/data.js'), {traitCounts, tierOf} = await import('../../../../Agora/bestiary/js/sim.js');
  globalThis.ALSO = (G, M, R) => { M.cls ??= {}; M.clsAt ??= {}; const n = traitCounts(R.you(G).board); for (const k in {...KINDS, ...ROLES}) { const t = tierOf(k, n[k] || 0); if (t) { M.cls[k] = (M.cls[k] || 0) + 1; M.clsAt[t] = (M.clsAt[t] || 0) + 1; } } };
}
