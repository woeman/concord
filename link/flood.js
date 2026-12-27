// One flood, in every window at once. When the tide comes in, the same water washes over all the games: it enters on the
// court's side of the table and runs across to the land, because each window works out where it stands on the whole screen.
// It takes no click, says nothing, and has gone again in under five seconds. Nothing in any game is changed by it.
//   C.flood(stage)   call it where the tide lands. Every open window hears, and they all start at the same moment.
(() => {
  const C = window.CONCORD; if (!C?.session || !C.on) return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  // deep water, shallow water, foam: silt at Ur, snowmelt at Birkleyn, and so on down to the marsh
  const WATER = { 1: ['9,52,68', '38,120,136', '214,238,234'], 2: ['14,44,66', '74,128,156', '232,244,250'], 3: ['8,60,70', '40,136,140', '240,232,212'], 4: ['6,58,78', '26,132,150', '226,242,236'], 5: ['14,44,92', '44,104,160', '232,236,240'], 6: ['20,54,50', '92,136,122', '232,240,230'] };
  const RISE = 1.15, STAY = 1.2, FALL = 1.9, CROSS = .7; // seconds
  let cv = null, frame = 0;

  // where this window's left edge is on the whole table, how large its own pixels are there, and how wide the table is
  function lie() {
    try { const f = window.frameElement; if (f) { const r = f.getBoundingClientRect(); return { x: r.left, k: r.width / innerWidth || 1, all: window.parent.innerWidth }; } } catch { /* not ours to ask */ }
    return { x: window.screenX - (screen.availLeft || 0), k: 1, all: screen.availWidth };
  }
  const ease = t => t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t);
  const height = t => t < RISE ? ease(t / RISE) : t < RISE + STAY ? 1 : 1 - ease((t - RISE - STAY) / FALL);
  const swell = (x, t, n) => Math.sin(x * .0062 + t * 1.5 + n * 2.1) * 9 + Math.sin(x * .0151 - t * 2.2 + n) * 4.5 + Math.sin(x * .037 + t * 3.4 + n * 4) * 1.6;

  function wash(stage, at) {
    if (document.hidden || window.Yew?.b?.phase === 'battle' || !document.body) return; // never in the middle of a wave at the wall
    cancelAnimationFrame(frame); cv?.remove();
    const W = innerWidth, H = innerHeight, top = H * (.1 + .06 * Math.min(4, Math.max(2, stage))), h = Math.ceil(top + 40), here = lie(), [deep, pale, foam] = WATER[C.session_()?.n] || WATER[1];
    cv = document.body.appendChild(Object.assign(document.createElement('canvas'), { id: 'concordFlood', width: W, height: h })); cv.setAttribute('aria-hidden', 'true');
    cv.style.cssText = `position:fixed;inset:auto 0 0 0!important;width:100%!important;height:${h}px!important;z-index:2147480500;pointer-events:none` /* final: Yew gives every canvas the whole window */;
    const g = cv.getContext('2d'), mine = cv, STEP = 6, still = calm.matches;
    const draw = () => {
      if (mine !== cv) return;
      const t = (Date.now() - at) / 1000; if (t > RISE + STAY + FALL + CROSS) { cv.remove(); cv = null; return; }
      frame = requestAnimationFrame(draw); g.clearRect(0, 0, W, h);
      const line = (x, n) => { // the top of the water at x: later further from the court, and never quite flat
        const X = here.x + x * here.k, up = still ? 1 : height(t - CROSS * (1 - X / here.all)); return h - up * (top - n * 10) - (still ? 0 : swell(X, t, n) * Math.min(1, up * 2)) + (1 - up) * 26;
      };
      if (still) g.globalAlpha = height(t);
      for (let n = 2; n >= 0; n--) { // far water first, the near sheet last
        g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= W + STEP; x += STEP) g.lineTo(x, line(x, n)); g.lineTo(W, h); g.closePath();
        const c = g.createLinearGradient(0, h - top - 12, 0, h); c.addColorStop(0, `rgba(${pale},${.2 + .1 * (2 - n)})`); c.addColorStop(1, `rgba(${deep},${.2 + .07 * (2 - n)})`); g.fillStyle = c; g.fill();
      }
      // foam: a broken bright line on the crest, and thinner threads trailing under it
      for (let n = 0; n < 3; n++) {
        for (let x = 0; x < W; x += STEP) {
          const X = here.x + x * here.k, a = Math.max(0, Math.sin(X * .021 + t * (1.1 - n * .7) + n * 2) + Math.sin(X * .0083 - t * .8 + n * 5) + (n ? -.5 : .55)) * (n ? .22 : .5); if (a < .03) continue;
          g.strokeStyle = `rgba(${foam},${Math.min(.85, a)})`; g.lineWidth = n ? 1 : 1.2 + a * 2; g.beginPath(); const d = n * 13 + (n ? Math.sin(X * .03 + n) * 4 : 0); g.moveTo(x, line(x, 0) + d); g.lineTo(x + STEP, line(x + STEP, 0) + d); g.stroke();
        }
      }
    };
    draw();
  }
  C.on(m => { if (m.what?.flood) wash(m.what.flood, m.what.at); });
  C.flood = stage => { const at = Date.now() + 120; C.ring({ flood: stage, at }); wash(stage, at); };
})();
