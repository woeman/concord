// Yew in the Middle East • what this battle adds to Yew's rules: the sluice, the courses of the gate, and the choice.
// `makeWorks(S)` is given Yew's own rules (sim/battle.js) and changes none of them. It draws nothing.
import { COURSES } from '../data/ishtar.js';

const { min, max, floor, round } = Math;

export function makeWorks(S) {
  // ---------------------------------------------------------------- the sluice
  const flooding = b => b.water && b.t < b.water.until;
  // Which road has the most of them on the stretch the water reaches.
  function worstRoad(b) {
    const F = b.data.sluice, n = {};
    let best = null;
    for (const a of b.agents) {
      const road = a.group.route && Object.keys(b.routes).find(k => b.routes[k] === a.group.route);
      if (!road || !S.isActive(a) || a.state === 'rout' || a.z < F.near || a.z > F.close) continue;
      n[road] = (n[road] || 0) + (a.mounted ? 2 : 1);
      if (!best || n[road] > n[best]) best = road;
    }
    return best && n[best] >= 3 ? best : null;
  }
  const sluiceReady = b => !!b.data.sluice && b.phase === 'battle' && b.sluiceWave !== b.wave;
  function openSluice(b, road = worstRoad(b)) {
    if (!sluiceReady(b) || !b.routes[road]) return null;
    const F = b.data.sluice, f = b.field, cells = [];
    for (let j = 0; j < f.rows; j++) for (let i = 0; i < f.cols; i++) {
      const x = -f.half + (i + .5) * f.cell, z = f.zMin + (j + .5) * f.cell;
      if (z < F.from || z > F.to || b.routes[road].project(x, z).d > b.routes[road].half + F.wide) continue;
      const k = j * f.cols + i;
      cells.push({ k, z, dry: f.wet[k], had: f.pool[k] });
    }
    cells.sort((p, q) => q.z - p.z);        // it runs from the canal, behind you, towards the gate
    b.sluiceWave = b.wave; b.sluices = (b.sluices || 0) + 1;
    b.water = { road, from: b.t, until: b.t + F.seconds, cells, wet: 0, front: F.to };
    b.events.push({ type: 'sluice', road });
    return road;
  }
  function run(b, dt) {
    const w = b.water;
    if (!w) return;
    const F = b.data.sluice, f = b.field;
    if (b.t < w.until && b.phase !== 'between') {
      const reach = floor(w.cells.length * min(1, (b.t - w.from) / F.run));
      if (reach > w.wet) {
        for (; w.wet < reach; w.wet++) { const c = w.cells[w.wet]; f.pool[c.k] = 1; f.wet[c.k] = max(f.wet[c.k], .9); w.front = c.z; }
        f.version++;
      }
      // Raw clay goes back to being river.
      for (const a of [...b.agents]) if (a.def.raw && S.isActive(a) && f.inPool(a.x, a.z) && b.r() < F.melt * dt) {
        S.blast(b, a.x, a.z, { radius: .02, wounds: 1, fear: 0, reach: 0 });
        b.melted = (b.melted || 0) + (S.isActive(a) ? 0 : 1);
        b.events.push({ type: 'melt', x: a.x, z: a.z });
      }
      return;
    }
    for (const c of w.cells) { f.pool[c.k] = c.had; if (f.wet[c.k] > .5) f.wet[c.k] = max(c.dry, .34); }
    f.version++; b.water = null;
    b.events.push({ type: 'drained', road: w.road });
  }

  // ---------------------------------------------------------------- the gate
  // Courses finished so far. `gifts` are courses another game has already finished (b.gifts, a list of ids).
  const courses = b => COURSES.filter(c => (b.gifts || []).includes(c.id) || b.wave > c.after || (b.wave === c.after && b.phase !== 'battle' && b.result !== 'defeat'));
  function build(b) {
    b.laid ??= [];
    for (const c of courses(b)) if (!b.laid.includes(c.id)) {
      b.laid.push(c.id);
      if (c.guard) for (const k of b.companies) k.def = { ...k.def, guard: min(.9, k.def.guard + c.guard) };
      b.events.push({ type: 'course', id: c.id, name: c.name, gift: c.gift });
    }
  }
  // How much of the gate is glazed, from 0 to 3, creeping up while a wave is on. Read by the drawing.
  function height(b) {
    let h = 0;
    COURSES.forEach((c, i) => {
      if ((b.laid || []).includes(c.id)) return void (h = max(h, i + 1));
      const from = i ? COURSES[i - 1].after + 1 : 0, all = c.after - from + 1, gone = b.wave - from + (b.phase === 'battle' ? min(1, (b.t - b.waveStart) / 75) : 1);
      if (h >= i && gone > 0) h = max(h, i + .82 * min(1, gone / all));
    });
    return h;
  }

  // ---------------------------------------------------------------- one step, round Yew's own
  function step(b, dt) {
    if (b.phase === 'over') return;
    build(b);
    const fast = b.laid.includes('lions') && COURSES[0].speed, deep = b.laid.includes('dragons') && COURSES[2].pen, was = b.companies.map(c => c.carry);
    S.step(b, dt);
    if (fast) b.companies.forEach((c, i) => { if (c.carry > was[i]) c.carry += (c.carry - was[i]) * fast; });
    if (deep) for (const f of b.flights) if (!f.blessed) { f.blessed = true; f.pen = (f.pen || 1) * deep; }
    run(b, dt);
    build(b);
    if (b.chosen?.carry !== undefined && !b.carried) carry(b);
  }
  function carry(b) {
    b.carried = true;
    const w = b.data.choices[4].options[b.chosen.carry].do;
    if (w.mend) for (const c of b.companies) if (c.men > 0) c.men = min(c.start, c.men + w.mend);
    if (w.narrow) b.narrow = w.narrow;
  }
  // The sea notices every time the sluice is opened, and settles up in the last wave.
  const owed = b => (b.sluices || 0) * (b.data.sluice?.grow || 0);
  function startWave(b) {
    if (b.chosen?.carry !== undefined && !b.carried) carry(b);
    if (!S.startWave(b)) return false;
    if (b.wave === b.data.waves.length - 1) {
      if (b.narrow) for (const g of b.pending) if (g.count > 2) g.count = round(g.count * b.narrow);
      const raw = b.pending.find(g => g.type === 'coutilier');
      if (raw) raw.count += owed(b);
    }
    return true;
  }
  return { step, startWave, sluiceReady, openSluice, worstRoad, flooding, courses, height, owed };
}
