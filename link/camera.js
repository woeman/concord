// One camera for the three games.
//   W A S D  move        I J K L  turn and tilt        Z X  zoom in and out        arrows  the next or last good view
// Each game had its own keys, and Vassalia's wheel moved the board a fixed jump for every tick it was sent, which on a trackpad is
// dozens a second. Here every key, wheel and drag only says where the camera should be. It then glides there, starting and
// stopping softly, at the same speed whatever the picture rate. The views are in link/views.js. docs/CAMERA.md has the choices made.
(() => {
  const C = window.CONCORD; if (!C?.game || C.game === 'table') return;
  const still = matchMedia('(prefers-reduced-motion: reduce)'), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const KEYS = { KeyW: ['y', 1], KeyS: ['y', -1], KeyA: ['x', -1], KeyD: ['x', 1], KeyJ: ['yaw', -1], KeyL: ['yaw', 1], KeyI: ['tilt', 1], KeyK: ['tilt', -1], KeyZ: ['zoom', 1], KeyX: ['zoom', -1] };
  const ARROWS = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 };
  const held = new Set(), eaten = new Set();
  let game = null;

  // ---------------------------------------------------------------- the keys
  const typing = e => e.target?.closest?.('input,textarea,select,[contenteditable=""],[contenteditable=true]');
  const busy = () => document.querySelector('dialog[open],#concordAsk'); // a card is asking something: its own keys come first
  addEventListener('keydown', e => {
    if (e.metaKey || e.ctrlKey || e.altKey || !(e.code in KEYS || e.code in ARROWS)) return;
    if (held.has(e.code) || eaten.has(e.code)) { e.preventDefault(); e.stopImmediatePropagation(); return; } // the repeats of a key already in use
    if (!game || typing(e) || busy() || !game.ready() || !game.takes(e)) return;
    if (e.code in ARROWS && e.target?.closest?.('[role=tab],[role=radio],[role=slider],[role=menuitem],[role=listbox]')) return;
    e.preventDefault(); e.stopImmediatePropagation();
    if (e.code in ARROWS) { eaten.add(e.code); if (!e.repeat) show(game.view(ARROWS[e.code])); return; }
    held.add(e.code); game.wake?.();
  }, true);
  // While the Mac's command key is down, no key says when it comes up. So letting go of command lets go of everything.
  addEventListener('keyup', e => { if (e.key === 'Meta') { drop(); return; } if (held.delete(e.code) || eaten.delete(e.code)) e.stopImmediatePropagation(); }, true);
  const drop = () => { held.clear(); eaten.clear(); };
  addEventListener('blur', drop); document.addEventListener('visibilitychange', drop);
  const push = () => { const p = { x: 0, y: 0, yaw: 0, tilt: 0, zoom: 0, any: false }; for (const k of held) { const [a, d] = KEYS[k]; p[a] += d; } if (p.x && p.y) { p.x *= Math.SQRT1_2; p.y *= Math.SQRT1_2; } p.any = !!(p.x || p.y || p.yaw || p.tilt || p.zoom); return p; };

  // How far one message from a wheel or trackpad zooms. A pinch arrives as a small turn with Ctrl held.
  const wheel = e => clamp(e.deltaY * (e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? innerHeight : 1) * (e.ctrlKey ? .009 : .0016), -.3, .3);

  // A list you have just chosen from gives the keys back, or the next W would look for a name starting with W
  addEventListener('change', e => { if (e.target.matches?.('#find,.view-picker')) setTimeout(() => e.target.blur(), 0); });

  // The name of the view, for a moment
  let tag, gone = 0;
  function show(v) {
    if (!v) return;
    if (!tag) {
      document.head.appendChild(Object.assign(document.createElement('style'), { textContent: `@font-face{font-family:ConcordText;src:url(${C.base || ''}shell/fonts/alegreya-sans-latin-500-normal.woff2) format("woff2")}#concordView{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:60;pointer-events:none;display:flex;flex-direction:column;align-items:center;gap:7px;padding:9px 22px 10px;border-radius:3px;color:var(--l-letter,#f3e6c6);background:var(--l-field,#14100be6);border:1px solid #a8874a99;box-shadow:0 8px 26px #0008;font:500 19px/1.2 ConcordText,"Gill Sans",sans-serif;white-space:nowrap}#concordView[hidden]{display:none}#concordView[data-clear]{transform:none}#concordView i{display:flex;gap:7px}#concordView u{width:6px;height:6px;border-radius:50%;background:currentColor;opacity:.3}#concordView u.on{opacity:1}` }));
      tag = document.body.appendChild(Object.assign(document.createElement('div'), { id: 'concordView', hidden: true })); tag.setAttribute('role', 'status');
    }
    tag.innerHTML = '<span></span><i aria-hidden="true"></i>'; tag.firstChild.textContent = v.name; tag.lastChild.innerHTML = Array.from({ length: v.of }, (_, i) => `<u class="${i === v.at ? 'on' : ''}"></u>`).join('');
    tag.hidden = false; clearTimeout(gone); gone = setTimeout(() => { tag.hidden = true; }, 1700);
  }

  // Runs once a picture while there is something to do, then stops by itself
  const loop = step => { let on = 0, last = 0; const go = t => { const dt = Math.min(.1, (t - last) / 1000); last = t; on = step(dt) ? requestAnimationFrame(go) : 0; }; return () => { if (!on) { last = performance.now(); on = requestAnimationFrame(go); } }; };

  // ================================================================ Vassalia
  function vassalia() {
    // where the camera is, where it is going, how fast each part is moving, and how long it takes to get there
    const P = ['x', 'z', 'd', 'th', 'ph']; let now = null, goal = null, speed = null, ease = .13, K = null, cam = null, mine = null, at = -1, last = 0, box = null, boxed = null;
    const look3 = () => window.__v3?.(), on = () => typeof V3 !== 'undefined' && V3.on;
    const read = () => { const o = cam.position, t = K.target, dx = o.x - t.x, dy = o.y - t.y, dz = o.z - t.z, d = Math.hypot(dx, dy, dz) || 1; return { x: t.x, z: t.z, d, th: Math.atan2(dx, dz), ph: Math.acos(clamp(dy / d, -1, 1)) }; };
    const write = p => { const s = Math.sin(p.ph) * p.d; K.target.set(p.x, 0, p.z); cam.position.set(p.x + s * Math.sin(p.th), Math.cos(p.ph) * p.d, p.z + s * Math.cos(p.th)); };
    const halt = () => { speed = { x: 0, z: 0, d: 0, th: 0, ph: 0 }; };
    const adopt = () => { now = read(); goal = { ...now }; halt(); };
    const same = () => mine && [cam.position.x, cam.position.y, cam.position.z, K.target.x, K.target.z].every((v, i) => Math.abs(v - mine[i]) < 1e-4);
    const land = () => { if (boxed !== MAPD.id) { boxed = MAPD.id; let a = W, b = 0, c = H, d = 0; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (G[y * W + x] > 0) { a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); d = Math.max(d, y); } box = [a, b, c, d]; } return box; };
    // Babylon's board is a clay tablet with nothing round it, so there the camera stops before the tablet's own edge shows
    let rim = 1e9, rimmed = ''; const edge = () => { const far = C.VIEWS?.far?.[MAPD.id]; if (!far) return 1e9; const k = MAPD.id + innerWidth + 'x' + innerHeight; if (k !== rimmed) { rimmed = k; rim = frame(MAPD.p.map((_, i) => i), 0, 47).d * far; } return rim; };
    // The middle of the picture stays over the land. The game let it slide on past the edge, and then tipped the whole board.
    const hold = g => { const [a, b, c, d] = land(); g.x = clamp(g.x, Math.max(0, a), Math.min(W, b)); g.z = clamp(g.z, Math.max(0, c), Math.min(H, d + (d - c) * .06)); g.d = clamp(g.d, K.minDistance, Math.min(K.maxDistance, edge())); g.ph = clamp(g.ph, K.minPolarAngle + .001, K.maxPolarAngle - .001); };
    // The spot on the ground under a point of the screen, for a camera standing at p
    const under = (p, mx, my) => {
      const r = K.domElement.getBoundingClientRect(), tan = Math.tan(cam.fov * Math.PI / 360), nx = ((mx - r.left) / r.width * 2 - 1) * tan * cam.aspect, ny = (1 - (my - r.top) / r.height * 2) * tan;
      const st = Math.sin(p.th), ct = Math.cos(p.th), sp = Math.sin(p.ph), cp = Math.cos(p.ph), y = -cp + sp * ny, k = cp * p.d / Math.max(.06, -y), f = -sp - cp * ny;
      return [p.x + sp * st * p.d + (f * st + ct * nx) * k, p.z + sp * ct * p.d + (f * ct - st * nx) * k];
    };
    const tick = () => {
      const t = performance.now(), dt = clamp((t - last) / 1000, 0, .1); last = t;
      if (!now || !same()) adopt(); // the game has put the camera somewhere itself, as it does when a map opens
      const p = push();
      if (p.any) {
        ease = .13; at = -1; const m = goal.d * .62 * dt, s = Math.sin(goal.th), c = Math.cos(goal.th);
        goal.x += (p.x * c - p.y * s) * m; goal.z += (-p.x * s - p.y * c) * m; goal.th -= p.yaw * 1.2 * dt; goal.ph += p.tilt * .7 * dt; goal.d *= Math.exp(-p.zoom * 1.25 * dt);
      }
      hold(goal);
      if (still.matches && !p.any && !grip) { now = { ...goal }; halt(); }
      else { // a spring that never overshoots, worked out exactly, so 20 pictures a second and 60 follow the same path
        const w = 2 / ease, e = Math.exp(-w * dt); for (const k of P) { const c = now[k] - goal[k], q = (speed[k] + w * c) * dt; speed[k] = (speed[k] - w * q) * e; now[k] = goal[k] + (c + q) * e; }
        if (P.every(k => Math.abs(now[k] - goal[k]) < 1e-4 && Math.abs(speed[k]) < 1e-3)) { now = { ...goal }; halt(); }
      }
      write(now); update(); mine = [cam.position.x, cam.position.y, cam.position.z, K.target.x, K.target.z];
    };
    let update, grip = null; const hands = new Map();
    const fly = (g, slow = .3) => { Object.assign(goal, g); while (goal.th - now.th > Math.PI) goal.th -= 2 * Math.PI; while (goal.th - now.th < -Math.PI) goal.th += 2 * Math.PI; hold(goal); ease = slow; };
    const zoomAt = (f, x, y) => { const d = clamp(goal.d * f, K.minDistance, Math.min(K.maxDistance, edge())), k = d / goal.d, [gx, gz] = under(goal, x, y); goal.x = gx + (goal.x - gx) * k; goal.z = gz + (goal.z - gz) * k; goal.d = d; };

    // The mouse and fingers. The land under the pointer stays under it. Right button, or Shift, turns.
    function pointers(el) {
      const spread = () => { const [a, b] = hands.values(); return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, gap: Math.max(20, Math.hypot(a.x - b.x, a.y - b.y)), turn: Math.atan2(b.y - a.y, b.x - a.x) }; };
      const slide = (x0, y0, x, y) => { const a = under(goal, x0, y0), b = under(goal, x, y), far = goal.d * .5; goal.x += clamp(a[0] - b[0], -far, far); goal.z += clamp(a[1] - b[1], -far, far); };
      el.addEventListener('pointerdown', e => { if (hands.size > 1) return; hands.set(e.pointerId, { x: e.clientX, y: e.clientY }); grip = hands.size === 2 ? { ...spread(), two: 1, moved: 1 } : { x: e.clientX, y: e.clientY, spin: e.button === 2 || e.shiftKey || e.ctrlKey, moved: 0 }; });
      el.addEventListener('pointermove', e => {
        const h = hands.get(e.pointerId); if (!h || !grip || !now) return; h.x = e.clientX; h.y = e.clientY;
        if (!grip.moved) { if (Math.hypot(h.x - grip.x, h.y - grip.y) < 6) return; grip.moved = 1; grip.x = h.x; grip.y = h.y; for (const id of hands.keys()) try { el.setPointerCapture(id); } catch { /* it has already left */ } }
        ease = .05; at = -1;
        if (grip.two) { if (hands.size < 2) return; const s = spread(); slide(grip.x, grip.y, s.x, s.y); zoomAt(grip.gap / s.gap, s.x, s.y); goal.th += Math.atan2(Math.sin(s.turn - grip.turn), Math.cos(s.turn - grip.turn)); Object.assign(grip, s); }
        else { if (grip.spin) { goal.th -= (h.x - grip.x) * 3.4 / el.clientHeight; goal.ph -= (h.y - grip.y) * 2.2 / el.clientHeight; } else slide(grip.x, grip.y, h.x, h.y); grip.x = h.x; grip.y = h.y; }
        hold(goal);
      });
      for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) el.addEventListener(t, e => { if (!hands.delete(e.pointerId)) return; const [h] = hands.values(); grip = h ? { x: h.x, y: h.y, spin: false, moved: 1 } : null; });
      el.addEventListener('wheel', e => { e.preventDefault(); if (!now) return; ease = .11; at = -1; zoomAt(Math.exp(wheel(e)), e.clientX, e.clientY); hold(goal); }, { passive: false });
    }

    // The good views. Each is a set of places to keep in the picture, seen from one side at one tilt, and the distance is worked out
    // for this window's shape, so half a screen gets its own framing.
    const DEG = Math.PI / 180;
    function edges(list) { // the outermost points of these places
      const want = new Set(list), out = []; for (let k = 0; k < 16; k++) out.push([-1e9]);
      for (let y = 0; y < H; y += 2) for (let x = 0; x < W; x += 2) if (want.has(G[y * W + x] - 1)) for (let k = 0; k < 16; k++) { const v = x * Math.cos(k * Math.PI / 8) + y * Math.sin(k * Math.PI / 8); if (v > out[k][0]) out[k] = [v, x, y]; }
      return out.filter(p => p.length > 1).map(p => [p[1], p[2]]);
    }
    function frame(list, turn, tilt, close = 1) {
      const pts = edges(list), g = { x: 0, z: 0, d: 100, th: turn * DEG, ph: tilt * DEG }; if (!pts.length) return null;
      for (const p of pts) { g.x += p[0] / pts.length; g.z += p[1] / pts.length; }
      const tan = Math.tan(cam.fov * Math.PI / 360), s = Math.sin(g.th), c = Math.cos(g.th), sp = Math.sin(g.ph), cp = Math.cos(g.ph), r = K.domElement.getBoundingClientRect();
      // clear of the bar above and the buttons, wherever this window has put them, with room for a capital's crest at the top
      let up = r.top, low = r.bottom; for (const q of ['.topbar', '.turnctl', '.rail', '.mapctl']) { const b = document.querySelector(q)?.getBoundingClientRect(); if (!b?.width || b.height > r.height * .4) continue; if (b.top < r.top + r.height * .4) up = Math.max(up, b.bottom); else if (b.top > r.top + r.height * .6) low = Math.min(low, b.top); }
      const top = 1 - 2 * clamp((up + 52 - r.top) / r.height, .05, .36), foot = -1 + 2 * clamp((r.bottom - low + 12) / r.height, .04, .3), side = .9;
      const seen = () => { let a = 9, b = -9, e = 9, f = -9; for (const [x, z] of pts) { const dx = x - g.x, dz = z - g.z, along = dx * s + dz * c, deep = g.d - along * sp, u = (dx * c - dz * s) / (deep * tan * cam.aspect), v = -along * cp / (deep * tan); if (deep < 1) return null; a = Math.min(a, u); b = Math.max(b, u); e = Math.min(e, v); f = Math.max(f, v); } return [a, b, e, f]; };
      for (let i = 0; i < 40; i++) {
        const q = seen(); if (!q) { g.d *= 1.5; continue; } const [a, b, e, f] = q;
        g.d *= clamp(Math.max((b - a) / (2 * side), (f - e) / (top - foot)), .6, 1.6);
        const u = (a + b) / 2 * g.d * tan * cam.aspect * .8, v = ((e + f) / 2 - (top + foot) / 2) * g.d * tan / Math.max(.35, cp) * .8; g.x += u * c - v * s; g.z += -u * s - v * c;
      }
      g.d /= close; K.maxDistance = Math.max(K.maxDistance, Math.min(g.d, Math.max(W, H) * 2.8)); return g; // a narrow window has to stand further back to see it all
    }
    function views() {
      const all = P_().map((_, i) => i), of = names => names.map(n => P_().findIndex(p => p.n === n)).filter(i => i >= 0), own = S ? all.filter(i => S.pv[i].o === S.hi) : [];
      return [['The whole land', all, 0, 47], ...own.length ? [['Your land', own, 0, 50, own.length < 3 ? .6 : .85]] : [], ...(C.VIEWS?.[MAPD.id] || []).map(([n, l, ...r]) => [n, of(l), ...r]), ['From above', all, 0, 17]].filter(v => v[1].length);
    }
    const P_ = () => MAPD.p;

    const flat = p => { const s = document.querySelector('.mapscroll'); if (s) s.scrollBy(p.x * 14, -p.y * 14); }; // the flat atlas moves by scrolling
    const slideFlat = loop(() => { const p = push(); if (on() || !p.any) return false; flat(p); return true; });
    const hook = () => {
      const v = look3(); if (!v?.controls || v.controls === K) return;
      K = v.controls; cam = v.camera; now = null; mine = null; K.enabled = false; K.enableDamping = false; // its own hands off: only its last step, which tells the labels, is kept
      const was = K.update; update = () => was.call(K); K.update = tick; last = performance.now();
      pointers(K.domElement);
      const reset = V3.reset, wait = f => (...a) => { if (!on()) return; if (!now || !same()) adopt(); f(...a); };
      V3.reset = () => { reset(); adopt(); mine = null; };
      V3.zoomBy = wait(f => { ease = .16; goal.d *= f; hold(goal); });
      V3.turn = wait(a => { ease = .2; goal.th += a; });
      V3.pan = wait((x, y) => { ease = .16; const s = Math.sin(goal.th), c = Math.cos(goal.th), m = goal.d * .08; goal.x += (x * c - y * s) * m; goal.z += (-x * s - y * c) * m; hold(goal); });
      V3.focus = wait((p, x, z) => { const i = p >= 0 && v.info[p]; const a = i ? i.ax : x, b = i ? i.ay : z; if (a === undefined || held.size || grip?.moved) return; ease = .19; goal.x = a; goal.z = b; hold(goal); });
    };
    // The home button flies back instead of cutting
    addEventListener('click', e => { if (!e.target.closest?.('#rHome') || !on() || !now) return; e.stopImmediatePropagation(); at = 0; const v = views()[0]; fly(frame(v[1], v[2], v[3], v[4])); }, true);
    addEventListener('DOMContentLoaded', () => setInterval(() => { try { hook(); } catch (e) { console.error('Concord camera:', e); } }, 250));
    C.camera = { get now() { return now && { ...now }; }, get goal() { return goal && { ...goal }; }, views: () => views().map(v => v[0]), go: n => { at = n - 1; return game.view(1); }, jump: () => { now = { ...goal }; halt(); write(now); update(); mine = [cam.position.x, cam.position.y, cam.position.z, K.target.x, K.target.z]; } };
    const modal = () => [...document.querySelectorAll('.modal')].some(m => !m.hidden);
    return {
      ready: () => typeof S !== 'undefined' && !!S && !modal() && document.querySelector('#title')?.hidden !== false, takes: e => on() ? !!now : e.code in KEYS && !/Key[IJKL]/.test(e.code),
      wake() { if (on()) return; if (held.has('KeyZ')) document.querySelector('#zIn')?.click(); else if (held.has('KeyX')) document.querySelector('#zOut')?.click(); else slideFlat(); },
      view(d) { const l = views(); at = at < 0 ? (d > 0 ? 0 : l.length - 1) : (at + d + l.length) % l.length; const v = l[at], keep = at, g = frame(v[1], v[2], v[3], v[4]); if (g) fly(g); at = keep; return { name: v[0], at, of: l.length }; },
    };
  }

  // ================================================================ Yew
  // Its camera already glides to wherever field.view says, so only the keys and the wheel change. It goes back to following the
  // fight four seconds after you let go, unless told you are still looking: a wheel turn of nothing tells it so.
  function yew() {
    let at = -1, wave = -1, hold = false, seen = 0;
    const Y = () => window.Yew, f = () => Y()?.field, view = () => f()?.view, canvas = () => f()?.renderer?.domElement, battle = () => Y()?.b;
    const live = () => !!view() && !f().fp && !f().shot && !!canvas()?.isConnected, tell = () => { seen = performance.now(); canvas().dispatchEvent(new WheelEvent('wheel', { deltaY: 0, cancelable: true })); };
    const mine = () => { hold = true; wave = battle()?.wave ?? -1; tell(); };
    const go = loop(dt => {
      const p = push(); if (!p.any || !live()) return false; const v = view(), k = v.dist * .75 * dt, s = Math.sin(v.yaw), c = Math.cos(v.yaw); at = -1;
      v.x += (p.x * c - p.y * s) * k; v.z += (-p.x * s - p.y * c) * k; v.yaw -= p.yaw * 1.1 * dt; v.pitch -= p.tilt * .8 * dt; v.dist = clamp(v.dist * Math.exp(-p.zoom * 1.25 * dt), 25, 220);
      const y = v.base || 0; v.yaw = clamp(v.yaw, y - .55, y + .55); v.pitch = clamp(v.pitch, .5, 1.35); mine(); return true;
    });
    // A view you chose stays until the next wave opens. Then the camera follows the fight again.
    setInterval(() => { if (!hold || !live()) return; if ((battle()?.wave ?? -1) !== wave) { hold = false; at = -1; return; } if (performance.now() - seen > 1500) tell(); }, 700);
    addEventListener('wheel', e => {
      if (!e.isTrusted || e.target !== canvas() || !live()) return; e.preventDefault(); e.stopImmediatePropagation();
      const v = view(), d = clamp(v.dist * Math.exp(wheel(e)), 25, 220), k = d / v.dist, g = f().ground?.(e.clientX, e.clientY); at = -1; if (g) { v.x = g.x + (v.x - g.x) * k; v.z = g.z + (v.z - g.z) * k; } v.dist = d; mine();
    }, { capture: true, passive: false });
    const VIEWS = [['Follow the fight', null], ['The whole field', [0, -34, 0, .95, 150]], ['Behind the line', [0, -20, 0, .56, 66]], ['Left wing', [-32, -20, .34, .68, 68]], ['Right wing', [32, -20, -.34, .68, 68]], ['From above', [0, -20, 0, 1.33, 125]]];
    return {
      ready: () => live(), takes: () => true, wake: go,
      view(d) {
        at = at < 0 ? (d > 0 ? 1 : VIEWS.length - 1) : (at + d + VIEWS.length) % VIEWS.length; const [name, g] = VIEWS[at], v = view();
        if (g) { const tall = innerWidth / innerHeight < .9 ? 1.25 : 1; Object.assign(v, { x: g[0], z: g[1], yaw: (v.base || 0) + g[2], pitch: g[3], dist: Math.min(220, g[4] * tall) }); mine(); } else { hold = false; v.yaw = v.base || 0; v.pitch = .8; }
        return { name, at, of: VIEWS.length };
      },
    };
  }

  // ================================================================ Agora
  // Its camera is inside a module, but it listens to the mouse. So the keys are turned into a very steady hand: a middle button drag
  // moves, a right one turns, a wheel zooms. While you are shopping, A S D and Z already do things there (armoury, ranks, new
  // shop, undo) and D costs gold, so they keep their meaning unless Shift is held. In a fight all ten are the camera's.
  function agora() {
    let M = null, ended = 0, was = false, owed = 0, spot = [0, 0], down = null, real = 0;
    addEventListener('DOMContentLoaded', () => import(new URL('js/agora/fight3d.js', document.baseURI)).then(m => { M = m; }).catch(() => { /* another Agora: it keeps its own camera */ }));
    const $ = id => document.getElementById(id), gl = () => $('gl3'), fighting = () => !!document.querySelector('#battleCamera:not([hidden])') && !!M?.b3on;
    const looking = () => !!M?.cameraLooking() || fighting(), modal = () => $('modal')?.classList.contains('show') || document.querySelector('#rankStage[open],#tale.on');
    setInterval(() => { const f = fighting(); if (was && !f) { ended = performance.now(); held.clear(); } was = f; }, 100);
    for (const [t, n] of [['pointerdown', 1], ['pointerup', 0], ['pointercancel', 0]]) addEventListener(t, e => { if (e.isTrusted) real = n; }, true);
    const ID = 7711, send = (type, button, buttons) => gl().dispatchEvent(new PointerEvent(type, { pointerId: ID, pointerType: 'mouse', clientX: spot[0], clientY: spot[1], button, buttons, cancelable: true }));
    const BITS = [1, 4, 2], release = () => { if (down === null) return; send('pointerup', down, 0); down = null; };
    // The middle button always moves. Which one turns depends on what the game thinks a plain drag means just now.
    const plain = () => fighting() ? /turn/i.test($('fightDrag')?.textContent || '') : M.cameraViewLabel() === 'Free rotate' || M.cameraLooking() && !document.querySelector('#lensReset:not([hidden])');
    function drag(turn, dx, dy) {
      const b = turn ? plain() ? 0 : 2 : 1;
      if (down !== b) { release(); spot = [0, 0]; const el = gl(); el.setPointerCapture = () => {}; send('pointerdown', b, BITS[b]); delete el.setPointerCapture; down = b; for (const x of [6, 0]) { spot = [x, 0]; send('pointermove', -1, BITS[b]); } } // the game waits for five pixels before it calls it a drag
      spot = [spot[0] + dx, spot[1] + dy]; send('pointermove', -1, BITS[b]);
    }
    const v = { x: 0, y: 0, yaw: 0, tilt: 0, zoom: 0 }; let aim = null;
    const go = loop(dt => {
      const p = push(), e = still.matches ? 1 : 1 - Math.exp(-dt * 11); let more = false;
      for (const k in v) { v[k] += (p[k] - v[k]) * e; if (!p[k] && Math.abs(v[k]) < .012) v[k] = 0; if (v[k]) more = true; }
      if (!M?.b3on || modal() || real) { release(); owed = 0; for (const k in v) v[k] = 0; return p.any; }
      const pay = owed * (still.matches ? 1 : 1 - Math.exp(-dt * 14)); owed -= pay; if (Math.abs(owed) < .0005) owed = 0;
      const z = v.zoom * 1.1 * dt - pay; if (z) gl().dispatchEvent(new WheelEvent('wheel', { deltaY: -z / .0014, clientX: v.zoom || !aim ? innerWidth / 2 : aim[0], clientY: v.zoom || !aim ? innerHeight / 2 : aim[1], cancelable: true }));
      if (v.yaw || v.tilt) drag(true, v.yaw * 1.15 * dt * Math.max(300, innerWidth) / 5, -v.tilt * .7 * dt * Math.max(340, innerHeight) / 2.15);
      if (v.x || v.y) { const m = Math.min(innerWidth, innerHeight) * .75 * dt; drag(false, -v.x * m, v.y * m); }
      if (!more && !owed) { release(); return p.any; } return true;
    });
    addEventListener('wheel', e => { if (!e.isTrusted || !M?.b3on || modal() || !e.target.closest?.('#gl3,#floor,#restoreHud') || e.target.closest('button:not(#restoreHud),.camera-look,.battle-camera')) return; e.preventDefault(); e.stopImmediatePropagation(); owed += wheel(e); aim = [e.clientX, e.clientY]; go(); }, { capture: true, passive: false });
    return {
      ready: () => !!M?.b3on && !!gl() && !modal(),
      takes(e) {
        if (e.code in ARROWS) return fighting() || !document.querySelector('#sel:not([hidden])'); // with a creature picked up, the arrows walk it over the board
        if (/Key[ASDZ]/.test(e.code) && !looking() && !e.shiftKey) { if (performance.now() - ended > 1200) return false; eaten.add(e.code); } // just after a fight, a finger still on D must not buy a new shop
        return true;
      },
      wake: go,
      view(d) {
        const s = fighting() ? $('fightView') : document.querySelector('#cameraLook:not([hidden]) .view-picker'), name = () => s?.isConnected ? s.selectedOptions[0]?.textContent : M.cameraViewLabel();
        if (s) { const o = [...s.options].filter(x => /^\d+$/.test(x.value)), i = o.findIndex(x => x.value === s.value), n = i < 0 ? (d > 0 ? 0 : o.length - 1) : (i + d + o.length) % o.length; s.value = o[n].value; s.dispatchEvent(new Event('change', { bubbles: true })); return { name: o[n].textContent, at: n, of: o.length }; }
        const first = M.cameraViewLabel(); M.cycleCameraView(); if (M.cameraViewLabel() === first) return null; return { name: name(), at: 0, of: 0 };
      },
    };
  }

  try { game = { vassalia, yew, agora }[C.game]?.() || null; } catch (e) { console.error('Concord camera:', e); }
})();
