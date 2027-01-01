// An Agora round is settled synchronously before its next set of choices is
// shown. Native saves intentionally skip most pending decisions; Concord has
// already exchanged letters by then. Keep the settled choice queue, RNG and
// read marks in the same native per-session save slot, never replay the fight.
// This codec is only used by Concord; native planning/Undo saves are unchanged.
const VERSION = 1;
const plain = v => !!v && typeof v === 'object' && !Array.isArray(v);
const strings = a => a.length > 0 && a.every(x => typeof x === 'string' && x.length > 0);
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const named = new Set(['blessing', 'counsel', 'relic', 'bargain', 'labour', 'statesman', 'strange', 'landing']);
const offer = x => plain(x) && typeof x.cid === 'string' && typeof x.item === 'string';
function validQueue(game) {
  if (!Array.isArray(game?.pending) || !game.pending.length || game.fight || game.over) return false;
  let carousel = false, senate = false;
  for (const q of game.pending) {
    if (!plain(q) || typeof q.title !== 'string' || !Array.isArray(q.options)) return false;
    if (named.has(q.kind)) { if (!strings(q.options)) return false; }
    else if (q.kind === 'tile') { if (!q.options.length || !q.options.every(o => plain(o) && typeof o.t === 'string' && Number.isInteger(o.n))) return false; }
    else if (q.kind === 'carousel') {
      if (carousel || !q.options.length || !q.options.every(offer) || !same(q.options, game.carouselOffer) || !Array.isArray(game.carouselAfter)) return false;
      carousel = true;
    } else if (q.kind === 'senate') {
      if (senate || !plain(game.senate) || !q.options.length || !q.options.every(o => plain(o) && typeof o.id === 'string') || !same(q.options, game.senate.laws) || !same(q.bribe, game.senate.bribe) || !Array.isArray(game.senate.prefs)) return false;
      senate = true;
    } else if (q.kind === 'mat') {
      if (!['leave','offers','mats'].includes(q.step) || !Array.isArray(q.mats) || !q.mats.every(o => plain(o) && typeof o.cid === 'string' && Number.isFinite(o.ask))) return false;
    } else return false;
  }
  return true;
}
export function makeChoiceSave(A, { enabled, storage, key, warn = () => {} }) {
  let warned = false;
  const due = G => enabled(G) && !!G.pending?.length && !A.openingCounsel(G);
  const fail = e => { if (!warned) { warned = true; warn(e); } };
  function keep(G, answered = false) {
    if (!enabled(G) || G.fight || G.over || (!due(G) && !answered)) return false;
    try {
      let data;
      if (due(G)) {
        if (!validQueue(G)) throw Error('Unsupported settled choice queue');
        const cursor = G.R.state(); if (!Number.isInteger(cursor)) throw Error('Invalid random cursor');
        data = JSON.stringify({v: 1, cursor, game: G, concordChoice: VERSION});
      } else data = A.snapshot(G); // answering the final card uses the ordinary format
      if (!data) return false;
      if (storage.getItem(key) !== data) storage.setItem(key, data);
      warned = false;
      return true;
    } catch (e) { fail(e); return false; }
  }
  function restore(data) {
    // Concord follows native restore via its JSON.parse hook. Inspect an
    // envelope without handing that hook a temporary, not-yet-validated game.
    const inspected = JSON.parse('[' + data + ']');
    if (inspected.length !== 1) throw Error('Invalid save envelope');
    const o = inspected[0];
    if (!o || !Object.hasOwn(o, 'concordChoice')) return A.restore(data);
    if (o.concordChoice !== VERSION || !enabled(o.game) || o.v !== 1 || !validQueue(o.game)) throw Error('Invalid settled choice save');
    const pending = o.game.pending;
    // Native restore validates the planning save, restores RNG, and rejoins
    // senate preference/after-carousel player object references. The queue is
    // deliberately restored only after that validation; no action is replayed.
    const game = A.restore(JSON.stringify({...o, game: {...o.game, pending: []}}));
    game.pending = pending;
    for (const q of pending) {
      // These aliases are independent copies after JSON. Keep their original
      // identity as in startRound, rather than inventing another pot of cards.
      if (q.kind === 'carousel') game.carouselOffer = q.options;
      if (q.kind === 'senate') { game.senate.laws = q.options; game.senate.bribe = q.bribe; }
    }
    return game;
  }
  return { due, keep, restore };
}
