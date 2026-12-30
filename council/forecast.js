// The Far-sighted level: how often a piece of land is still yours when your next turn begins. The rivals' next turns are played
// out many times on a copy of the board, by Vassalia's own rivals and rules, in a worker of its own so that the game never waits.
// It uses dice of its own and only what the board shows, so it is a chance and not a peek. If it cannot run, nothing is said.
(() => {
  const C = window.CONCORD; if (!C) return;
  const FILES = ['maps.js', 'roster.js', 'engine.js', 'chronicle.js', 'voices.js', 'easy-rules.js'], GAMES = 160;
  // runs inside the worker, under the game's own scripts
  const inside = `
    const theirs = bonuses; bonuses = (fi, to) => { const r = theirs(fi, to); if (S.concord && S.concord.guest === 'alghazali' && fi !== S.hi && S.pv[to].o === S.hi && (isCap(to) || isKey(to))) r[1]++; return r; };
    function play(m) { const me = S.hi; if (!m) return; // the move itself, for certain, except a fight, which is fought
      const v = S.pv[m.p], pay = c => { for (const r of RES) S.f[me].res[r] = Math.max(0, S.f[me].res[r] - (c[r] || 0)); };
      if (m.k === 'claim') { pay(claimCost(me)); v.o = me; v.a = v.sp = 1; } else if (m.k === 'market') { pay(marketCost(me)); v.mk = 1; } else if (m.k === 'army') { pay(recruitCost(me)); v.a++; } else doAttack(me, m.from, m.p); }
    // an empty chair at court makes a rival miss an attack (link/vassalia.js)
    function chair(fi) { const c = S.concord || {}, me = S.hi, own = (c.hold || []).indexOf(fi); if (S.round < DIFF.gentle.start) return; if (own >= 0) { c.hold.splice(own, 1); S.f[fi].bc.atk = 6; } else if (c.chairs) { const beside = i => ownList(i).filter(p => P[p].adj.some(q => S.pv[q].o === me)).length; const near = S.f.map((f, i) => i).filter(i => i !== me && S.f[i].alive).sort((a, b) => beside(b) - beside(a))[0]; if (fi === near && beside(fi)) { c.chairs--; S.f[fi].bc.atk = 6; } } }
    function round() { const me = S.hi; for (let g = 0; g < 12; g++) { if (S.over || !nextTurn()) return; const fi = S.turn; if (fi === me) return; EASY_RULES.catchUp(fi); beginTurn(); if (S.over) return; EASY_RULES.turnBegun(fi); chair(fi); for (let n = 0; n < 60 && botStep(fi) !== null; n++); } }
    let set = '';
    onmessage = e => { const { id, board, asks } = e.data; try {
      const o = JSON.parse(board); if (set !== o.map) { loadMap(o.map); set = o.map; }
      const out = asks.map(a => { let kept = 0; for (let n = 0; n < ${GAMES}; n++) { S = JSON.parse(board); if (!n) EASY_RULES.setup(); play(a.m); round(); if (S.pv[a.p].o === S.hi) kept++; } return kept / ${GAMES}; });
      postMessage({ id, out });
    } catch (x) { postMessage({ id, fail: String(x) }); } };`;
  const stubs = `const window = self, document = { addEventListener(){}, querySelector(){ return null; } }, localStorage = { getItem(){ return null; }, setItem(){}, removeItem(){} };
    const $ = () => null, esc = s => String(s), toast = () => {}, myTurn = () => true, pickTerr = () => {}, renderTabs = () => {}, SFX = { play(){} }, renderAll = () => {}, renderSetup = () => {}, paint = () => {}, centreOn = () => {}, resize = () => {}; let sideTab = null;`;
  let worker = null, n = 0; const waiting = new Map();
  async function start() {
    const at = f => [...document.scripts].find(s => new RegExp(`(^|/)js/${f.replace('.', '\\.')}(\\?|$)`).test(s.getAttribute('src') || ''))?.src;
    const text = await Promise.all(FILES.map(async f => { const r = await fetch(at(f)); if (!r.ok) throw Error(f); return r.text(); }));
    const w = new Worker(URL.createObjectURL(new Blob([`(() => { ${stubs}\n${text.join('\n')}\n${inside} })();`], { type: 'text/javascript' })));
    w.onmessage = e => { const go = waiting.get(e.data.id); waiting.delete(e.data.id); if (e.data.fail) console.warn('Concord: no forecast.', e.data.fail); go?.(e.data.out || null); };
    w.onerror = e => { console.warn('Concord: no forecast.', e.message); for (const go of waiting.values()) go(null); waiting.clear(); }; return w;
  }
  // asks: [{p: the land, m: the move first, or null for as things stand}]; back comes a chance for each, or null
  C.forecast = async asks => { try { worker ||= start(); const w = await worker, id = ++n; return await new Promise(go => { waiting.set(id, go); w.postMessage({ id, board: JSON.stringify(S), asks }); }); } catch (e) { console.warn('Concord: no forecast.', e); return null; } };
})();
