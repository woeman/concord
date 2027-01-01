// Keeps the games light on the machine, whatever else is open on it. Four rules, the same in all three games:
//   1. The game you are in comes first. It is yours while the pointer is in it, and after that until you go to another.
//      The others keep moving, but draw fewer pictures a second.
//   2. When it is your turn and nobody has touched anything for a while, the board draws half as many. A laptop without a fan slows itself down
//      when it gets hot, so work saved while you think is speed you still have an hour later.
//   3. When pictures come late, the board is painted with fewer dots, a step at a time, and gets them back when there is room.
//      If a step doesn't help, the dots were not the trouble (a battery saver holds pages to 30, for one), so it is undone.
//   4. When the machine is choking, this draws 30 a second at most and the resting games almost stop. It asks for less; it
//      never tries to catch up.
// The light on the maps is never taken away: Vassalia would drop it for the rest of the visit after a slow stretch, so here
// its board is asked for one picture at a time, which its own watcher does not count. docs/SPEED.md has the measurements.
(() => {
  const C = window.CONCORD, raf = window.requestAnimationFrame.bind(window), cut = window.cancelAnimationFrame.bind(window);
  if (!C?.session || C.session_?.()?.calm === false) return;
  const REST = [33, 50, 100, 250], FIGHT = [33, 33, 50, 100], CARD = [33, 50, 100, 250]; // milliseconds between pictures, by how hard pressed the machine is
  const alone = () => !C.others().length, first = () => C.session_()?.games?.[0] === C.game;
  let away = !first() && !document.hasFocus(), touched = performance.now(), theirs = 0, step = 0, choking = false;
  const press = () => Math.max(theirs, choking ? 3 : Math.min(2, step)); // 0 easy, 3 choking
  const calm = () => away && !alone();
  // In Concord's compact layout only one seat is visible. Rest an actual
  // hidden seat after it is fully loaded; never infer this merely from focus.
  // This neither closes the frame nor pauses linked state, letters or audio.
  const parked = () => {
    if (!C.dressed || C.covered?.()) return false;
    try {
      const frame = window.frameElement, seat = frame?.parentElement;
      return !!(seat?.classList.contains('seat') && seat.dataset.g === C.game && seat.hidden);
    } catch { return false; }
  };
  const ended = () => { try { const e = window.parent !== window && window.parent.document.getElementById('ending'); return !!e && !e.hidden; } catch { return false; } }; // the last page is over the table
  const still = () => C.dressed && C.covered?.() || ended(); // ready and behind the loading cover, or behind the last page: it draws nothing, and leaves the machine to what you can see
  const mine = () => { touched = performance.now(); if (away) { away = false; C.ring({ here: true }); } };
  Object.defineProperty(C, 'calm', { get: calm });
  Object.defineProperty(C, 'pressed', { get: () => ({ step, choking, theirs, away }) }); // for the tests and lab/speed.html
  for (const t of ['focus', 'pointerdown', 'pointermove', 'wheel', 'keydown']) addEventListener(t, mine, { capture: true, passive: true });
  C.on(m => {
    if (m.from === C.game || !m.what) return;
    if (m.what.here || m.what.focus) { away = true; theirs = 0; if (step || choking) tell(); }
    if (m.what.press !== undefined && away) theirs = m.what.press;
  });
  const tell = () => C.ring({ press: choking ? 3 : Math.min(2, step) });
  // a game's watcher may look again once this much time has passed since the last rest, so no slow frame from before is counted
  let rested = 0; const resting = () => { const c = calm() || choking || still() || parked(); if (c) rested = performance.now(); return c || performance.now() - rested < 400; };

  // How often the browser is ready for a picture, in the game being played. `lower` and `raise` change how many dots it is painted with.
  let n = 0, since = 0, last = 0, long = 0, late = 0, good = 0, hold = 0, trial = null, wait = 45000, vain = 60000, up = 0, enough = 3;
  const forget = () => { n = 0; since = 0; long = 0; };
  function watch(now, dots) {
    const gap = now - last; last = now; if (calm() || still() || parked() || C.covered?.() || document.hidden || gap > 4000) { late = good = 0; trial = null; return forget(); }
    if (!since) { since = now; return; } n++; if (gap > 120) long++;
    if (now - since < 1500) return;
    const rate = n * 1000 / (now - since), many = long; forget(); if (now < hold) return;
    // choking: many long waits, not one, so a single hitch does not count
    if (rate < 14 && many > 2) { if (!choking) { choking = true; good = 0; dots.least(); tell(); } return; }
    if (choking) { if (rate > 24 && ++good > enough) { choking = false; enough = Math.min(40, enough * 2); // slower to trust it each time, so it does not flicker
      good = 0; hold = now + 4000; dots.free(); tell(); } return; }
    if (trial) {
      const t = trial; trial = null; if (rate < t.rate * 1.07) { dots.raise(); hold = now + vain; vain = Math.min(1800000, vain * 5); late = 0; tell(); return; } // that was not it
    }
    if (rate < 46) { good = 0; if (up && now - up < 12000) { wait = Math.min(480000, wait * 2); up = 0; } if (++late > 1 && dots.lower()) { late = 0; trial = { rate }; hold = now + 700; tell(); } }
    else { late = 0; good = rate > 56 ? good + 1 : 0; if (good * 1500 > wait && dots.raise()) { good = 0; up = now; hold = now + 700; tell(); } }
  }

  if (C.game === 'vassalia') {
    const STEPS = () => { const top = Math.min(window.devicePixelRatio || 1, window.__v3().q.dpr || 1); return [top, ...[1.4, 1.2, 1].filter(r => r < top - .1)]; };
    let floor = false, R = null, board = null, drawn = 0, opened = 0, tidied = 0;
    const dots = { lower: () => step < STEPS().length - 1 && !!++step, raise: () => step > 0 && (step--, true), least: () => { floor = true; }, free: () => { floor = false; } };
    const fit = () => { const all = STEPS(), want = floor ? Math.min(.85, all[0]) : all[Math.min(step, all.length - 1)]; if (Math.abs(R.getPixelRatio() - want) > .01) { R.setPixelRatio(want); V3.resize(); } };
    const go = now => {
      raf(go); if (typeof V3 === 'undefined' || !V3.on || !(R = window.__v3?.().renderer)) return;
      const scene = window.__v3().scene; if (scene !== board) { board = scene; opened = now; } if (document.hidden) return;
      if (document.querySelector('#title:not([hidden]):not(.see-through)')) return;
      R.setAnimationLoop(null); if (still()) return; if (parked()) {
        watch(now, dots);
        // Keep the land engine's existing no-draw path for visual expiry
        // and camera bookkeeping, without asking its lens for a GPU picture.
        C.perf?.pause(); if (now - tidied >= 250) { tidied = now; V3.step(now, true); }
        return;
      } if (now - opened > 5000) watch(now, dots); fit();
      const k = press(), card = document.querySelector('.modal:not([hidden]):not(.see-through)');
      const gap = calm() ? REST[k] : card ? CARD[k] : choking || now - touched > 12000 && (typeof myTurn !== 'function' || myTurn()) ? 33 : Math.max(14, window.__v3().q.gap || 0); // Vassalia's own Low and Medium draw fewer
      if (now - drawn < gap - 4) return; drawn = now; if(!C.perf)return V3.step(now); const begin=performance.now(); V3.step(now); C.perf.rendered(R,'map',begin);
    };
    raf(go); return;
  }

  // Agora and Yew ask the browser for each picture. While they rest, some of those are passed over. Both already lower their own
  // sharpness by steps, so here they are only held back when the machine is choking.
  let gap = () => REST[press()], stamp = -1, pass = true, shown = 0; const alias = new Map(), dots = { lower: () => false, raise: () => false, least() {}, free() {} };
  const turn = t => { if (t !== stamp) { stamp = t; const g = calm() ? gap() : quiet() || choking ? 33 : 0; pass = !still() && (!g || t - shown >= g - 4); if (pass) shown = t; } return pass; };
  let quiet = () => false;
  window.requestAnimationFrame = f => {
    let id; const ask = first => { const now = raf(t => { if (turn(t)) { alias.delete(id); f(t); } else ask(false); }); if (first) id = now; else alias.set(id, now); };
    ask(true); return id;
  };
  window.cancelAnimationFrame = id => { cut(alias.get(id) ?? id); alias.delete(id); };
  let from = 0; const go = now => { raf(go); from ||= now; if (now - from > 8000) watch(now, dots); }; raf(go);

  if (C.game === 'agora') {
    gap = () => (C.match?.()?.fight ? FIGHT : REST)[press()];
    quiet = () => performance.now() - touched > 12000 && !C.match?.()?.fight;
    addEventListener('DOMContentLoaded', () => import(new URL('../js/board.js', document.baseURI)).then(({ Board }) => {
      const P = Board.prototype, pace = P.pace, top = P.ratioTop, paint = P.paintFrame;
      if (typeof paint === 'function') P.paintFrame = function (...args) {
        // Keep every native tick, fight and finisher running. Only the
        // unobservable planning picture is skipped before GPU drawing.
        if (parked() && !this.battle && !C.match?.()?.fight && !this.finishers?.on) {
          // The native paint path also advances its out-of-sight shader dress
          // rehearsals. Preserve those so a newly unlocked figure still loads
          // while its seat is hidden, rather than hitching or stalling on wake.
          this.backstage?.tick();
          C.perf?.pause();return;
        }
        if(!C.perf)return paint.apply(this,args);
        const begin=performance.now(),out=paint.apply(this,args);
        C.perf.rendered(this.R,this.battle?'fight':this.intro?'arrival':'planning',begin,this);return out;
      };
      P.pace = function (raw) { if (!resting() && !quiet()) return pace.call(this, raw); if (this.R.getPixelRatio?.() > this.ratioTop() + .01) this.R.setPixelRatio(this.ratioTop()); };
      P.ratioTop = function () { const r = top.call(this); return choking ? Math.min(r, .8) : r; };
    }).catch(() => { /* another Agora: it keeps its own watch */ }));
  } else {
    const STILL = 250; gap = () => window.Yew?.b?.phase === 'battle' && !document.getElementById('card')?.hidden ? STILL : REST[press()];
    let done = null; setInterval(() => { const p = window.Yew?.field?.pacer; if (!p || p === done) return; done = p; const was = p.tick; p.tick = dt => { if (!resting()) was.call(p, dt); }; }, 500);
  }
})();
