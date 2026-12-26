// Concord inside Vassalia. This runs in the game's own page, after its scripts, and uses the game's own functions by name.
// It changes nothing on disk. What it adds to a game in play is kept in S.concord, inside that game's save.
(() => {
  const C = window.CONCORD; if (!C?.session || typeof S === 'undefined') return;
  const me = () => S.hi, live = () => !!(S && S.easy && S.hi >= 0 && !S.watched);
  const mark = () => (S.concord ||= { seen: {}, renown: 0, sight: 1, carry: null });
  const NAME = { F: 'Food', M: 'Materials', G: 'Gold' }, few = (n, w) => `${n} ${w}`;

  // ---------- the score: renown won in the other games counts at the end ----------
  const score = scoreOf;
  scoreOf = fi => { const s = score(fi), r = S.concord && fi === S.hi ? S.concord.renown || 0 : 0; return r ? { ...s, renown: r, total: s.total + r } : s; };

  // ---------- what happened here, told to the others ----------
  const at = p => ({ place: P[p].n, region: MAPD.reg[P[p].r], p });
  const whole = () => Object.keys(REGP).filter(r => REGP[r].every(q => S.pv[q].o === me()));
  function stand(extra = {}) {
    if (!live()) return;
    const rk = ranking(), i = rk.findIndex(x => x.i === me()), top = rk[0].s.total, mine = rk[i].s.total;
    C.stand({ map: S.map, name: MAPD.name, house: S.f[me()].name, round: S.round, of: S.maxRounds, place: i + 1, score: mine, lead: mine - (i ? top : rk[1]?.s.total || 0), mine: S.turn === me() && !S.over, sight: mark().sight, renown: mark().renown, over: S.over ? { won: rk[0].i === me() || S.over.fi === me(), type: S.over.type } : null, ...extra });
  }
  const claim = doClaim, build = doMarket, attack = doAttack;
  const regions = f => { const was = whole(), r = f(); for (const k of whole()) if (!was.includes(k) && !(mark().told ||= []).includes(k)) { mark().told.push(k); C.send('region', { region: MAPD.reg[k] }); } return r; };
  doClaim = (fi, p) => regions(() => { const ok = claim(fi, p); if (ok && live() && fi === me()) C.send('settled', at(p)); return ok; });
  doMarket = (fi, p) => { const ok = build(fi, p); if (ok && live() && fi === me()) C.send('market', at(p)); return ok; };
  doAttack = (fi, a, b) => regions(() => { const r = attack(fi, a, b); if (r?.won && live()) { if (fi === me()) C.send('stormed', at(b)); else if (r.def === me()) C.send('fell', at(b)); } return r; });

  // ---------- what the others send, landing at the start of your turn ----------
  const least = f => RES.reduce((a, r) => f.res[r] < f.res[a] ? r : a, 'F');
  // the lands along the Tigris, from the game's own flood list (Iraq); elsewhere the lands beside the most water would need a list
  const river = () => /Tigris/.test(EV?.dis?.[0] || '') ? EV.dis[1] : [];
  function land(x) {
    const f = S.f[me()], g = x.give, got = [];
    for (let n = g.goods || 0; n > 0; n--) { const r = least(f); f.res[r]++; got.push(r); }
    if (g.army) { const p = S.pv[f.cap].o === me() ? f.cap : ownList(me())[0]; if (p !== undefined) { S.pv[p].a += g.army; got.army = P[p].n; } }
    if (g.renown) mark().renown += g.renown;
    if (g.sight) mark().sight = Math.max(mark().carry === 'tablets' ? 1 : 0, Math.min(2, mark().sight + g.sight));
    if (g.flood) flood();
    if (x.link.quiet || g.flood) return;
    const sum = {}; for (const r of got) sum[r] = (sum[r] || 0) + 1;
    C.slip(x.say, [...Object.entries(sum).map(([r, n]) => few(n, NAME[r])), got.army && `1 army in ${got.army}`, g.renown && `${g.renown} renown`].filter(Boolean).join(', '), x.link.art);
  }
  // The river rises on everyone who farms it. The silt feeds them, then the water takes a share of what was stored:
  // you lose nothing you chose to carry out.
  function flood() {
    const on = river(); if (!on.length) return;
    const mine = on.filter(p => S.pv[p].o === me()), keep = mark().carry;
    S.f.forEach((f, i) => { if (f.alive) f.res.F += Math.min(2, on.filter(p => S.pv[p].o === i).length); });
    const f = S.f[me()]; let gain = Math.min(2, mine.length), lost = '';
    if (keep === 'grain') { f.res.F += 2; gain += 2; }
    if (mine.length && keep !== 'grain') { const r = RES.reduce((a, z) => f.res[z] > f.res[a] ? z : a, 'M'); if (f.res[r] > 3) { f.res[r]--; lost = `, less 1 ${NAME[r]}`; } }
    if (keep === 'people') { const p = mine.concat(ownList(me())).find(q => S.pv[q].o === me()); if (p !== undefined) S.pv[p].a++; lost += `, 1 army in ${P[p].n}`; }
    log(-1, `The Tigris rose over ${on.map(p => P[p].n).join(', ')}, and left good soil behind.`);
    C.slip(mine.length ? `The Tigris rises over ${P[mine[0]].n}` : 'The Tigris rises, away from your land', gain ? `${gain} Food in the silt${lost}` : lost.slice(2), 'wave');
  }
  const begin = beginTurn;
  beginTurn = () => {
    const t = begin();
    if (live() && S.turn === me() && !S.over) {
      const rk = ranking(), behind = rk[0].s.total - rk.find(x => x.i === me()).s.total >= 3;
      for (const x of C.post('vassalia', mark().seen, behind)) land(x);
      C.send('turn', { round: S.round, of: S.maxRounds });
      setTimeout(() => { stand(); ask(); }, 0);
    }
    return t;
  };

  // ---------- the question ----------
  // One philosopher asks one thing, once, before the second tide. Whichever answer you give is kept for the whole session.
  const ASK = { who: 'Ibn Sina', q: 'The water is at the door. What do you carry out first?', a: [
    ['grain', 'The grain', 'Each flood leaves you 2 more Food.'],
    ['tablets', 'The tablets', 'Your advisers never lose their light.'],
    ['people', 'The people', 'Each flood sends you 1 army.'] ] };
  function ask() {
    if (!live() || S.over || mark().carry || !river().length || S.turn !== me() || !C.others().includes('agora')) return;
    if ((C.standing('agora')?.stage || 0) < 2 && S.round < 3) return;
    if (document.getElementById('concordAsk') || modalOpen()) return;
    const d = document.body.appendChild(Object.assign(document.createElement('div'), { id: 'concordAsk' }));
    d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', ASK.q);
    d.innerHTML = `<style>#concordAsk{position:fixed;inset:0;z-index:2147482000;display:grid;place-items:center;background:radial-gradient(#0a1014aa,#05080bf2);font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif}
      #concordAsk .in{width:min(92vw,560px);padding:30px 30px 26px;text-align:center;color:#ecdfc0;animation:caIn .7s both}
      #concordAsk small{letter-spacing:.04em;color:#c9a65b;font-size:15px}#concordAsk h2{font:500 clamp(23px,4.4vw,31px)/1.25 inherit;font-family:inherit;margin:8px 0 24px;color:#f4e9cd;text-wrap:balance}
      #concordAsk .as{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}#concordAsk button{all:unset;box-sizing:border-box;cursor:pointer;padding:16px 12px;border:1px solid #c9a65b66;background:#141c22e6;color:#ecdfc0;transition:background .2s,border-color .2s}
      #concordAsk button:hover,#concordAsk button:focus-visible{background:#24333c;border-color:#e6c983}#concordAsk button:focus-visible{outline:2px solid #e6c983;outline-offset:3px}
      #concordAsk button b{display:block;font-size:19px;font-weight:600;margin-bottom:6px;color:#f4e9cd}#concordAsk button span{font-size:14.5px;line-height:1.35;color:#cbbd9b}
      @keyframes caIn{from{opacity:0;transform:translateY(14px)}}@media (max-width:480px){#concordAsk .as{grid-template-columns:1fr}}@media (prefers-reduced-motion:reduce){#concordAsk .in{animation:none}}</style>
      <div class="in"><small>${ASK.who} asks</small><h2>${ASK.q}</h2><div class="as">${ASK.a.map(([k, t, w]) => `<button data-k="${k}"><b>${t}</b><span>${w}</span></button>`).join('')}</div></div>`;
    d.addEventListener('keydown', e => { e.stopPropagation(); const i = '123'.indexOf(e.key); if (e.key && i >= 0) d.querySelectorAll('button')[i]?.click(); });
    d.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      mark().carry = b.dataset.k; if (b.dataset.k === 'tablets') mark().sight = Math.max(1, mark().sight);
      C.send('carried', { what: b.dataset.k }); save(); d.remove(); stand();
    });
    d.querySelector('button').focus({ preventScroll: true });
  }

  // ---------- the hint: as clear as the advisers' lamp ----------
  // 2, bright: the move and the reason. 1: the move, as the game gives it. 0, low: only what kind of move, and roughly where.
  // All three come from the same pick, so a low lamp is vaguer and never wrong.
  const hint = HINT.show;
  HINT.show = () => {
    if (!live() || !myTurn() || S.over) return hint();
    const s = mark().sight, h = HINT.pick(me());
    if (s === 1 || h.end && s === 0) return hint();
    if (s === 2) { hint(); return toast(h.t, 8000); }
    const where = h.p >= 0 ? MAPD.reg[P[h.p].r] : '';
    toast(/attack/i.test(h.t) && !/raise an army/.test(h.t) ? `The lamp is low. There is a fight worth having in ${where}.` : /market/.test(h.t) && !/settle/.test(h.t) ? `The lamp is low. Somewhere in ${where} would do well with a market.` : /settle/.test(h.t) ? `The lamp is low. There is good empty land in ${where}.` : `The lamp is low. A border in ${where} looks thin.`, 6000);
    SFX.play('click');
  };
  const lamp = () => {
    const b = document.getElementById('hintBtn'); if (!b || !S?.concord) return;
    b.dataset.lamp = S.concord.sight; b.title = ['The advisers’ lamp is low: hints are vague (H)', 'Show me a good move (H)', 'The advisers’ lamp is bright: hints give their reasons (H)'][S.concord.sight];
  };
  document.head.appendChild(Object.assign(document.createElement('style'), { textContent: `#hintBtn[data-lamp="2"]{box-shadow:0 0 0 1px #ffd98a,0 0 22px #ffb84a99}#hintBtn[data-lamp="0"]{filter:saturate(.35) brightness(.78)}` }));

  // ---------- the end ----------
  const end = finish;
  finish = () => {
    if (live()) { // anything still in the post counts before the scores are read
      const rk = ranking(), behind = rk[0].i !== me();
      for (const x of C.post('vassalia', mark().seen, behind)) if (x.give.renown) land(x);
    }
    const r = end();
    if (live() && !mark().ended) { mark().ended = 1; const k = ranking(); C.send('over', { won: k[0].i === me() || S.over?.fi === me(), place: k.findIndex(x => x.i === me()) + 1, score: scoreOf(me()).total }); }
    stand(); return r;
  };
  const draw = renderAll;
  let told = 0; renderAll = () => { draw(); lamp(); clearTimeout(told); told = setTimeout(stand, 120); };

  // the other games may finish after this one: renown still arrives, and can change who won
  C.on(() => {
    if (!live() || !S.over) return;
    const rows = C.post('vassalia', mark().seen, false).filter(x => x.give.renown);
    if (!rows.length) return;
    for (const x of rows) land(x);
    end(); stand();
  });

  // pick up a game left half way (play/door.js has seen the save)
  if (C.resume) setTimeout(() => EASY.resume(), 300);
  C.ready = true; C.ring('here');
})();
