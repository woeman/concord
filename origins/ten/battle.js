// Agora's own fight with the ten origins' bonuses and the five pairs added. It stands in for Agora's js/sim.js the way origins/sim.js
// does, so nothing of Agora's changes. Everything here is read from what the fight itself reports, step by step.
import * as own from '../../../Agora/bestiary/js/sim.js?own';
import {TRAITS} from '../../../Agora/bestiary/js/data.js';
import {ORIGINS as O, PAIRS, NEED} from './origins.js';
import {CLASSES} from './classes.js';
import {classes} from './classfight.js';
import {on, kin} from './lands.js';
export * from '../../../Agora/bestiary/js/sim.js?own';

const other = {A: 'B', B: 'A'};
// how many different creatures of each origin, and so which pairs are lit
export const pairsLit = counts => PAIRS.filter(p => p.of.every(k => (counts[k] || 0) >= NEED));

// Agora gives its six kinds something of its own. Ours say more, so while it sets a fight up they are out of its reach.
function setUp(a) {
  const kept = Object.keys(CLASSES).filter(k => TRAITS[k]).map(k => [TRAITS[k], TRAITS[k].th]);
  for (const [t] of kept) t.th = NEVER;
  try { return own.createBattle(...a); } finally { for (const [t, th] of kept) t.th = th; }
}
const NEVER = [99];

