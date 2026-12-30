// Preserve the native placement rules and the existing formation. This layer
// only automates the player's ordinary "Fill" action at appropriate moments.
// Held reserves live in the game save, so Undo and restore respect the player's
// explicit decision to bench or swap out a champion.
export function makeAutoFill(A, { enabled = G => !G.setup?.lesson && !G.setup?.trial, state = () => {}, bought = () => {} } = {}) {
  const active = G => enabled(G);
  const own = G => A.you(G);
  const hold = (G, uid) => {
    if (!G.concordAutoHeld) G.concordAutoHeld = [];
    if (!G.concordAutoHeld.includes(uid)) G.concordAutoHeld.push(uid);
  };
  const forget = (G, uid) => {
    if (G.concordAutoHeld) G.concordAutoHeld = G.concordAutoHeld.filter(id => id !== uid);
  };
  const stamp = p => new Set([...p.board, ...p.bench].map(u => u.uid + ':' + u.star));
  const fill = G => {
    if (!active(G) || G.over || G.fight) return [];
    const p = own(G), before = new Set(p.board.map(u => u.uid));
    if (!p.bench.length || A.places(p) >= p.lvl) return [];
    const held = new Set(G.concordAutoHeld || []);
    const order = p.bench.slice();
    if (!order.some(u => !held.has(u.uid))) return [];
    if (!order.some(u => held.has(u.uid))) A.autoPlace(G, p);
    else {
      // Native autoPlace only scans the bench and places into empty legal
      // squares. Give it eligible reserves, then restore the exact relative
      // bench order of everyone remaining. Keep the original array identity.
      p.bench.splice(0, p.bench.length, ...order.filter(u => !held.has(u.uid)));
      try { A.autoPlace(G, p); }
      finally {
        const remaining = new Set(p.bench);
        p.bench.splice(0, p.bench.length, ...order.filter(u => held.has(u.uid) || remaining.has(u)));
      }
    }
    return p.board.filter(u => !before.has(u.uid));
  };
  return {
    newGame(setup) {
      const G = A.newGame(setup);
      state(active(G));
      fill(G);
      return G;
    },
    restore(data) {
      const G = A.restore(data);
      state(active(G)); // Never alter a restored formation.
      return G;
    },
    buy(G, slot, p = own(G)) {
      const cid = p.shop[slot], ok = A.buy(G, slot, p);
      if (p !== own(G) || !active(G)) return ok;
      const joined = ok && fill(G).some(u => u.cid === cid);
      bought(!!joined);
      return ok; // Placement is part of the same synchronous Undo action.
    },
    buyXP(G, p = own(G)) {
      const old = p.lvl, ok = A.buyXP(G, p);
      if (ok && p === own(G) && p.lvl > old) fill(G);
      return ok;
    },
    answer(G, choice) {
      const p = own(G), before = stamp(p), lvl = p.lvl;
      const ok = A.answer(G, choice);
      // Choices that only spend resources, select counsel, or sell a unit
      // must not refill a deliberately opened vacancy.
      const after = [...p.board, ...p.bench];
      const added = after.some(u => !before.has(u.uid + ':' + u.star));
      if (ok && (added || p.lvl > lvl)) fill(G);
      return ok;
    },
    place(G, uid, c, r) {
      const p = own(G), onBoard = new Set(p.board.map(u => u.uid));
      const ok = A.place(G, uid, c, r);
      if (ok && active(G)) {
        forget(G, uid);
        for (const u of p.bench) if (onBoard.has(u.uid)) hold(G, u.uid);
      }
      return ok;
    },
    toBench(G, uid) {
      const ok = A.toBench(G, uid);
      if (ok && active(G)) hold(G, uid);
      return ok;
    },
    sell(G, uid, p = own(G)) {
      const ok = A.sell(G, uid, p);
      if (ok && p === own(G) && active(G)) forget(G, uid);
      return ok;
    },
    startFight(G) {
      const round = G.round, result = A.startFight(G);
      // A carousel/rest round can advance without a battle.
      if (!result && G.round !== round) fill(G);
      return result;
    },
    finishFight(G) {
      const round = G.round, result = A.finishFight(G);
      if (G.round !== round) fill(G);
      return result;
    },
  };
}
