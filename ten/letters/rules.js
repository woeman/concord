// Agora's rules with ships and letters added. In the trial, and only there, the page's import map hands this out wherever Agora
// asks for its own rules.js (play/door.js). Everything it does not mention is Agora's, untouched.
import * as A from '../../../Agora/bestiary/modes/js/agora/rules.js?own';
import { LETTERS, WORDS, PORTS, START, HEALTH, RIVALS_SPEAK } from './letters.js';
export * from '../../../Agora/bestiary/modes/js/agora/rules.js?own';

// Chance of our own, so Agora's shop, fights and rivals fall exactly as they would have
function dice(...n) { let a = n.reduce((s, x) => Math.imul(s ^ x, 2654435761) + 0x9e3779b9 | 0, 7); return () => { a = a + 0x6d2b79f5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const pick = (r, a) => a[Math.floor(r() * a.length)];

export const canSpell = (sea, w) => !!WORDS[w] && WORDS[w].spell.every(l => sea.letters.includes(l));
export const wordsKnown = sea => Object.keys(WORDS).filter(w => canSpell(sea, w));
export const canSay = (sea, w) => canSpell(sea, w) && sea.last !== w; // not twice running
const ready = S => wordsKnown(S).filter(w => canSay(S, w)).sort((a, b) => WORDS[b].spell.length - WORDS[a].spell.length)[0] || null; // what is said if you never choose
const missing = (letters, w) => [...new Set(WORDS[w].spell)].filter(l => !letters.includes(l));

// ---------- the harbour ----------
// What waits at each port: letters you don't have, no letter in two places. Kition, being near, has one that finishes a word if any does.
function stock(G) {
  const S = G.sea, r = dice(G.seed, G.round, S.trips), left = Object.keys(LETTERS).filter(l => !S.letters.includes(l));
  S.ports = {};
  for (const [id, p] of Object.entries(PORTS)) {
    const got = [];
    while (got.length < p.letters && left.length) {
      const ends = id === 'kition' ? left.filter(l => Object.keys(WORDS).some(w => { const m = missing(S.letters, w); return m.length === 1 && m[0] === l; })) : [];
      const l = pick(r, ends.length ? ends : left); got.push(l); left.splice(left.indexOf(l), 1);
    }
    S.ports[id] = got;
  }
}
export const silverOf = (S, id) => PORTS[id].silver + 2 * (PORTS[id].letters - (S.ports[id]?.length || 0)); // no letters left to learn: silver instead
export function send(G, id) { const S = G.sea; if (S.ship && S.ship.sent !== G.round || !PORTS[id]) return false; S.ship = { port: id, left: PORTS[id].steps, sent: G.round, letters: S.ports[id], silver: silverOf(S, id) }; keep(G); return true; }
export function recall(G) { const S = G.sea; if (S.ship?.sent !== G.round) return false; S.ship = null; keep(G); return true; } // only before she has left
export function speak(G, w) { const S = G.sea; if (!canSay(S, w)) return false; S.word = w; keep(G); return true; }
function learn(S, l, from) { if (S.letters.includes(l)) return; S.letters.push(l); S.news.push({ letter: l, from }); }

// ---------- who is next, and what they will say ----------
function ahead(G) {
  const S = G.sea, me = A.you(G), kind = A.roundAt(G).kind; S.next = null;
  if (kind === 'pve' || kind === 'carousel') return;
  const live = A.rivals(G), r = dice(G.seed, G.round, 11); let list = live.filter(p => !(me.recent || []).includes(p.id)); if (!list.length) list = live; if (!list.length) return;
  const opp = pick(r, list), st = A.stageOf(G), long = st < 3 ? [2] : st < 4 ? [2, 3] : [3, 3, 5], size = pick(r, long), known = Object.keys(WORDS).filter(w => WORDS[w].say.length === size); // the longer they last, the more they have picked up
  S.next = { opp: opp.id, word: r() < RIVALS_SPEAK[Math.min(st, 7)] ? pick(r, known) : null };
}

// ---------- a round goes by ----------
function pass(G, res, met) {
  const S = G.sea; if (G.over) return; // news waits until it has been seen (harbour.mjs)
  if (res) S.last = S.word;
  if (S.ship && (S.ship.left -= res?.won ? 2 : 1) <= 0) {
    const h = S.ship; S.ship = null; S.trips++; for (const l of h.letters) learn(S, l, h.port);
    if (h.silver) A.you(G).gold += h.silver; S.home = { port: h.port, silver: h.silver, round: G.round };
    stock(G);
  }
  // a word that beat you is a word you have heard
  if (res?.lost && met?.word) { const l = missing(S.letters, met.word)[0]; if (l) { learn(S, l, G.players[met.opp].name); if (!S.ship) stock(G); else S.ship.letters = S.ship.letters.filter(x => x !== l); } }
  if (res) S.word = ready(S);
  ahead(G); keep(G);
}

// ---------- what a word does ----------
export function voice(B, side, w) {
  const mine = B.units.filter(u => u.side === side), foes = B.units.filter(u => u.side !== side), n = WORDS[w].n; if (!mine.length) return;
  const grow = (u, m) => { u.maxhp = Math.round(u.maxhp * m); u.hp = Math.round(u.hp * m); }, by = d => mine.slice().sort((a, b) => d * (a.d.cost - b.d.cost) || d * (a.star - b.star))[0];
  const near = u => mine.some(v => v !== u && Math.max(Math.abs(u.c - v.c), Math.abs(u.r - v.r)) === 1);
  switch (w) {
    case 'sea': foes.forEach(u => { u.asMul *= 1 - n; }); break;
    case 'house': mine.forEach(u => { u.arm += n; }); break;
    case 'heart': mine.forEach(u => { u.regen += n; }); break;
    case 'son': { const u = by(1); grow(u, 1 + n); u.dmgMul *= 1 + n; break; }
    case 'king': { const u = by(-1); grow(u, 1 + n); u.dmgMul *= 1 + n; break; }
    case 'ox': { const f = side === 'A' ? Math.min(...mine.map(u => u.r)) : Math.max(...mine.map(u => u.r)); mine.filter(u => u.r === f).forEach(u => grow(u, 1 + n)); break; }
    case 'sun': mine.forEach(u => { u.manaMul *= 1 + n; }); break;
    case 'city': mine.filter(near).forEach(u => { u.dmgMul *= 1 + n; }); break;
    case 'melqart': voice(B, side, 'king'); voice(B, side, 'city'); break;
  }
}

// ---------- Agora's own steps, with ours beside them ----------
export function newGame(setup) {
  const G = A.newGame(setup); if (setup.lesson || setup.descent || setup.boss) return G;
  G.startHp = HEALTH; for (const p of G.players) p.hp = HEALTH;
  G.sea = { ship: null, letters: [...START.letters], word: START.word, ports: {}, trips: 0, last: null, news: [], home: null, next: null };
  stock(G); ahead(G); return G;
}
export function startFight(G) {
  const S = G.sea; if (!S) return A.startFight(G);
  const me = A.you(G), was = me.recent, round = G.round, met = S.next && A.rivals(G).some(p => p.id === S.next.opp) ? S.next : null, live = A.rivals(G);
  if (met) me.recent = live.filter(p => p.id !== met.opp).map(p => p.id); // so Agora draws the rival who was announced
  const F = A.startFight(G);
  if (met) me.recent = F ? [met.opp, ...was || []].slice(0, Math.min(2, live.length - 1)) : was;
  if (!F) { if (G.round !== round) pass(G); return F; }
  const mine = S.word, said = B => { if (mine) voice(B, 'A', mine); if (met?.word) voice(B, 'B', met.word); return B; };
  said(F.B); if (F.sendHome) { const plain = F.sendHome; F.sendHome = () => said(plain()); }
  F.words = { mine: S.word, theirs: met?.word || null }; return F;
}
export function finishFight(G) { const met = G.fight && G.sea?.next, res = A.finishFight(G); if (G.sea && res) pass(G, res, met); return res; }
// Agora's own way of filling a seat for its tests: a ship goes where the most letters are, and the longest word is said
export function autoTurn(G) { A.autoTurn(G); const S = G.sea; if (!S) return; if (!S.ship) send(G, Object.keys(PORTS)[G.round % 3]); speak(G, ready(S)); }

// ---------- undo, and coming back ----------
// Undo gives back creatures and gold. It does not call back a ship, and closing the window does not either.
let live = null; const slot = () => globalThis.CONCORD?.session && `concord.${globalThis.CONCORD.session}.letters`;
function keep(G) { live = { seed: G.seed, round: G.round, sea: G.sea }; try { if (slot()) localStorage.setItem(slot(), JSON.stringify(live)); } catch { /* closed: the match's own save still has it */ } }
export function restore(data) {
  const G = A.restore(data); if (!G.sea) return G;
  let k = live; if (!k) try { k = JSON.parse(localStorage.getItem(slot())); } catch { /* none */ }
  if (k && k.seed === G.seed && k.round === G.round) G.sea = JSON.parse(JSON.stringify(k.sea));
  return G;
}
