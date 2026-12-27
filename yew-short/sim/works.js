// What each short battle adds to Yew's rules. `makeWorks(S)` is given Yew's own rules and lays these round them.
// It draws nothing. What the drawing needs to know is kept on the battle: b.tide, b.lamps, b.chests, b.mirror, b.vote, b.calm.
const { min, max, floor, round, hypot, abs, exp } = Math;

export function makeWorks(S) {
  const up = a => S.isActive(a), on = a => up(a) && a.state !== 'rout';
  const roadOf = (b, a) => a.group.route && Object.keys(b.routes).find(k => b.routes[k] === a.group.route);
  const say = (b, type, o) => b.events.push({ type, ...o });
  const once = b => b.actWave !== b.wave, use = b => { b.actWave = b.wave; b.acts = (b.acts || 0) + 1; };

  // ---------------------------------------------------------------- 1. the tide
  const tide = {
    start(b) {
      const T = b.data.tide, f = b.field, cells = [];
      for (let j = 0; j < f.rows; j++) for (let i = 0; i < f.cols; i++) { const z = f.zMin + (j + .5) * f.cell; if (z < T.to + 8) cells.push([j * f.cols + i, z]); }
      b.tide = { level: 0, want: 0, left: T.out, cells, edge: null };
    },
    step(b, dt) {
      const T = b.data.tide, t = b.tide;
      if (b.phase === 'battle') { t.left -= dt; if (t.left <= 0) { t.want = 1 - t.want; t.left = t.want ? T.in + (b.tideMore || 0) : T.out; t.shut = false; say(b, 'tide', { in: !!t.want }); } }
      else { t.want = 0; t.left = T.out * .6; t.shut = false; }
      t.level = max(0, min(1, t.level + (t.want ? 1 : -1) * dt / T.turn));
      // The edge of the water runs up the flats and back. Beyond it, men wade.
      const edge = T.from + (T.to - T.from) * t.level;
      if (t.edge === null || abs(edge - t.edge) > .9 || (t.level % 1 === 0 && t.edge !== edge)) {
        t.edge = edge; const f = b.field;
        for (const [k, z] of t.cells) f.pool[k] = t.level > .02 && z < edge + 3 * Math.sin((k % f.cols) * .37) ? 1 : 0;
        f.version++;
      }
      // Shut in, the water has time to work on them. Loose silt slumps. Packed silt does not.
      if (t.shut && t.want) for (const a of b.agents) if (up(a) && a.def.loose && b.field.inPool(a.x, a.z) && b.r() < T.slump * dt) { S.wound(b, a, 'water'); if (!up(a)) say(b, 'slump', { x: a.x, z: a.z }); }
    },
    ready: b => once(b) && b.tide.want === 1 && b.tide.level > .4,
    act(b) { use(b); b.tide.left += b.data.tide.hold; b.tide.shut = true; return true; },
    good: b => b.tide.left < 5 && b.agents.filter(a => on(a) && b.field.inPool(a.x, a.z) && a.z > -100).length > 12,
  };

  // ---------------------------------------------------------------- 2. the lamps
  const lamps = {
    start(b) { const L = b.data.lamps; b.lamps = L.rows.flatMap((z, row) => Object.entries(L.roads).map(([road, side]) => ({ road, row, z, x: b.routes[road].at(b.routes[road].project(b.routes[road].end.x * .9, z).s).x, lit: true, glow: 1, side }))); },
    step(b, dt) {
      const L = b.data.lamps;
      for (const l of b.lamps) {
        if (l.lit && b.phase === 'battle' && !(b.t < l.safe) && b.agents.some(a => on(a) && roadOf(b, a) === l.road && abs(a.z - l.z) < L.touch)) { l.lit = false; say(b, 'lampOut', { x: l.x, z: l.z, row: l.row }); }
        if (!l.lit && l.at !== undefined && b.t >= l.at) { l.lit = true; l.at = undefined; l.safe = b.t + L.guard; say(b, 'lampLit', { x: l.x, z: l.z }); }
        if (b.phase !== 'battle' && !l.lit) l.lit = true;
        l.glow += ((l.lit ? 1 : 0) - l.glow) * (1 - exp(-dt * 5));
      }
    },
    // The archers cannot pick out what no lamp shows them.
    unseen(b, a) { const L = b.data.lamps; if (a.z > L.dark || b.t - a.hit < 2 && a.hit) return false; for (const l of b.lamps) if (l.lit && abs(a.z - l.z) < L.reach && (abs(a.x - l.x) < 15)) return false; return true; },
    ready: b => once(b) && b.lamps.some(l => !l.lit),
    act(b) { use(b); for (const l of b.lamps) if (!l.lit) l.at = b.t + .5 + (-l.z - 30) / 26; return true; },
    good: b => b.lamps.filter(l => !l.lit).length >= 5,
  };

  // ---------------------------------------------------------------- 3. the chests
  const loot = {
    start(b) { b.chests = Array.from({ length: b.data.loot.chests }, (_, i) => ({ i, who: null, gone: false })); },
    drop(b, c, a) { c.who = null; a.loot = null; say(b, 'chestBack', { x: a.x, z: a.z, i: c.i }); },
    step(b, dt) {
      const L = b.data.loot, K = b.standard;
      for (const c of b.chests) if (c.who) {
        const a = c.who;
        if (a.state === 'gone') { c.who = null; c.gone = true; say(b, 'chestGone', { i: c.i, left: b.chests.filter(k => !k.gone).length }); }
        else if (!up(a) || b.phase !== 'battle') loot.drop(b, c, a);
        else if (a.state === 'rout') { a.z -= max(0, L.run - 1.8) * dt; }       // he is in a hurry
      }
      for (const a of b.agents) if (a.def.burner && !a.loot && on(a) && hypot(a.x - K.x, a.z - K.z) < L.reach) {
        const c = b.chests.find(c => !c.who && !c.gone);
        a.foe = null; a.state = 'rout';
        if (c) { c.who = a; a.loot = c; say(b, 'chestTaken', { x: a.x, z: a.z, i: c.i }); }
      }
      if (b.phase === 'battle' && b.standard.alive && b.chests.filter(c => !c.gone).length < L.keep) { b.standard.alive = false; say(b, 'standardFell'); }
    },
    ready: b => once(b) || (b.curses || 0) > 0 && b.wave === 2,
    act(b) {
      const near = b.agents.filter(a => up(a) && a.z > -95 && (a.loot || on(a))); if (near.length < 3) return false;
      if (once(b)) use(b); else b.curses--;
      for (const a of near) { if (a.loot) { loot.drop(b, a.loot, a); a.morale = min(a.morale, .2); } else { a.morale -= b.data.loot.fear * (a.def.burner ? 1.4 : .7); a.supp = min(2, a.supp + 1); } }
      return true;
    },
    good: b => b.chests.filter(c => c.who).length >= 2 || b.agents.filter(a => on(a) && a.z > -52).length > 22,
  };

  // ---------------------------------------------------------------- 4. the mirror, and the vote
  const mirror = {
    start(b) { b.mirror = { until: -99, ready: 0, road: null, turn: 0 }; b.vote = null; },
    worst(b) { const M = b.data.mirror, n = {}; let best = null; for (const a of b.agents) { if (!on(a) || a.z < M.from || a.z > M.to) continue; const k = a.x < -20 ? 'left' : a.x > 20 ? 'right' : 'centre'; n[k] = (n[k] || 0) + (a.def.pavise ? 2 : a.z > -60 ? 1 : .5); if (!best || n[k] > n[best]) best = k; } return best && n[best] >= 4 ? best : null; },
    step(b, dt) {
      const m = b.mirror, M = b.data.mirror, lit = b.t < m.until;
      if (lit) for (const a of b.agents) if (up(a) && a.z > M.from && a.z < M.to && (a.x < -20 ? 'left' : a.x > 20 ? 'right' : 'centre') === m.road) {
        a.supp = max(a.supp, .8); if (a.def.pavise) { a.def = { ...a.def, pavise: 0, dropped: true, walk: a.def.walk * 1.12 }; say(b, 'shieldDown', { x: a.x, z: a.z }); }
      }
      const V = b.data.vote;
      if (b.phase === 'battle' && b.wave === V.wave && !b.vote) b.vote = { from: b.t, need: V.seconds + (b.voteMore || 0) };
      if (b.vote && !b.vote.done && b.phase === 'battle' && b.t - b.vote.from >= b.vote.need) { b.vote.done = true; b.pending.length = 0; say(b, 'voted'); for (const a of b.agents) if (on(a) && !a.mounted) { a.state = 'rout'; a.morale = 0; a.foe = null; } }
    },
    ready: b => b.t >= b.mirror.ready,
    act(b, road = mirror.worst(b)) { if (!road) return false; const M = b.data.mirror, m = b.mirror; m.road = road; m.until = b.t + M.seconds; m.ready = b.t + M.rest; b.acts = (b.acts || 0) + 1; return true; },
    good: b => b.agents.filter(a => on(a) && a.def.pavise && a.z > -92).length > 9,
  };

  // ---------------------------------------------------------------- 6. the others
  const others = {
    start(b) { b.calm = 0; b.lowered = false; },
    step(b, dt) {
      const M = b.data.mirrorUs; if (b.wave !== M.wave || b.phase !== 'battle') { if (b.phase === 'between') b.lowered = false; return; }
      const them = b.agents.filter(a => a.def.other && on(a));
      if (b.shotAt === undefined) b.shotAt = b.t;
      if (b.stats.arrows !== b.shotCount) { b.angry = b.shotCount !== undefined; b.shotCount = b.stats.arrows; b.shotAt = b.t; b.calm = 0; if (b.angry) b.lowered = b.lowered && b.companies.every(c => c.order === 'hold'); }
      // They come as far as the shallows and stand. They loose when you have loosed, and hit about as often.
      for (const a of them) {
        const stand = b.lowered ? M.near - 6 * (a.id % 3) * .3 : M.line - (a.id % 4) * 1.6;
        if (a.state === 'advance' && a.z > stand - 1.5) { a.speed = 0; a.halt = true; a.z = min(a.z, stand); } else a.halt = false;
      }
      b.others = (b.others || 0) + max(0, b.stats.arrows - (b.answered ?? b.stats.arrows)); b.answered = b.stats.arrows;
      if (b.others > 0 && b.t > (b.nextReply || 0) && them.length) {
        b.nextReply = b.t + 1.1; const n = min(b.others, them.length); b.others = max(0, b.others - n * 1.6);
        const k = b.companies.filter(c => c.men > 0 && c.state !== 'broken'), c = k[floor(b.r() * k.length)];
        for (let i = 0; i < min(12, n); i++) { const a = them[floor(b.r() * them.length)]; say(b, 'bolt', { from: a.id, x: c.x + (b.r() - .5) * c.front, z: c.z, t: 1.5 }); }
        if (c) for (let i = 0; i < n; i++) if (b.r() < b.data.mirrorUs.aim) S.hurt(b, c, 1, 'arrow');
      }
      if (b.lowered && b.t - b.shotAt > 2) { b.calm += dt; if (b.calm > M.calm && !b.parted) { b.parted = true; b.pending.length = 0; say(b, 'parted'); for (const a of b.agents) if (up(a) && a.def.other) { a.state = 'gone'; a.group.alive--; b.frenchLost++; } } }
    },
    ready: b => !b.lowered && b.wave === b.data.mirrorUs.wave,
    act(b) { b.lowered = true; b.shotAt = b.t; b.calm = 0; b.others = 0; b.acts = (b.acts || 0) + 1; S.setOrder(b, 'all', 'hold'); return true; },
    good: b => false,
  };

  const RULES = { sundering: tide, shrine: lamps, treasury: loot, court: mirror, confluence: others }, of = b => RULES[b.data.id];

  // ---------------------------------------------------------------- the choice, once it has been made
  function choose(b) {
    const [at, d] = Object.entries(b.data.choices)[0], pick = b.chosen?.[d.key];
    if (pick === undefined || b.paid) return;
    b.paid = true; b.pick = pick; const w = b.own = d.options[pick].do, line = b.companies.filter(c => c.men > 0);
    if (w.mend) for (const c of line) { c.men = min(c.start + w.mend, c.men + w.mend); }
    if (w.stamina) for (const c of line) c.wind = 1.25;
    if (w.guard) for (const c of line) c.def = { ...c.def, guard: min(.9, c.def.guard + w.guard) };
    if (w.name) for (const c of line) { c.def = { ...c.def, guard: min(.9, c.def.guard + .12) }; c.nerve = 1.5; }
    if (w.heart) for (const c of line) { c.morale = 1; c.nerve = .6; }
    if (w.gold) b.gold += w.gold;
    if (w.tide) b.tideMore = w.tide; if (w.vote) b.voteMore = w.vote; if (w.curse) b.curses = w.curse;
  }
  function begin(b) { if (b.begun) return; b.begun = true; of(b).start(b); if (b.lamps) b.unseen = a => lamps.unseen(b, a); }
  function step(b, dt) {
    if (b.phase === 'over') return;
    const R = of(b); begin(b);
    choose(b); S.step(b, dt); if (b.phase !== 'over') R.step(b, dt);
  }
  function startWave(b) {
    begin(b); choose(b);
    if (!S.startWave(b)) return false;
    const w = b.own || {}, scale = (k, f = () => true) => { for (const g of b.pending) if (g.count > 2 && f(g)) g.count = round(g.count * k); };
    if (w.owe && b.wave === 1) scale(.67); if (w.owe && b.wave === 2) scale(1.33, g => g.type !== 'banner');
    if (w.more) scale(w.more); if (w.fewer) scale(w.fewer, g => g.type === 'torch'); if (w.theirs) for (const g of b.pending) g.count += 3;
    return true;
  }
  const ready = b => b.phase === 'battle' && b.begun && of(b).ready(b);
  // Returns true when it was done, false when there was nothing to do it to.
  function act(b) { if (!ready(b)) return false; const done = of(b).act(b); if (done) say(b, 'act', { id: b.data.act.id }); return done; }
  return { step, startWave, actReady: ready, act, actGood: b => ready(b) && of(b).good(b) };
}
