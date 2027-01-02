// The free camera of the round arenas (Jordan, Syria, Israel).
//   roundCamera({ board, views, height, home })  ->  { before, after, dispose, ... }
// Agora keeps its own camera in board.C, and goes on moving it: the planning pose, the whole board, following a fight. This module never
// changes that. It only lends board.C another pose while a picture is painted (so the scenery, the health bars and the level of detail all
// agree) and while Agora asks what is under the pointer (so a tap lands on what is seen), and then puts Agora's own pose back.
//
//   game   nobody has touched the camera: Agora's pose, to the last digit
//   sweep  once, when the arena first opens: three seconds in from a wider angle. Any press, key or wheel ends it
//   free   the player has it
//   home   on its way back to Agora's pose, wherever that is by now
//
// What stays and what goes back (docs/CAMERA.md has Agora's older rules):
//   An angle chosen while planning, or in the fight, stays for the whole fight.
//   The next planning phase glides back to the board. That is where champions are placed and where D spends gold again, so it must always
//   look the same and be reached without a key.
//   The next fight opens on one of the named views again if the last one ended on it, as Agora's own fight views do. An angle made by hand is
//   not brought back: it was a look at something that is over.
// It needs no imports, so it can be tested with a bare board.

const { min, max, abs, sin, cos, tan, exp, log, atan2, asin, hypot, PI, SQRT1_2 } = Math;
const clamp = (v, a, b) => max(a, min(b, v)), near = a => atan2(sin(a), cos(a)), step = k => { k = clamp(k, 0, 1); return k * k * (3 - 2 * k); };
const PARTS = ['x', 'y', 'z', 'th', 'ph', 'd', 'q', 'ox', 'oy']; // the spot looked at, turn, tilt, log distance, log zoom, and how far the picture is slid
const ROAM = 16, NEAREST = log(3), FURTHEST = log(48), LEVEL = .06, ABOVE = 1.5, EYE = .6, CLEAR = .35, OPENING = 3;
const WIDER = { x: 0, y: 1.2, z: 0, th: .95, ph: -.34, d: .42, q: 0, ox: 0, oy: 0 }; // where the opening sweep starts, from Agora's pose
const TURNS = [.06, .12, .18, .25, .33, .41], DIPS = [.05, .1, .16];

