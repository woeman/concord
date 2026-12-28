// What the eleven classes do in a fight. battle.js calls these: open as it begins, before and after each step, and heard for each thing Agora
// reports. Everything is a few sums over at most eighteen creatures, so it costs a fight next to nothing (trial/speed.mjs).
import {CLASSES, CALLING} from './classes.js';
const near = (a, b) => Math.max(Math.abs(a.c - b.c), Math.abs(a.r - b.r));
const less = (u, share) => (100 + Math.max(0, u.arm)) * (1 / (1 - share) - 1); // the armour that makes a creature take this much less harm

const GATES = .3; // how much harder a side hits once its five Guardians have held the first four seconds. More armour alone only made fights run out of time
export function classes(B, {tierOf, by, mend, hit, only}) {
  const S = {A: {}, B: {}}, off = {A: 'B', B: 'A'}, live = side => B.units.filter(u => u.alive && u.side === side);
  let any = false, crit = false;
  const has = (u, k, t) => u && S[u.side][k]?.t >= t && belongs(u, k);
  const belongs = (u, k) => u.d.kinds[0] === k || CALLING[u.d.role] === k;
  function open(side, all, n, rise) {
    const s = S[side], foes = B.units.filter(u => u.side !== side);
    for (const k in CLASSES) {
      const t = n[k] ? tierOf(k, n[k]) : 0; if (!t || only?.key === k && only.side !== side) continue; any = true;
      const {v, side: w} = CLASSES[k], x = v[t], y = w[t], of = all.filter(u => belongs(u, k)), rest = all.filter(u => !belongs(u, k));
      s[k] = {t, of, x, y};
      switch (k) {
        case 'beast': for (const u of of) u.steal = x; for (const u of all) u.asMul *= 1 + y; break;
        case 'serpent': for (const u of of) u.venom = x; for (const u of rest) u.venom = Math.max(u.venom, y); break;
        case 'winged': for (const u of of) u.dodge += x; for (const u of all) u.dodge = Math.min(.7, u.dodge + y); break;
        case 'guardian': for (const u of of) u.arm += x; for (const u of all) u.arm += y; if (t > 3) for (const u of all) { u.shut = less(u, .3); u.arm += u.shut; } break;
        case 'trickster': for (const u of of) u.mana = Math.max(u.mana, Math.round(u.maxMana * x)); for (const u of rest) u.mana = Math.max(u.mana, Math.round(u.maxMana * y)); break;
        case 'deathless': rise.push({of, n: Infinity, share: x}); if (y) rise.push({of: rest, n: 1, share: y}); break;
        case 'bulwark': for (const u of all) { u.maxhp = Math.round(u.maxhp * (1 + y + (belongs(u, k) ? x : 0))); u.hp = u.maxhp; } break;
        case 'brawler': for (const u of of) u.dmgMul *= 1 + x; for (const u of all) u.dmgMul *= 1 + y; break;
        case 'hunter': for (const u of of) { u.crit += x; if (t > 2) { u.sure = true; if (u.range <= 1) u.ambush = true; } } for (const u of all) u.crit += y; break;
        case 'hexer': for (const u of of) u.trap = (u.d.ab.stun || 0) + x; for (const u of foes) u.manaMul *= 1 - y; s.empty = t > 3 ? 2 : 0; break;
        case 'sorcerer': for (const u of of) u.abMul *= 1 + x; for (const u of all) u.abMul *= 1 + y; B.side[side].healMul = (B.side[side].healMul || 1) * (1 + x / 2 + y); break;
      }
    }
  }
  function before() {
    for (const side of ['A', 'B']) {
      const s = S[side], b = s.hexer;
      if (b && b.t > 2) for (const v of B.units) if (v.side !== side) {
        const held = v.alive && v.stun > 0; if (held && !v.bared) { v.bared = 25; v.arm -= 25; } else if (!held && v.bared) { v.arm += v.bared; v.bared = 0; }
        if (s.empty && v.alive && !v.big && v.mana >= v.maxMana) { v.mana = 0; s.empty--; B.events.push({t: 'miss', u: v.uid}); }
      }
      if (s.serpent?.t > 2) for (const v of B.units) if (v.side !== side) { const ill = v.alive && v.poison.length > 0; if (ill !== !!v.ill) { v.asMul *= ill ? .9 : 1 / .9; v.ill = ill; } }
      if (s.brawler?.t > 3) for (const u of s.brawler.of) if (u.alive) { const f = 1 + .4 * (1 - u.hp / u.maxhp); u.dmgMul *= f / (u.fury || 1); u.fury = f; }
    }
  }
  // e: what happened. who: the creature behind it, if there is one
  function heard(e, who) {
    const u = by.get(e.u);
    switch (e.t) {
      case 'crit': crit = has(who, 'hunter', 4); break;
      case 'dmg':
        if (!who || e.how !== 'atk' && e.how !== 'ab') break;
        if (crit) { crit = false; const v = live(off[who.side]).filter(x => x !== u && near(x, u) <= 2).sort((a, b) => near(a, u) - near(b, u))[0]; if (v) hit(who, v, e.n / 2); }
        if (has(who, 'beast', 4) && u.alive && !u.big && u.side !== who.side && u.hp < u.maxhp * .12) hit(who, u, (u.hp + u.shield) * (1 + Math.max(0, u.arm) / 100) + 1);
        break;
      case 'dodge':
        if (has(u, 'winged', 3)) u.sure = true;
        if (has(u, 'winged', 4) && who?.alive && who.side !== u.side) hit(u, who, u.atk * u.atkMul * .6);
        break;
      case 'cast': {
        if (has(u, 'trickster', 3) && !u.twice) { u.twice = true; u.mana = Math.max(u.mana, S[u.side].trickster.t > 3 ? u.maxMana : u.maxMana / 2); }
        const s = S[u.side].sorcerer; if (!has(u, 'sorcerer', 3)) break;
        u.mana = Math.max(u.mana, u.maxMana / 5);
        if (s.t > 3 && (s.seen = (s.seen || 0) + 1) % 3 === 0) for (const x of live(u.side)) x.mana = Math.min(x.maxMana, x.mana + x.maxMana * .15);
        break;
      }
      case 'die': {
        const k = by.get(u.slainBy);
        if (has(k, 'beast', 3)) { const s = S[k.side].beast; if ((s.howls = (s.howls || 0) + 1) <= 5) for (const x of s.of) x.asMul *= 1.1; }
        if (has(k, 'brawler', 3) && k.alive) mend(k, k.maxhp * .15);
        if (S[off[u.side]].serpent?.t > 3 && u.poison.length) { const p = u.poison[u.poison.length - 1]; for (const x of live(u.side)) if (near(x, u) <= 1) x.poison.push({...p, t: 3}); }
        break;
      }
      case 'rise':
        if (!has(u, 'deathless', 3)) break;
        for (const v of live(off[u.side])) if (near(v, u) <= 1) hit(u, v, u.maxhp * .08);
        if (S[u.side].deathless.t > 3 && !u.again) { u.again = true; u.revived = false; u.revive /= 2; u.last = true; }
        break;
    }
  }
  function after() {
    for (const side of ['A', 'B']) {
      const s = S[side], g = s.guardian, k = s.bulwark;
      if (g?.t > 3 && B.t >= 4 && !g.opened) { g.opened = true; for (const u of B.units) if (u.shut) { if (u.side === side) { u.arm -= u.shut; u.shut = 0; u.dmgMul *= 1 + GATES; } } }
      if (g?.t > 2) for (const u of B.units) if (u.alive && u.side === side && !u.kept && u.hp < u.maxhp * .4) {
        const by = g.of.find(x => x.alive && x !== u && !x.gave); if (!by) break;
        by.gave = u.kept = true; const n = Math.round(by.maxhp * .2); u.shield += n; by.shielded = (by.shielded || 0) + n; B.events.push({t: 'shield', u: u.uid});
      }
      if (k?.t > 2) for (const u of k.of) if (u.alive && !u.braced && u.hp < u.maxhp / 2) {
        u.braced = true; u.arm += less(u, .2); if (k.t < 4) continue;
        const n = Math.round(u.maxhp * .12); u.shield += n; u.shielded = (u.shielded || 0) + n; B.events.push({t: 'shield', u: u.uid});
        for (const v of live(off[side])) if (near(v, u) <= 2) { v.taunt = u; v.tauntT = 2; }
      }
    }
  }
  return {open, before, heard, after, lit: () => any};
}
