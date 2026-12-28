// Agora's own fight with the ten origins' bonuses and the five pairs added. It stands in for Agora's js/sim.js the way origins/sim.js
// does, so nothing of Agora's changes. Everything here is read from what the fight itself reports, step by step.
import * as own from '../../../Agora/bestiary/js/sim.js?own';
import {ORIGINS as O, PAIRS, NEED} from './origins.js';
export * from '../../../Agora/bestiary/js/sim.js?own';

const other = {A: 'B', B: 'A'};
// how many different creatures of each origin, and so which pairs are lit
export const pairsLit = counts => PAIRS.filter(p => p.of.every(k => (counts[k] || 0) >= NEED));

export function createBattle(...a) {
  const B = own.createBattle(...a), boss = !!a[3]?.boss, S = {A: {}, B: {}}, by = new Map(B.units.map(u => [u.uid, u]));
  let busy = false;
  for (const side of ['A', 'B']) {
    if (boss && side === 'B') continue; // a boss and its brood light nothing
    const all = B.units.filter(u => u.side === side), n = own.traitCounts(all), s = S[side];
    for (const k in O) {
      const t = n[k] ? own.tierOf(k, n[k]) : 0; if (!t) continue;
      s[k] = {t, v: O[k].v[t], of: all.filter(u => u.d.realm === k)}; busy = true;
    }
    if (s.israel) for (const u of s.israel.of) { const n = Math.round(u.maxhp * s.israel.v); u.shield += n; u.shielded = (u.shielded || 0) + n; }
    if (s.persians) for (const u of s.persians.of) { u.ownRise = u.revive; u.revive = Math.max(u.revive, O.persians.back[s.persians.t]); }
    s.pairs = pairsLit(n).filter(p => !a[3]?.only || a[3].only.pair !== p.id || a[3].only.side === side); // only: for measuring one pair (trial/bonus.mjs)
    for (const p of s.pairs) {
      busy = true; const both = all.filter(u => p.of.includes(u.d.realm));
      if (p.id === 'epic') for (const u of both) u.dmgMul *= 1 + p.v;
      if (p.id === 'incense') for (const u of both) u.mana = Math.max(u.mana, Math.round(u.maxMana * p.v));
      if (p.id === 'return') for (const u of both) u.asMul *= 1 + p.v;
      if (p.id === 'stone') for (const u of both) u.arm += p.v;
    }
  }
  if (!busy) return B;
  const step = B.step;
  const credit = (u, n) => { if (n > 0) { u.dealt = (u.dealt || 0) + n; u.otherDamage = (u.otherDamage || 0) + n; } };
  const mend = (u, n) => { const h = Math.min(u.maxhp - u.hp, Math.round(n * (B.side[u.side].healMul || 1))); if (h > 0) { u.hp += h; u.healed = (u.healed || 0) + h; B.events.push({t: 'heal', u: u.uid, n: h}); } };
  let drink = 3;
  B.step = dt => {
    const last = B.events[B.events.length - 1];
    const out = step(dt), news = B.events.slice(last ? B.events.lastIndexOf(last) + 1 : 0);
    for (const u of B.units) if (!by.has(u.uid)) by.set(u.uid, u); // a creature's double joins half way
    // who did it: Agora names the attacker or caster first, then what came of it
    let who = null, hit = null;
    for (const e of news) {
      if (e.t === 'atk') { who = by.get(e.a); hit = by.get(e.b); }
      else if (e.t === 'cast' || e.t === 'stomp') {
        who = by.get(e.u); hit = null;
        const s = who && S[who.side].sumer; if (s && e.t === 'cast' && who.d.realm === 'sumer') for (const u of B.units) if (u.side === who.side) u.abMul *= 1 + s.v;
      } else if (e.t === 'dmg' && who && (e.how === 'atk' || e.how === 'ab')) {
        const v = by.get(e.u), eye = v && S[v.side].babylon;
        if (eye && v.d.realm === 'babylon' && v.side !== who.side && who.alive) credit(v, B.strike(who, e.n * eye.v));
        const h = S[who.side].hittites;
        if (h && who.d.realm === 'hittites' && e.how === 'atk' && v === hit && !who.charged) {
          who.charged = true;
          if (v.alive) { credit(who, B.strike(v, v.maxhp * h.v * (v.big ? .2 : 1))); if (v.alive && !v.big) { v.stun = Math.max(v.stun, .6); B.events.push({t: 'stun', u: v.uid, s: .6}); } }
        }
      } else if (e.t === 'die') {
        const p = S[other[by.get(e.u)?.side]]?.palmyra; if (p) for (const u of p.of) if (u.alive) { u.atkMul *= 1 + p.v; u.abMul *= 1 + p.v; mend(u, u.maxhp * p.v / 2); }
      } else if (e.t === 'rise') {
        const u = by.get(e.u), p = u && S[u.side].persians;
        if (p && u.d.realm === 'persians' && --p.v <= 0) for (const x of p.of) if (!x.revived) x.revive = x.ownRise;
      }
    }
    drink -= dt; const cup = drink <= 0; if (cup) drink += 3;
    for (const side of ['A', 'B']) {
      const s = S[side];
      if (cup && s.nabataeans) for (const u of s.nabataeans.of) if (u.alive) mend(u, u.maxhp * s.nabataeans.v);
      if (s.moab) for (const u of s.moab.of) if (u.alive && u.hp < u.maxhp / 2) { if (!u.risen) { u.risen = true; u.atkMul *= 1 + s.moab.v; u.abMul *= 1 + s.moab.v; } u.stun = 0; }
      if (s.sheba) for (const u of s.sheba.of) if (u.alive && !(u.stun > 0)) u.mana = Math.min(u.maxMana, u.mana + s.sheba.v * dt * u.manaMul);
    }
    // the last blow may have been one of ours
    if (!B.over) { const up = k => B.units.some(u => u.alive && u.side === k), A = up('A'), Z = up('B'); if (!A || !Z) { B.over = true; B.winner = A ? 'A' : Z ? 'B' : 'draw'; B.events.push({t: 'end', w: B.winner}); } }
    return out;
  };
  return B;
}
export function runBattle(a, b, seed) { const B = createBattle(a, b, seed); while (!B.over) B.step(.05); return B; }