export function roundCamera({ board, views = [], height = () => 0, home = null, opening = true } = {}) {
  const quiet = matchMedia('(prefers-reduced-motion: reduce)'), still = () => quiet.matches || !!board.still, $ = id => document.getElementById(id);
  const zero = () => Object.fromEntries(PARTS.map(k => [k, 0])), phase = () => board.cameraChoices?.phase ?? 'planning';
  let mode = 'game', now = zero(), goal = zero(), rest = zero(), speed = zero(), seen = null, ease = .13, clock = 0, painted = 0, gone = false, inside = false;
  let keys = null, at = null, posed = false, kept = null, was = '', opened = opening ? 0 : -1, pressed = false, blockedAt = Infinity;
  const slide = { at: 0, v: 0 }, rise = { at: 0, v: 0 }, lift = { at: 0, v: 0 }; // pulled in by a wall, tilted up over one, and the spot raised onto one

  // ---------------------------------------------------------------- when it may act
  const stage = () => { const a = $('arena3d'); return !a || (a.classList.contains('on') || a.classList.contains('planning')) && !a.dataset.cut; };
  const ready = () => !gone && !!board.C?.isPerspectiveCamera && !board.comparing && phase() !== 'preview' && stage();
  const covered = () => !!document.querySelector('#modal.show,dialog[open],#tale.on,#concordAsk,html[data-arriving]');
  const fighting = () => phase() === 'combat';

  // ---------------------------------------------------------------- Agora's pose, in this module's terms
  // How far along its sightline a camera should turn about: where that passes closest to the middle of the court, so a turn goes round the
  // champions and not round whatever lies behind them.
  const pivot = (P, f) => { let k = -P[0] * f[0] + (EYE - P[1]) * f[1] - P[2] * f[2]; if (f[1] < -.02 && P[1] + f[1] * k < EYE) k = (EYE - P[1]) / f[1]; return clamp(k, 2, 70); };
  // Exact: the same picture to the last digit, whatever zoom and sideways slide Agora's own lens has on.
  function game() {
    const C = board.C, { x, y, z, w } = C.quaternion, V = C.view?.enabled ? C.view : null, s = V ? V.fullWidth / V.width : 1;
    const fx = -2 * (x * z + w * y), fy = -2 * (y * z - w * x), fz = -(1 - 2 * (x * x + y * y)), zoom = C.zoom * s;
    const D = pivot([C.position.x, C.position.y, C.position.z], [fx, fy, fz]);
    return {
      x: C.position.x + fx * D, y: C.position.y + fy * D, z: C.position.z + fz * D, th: atan2(-fx, -fz), ph: asin(clamp(-fy, -1, 1)), d: log(D / zoom), q: log(zoom),
      ox: V ? ((V.offsetX + V.width / 2) / V.fullWidth * 2 - 1) * s : 0, oy: V ? (1 - (V.offsetY + V.height / 2) / V.fullHeight * 2) * s : 0,
    };
  }
  const along = p => { const c = cos(p.ph); return [sin(p.th) * c, sin(p.ph), cos(p.th) * c]; }; // from the spot looked at to the camera
  const lens = () => tan(board.C.fov * PI / 360);
  // the way a point of the picture looks, for a camera turned as p is
  function ray(p, nx, ny) {
    const t = lens(), s = sin(p.th), c = cos(p.th), sp = sin(p.ph), cp = cos(p.ph), a = nx * t * board.C.aspect, b = ny * t;
    return [-s * cp + c * a - s * sp * b, -sp + cp * b, -c * cp - s * a - c * sp * b];
  }
  // The camera that shows nearly the same picture with nothing slid, and no more than a little zoom. Taking over aims for this one.
  function nearest(p) {
    const z = exp(p.q), q = clamp(p.q, -.4, .4); if (abs(p.ox) + abs(p.oy) < 1e-3) return hold({ ...p, q, ox: 0, oy: 0 });
    const D = exp(p.d + p.q), u = along(p), P = [p.x + u[0] * D, p.y + u[1] * D, p.z + u[2] * D], r = ray(p, p.ox / z, p.oy / z), l = hypot(...r), f = r.map(v => v / l), k = pivot(P, f);
    return hold({ x: P[0] + f[0] * k, y: P[1] + f[1] * k, z: P[2] + f[2] * k, th: p.th + near(atan2(-f[0], -f[2]) - p.th), ph: asin(clamp(-f[1], -1, 1)), d: log(k / z), q, ox: 0, oy: 0 });
  }
  function hold(g, far = ROAM) {
    const r = hypot(g.x, g.z); if (r > far) { g.x *= far / r; g.z *= far / r; }
    g.y = clamp(g.y, EYE, 14); g.ph = clamp(g.ph, LEVEL, ABOVE); g.d = clamp(g.d, NEAREST, FURTHEST); return g;
  }

  // ---------------------------------------------------------------- springs
  // One that never overshoots, worked out exactly, so 20 pictures a second and 120 follow the same path.
  function spring(o, k, to, v, kv, t, dt) { const w = 2 / t, e = exp(-w * dt), c = o[k] - to, q = (v[kv] + w * c) * dt; v[kv] = (v[kv] - w * q) * e; o[k] = to + (c + q) * e; }
  const ebb = (s, to, t, dt) => { if (still()) { s.at = to; s.v = 0; } else spring(s, 'at', to, s, 'v', t, dt); };

  // ---------------------------------------------------------------- walls
  const top = (x, z) => +height(x, z) || 0;
  const solid = (x, y, z, room) => y < top(x, z) + room;
  // How far back the camera can stand from a spot, on a line, before it meets something. `wide` also feels to each side.
  function clearTo(x, y, z, th, ph, D, wide) {
    const c = cos(ph), ux = sin(th) * c, uy = sin(ph), uz = cos(th) * c, rx = cos(th) * .32, rz = -sin(th) * .32, gap = wide ? .3 : .45;
    const hit = k => { const a = x + ux * k, b = y + uy * k, e = z + uz * k; return solid(a, b, e, CLEAR) || wide && k > 1 && (solid(a + rx, b, e + rz, CLEAR) || solid(a - rx, b, e - rz, CLEAR)); };
    let k = .4, out = false;
    for (; k < D; k += gap) { const h = hit(k); if (!h) out = true; else if (out || k > 2.5) break; } // the spot itself may still be rising out of a wall
    if (k >= D && !hit(D)) return D; k = min(k, D);
    let a = max(.1, k - gap), b = k; for (let i = 0; i < 6; i++) { const m = (a + b) / 2; if (hit(m)) b = m; else a = m; } return max(.6, a - .3);
  }
  function walls(dt) {
    const free = mode === 'free', D = exp(now.d + now.q);
    let up = 0; if (free) { for (const [a, b] of [[0, 0], [.5, 0], [-.5, 0], [0, .5], [0, -.5]]) up = max(up, top(now.x + a, now.z + b) + EYE - now.y); }
    ebb(lift, up, .22, dt); const y = now.y + lift.at, need = min(D, 3.4);
    let tilt = 0;
    if (free && clearTo(now.x, y, now.z, now.th, now.ph, D) < need) { // too close behind the spot to slide in: look over it instead
      let a = now.ph, b = a; while (b < 1.52 && clearTo(now.x, y, now.z, now.th, b, need) < need) { a = b; b = min(1.52, b + .09); }
      for (let i = 0; i < 5; i++) { const m = (a + b) / 2; if (clearTo(now.x, y, now.z, now.th, m, need) < need) a = m; else b = m; } tilt = b - now.ph;
    }
    ebb(rise, tilt, .2, dt); const ph = min(max(1.52, now.ph), now.ph + rise.at);
    let far = D;
    if (free) { // what stands a little to each side, or lower, begins to count before it is in the way
      far = clearTo(now.x, y, now.z, now.th, ph, D, true);
      for (const t of TURNS) for (const s of [-t, t]) { const l = clearTo(now.x, y, now.z, now.th + s, ph, D); if (l < D) far = min(far, l + (D - l) * step((t - .07) / .38)); }
      for (const t of DIPS) { const l = clearTo(now.x, y, now.z, now.th, max(LEVEL, ph - t), D); if (l < D) far = min(far, l + (D - l) * step((t - .03) / .17)); }
      far = max(far, min(D, 2.2));
    }
    blockedAt = far < D - .01 ? far : Infinity; const to = log(far / D); ebb(slide, to, to < slide.at ? .25 : .55, dt); slide.at = min(0, slide.at);
    const u = along({ th: now.th, ph }), put = k => [now.x + u[0] * k, y + u[1] * k, now.z + u[2] * k]; let E = D * exp(slide.at), P = put(E), turn = now.th, dip = ph;
    // And whatever the springs are doing, never inside anything, nor under the ground
    const C = board.C; if (free || !solid(C.position.x, C.position.y, C.position.z, .2)) {
      if (solid(...P, .2)) {
        let k = E; while (k > 1 && solid(...put(k), .2)) k -= .2;
        if (k > 1) { let b = k + .2; for (let i = 0; i < 6; i++) { const m = (k + b) / 2; if (solid(...put(m), .2)) b = m; else k = m; } E = k; slide.at = log(E / D); slide.v = 0; P = put(E); } else P[1] = top(P[0], P[2]) + .2;
      }
      if (P[1] < 2.6 && abs(P[0]) < 5 && abs(P[2]) < 6) { // low among the champions: over their heads, not through them
        let y1 = P[1]; for (const f of board.figs?.values?.() || []) { if (!f.g?.visible) continue; const s = f.size || 1, g = f.g.position, tall = g.y + 1.85 * s; y1 = max(y1, P[1] + max(0, tall - P[1]) * step((1.25 - hypot(P[0] - g.x, P[2] - g.z) / s) / .65)); }
        P[1] = y1;
      }
      const back = [P[0] - now.x, P[1] - y, P[2] - now.z], l = hypot(...back); if (l > .5) { if (hypot(back[0], back[2]) > .02) turn = atan2(back[0], back[2]); dip = asin(clamp(back[1] / l, -1, 1)); }
    }
    return { P, th: turn, ph: dip };
  }

  // ---------------------------------------------------------------- one picture
  const drop = () => { speed = zero(); };
  const level = () => { for (const s of [slide, rise, lift]) s.at = s.v = 0; };
  function go(dt) { // moves `now`, and says if it is anywhere but Agora's own pose
    if (mode === 'free') {
      const p = keys?.(); let n = max(1, Math.ceil(dt * 120)); const h = dt / n, calm = still(); if (p && !p.any) keys = null;
      if (p?.any) { ease = .13; posed = false; }
      while (n--) {
        if (p?.any) {
          const m = exp(min(goal.d, log(30))) * .58 * h, s = sin(goal.th), c = cos(goal.th);
          goal.x += (p.x * c - p.y * s) * m; goal.z += (-p.x * s - p.y * c) * m; goal.th -= p.yaw * 1.2 * h; goal.ph -= p.tilt * .7 * h; if (p.zoom) zoom(-p.zoom * 1.25 * h); hold(goal, reach());
        }
        if (calm) { Object.assign(now, goal); drop(); } else for (const k of PARTS) spring(now, k, goal[k], speed, k, ease, h);
      }
      return true;
    }
    const g = game();
    if (mode === 'sweep') {
      if (still()) { mode = 'game'; return false; }
      if (!covered() && !pressed) opened += min(dt, .1); const k = 1 - step(step(opened / OPENING) ** .8); // behind the opening page it waits at the wide angle
      for (const q of PARTS) { rest[q] = WIDER[q] * k; now[q] = g[q] + rest[q]; } if (opened >= OPENING) { mode = 'game'; level(); return false; } seen = g; return true;
    }
    if (mode === 'home') {
      // If Agora has just put its camera somewhere else, the way back starts again from what is on the screen: no cut
      if (!seen || abs(g.x - seen.x) + abs(g.y - seen.y) + abs(g.z - seen.z) > .25 || abs(near(g.th - seen.th)) + abs(g.ph - seen.ph) + abs(g.d - seen.d) + abs(g.q - seen.q) > .05 || abs(g.ox - seen.ox) + abs(g.oy - seen.oy) > .1) {
        for (const q of PARTS) rest[q] = now[q] - g[q]; rest.th = near(rest.th); if (ease > .2) ease = clamp(.22 + .07 * (abs(rest.th) + abs(rest.d)), .22, .45); // a long way back takes a little longer
      }
      seen = g; let left = 0;
      if (still()) { for (const q of PARTS) rest[q] = 0; level(); } else if (!pressed) for (const q of PARTS) spring(rest, q, 0, speed, q, ease, dt);
      for (const q of PARTS) { now[q] = g[q] + rest[q]; left = max(left, abs(rest[q]), abs(speed[q]) * .1); }
      for (const s of [slide, rise, lift]) left = max(left, abs(s.at));
      if (left < .0015) { mode = 'game'; level(); drop(); return false; } return true;
    }
    return false;
  }

  // Agora moved on to planning, or to the fight
  function turned() {
    const p = phase(); if (p === was) return; const from = was; was = p; if (p === 'combat' && opened >= 0) { opened = -1; if (mode === 'sweep') mode = 'home'; }
    if (from === 'combat' && p === 'planning') { kept = mode === 'free' && posed ? at : null; if (mode === 'free') back(.3); }
    else if (p === 'combat' && mode !== 'free' && kept) { const v = kept; kept = null; fly(v); }
    if (p === 'planning' && opened === 0 && mode === 'game' && !still() && !document.hidden) { mode = 'sweep'; seen = null; }
  }

  // ---------------------------------------------------------------- lending the pose
  const mine = { enabled: true, fullWidth: 1, fullHeight: 1, offsetX: 0, offsetY: 0, width: 1, height: 1 }; let pose = null, own = null;
  const settle = C => { C.updateProjectionMatrix(); C.updateMatrixWorld(); };
  function wear() {
    const C = board.C; if (!pose || own || !C?.isPerspectiveCamera) return false;
    own = { C, p: C.position.clone(), q: C.quaternion.clone(), zoom: C.zoom, near: C.near, view: C.view };
    const { P, th, ph, z, ox, oy } = pose, a = sin(th / 2), b = cos(th / 2), c = sin(-ph / 2), d = cos(-ph / 2);
    C.position.set(...P); C.quaternion.set(b * c, a * d, -a * c, b * d); C.zoom = z; C.near = .1;
    if (abs(ox) + abs(oy) > 1e-5) { mine.offsetX = ox / 2; mine.offsetY = -oy / 2; C.view = mine; } else C.view = null;
    settle(C); return true;
  }
  function doff() { if (!own) return; const { C, p, q, zoom, near, view } = own; own = null; C.position.copy(p); C.quaternion.copy(q); C.zoom = zoom; C.near = near; C.view = view; settle(C); }

  function next() {
    const t = performance.now(), dt = clamp((t - clock) / 1000, 0, .25); clock = t; turned();
    if (!go(dt)) { pose = null; return; }
    const { P, th, ph } = walls(dt); pose = { P, th, ph, z: exp(now.q), ox: now.ox, oy: now.oy };
  }
  // Agora's camera never had anybody behind it. Theirs would be health bars floating in the wrong place, so they are left out.
  let unseen = new Set(); const behind = g => pose && (g.x - pose.P[0]) * sin(pose.th) * cos(pose.ph) + (g.y + .9 - pose.P[1]) * sin(pose.ph) + (g.z - pose.P[2]) * cos(pose.th) * cos(pose.ph) > -.4;
  function mask() {
    const out = new Set(); if (pose) { for (const f of board.figs?.values?.() || []) if (f.el && f.g && behind(f.g.position)) out.add(f.el); for (const x of board.fx || []) if (x.kind === 'num' && x.el && x.f?.g && behind(x.f.g.position)) out.add(x.el); }
    for (const e of unseen) if (!out.has(e)) e.style.visibility = ''; for (const e of out) e.style.visibility = 'hidden'; unseen = out;
  }
  // The whole of a picture is painted from the lent pose, with the health bars. Agora's jolts and leans are added on top of it, and taken off again.
  const paint = board.paintFrame, pick = board.pick, figAt = board.figAt;
  const painter = function (...a) {
    if (inside || !ready()) return paint.apply(this, a);
    inside = true; try { next(); painted = performance.now(); wear(); return paint.apply(this, a); } finally { mask(); doff(); inside = false; }
  };
  const asking = f => function (...a) { const on = !inside && ready() && wear(); try { const s = f.apply(this, a); return on && s && [...board.figs?.values?.() || []].some(f => (f === s || f.slot === s) && behind(f.g.position)) ? null : s; } finally { if (on) doff(); } };
  const picker = pick && asking(pick), finder = figAt && asking(figAt);
  if (paint) board.paintFrame = painter; if (pick) board.pick = picker; if (figAt) board.figAt = finder;
  // A paused fight isn't painted again by Agora, so looking round it has to ask
  let raf = 0; const wake = () => { if (!raf && board.watch?.paused) raf = requestAnimationFrame(function f() { raf = 0; if (gone || !board.watch?.paused || mode === 'game') return; if (ready() && performance.now() - painted > 12) board.paintFrame(); raf = requestAnimationFrame(f); }); };

  // ---------------------------------------------------------------- taking it, and giving it back
  const reach = () => max(ROAM, posed && at?.look ? hypot(at.look[0], at.look[2]) : 0);
  function take() {
    if (mode === 'game') { now = game(); drop(); level(); }
    if (mode !== 'free') { goal = nearest(now); mode = 'free'; if (opened >= 0) opened = -1; } wake();
  }
  function back(slow = .24) {
    keys = null; posed = false; at = null; if (mode === 'game') return; if (mode === 'free') seen = null; mode = 'home'; ease = slow; wake();
  }
  function fly(v) {
    take(); keys = null; at = v; posed = true; ease = .36; const wide = clamp(1.3 / board.C.aspect, 1, 1.9); // a narrow window stands further back to see as much
    goal = hold({ x: v.look[0], y: v.look[1], z: v.look[2], th: now.th + near(v.yaw - now.th), ph: v.pitch, d: log(v.dist * wide), q: 0, ox: 0, oy: 0 }, reach());
  }
  const hand = slow => { take(); ease = slow; posed = false; };

  // the list the arrows walk. In a fight Agora has two framings of its own worth having: all of it, and following it
  const native = re => { const s = fighting() && $('fightView'); return s && [...s.options].find(o => re.test(o.textContent)) || null; };
  const list = () => [...native(/whole board/i) && native(/^action$/i) ? [{ name: 'Whole board', re: /whole board/i }, { name: 'Follow the fight', re: /^action$/i }] : [{ name: home?.name || 'The board', re: null }], ...views];
  const where = l => { let i = at ? l.indexOf(at) : -1; if (i < 0) i = max(0, l.findIndex(v => v.re && native(v.re)?.selected)); return i; };
  function choose(i) {
    const l = list(), v = l[i]; if (!v) return null;
    if (v.look) fly(v); else {
      if (fighting()) kept = null; back(.3);
      const o = v.re && native(v.re), s = $('fightView'); if (o && !o.selected) { if (mode === 'game') { now = game(); drop(); level(); seen = null; mode = 'home'; ease = .3; } s.value = o.value; s.dispatchEvent(new Event('change', { bubbles: true })); }
    }
    return { name: v.name, at: i, of: l.length };
  }
  const view = d => { const l = list(); return choose((where(l) + d + l.length) % l.length); };
  const goHome = () => { const l = list(), i = l[where(l)]?.look ? 0 : where(l); if (fighting()) kept = null; back(); return { name: l[i].name, at: i, of: l.length }; };

  // ---------------------------------------------------------------- keys, buttons, wheel
  // Farther out than a wall lets it stand, turning back in must answer at once
  function zoom(by, aimed) { if (by < 0 && !aimed && goal.y > EYE) goal.y = EYE + (goal.y - EYE) * exp(by); if (by < 0 && slide.at < -.02) goal.d = min(goal.d, now.d + slide.at + .02); if (by > 0 && blockedAt < Infinity) by = min(by, max(0, log(blockedAt) - goal.q + .3 - goal.d)); goal.d += by; }
  const spot = (x, y) => { const r = board.cv.getBoundingClientRect(); return [(x - r.left) / r.width * 2 - 1, 1 - (y - r.top) / r.height * 2]; };
  // where a point of the screen falls on the floor, or null near the horizon
  function under(x, y, D) { const z = exp(goal.q), [a, b] = spot(x, y), r = ray(goal, a / z, b / z), u = along(goal), P = [goal.x + u[0] * D, goal.y + u[1] * D, goal.z + u[2] * D]; if (r[1] > -.05 * hypot(...r)) return null; const k = (EYE - P[1]) / r[1]; return [P[0] + r[0] * k, P[2] + r[2] * k]; }
  const seenFrom = () => exp(goal.d + goal.q + min(0, slide.at));
  function zoomAt(by, x, y) { // everything moves towards that spot, so it stays under the pointer
    const D = seenFrom(), g = under(x, y, D), d = goal.d; zoom(by, true); goal.d = clamp(goal.d, NEAREST, FURTHEST); if (!g) return void hold(goal, reach());
    const s = 1 - exp(clamp(goal.d - d, -.5, .5)), far = D * .5; goal.x += clamp((g[0] - goal.x) * s, -far, far); goal.z += clamp((g[1] - goal.z) * s, -far, far); goal.y += (EYE - goal.y) * s; hold(goal, reach());
  }
  function pull(x0, y0, x, y) {
    const D = seenFrom(), a = under(x0, y0, D), b = under(x, y, D), far = D * .5; let dx, dz;
    if (a && b) { dx = a[0] - b[0]; dz = a[1] - b[1]; } else { const m = 2 * D * lens() / exp(goal.q) / board.cv.clientHeight, r = (x0 - x) * m, f = (y0 - y) * -m * 2, s = sin(goal.th), c = cos(goal.th); dx = r * c - f * s; dz = -r * s - f * c; } // above the horizon there is no ground to hold
    goal.x += clamp(dx, -far, far); goal.z += clamp(dz, -far, far); hold(goal);
  }
  const spin = (dx, dy) => { const h = board.cv.clientHeight || 600; goal.th -= dx * 3.4 / h; goal.ph += dy * 2.2 / h; hold(goal, reach()); };
  function button(a) {
    if (a === 'home') return goHome(); if (a === 'view') return view(1);
    if (!['in', 'out', 'left', 'right', 'turnLeft', 'turnRight'].includes(a)) return null;
    hand(.2); if (a === 'in' || a === 'out') zoom(a === 'in' ? -.22 : .22);
    else if (a === 'left' || a === 'right') { const m = exp(goal.d) * (a === 'left' ? -.12 : .12); goal.x += cos(goal.th) * m; goal.z -= sin(goal.th) * m; } else goal.th += a === 'turnLeft' ? -PI / 8 : PI / 8;
    hold(goal, reach()); return {};
  }
  const typing = e => e.target?.closest?.('input,textarea,select,[contenteditable=""],[contenteditable=true]'), stop = e => { e.stopImmediatePropagation(); if (e.cancelable) e.preventDefault(); };
  const skip = () => { if (mode === 'sweep' && !covered()) { opened = -1; seen = null; drop(); mode = 'home'; ease = .16; } };
  function key(e) { // W A S D, I J K L, Z, X and the arrows come through link/camera.js. These are the keys Agora gives its own camera
    if (!e.isTrusted || !ready()) return; skip(); if (covered() || typing(e) || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === 'Escape') { if (mode === 'free' && $('restoreHud')?.hidden !== false && !document.querySelector('#sel:not([hidden])')) { stop(e); goHome(); } return; } // with a champion picked up, it puts that down first
    if (e.code === 'KeyV') { stop(e); if (!e.repeat) { const b = document.querySelector('#concordPlanCamera:not([hidden]) [data-plan-camera=view]'); b ? b.click() : view(1); } }
    else if (e.code === 'KeyR') stop(e); // Agora's "free rotate": this camera always is
    else if (/^[-+=_]$/.test(e.key)) { stop(e); button(/[+=]/.test(e.key) ? 'in' : 'out'); }
  }
  const floor = e => !!e.target.closest?.('#gl3,#floor,#restoreHud') && !e.target.closest('button:not(#restoreHud),a,select,input,.camera-look,.battle-camera,[data-camera-action]');
  function wheel(e) {
    if (!e.isTrusted || !ready() || covered() || !floor(e)) return; stop(e); hand(.11);
    zoomAt(clamp(e.deltaY * (e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? innerHeight : 1) * (e.ctrlKey ? .009 : .0016), -.3, .3), e.clientX, e.clientY);
  }

  // ---------------------------------------------------------------- mouse and fingers
  // A champion always belongs to the game, and so does one finger on the board while nobody is looking round. Anything else may become
  // a drag of the camera once it has moved six pixels. Until then the game has it too, so a tap is still a tap.
  const hands = new Map(); let grip = null, hush = 0;
  const grabbed = e => { if (fighting() || $('restoreHud')?.hidden === false) return false; if (e.target.closest('.u')) return true; const s = board.pick?.(e.clientX, e.clientY); return s?.zone === 'board' && [...board.figs?.values?.() || []].some(f => f.slot?.zone === 'board' && f.slot.c === s.c && f.slot.r === s.r); };
  const letGo = h => { if (h.told) return; h.told = true; h.el.dispatchEvent(new PointerEvent('pointercancel', { pointerId: h.id, pointerType: h.type, isPrimary: true, bubbles: true })); }; // the game forgets this press
  const catchIt = h => { try { h.el.setPointerCapture(h.id); } catch { /* it has already left */ } };
  const spread = () => { const [a, b] = hands.values(); return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, gap: max(24, hypot(a.x - b.x, a.y - b.y)), turn: atan2(b.y - a.y, b.x - a.x) }; };
  function down(e) {
    if (!e.isTrusted || !ready()) return; skip(); if (covered() || !floor(e)) return;
    const finger = e.pointerType !== 'mouse', h = { id: e.pointerId, x: e.clientX, y: e.clientY, el: e.target, type: e.pointerType };
    if (!finger) hands.clear(); if (hands.size > 1) return stop(e); hands.set(h.id, h); pressed = !fighting();
    if (hands.size === 2) { stop(e); h.told = true; for (const o of hands.values()) { letGo(o); catchIt(o); } hand(.05); pressed = false; grip = { two: true, moved: true, ...spread() }; return; }
    const turn = e.button === 2 || e.shiftKey || e.ctrlKey; grip = null; hush = 0;
    if (!finger && (turn || e.button === 1)) { stop(e); h.told = true; catchIt(h); grip = { id: h.id, x: h.x, y: h.y, turn, moved: false }; }
    else if (e.button === 0 && !(finger && mode !== 'free' && !fighting()) && !grabbed(e)) grip = { id: h.id, x: h.x, y: h.y, turn: false, moved: false };
  }
  function move(e) {
    const h = e.isTrusted && hands.get(e.pointerId); if (!h) return; if (h.type === 'mouse' && !e.buttons) return clear(); h.x = e.clientX; h.y = e.clientY; if (!grip || !grip.two && grip.id !== h.id) return;
    stop(e); if (!ready()) return;
    if (!grip.moved) { if (hypot(h.x - grip.x, h.y - grip.y) < 6) return; grip.moved = true; grip.x = h.x; grip.y = h.y; letGo(h); catchIt(h); pressed = false; }
    hand(.05);
    if (grip.two) { if (hands.size < 2) return; const s = spread(); pull(grip.x, grip.y, s.x, s.y); zoomAt(log(grip.gap / s.gap), s.x, s.y); goal.th += near(s.turn - grip.turn); Object.assign(grip, s); }
    else { if (grip.turn) spin(h.x - grip.x, h.y - grip.y); else pull(grip.x, grip.y, h.x, h.y); grip.x = h.x; grip.y = h.y; }
  }
  function up(e) {
    if (!e.isTrusted || !hands.delete(e.pointerId)) return; pressed = false; const g = grip; if (!g || !g.two && g.id !== e.pointerId) return;
    if (g.moved || g.turn) { stop(e); hush = performance.now() + 120; }
    const [h] = hands.values(); grip = g.two && h ? { id: h.id, x: h.x, y: h.y, turn: false, moved: true } : null;
  }
  const click = e => { if (!e.isTrusted || e.detail === 0 || performance.now() > hush || !floor(e)) return; hush = 0; stop(e); }; // the click a drag leaves behind
  const menu = e => { if (ready() && floor(e)) e.preventDefault(); };
  // Agora's own camera menu, on a small screen with the strip folded away: what is chosen there is shown
  const chosen = e => { if (e.isTrusted && ready() && e.target.closest?.('[data-camera-action=choose],[data-camera-action=reset]')) back(.3); };
  const clear = () => { hands.clear(); grip = null; pressed = false; };
  const ears = [['keydown', key], ['wheel', wheel], ['pointerdown', down], ['pointermove', move], ['pointerup', up], ['pointercancel', up], ['click', click], ['contextmenu', menu], ['change', chosen], ['blur', clear]];
  for (const [t, f] of ears) addEventListener(t, f, { capture: true, passive: false });

  return {
    ready, get looking() { return mode === 'free'; }, get mode() { return mode; },
    steer(push) { take(); posed = false; keys = push; }, // the keys held down, asked for once a picture while any is down
    view, button, home: goHome,
    // The engine calls these round its R.render. The pose is already on by then, so they do nothing unless the board has no paintFrame to lend it in.
    before() { if (!paint && !own && ready()) { next(); wear(); } }, after() { if (!paint) doff(); },
    dispose() {
      gone = true; doff(); pose = null; mask(); cancelAnimationFrame(raf); for (const [t, f] of ears) removeEventListener(t, f, { capture: true });
      if (board.paintFrame === painter) board.paintFrame = paint; if (board.pick === picker) board.pick = pick; if (board.figAt === finder) board.figAt = figAt;
    },
    // For tests, and for whoever places the views
    get now() { if (mode === 'game') now = game(); return { ...now, D: exp(now.d + now.q) * exp(slide.at), slide: slide.at, rise: rise.at, lift: lift.at, P: pose?.P.slice() ?? null, game: game() }; }, get goal() { return { ...goal }; },
    jump() { if (mode === 'free') { now = { ...goal }; drop(); } else { mode = 'game'; opened = -1; level(); pose = null; } },
    audit: () => views.map(v => ({ name: v.name, asked: v.dist, given: +clearTo(v.look[0], max(v.look[1], top(v.look[0], v.look[2]) + EYE), v.look[2], v.yaw, v.pitch, v.dist, true).toFixed(1) })), // is a wall in the way of a view?
  };
}
