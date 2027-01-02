// Notices keep clear of the game. One rule, the same in all three: a notice may only stand on open ground, never on something
// you press or read. Before a notice is painted, this measures what is on screen, finds the open ground that is left, and
// puts the notice in the free spot nearest to where the game wanted it. It looks again whenever the screen changes, so it holds
// at any window size, with any frames, and late in a match. If a notice cannot fit anywhere, it is made smaller, then waits.
//
// A new notice: add its selector to NOTES. A new panel or button: add it to KEEP. That is all.
//   NOTES  [selector, where it would like to be, options]   first come first: earlier ones choose their spot before later ones
//     must:  it has to be seen now, so with no room at all it takes the spot that covers least. The rest wait
//     stack: it holds several cards, newest first, and the oldest are held back until there is room
//     own:   when there is no room it goes back to where the game puts it
//     small: it has a smaller form ([data-size=small] in clear.css)
(() => {
  const C = window.CONCORD; if (!C?.game || C.game === 'table') return;
  const MEET = ['#concordMeet', 'top', { must: 1 }], SLIP = ['#concordSlip', 'top'], VIEW = ['#concordView', 'bottom']; // VIEW: the name of a camera view (link/camera.js)
  const G = {
    vassalia: {
      keep: '.topbar,.rail,.turnctl,.mapctl,#councilStrip,#card,#drawer,#minimap,#watchBar,#counsel,#quiz',
      yields: '#drawer,#card', // in a narrow window an open panel can fill the page: then a notice may stand on the panel, never on a button outside it
      within: '#drawer button,#card button,#card .ch',
      notes: [MEET, ['#concordCouncil', 'left', { must: 1, small: 1 }], ['#toast', 'bottom', { must: 1 }], ['#race', 'top'], ['#herald', 'top', { stack: 1, small: 1 }], SLIP, ['#advise', 'left bottom'], VIEW],
    },
    agora: {
      keep: '#shop .card,#shopbar button,#bench .slot,#tools .btn,#tray,#tray .it,#tray .quick-items,#inspect,.logbox,#traits,#lobby,#floor .cap,#stats span,#strip .chipx,.top .btn,.top .back,.top .brand,#sky,#socrates,.hud3,.btn3,#readout,#concordBattleHud,#concordBattleBench,#concordBattleStanding,#concordBattleArm,#concordPlanCamera,#concordRecap,#battleCamera',
      // planning: your creatures stand on the near half of the board, so the far half is the open ground
      notes: [['#council', 'top', { own: 1 }], ['#sel', 'top', { own: 1 }], MEET, ['.at-tip', 'top'], ['#banner', 'top'], ['#toast', 'top'], ['.deed.ours', () => fighting() ? 'left bottom' : 'left top', { small: 1 }], SLIP, ['.deed.theirs', 'left top', { small: 1 }], VIEW],
      soft: () => fighting() ? null : [0, innerHeight * .44, innerWidth, innerHeight * .56],
    },
    yew: {
      keep: '#top,#stats span,#deploy,#tray,#cmd,#council,#gauge,#breath,.flank,#fp-tag,#fp-bar,#hand,#lanes,#fp-hint,#card .panel',
      notes: [MEET, ['#tutor', 'top', { must: 1 }], ['#toast', 'top'], SLIP, ['#who', 'bottom'], VIEW],
    },
  }[C.game];
  const fighting = () => !!document.querySelector('#arena3d.on');
  const GAP = 8, EDGE = 8;

  // Shown at all? A notice fading in counts from its first moment, so it never appears in the wrong place first.
  const there = e => { if (!e.isConnected || e.hidden || !e.offsetWidth && !e.getClientRects().length) return false; const s = getComputedStyle(e); return s.visibility !== 'hidden' || e.dataset.clear === 'wait'; };
  const going = e => !!e.dataset.clear && +getComputedStyle(e).opacity > .05; // on its way out, and still in sight
  const live = e => there(e) && (e.id === 'herald' ? e.children.length > 0 : e.id === 'banner' ? e.getAnimations().some(a => a.playState === 'running') : e.id === 'toast' && C.game !== 'yew' ? e.classList.contains('show') || going(e) : e.id === 'concordSlip' ? e.classList.contains('in') || going(e) : true);
  const hit = (a, b) => a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3];

  // The open ground: every largest empty rectangle left once the things to keep are taken out.
  function ground(taken) {
    let free = [[EDGE, EDGE, innerWidth - 2 * EDGE, innerHeight - 2 * EDGE]];
    for (const t of taken) {
      const next = [];
      for (const f of free) {
        if (!hit(f, t)) { next.push(f); continue; }
        const [x, y, w, h] = f, [a, b, c, d] = t;
        if (a - x > 90) next.push([x, y, a - x, h]); if (x + w - a - c > 90) next.push([a + c, y, x + w - a - c, h]);
        if (b - y > 30) next.push([x, y, w, b - y]); if (y + h - b - d > 30) next.push([x, b + d, w, y + h - b - d]);
      }
      free = next.filter((f, i) => !next.some((o, j) => j !== i && o[0] <= f[0] && o[1] <= f[1] && o[0] + o[2] >= f[0] + f[2] && o[1] + o[3] >= f[1] + f[3] && (j < i || o[2] * o[3] > f[2] * f[3])));
    }
    return free;
  }
  // (Vassalia's top bar has battlements hanging below it, painted over anything that stands there)
  const kept = (but, more) => {
    const out = [];
    for (const e of document.querySelectorAll(more ? G.keep + ',' + more : G.keep)) { if (!e.offsetWidth || !there(e) || but && e.matches(but)) continue; const b = e.getBoundingClientRect(), hang = e.matches('.topbar') ? Math.max(0, -parseFloat(getComputedStyle(e, '::before').bottom) || 0) * .8 : 0, r = { left: b.left, top: b.top, right: b.right, bottom: b.bottom + hang, width: b.width, height: b.height + hang }; if (r.width > 4 && r.height > 4 && r.right > 0 && r.bottom > 0 && r.left < innerWidth && r.top < innerHeight) out.push([r.left - GAP / 2, r.top - GAP / 2, r.width + GAP, r.height + GAP]); }
    // neighbours in a row or column count as one, which keeps the sums small
    for (let i = 0; i < out.length; i++) for (let j = i + 1; j < out.length; j++) {
      const a = out[i], b = out[j], row = Math.abs(a[1] - b[1]) < 3 && Math.abs(a[3] - b[3]) < 3 && a[0] <= b[0] + b[2] + 14 && b[0] <= a[0] + a[2] + 14, col = Math.abs(a[0] - b[0]) < 3 && Math.abs(a[2] - b[2]) < 3 && a[1] <= b[1] + b[3] + 14 && b[1] <= a[1] + a[3] + 14;
      if (!row && !col) continue;
      const x = Math.min(a[0], b[0]), y = Math.min(a[1], b[1]); out[i] = [x, y, Math.max(a[0] + a[2], b[0] + b[2]) - x, Math.max(a[1] + a[3], b[1] + b[3]) - y]; out.splice(j, 1); i = -1; break;
    }
    return out;
  };

  const set = (e, k, v) => { if (e.style.getPropertyValue(k) !== v) e.style.setProperty(k, v); };
  const mark = (e, k, v) => { if (e.dataset[k] !== v) { if (v === undefined) delete e.dataset[k]; else e.dataset[k] = v; } };
  const was = new WeakMap(); // where each one stands, so it does not hop about while you read it

  function stand(e, x, y) {
    const o = e.offsetParent && e.offsetParent !== document.body ? e.offsetParent.getBoundingClientRect() : { left: 0, top: 0 }, X = Math.round(x - o.left), Y = Math.round(y - o.top);
    set(e, '--cx', X + 'px'); set(e, '--cy', Y + 'px');
    const dx = e.offsetLeft - X, dy = e.offsetTop - Y; // a margin or border from another stylesheet: take it off again
    if (dx) set(e, '--cx', X - dx + 'px'); if (dy) set(e, '--cy', Y - dy + 'px');
  }
  function settle(e, want, taken, soft) {
    const put = (x, y, w, h) => { stand(e, x, y); was.set(e, { x, y, w, h, want, size: innerWidth + 'x' + innerHeight }); return [x - GAP / 2, y - GAP / 2, w + GAP, h + GAP]; };
    const old = was.get(e), full = Math.min(innerWidth - 2 * EDGE, 640);
    if (old && old.want === want && old.size === innerWidth + 'x' + innerHeight && e.dataset.clear === 'on') {
      const w = e.offsetWidth, h = e.offsetHeight, now = [old.x, old.y, w, h];
      if (Math.abs(w - old.w) < 3 && h <= old.h + 3 && !taken.some(t => hit(now, t)) && !(soft && hit(now, soft))) return put(old.x, old.y, w, h);
    }
    mark(e, 'clear', 'on'); set(e, '--cx', '0px'); set(e, '--cy', '0px'); set(e, '--cw', full + 'px');
    const W = e.offsetWidth, free = ground(taken); let best = null;
    const wantX = w => /left/.test(want) ? EDGE : (innerWidth - w) / 2, low = /bottom/.test(want);
    for (const f of free.sort((a, b) => b[2] - a[2])) {
      const cw = Math.min(full, f[2]); if (cw < Math.min(W, 200)) continue;
      set(e, '--cw', cw + 'px'); if(e.id==='concordCouncil') set(e,'--councilh',Math.max(88,Math.floor(f[3]))+'px'); const w = e.offsetWidth, h = e.offsetHeight; if (w > f[2] + 1 || h > f[3] + 1) continue;
      const x = Math.max(f[0], Math.min(f[0] + f[2] - w, wantX(w))), y = low ? f[1] + f[3] - h : f[1], s = soft && hit([x, y, w, h], soft) ? 600 : 0;
      const cost = Math.abs(x - wantX(w)) * .6 + (low ? innerHeight - y - h : y) + (W - w) * .5 + s;
      if (!best || cost < best.cost - .5) best = { cost, x, y, w, h, cw };
    }
    if (!best) return null;
    set(e, '--cw', best.cw + 'px'); if(e.id==='concordCouncil') set(e,'--councilh',best.h+'px'); return put(best.x, best.y, best.w, best.h);
  }
  // nowhere is quite free: the spot that covers the least
  function least(e, taken) {
    mark(e, 'clear', 'on'); set(e, '--cw', Math.min(innerWidth - 2 * EDGE, 640) + 'px'); const w = e.offsetWidth, h = e.offsetHeight; let best = null;
    for (let y = EDGE; y <= Math.max(EDGE, innerHeight - h - EDGE); y += 16) for (const x of [EDGE, (innerWidth - w) / 2, innerWidth - w - EDGE]) {
      const over = taken.reduce((n, t) => n + Math.max(0, Math.min(x + w, t[0] + t[2]) - Math.max(x, t[0])) * Math.max(0, Math.min(y + h, t[1] + t[3]) - Math.max(y, t[1])), 0); if (!best || over < best.over) best = { over, x, y };
    }
    stand(e, best.x, best.y); return [best.x, best.y, w, h];
  }
  let any = false;
  function clear() {
    const up = []; for (const [s, want, o = {}] of G.notes) for (const e of document.querySelectorAll(s)) if (live(e)) up.push([e, typeof want === 'function' ? want() : want, o]);
    any = up.length > 0; if (!any) return;
    const taken = kept(), soft = G.soft?.(), mine = [];
    for (const [e, want, o] of up) {
      if (e.matches('.deed.ours')) mark(e, 'size', fighting() ? undefined : 'small'); // the fight is over: it says its last word and gets out of the way
      const cards = o.stack ? [...e.children] : []; for (const c of cards) mark(c, 'held', undefined);
      let at = settle(e, want, taken, soft);
      if (!at && o.small && e.dataset.size !== 'small') { mark(e, 'size', 'small'); at = settle(e, want, taken, soft); }
      while (!at && cards.length > 1) { mark(cards.pop(), 'held', ''); at = settle(e, want, taken, soft); }
      if (!at && o.own) { mark(e, 'clear', undefined); const r = e.getBoundingClientRect(); taken.push([r.left, r.top, r.width, r.height]); continue; }
      // Compact council advice is optional and must never yield over province/drawer content.
      const compactCouncil = e.id === 'concordCouncil' && e.hasAttribute('data-compact');
      if (!at && o.must && !compactCouncil) at = G.yields && (settle(e, want, [...kept(G.yields, G.within), ...mine], soft) || settle(e, want, [...kept(G.yields), ...mine], soft)) || least(e, taken);
      if (!at) { mark(e, 'clear', 'wait'); continue; }
      taken.push(at); mine.push(at);
    }
  }
  C.clear = clear;
  let due = 0; const soon = () => { due ||= requestAnimationFrame(() => { due = 0; try { clear(); } catch (e) { console.error('Concord:', e); } }); };
  // Vassalia's small map shows which part of the big one you are looking at. With the flat map all in view it only covers a corner of it.
  function small() {
    const m = document.getElementById('minimap'); if (!m || typeof cv === 'undefined' || typeof V3 === 'undefined') return;
    const r = cv.getBoundingClientRect(), all = !V3.on && r.width > 0 && r.left > -2 && r.top > -2 && r.right < innerWidth + 2 && r.bottom < innerHeight + 2; if (m.classList.contains('allseen') !== all) m.classList.toggle('allseen', all);
  }
  document.addEventListener('DOMContentLoaded', () => {
    document.head.appendChild(Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL('link/clear.css', C.base).href }));
    new MutationObserver(soon).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ['class', 'hidden', 'open', 'data-screen'] });
    addEventListener('resize', soon); setInterval(() => { small(); if (any) soon(); }, 300); // panels that slide in have moved by then
    soon();
  });
})();