// Agora's gods, its Tablet and Hammurabi do more for 'mesopotamia', which is now Sumer and Babylon (or `kin` in lands.js). Agora adds those gifts between making
// a fight and its first step, so for just that long those peoples answer to the old name.
function elders(B) {
  const own = B.units.filter(u => kin.has(u.d.realm)).map(u => [u, u.d]); if (!own.length) return;
  for (const [u, d] of own) u.d = {...d, realm: 'mesopotamia'};
  const step = B.step; let begun = false; B.step = dt => { if (!begun) { begun = true; for (const [u, d] of own) u.d = d; } return step(dt); };
}
export function createBattle(...a) { const B = fight(...a); if (on) elders(B); return B; }
function fight(...a) {
  const B = setUp(a), only = a[3]?.only, boss = !!a[3]?.boss, S = {A: {}, B: {}}, by = new Map(B.units.map(u => [u.uid, u]));
  const credit = (u, n) => { if (n > 0) { u.dealt = (u.dealt || 0) + n; u.otherDamage = (u.otherDamage || 0) + n; } };
  const mend = (u, n) => { const h = Math.min(u.maxhp - u.hp, Math.round(n * (B.side[u.side].healMul || 1))); if (h > 0) { u.hp += h; u.healed = (u.healed || 0) + h; B.events.push({t: 'heal', u: u.uid, n: h}); } };
  // a blow of ours, put down to whoever it comes from
  const blow = (u, v, n) => { const d = B.strike(v, n); if (!v.alive && v.slainBy == null) { v.slainBy = u.uid; u.finishes = (u.finishes || 0) + 1; } credit(u, d); };
  let busy = false; const C = classes(B, {tierOf: own.tierOf, by, mend, hit: blow, only});
  for (const side of ['A', 'B']) {
    if (boss && side === 'B') continue; // a boss and its brood light nothing
    const all = B.units.filter(u => u.side === side), n = own.traitCounts(all), s = S[side], rise = s.rise = [];
    C.open(side, all, n, rise);
    for (const k in O) {
      const t = n[k] ? own.tierOf(k, n[k]) : 0; if (!t) continue;
      s[k] = {t, v: O[k].v[t], of: all.filter(u => u.d.realm === k)}; busy = true;
    }
    if (s.israel) for (const u of s.israel.of) { const n = Math.round(u.maxhp * s.israel.v); u.shield += n; u.shielded = (u.shielded || 0) + n; }
    if (s.persians) rise.push({of: s.persians.of, n: s.persians.v, share: O.persians.back[s.persians.t]});
    s.pairs = pairsLit(n).filter(p => only?.key !== p.id || only.side === side); // only: for measuring one pair (trial/bonus.mjs)
    if (rise.length) for (const u of all) { u.ownRise = u.revive; ready(u, rise); }
    for (const p of s.pairs) {
      busy = true; const both = all.filter(u => p.of.includes(u.d.realm));
      if (p.id === 'epic') for (const u of both) u.dmgMul *= 1 + p.v;
      if (p.id === 'incense') for (const u of both) u.mana = Math.max(u.mana, Math.round(u.maxMana * p.v));
      if (p.id === 'return') for (const u of both) u.asMul *= 1 + p.v;
      if (p.id === 'stone') for (const u of both) u.arm += p.v;
    }
  }
  if (!busy && !C.lit()) return B;
  const step = B.step;
  let drink = 3;
  // everything the fight reports, ours included, in order
  const news = [], push = B.events.push; B.events.push = function (...e) { news.push(...e); return push.apply(this, e); };
  B.step = dt => {
    C.before();
    const out = step(dt);
    for (const u of B.units) if (!by.has(u.uid)) by.set(u.uid, u); // a creature's double joins half way
    // who did it: Agora names the attacker or caster first, then what came of it
    let who = null, hit = null;
    for (let i = 0; i < news.length; i++) { const e = news[i];
      if (e.t === 'atk') { who = by.get(e.a); hit = by.get(e.b); }
      else if (e.t === 'cast' || e.t === 'stomp') {
        who = by.get(e.u); hit = null;
        const s = who && S[who.side].sumer; if (s && e.t === 'cast' && who.d.realm === 'sumer') for (const u of B.units) if (u.side === who.side) u.abMul *= 1 + s.v;
      } else if (e.t === 'dmg' && who && (e.how === 'atk' || e.how === 'ab')) {
        const v = by.get(e.u), eye = v && S[v.side].babylon;
        if (eye && v.d.realm === 'babylon' && v.side !== who.side && who.alive) blow(v, who, e.n * eye.v);
        const h = S[who.side].hittites;
        if (h && who.d.realm === 'hittites' && e.how === 'atk' && v === hit && !who.charged) {
          who.charged = true;
          if (v.alive) { blow(who, v, v.maxhp * h.v * (v.big ? .2 : 1)); if (v.alive && !v.big) { v.stun = Math.max(v.stun, .6); B.events.push({t: 'stun', u: v.uid, s: .6}); } }
        }
      } else if (e.t === 'die') {
        const p = S[other[by.get(e.u)?.side]]?.palmyra; if (p) for (const u of p.of) if (u.alive) { u.atkMul *= 1 + p.v; u.abMul *= 1 + p.v; mend(u, u.maxhp * p.v / 2); }
      } else if (e.t === 'rise') {
        const u = by.get(e.u), pools = u && S[u.side].rise;
        if (pools?.length) { const p = best(u, pools); if (p && --p.n <= 0) for (const x of p.of) if (!x.revived) ready(x, pools); }
      }
      C.heard(e, who);
    }
    news.length = 0; C.after();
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
// Several things can raise the fallen: a creature is raised by the best that still can.
const best = (u, pools) => pools.filter(p => p.n > 0 && p.of.includes(u)).sort((a, b) => b.share - a.share)[0];
function ready(u, pools) { u.revive = Math.max(u.ownRise || 0, best(u, pools)?.share || 0); }
export function runBattle(a, b, seed) { const B = createBattle(a, b, seed); while (!B.over) B.step(.05); return B; }

// Planning preview: Concord's battle opens with its current classes, not Agora's old class bonuses.
// Keep own.previewFormation's private negative IDs and local RNG. Do not create/step a real battle.
export function previewFormation(specs, field = true) {
  if (!field) return own.previewFormation(specs, false);
  const kept = Object.keys(CLASSES).filter(k => TRAITS[k]).map(k => [TRAITS[k], TRAITS[k].th]);
  let B;
  for (const [t] of kept) t.th = NEVER;
  try { B = own.previewFormation(specs, true); } finally { for (const [t, th] of kept) t.th = th; }
  const all = B.units, n = own.traitCounts(all), rise = [], by = new Map(all.map(u => [u.uid, u]));
  const notAnOpeningEffect = () => { throw Error('Planning preview must not run a combat effect'); };
  const C = classes(B, {tierOf: own.tierOf, by, mend: notAnOpeningEffect, hit: notAnOpeningEffect});
  C.open('A', all, n, rise);
  // Deterministic own-side opening origins/pairs, in the same order as fight().
  // Any enemy-specific, event-driven or in-fight effects remain outside this forecast.
  const israel = n.israel ? own.tierOf('israel', n.israel) : 0;
  if (israel) for (const u of all.filter(u => u.d.realm === 'israel')) {
    const shield = Math.round(u.maxhp * O.israel.v[israel]); u.shield += shield; u.shielded = (u.shielded || 0) + shield;
  }
  const persians = n.persians ? own.tierOf('persians', n.persians) : 0;
  if (persians) rise.push({of: all.filter(u => u.d.realm === 'persians'), n: O.persians.v[persians], share: O.persians.back[persians]});
  if (rise.length) for (const u of all) { u.ownRise = u.revive; ready(u, rise); }
  for (const p of pairsLit(n)) {
    const both = all.filter(u => p.of.includes(u.d.realm));
    if (p.id === 'epic') for (const u of both) u.dmgMul *= 1 + p.v;
    if (p.id === 'incense') for (const u of both) u.mana = Math.max(u.mana, Math.round(u.maxMana * p.v));
    if (p.id === 'return') for (const u of both) u.asMul *= 1 + p.v;
    if (p.id === 'stone') for (const u of both) u.arm += p.v;
  }
  return B;
}
