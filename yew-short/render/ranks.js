// How a company stands and goes. The rules keep every man in a tight block, a pace from the next, and from high up men are
// drawn larger than life, so a block closed into one lump. Here each man is drawn a little away from where the rules have
// him: the order opens on the march and as the eye rises, ranks waver, a leader walks out in front, and it all closes up
// again before the lines meet. Only the drawing moves. Nothing here is read by the rules, and from your own bow every man
// of theirs stands exactly where he can be hit.
import { breeze } from './skin.js';

const { sin, cos, min, max, floor, ceil, exp } = Math;
const own = (id, k) => { const v = sin(id * 78.233 + k * 37.719) * 43758.5453; return v - floor(v); };
const rise = (a, b, x) => { const u = max(0, min(1, (x - a) / (b - a))); return u * u * (3 - 2 * u); };

const fit = a => !a.mounted && !a.def.shoot && !a.def.burner && a.type !== 'banner' && a.type !== 'torch' && a.type !== 'pavisier';       // who may lead

// As the eye rises or falls the order opens or closes under it. That is the drawing's doing and no man's walk, so his feet go with him.
function carry(m, dx, dz) { m.x += dx; m.z += dz; for (const f of m.feet) { f.x += dx; f.z += dz; f.fx += dx; f.fz += dz; f.tx += dx; f.tz += dz; } }

export function makeRanks() {
  const groups = new Map(), lines = new Map();
  let high = 1, hand = 1, soft = 0, now = 0, shift = false;       // hand: 0 while the player looks along his own arrow
  return {
    // Once a frame, before the men are drawn: where the middle of each of their companies is.
    muster(b, big, shooting, t, dt) {
      const was = high + hand; high = big; now = breeze.value = t; soft = 1 - exp(-dt * 1.4); hand += ((shooting ? 0 : 1) - hand) * (1 - exp(-dt * 6)); shift = Math.abs(high + hand - was) > 4e-4;
      for (const g of b.groups) {
        let n = 0, x = 0, z = 0, lead = null, front = -1e9;
        for (const a of g.agents) if (a.state === 'advance') { n++; x += a.x; z += a.z; front = max(front, a.z); if (fit(a) && (!lead || own(a.id, 9) > own(lead.id, 9))) lead = a; }
        if (!n) continue;
        let m = groups.get(g.id); if (!m) groups.set(g.id, m = { x: x / n, z: z / n, front, lead: 0, n: 0 });
        // When men fall the middle jumps. The rest walk to their new places, they do not leap there.
        const k = m.n ? 1 - exp(-dt * 3) : 1; m.vx = (g.lastX === undefined ? 0 : x / n - g.lastX); m.vz = (g.lastX === undefined ? 0 : z / n - g.lastZ); g.lastX = x / n; g.lastZ = z / n;
        if (m.n === n) { m.x += m.vx; m.z += m.vz; } m.x += (x / n - m.x) * k; m.z += (z / n - m.z) * k; m.n = n; m.front += (front - m.front) * k;
        if (n > 5 && lead) m.lead = lead.id;
      }
    },
    // One of theirs. `at` is where the rules have him, and is moved to where he is drawn.
    loose(a, at) {
      const g = groups.get(a.group.id), going = a.state === 'advance' && !a.group.rear, want = !going ? 0 : rise(-15, -40, a.z);
      a.open = a.open === undefined ? want : a.open + (want - a.open) * soft;
      const k = a.open * hand; if (!g || k < .004) { if (shift && a.man && a.ox) carry(a.man, -a.ox, -a.oz); a.ox = a.oz = 0; return at; }
      const lone = a.group.agents.length < 3, wide = (a.mounted ? .15 : .34) + 1.05 * (high - 1), deep = (a.mounted ? .10 : .42) + .85 * (high - 1);
      let x = lone ? 0 : max(-9, min(9, (at.x - g.x) * wide)), z = lone ? 0 : max(-8, min(8, (at.z - g.z) * deep));
      if (!lone) { x += (own(a.id, 1) - .5) * .62 * high + .16 * sin(now * .31 + a.id * 1.7); z += (own(a.id, 2) - .5) * 1.05 * high + .22 * sin(now * .23 + a.id * 2.9); }
      if (a.id === g.lead) { x = (g.x - at.x) * .8 + 1.1; z = g.front - at.z + (g.front - g.z) * deep + 2.1 * high; }
      x *= k; z *= k; if (shift && a.man && a.ox !== undefined) carry(a.man, x - a.ox, z - a.oz);
      a.ox = x; a.oz = z; at.x += a.ox; at.z += a.oz;
      return at;
    },
    // One of your companies, its places already worked out in `slots`.
    dress(c, slots, dt) {
      let m = lines.get(c.id); if (!m) lines.set(c.id, m = { ease: 1, lead: 0, off: [] });
      const busy = c.engaged > 0 ? 1 : 0; m.ease += ((busy ? .25 : 1) - m.ease) * (1 - exp(-dt * 2)); m.lead += ((busy || hand < .5 ? 0 : 1) - m.lead) * (1 - exp(-dt * 1.6));
      const per = ceil(c.start / c.def.ranks), ca = cos(c.face), sa = sin(c.face), more = .55 * (high - 1), mid = floor(per / 2);
      for (let i = 0; i < slots.length; i++) {
        const s = slots[i], id = c.id * 100 + i, rank = floor(i / per), file = i % per, u = per > 1 ? file / (per - 1) * 2 - 1 : 0;
        const dx = s.x - c.x, dz = s.z - c.z;
        let lx = dx * ca - dz * sa, lz = dx * sa + dz * ca;
        lx += lx * more + (own(id, 1) - .5) * .50 * m.ease * high; lz += rank * 1.4 * more + ((own(id, 2) - .5) * .62 + .75 * u * u) * m.ease * high;
        if (!rank && file === mid) lz -= 1.9 * m.lead * high;                   // the one who gives the word
        const x = lx * ca + lz * sa - dx, z = lz * ca - lx * sa - dz, o = m.off[i] ??= { x, z, by: null };
        o.by = shift ? [x - o.x, z - o.z] : null; o.x = x; o.z = z; s.x += x; s.z += z;
      }
      return slots;
    },
    leads: a => (a.leads = groups.get(a.group.id)?.lead === a.id),
    captain: (c, i) => i === floor(ceil(c.start / c.def.ranks) / 2),
    // No two of a height. Most are near the middle.
    height(id, man, c, i) { const by = man && lines.get(c.id)?.off[i]?.by; if (by) carry(man, by[0], by[1]); return 1 + ((own(id, 5) + own(id, 6)) / 2 - .5) * .22; },
    // How far he stands turned from the rest when there is nothing to face.
    turned: (id, idle) => (own(id, 7) - .5) * (idle ? .62 : .12),
  };
}
