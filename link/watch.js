// The table plays itself: open Concord with ?watch=1. Vassalia follows its own Hint, Agora its own test player, slowly enough
// to follow. Touch a game and it is yours from then on.
(() => {
  const C = window.CONCORD; if (!C?.session_?.()?.watch) return;
  let hands = false; for (const t of ['pointerdown', 'keydown']) addEventListener(t, e => { if (e.isTrusted && !hands) { hands = true; C.slip?.('Your move', 'The game is yours now', 'seal'); } }, true);
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const land = async () => {
    if (typeof S === 'undefined' || !S?.easy || S.over || !myTurn()) return 700;
    const ask = document.querySelectorAll('#concordAsk button'); if (ask.length) { await wait(4200); const b = ask[Math.floor(Math.random() * 3)]; b.focus(); await wait(1100); if (!hands) b.click(); return 1200; }
    if (modalOpen()) { document.querySelector('.modal:not([hidden]) [data-act=close], .modal:not([hidden]) button')?.click(); return 900; }
    const me = S.hi, h = HINT.pick(me), p = h.p, v = p >= 0 && S.pv[p], kind = !v || h.end ? '' : v.o === -1 ? 'claim' : v.o !== me ? 'attack' : /market/.test(h.t) ? 'market' : 'army';
    // keep step with the court: about three of its rounds to a turn here
    if (C.others().includes('agora') && !C.standing('agora')?.over && C.letters('agora').filter(e => e.type === 'round').length < (S.round - 1) * 2.5) return 900;
    const cost = { claim: claimCost, market: marketCost, army: recruitCost }[kind]?.(me);
    if (!kind || cost && !has(me, cost) && !tryAfford(me, cost)) { endTurnNow(); return 1500; }
    if (kind === 'claim') doClaim(me, p); else if (kind === 'market') doMarket(me, p); else if (kind === 'army') doRecruit(me, p); else doAttack(me, P[p].adj.filter(q => S.pv[q].o === me).sort((x, y) => ready(y) - ready(x))[0], p);
    renderAll(); return 1500;
  };
  let R; const court = async () => {
    const G = C.match?.(); if (!G || G.over) return 1000; R ||= await import(new URL('js/agora/rules.js', document.baseURI));
    const press = s => { const e = document.querySelector(s); if (e?.getClientRects().length && !e.disabled) { e.click(); return true; } return false; };
    if (press('.at-ok') || press('#tale.on .begin')) return 1200; if (G.fight || document.querySelector('#arena3d.on')) return 900;
    R.autoTurn(G); R.field(G); press('[data-done]') || press('#modal.show .btn'); dispatchEvent(new Event('resize')); await wait(1600); if (!hands) press('[data-a="fight"]'); return 1500;
  };
  const go = { vassalia: land, agora: court }[C.game]; if (!go) return;
  (async () => { await wait(2500); while (!hands) { let ms = 1500; try { ms = await go(); } catch (e) { console.warn('Concord, watching:', e.message); } await wait(ms); } })();
})();
