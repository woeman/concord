// The game you are in gets the machine. The others keep moving, but draw about twenty pictures a second instead of sixty, or
// four for a battle that is waiting on its pause card. A game counts as yours from the moment you click in it, or while the pointer
// moves over it, until you go to another. Clicking away to Concord's strip or another program changes nothing.
// Every one of the games watches its own frames and draws a poorer picture when they come late. It must not take this rest
// for a slow machine, so each game's own watcher is told to look away while it lasts. docs/SPEED.md has the measurements.
(() => {
  const C = window.CONCORD, raf = window.requestAnimationFrame.bind(window), cut = window.cancelAnimationFrame.bind(window);
  if (!C?.session || C.session_?.()?.calm === false) return;
  const REST = 50, BUSY = 33, STILL = 250; // milliseconds between pictures
  const alone = () => !C.others().length, first = () => C.session_()?.games?.[0] === C.game;
  let away = !first() && !document.hasFocus(), seen = -1e9;
  const calm = () => away && !alone() && performance.now() - seen > 2500;
  const mine = () => { seen = performance.now(); away = false; };
  Object.defineProperty(C, 'calm', { get: calm });
  addEventListener('focus', mine); addEventListener('pointerdown', mine, true);
  for (const t of ['pointermove', 'wheel']) addEventListener(t, () => { seen = performance.now(); }, { capture: true, passive: true });
  C.on(m => { if (m.what?.focus && m.from !== C.game && !document.hasFocus()) away = true; });
  // a game's watcher may look again once this much time has passed since the last rest, so no slow frame from before is counted
  const still = () => C.dressed && C.covered?.(); // ready, and behind the loading cover: it draws nothing, so the next game is built sooner
  let rested = 0; const resting = () => { const c = calm() || still(); if (c) rested = performance.now(); return c || performance.now() - rested < 400; };

  if (C.game === 'vassalia') { // its board can be asked for one picture at a time, which its watcher does not count
    let last = 0, asleep = false;
    const go = now => {
      raf(go); if (typeof V3 === 'undefined' || !V3.on) return; const R = window.__v3?.().renderer; if (!R) return;
      if (still()) { asleep = true; R.setAnimationLoop(null); return; }
      if (calm() && !document.hidden) { asleep = true; R.setAnimationLoop(null); if (now - last >= REST - 4) { last = now; V3.step(now); } }
      else if (asleep) { asleep = false; V3.enable(true); }
    };
    raf(go); return;
  }

  // Agora and Yew ask the browser for each picture. While they rest, some of those are passed over.
  let gap = () => REST, stamp = -1, pass = true, last = 0; const alias = new Map();
  const turn = t => { if (t !== stamp) { stamp = t; pass = !still() && (!calm() || t - last >= gap() - 4); if (pass) last = t; } return pass; };
  window.requestAnimationFrame = f => {
    let id; const ask = first => { const now = raf(t => { if (turn(t)) { alias.delete(id); f(t); } else ask(false); }); if (first) id = now; else alias.set(id, now); };
    ask(true); return id;
  };
  window.cancelAnimationFrame = id => { cut(alias.get(id) ?? id); alias.delete(id); };

  if (C.game === 'agora') {
    gap = () => C.match?.()?.fight ? BUSY : REST;
    addEventListener('DOMContentLoaded', () => import(new URL('../js/board.js', document.baseURI)).then(({ Board }) => {
      const was = Board.prototype.pace; Board.prototype.pace = function (raw) { if (!resting()) return was.call(this, raw); };
    }).catch(() => { /* another Agora: it keeps its own watch */ }));
  } else {
    gap = () => window.Yew?.b?.phase === 'battle' && !document.getElementById('card')?.hidden ? STILL : REST;
    let done = null; setInterval(() => { const p = window.Yew?.field?.pacer; if (!p || p === done) return; done = p; const was = p.tick; p.tick = dt => { if (!resting()) was.call(p, dt); }; }, 500);
  }
})();
