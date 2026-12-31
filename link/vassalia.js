// Concord inside Vassalia. This runs in the game's own page, after its scripts, and uses the game's own functions by name.
// It changes nothing on disk. What it adds to a game in play is kept in S.concord, inside that game's save.
(() => {
  const C = window.CONCORD; if (!C?.session || typeof S === 'undefined') return;
  const fx = () => S.concord?.fx || {};
  const me = () => S.hi, live = () => !!(S && S.easy && S.hi >= 0 && !S.watched);
  const mark = () => (S.concord ||= { seen: {}, renown: 0, sight: 1, run: 0, dim: 0, chairs: 0, wet: null, said: null, lost: [] });
  const NAME = { F: 'Food', M: 'Materials', G: 'Gold' };

  // ---------- the house you play ----------
  // Each place in Concord has its own house (shell/places.js). A quick game always starts as the map's first house, with a head
  // start tuned for it, so both are set as the game is made.
  const set = C.session_() || {}, make = newGame, headStart = EASY_RULES.headStart;
  let games = 0;
  newGame = o => {
    const h = MAPS[o.map]?.houses.find(x => x.name === set.house); let ours = h && o.map === set.map ? { ...o, fid: h.id } : o;
    // Explicit fresh linked Ur appointment, validated against the actual runtime roster. Never override a resumed save.
    const t = set.ministers, allowed = set.councilTrial === 1 && set.n === 1 && set.map === 'irq' && h && !C.resume && !set.watch && set.games?.includes('agora');
    if (allowed && t && !games) {
      const r = window.council('irq'), ts = ['hammurabi','abu-yusuf','abu-ubayd'], ms = ['castle','alex','alp'], cs = ['al-jazari','ibn-khaldun','al-jahiz'];
      if (ts.includes(t.treas) && r.treas.some(p=>p.k===t.treas&&!p.late) && ms.includes(t.marsh) && r.marsh.some(p=>p.id===t.marsh) && cs.includes(t.chan) && r.ch.some(p=>p.k===t.chan&&!p.late))
        ours = {...ours, treas:t.treas, marsh:t.marsh, chan:t.chan};
    }
    let r = make(ours);
    // the two rivals this session's cast puts on the land (link/cast.js). Vassalia draws one of two pairs, about evenly, so ask again until it is ours
    const cast = h && o.map === set.map && C.cast?.(); if (cast) for (let n = 0; n < 60 && !cast.land.every(id => S.f.some(f => f.fid === id)); n++) r = make(ours);
    if (games++) { S.concord = null; mark().seen = C.caughtUp(); } // played again: the last game's post is not for this one
    return r;
  };
  if (set.head !== undefined) EASY_RULES.headStart = () => headStart(set.head);

  // ---------- the score: renown won in the other games counts at the end ----------
  // An answer to the question can count too: holding on to key lands, or losing them.
  const score = scoreOf, KEYS = () => P.map((_, p) => p).filter(isKey);
  const held = () => (fx().bet && mark().court ? (mark().court === 1 ? 1 : -1) : 0) + (!fx().keys ? 0 : KEYS().filter(p => S.pv[p].o === me()).length - mark().lost.length);
  scoreOf = fi => { const s = score(fi), r = S.concord && fi === S.hi ? (S.concord.renown || 0) + held() : 0; return r ? { ...s, renown: r, total: s.total + r } : s; };

  // ---------- what happened here, told to the others ----------
  const seat = i => { const x = C.cast?.() && C.CAST[S.f[i]?.fid]; return x ? { id: S.f[i].fid, foe: x.the } : {}; }; // a rival who also sits at Agora's table
  const at = p => ({ place: P[p].n, region: MAPD.reg[P[p].r], p });
  const whole = () => Object.keys(REGP).filter(r => REGP[r].every(q => S.pv[q].o === me()));
  function stand(extra = {}) {
    if (!live()) return;
    const rk = ranking(), i = rk.findIndex(x => x.i === me()), top = rk[0].s.total, mine = rk[i].s.total;
    C.stand({ map: S.map, name: MAPD.name, house: S.f[me()].name, round: S.round, of: S.maxRounds, place: i + 1, score: mine, lead: mine - (i ? top : rk[1]?.s.total || 0), all: rk.map(x => [x.s.total, x.i === me() ? 1 : 0]), mine: S.turn === me() && !S.over, sight: mark().sight, renown: mark().renown, crown: !!S.crown && S.pv[S.crown.p].o === me(), crownAt: S.crown ? P[S.crown.p].n : '', crownOf: S.crown && S.pv[S.crown.p].o === rk[0].i ? COACH.the(S.f[rk[0].i].name) : '', crownWorth: S.crown?.v || 0, sealed: sealed(), said: mark().said, you: window.OTHER_YOU?.stand() || undefined, over: S.over && !sealed() ? { won: rk[0].i === me() || S.over.fi === me(), type: S.over.type } : null, rivals: C.cast?.() ? rk.map((x, n) => ({ id: S.f[x.i].fid, place: n + 1, score: x.s.total, alive: S.f[x.i].alive })).filter(x => C.CAST[x.id]) : undefined, ...extra });
  }
  const claim = doClaim, build = doMarket, attack = doAttack;
  const regions = f => { const was = whole(), r = f(); for (const k of whole()) if (!was.includes(k) && !(mark().told ||= []).includes(k)) { mark().told.push(k); C.send('region', { region: MAPD.reg[k] }); } return r; };
  doClaim = (fi, p) => regions(() => { const ok = claim(fi, p); if (ok && live() && fi === me()) { C.send('settled', at(p)); key(p); } return ok; });
  doMarket = (fi, p) => { const ok = build(fi, p); if (ok && live() && fi === me()) C.send('market', at(p)); return ok; };
  doAttack = (fi, a, b) => regions(() => { const r = attack(fi, a, b); if (r && live() && (fi === me() ? r.lostA : r.def === me() && r.lostD)) mark().hurt = 1; if (r?.won && live()) { if (fi === me()) { C.send('stormed', { ...at(b), ...seat(r.def) }); key(b); } else if (r.def === me()) { C.send('fell', at(b)); (mark().taken ||= []).push(b); if (isKey(b)) mark().lost.push(b); } } return r; });
  // the first time you hold each key land that was not yours at the start
  const key = p => { if (isKey(p) && !(mark().keys ||= []).includes(p)) { mark().keys.push(p); C.send('key', at(p)); } };

  // ---------- what the others send, landing at the start of your turn ----------
  const least = f => RES.reduce((a, r) => f.res[r] < f.res[a] ? r : a, 'F');
  const muster = n => { const p = S.pv[S.f[me()].cap].o === me() ? S.f[me()].cap : ownList(me())[0]; if (p !== undefined) S.pv[p].a += n; };
  const onLand = id => { const i = id ? S.f.findIndex(f => f.fid === id && f.alive) : -1; return i === me() ? -1 : i; };
  // several fights can be won or lost between two turns, and one of them is told: one against somebody with land here, if there was one
  const aim = (x, fresh) => { if (x.link.id !== 'lamp' && x.link.id !== 'theirs') return x; const e = fresh.findLast(e => e.type === x.e.type && onLand(e.id) >= 0); return e ? { ...x, e, say: x.link.say(e) } : x; };
  const noteAid=(x,say,gain)=>{if(x.e.from!=='agora'||!gain)return;const m=mark();if(m.aidReceipt?.round!==S.round||!m.aidReceipt.entries)m.aidReceipt={round:S.round,entries:[]};m.aidReceipt.entries.push({say,gain,art:x.link.art});};
  function land(x) {
    const f = S.f[me()], g = x.give, got = [];
    const rival = onLand(x.e.id);
    if (g.goods && mark().skip) { mark().skip = 0; return; } // the price of 'ask me when it is gone'
    const sum = {}; for (let n = g.goods || 0; n > 0; n--) { const r = least(f); f.res[r]++; sum[r] = (sum[r] || 0) + 1; }
    for (const [r, n] of Object.entries(sum)) got.push(`${n} ${NAME[r]}`);
    if (g.goods && rival >= 0) { const o = S.f[rival], r = RES.reduce((a, r) => o.res[r] > o.res[a] ? r : a, 'F'); if (o.res[r] > 0) { o.res[r]--; got.push(`${P[o.cap].n} loses 1 ${NAME[r]}`); } }
    if (g.unseat) { if (rival < 0) return; const o = S.f[rival], v = S.pv[o.cap]; (mark().hold ||= []).push(rival); if (v.o === rival && v.a > 1) { v.a--; got.push(`${P[o.cap].n} loses 1 army`); } got.push('Their next attack will not come'); }
    if (g.theirs) { const i = rival >= 0 ? rival : ranking().map(x => x.i).find(i => i !== me() && S.f[i].alive); if (i !== undefined) { const r = least(S.f[i]); S.f[i].res[r]++; got.push(`${S.f[i].name}: 1 ${NAME[r]}`); } }
    if (g.chair) { mark().chairs += g.chair; got.push('One rival attack will not come'); }
    if (x.link.id === 'laurels') mark().court = x.e.place;
    if (g.renown) { mark().renown += g.renown; got.push(`${g.renown} point${g.renown === 1 ? '' : 's'} at the end`); }
    if (g.flood) return flood(g.flood);
    if (g.guest) return welcome(g.guest, x);
    noteAid(x,x.say,got.join(', '));
    C.slip(x.say, got.join(', '), x.link.art, got.length ? C.receipts?.meta({...x,round:S.round},g.renown?'renown':g.chair||g.unseat?'chair':'received'):null);
  }
  // ---------- the guest: whoever you invited first at court, in a chair of their own (link/guests.js) ----------
  const guest = () => C.GUESTS[S?.concord?.guest], isGuest = x => !!guest()?.also.includes(x.name);
  function welcome(id, x) {
    const g = C.GUESTS[id]; if (!g) return; mark().guest = id;
    let say = isGuest(personOf(me(), 'ch')) ? `${g.name} already sits with you` : x.say;
    // nobody serves two houses: a rival's chancellor of the same name leaves, and someone with the same gift takes over if there is one
    const from = S.f.findIndex((f, i) => i !== me() && f.alive && isGuest(personOf(f, 'ch')));
    if (from >= 0) {
      const f = S.f[from], free = PHIL.filter(p => !isGuest(p) && !S.f.some(o => personOf(o, 'ch').k === p.k)), next = free.find(p => p.id === f.ch) || free.find(p => !p.late && !p.x);
      if (next) { f.ch = next.id; f.cp = next.k; say = `${g.name} leaves ${COACH.the(f.name)} for you`; }
    }
    noteAid(x,say,g.does);
    log(me(), `${say}. ${g.does}`); C.slip(say, g.does, x.link.art, C.receipts?.meta({...x,round:S.round},'guest'));
  }
  // Al-Farabi: a little gold for a city that trades. Ibn Sina: one of the fallen is back on their feet.
  function counselled() {
    const id = mark().guest, f = S.f[me()], hurt = mark().hurt; mark().hurt = 0;
    if (id === 'alfarabi') { const n = ownList(me()).filter(p => S.pv[p].mk).length; if (n >= 2) { f.res.G++; log(me(), 'Al-Farabi’s city brings in 1 Gold.'); } }
    if (id === 'ibnsina' && hurt) { muster(1); log(me(), 'Ibn Sina sends 1 army back to you, healed.'); }
  }
  const odds = bonuses; // Al-Ghazali: read by the dice, the odds you are shown and the rivals' own reckoning alike
  bonuses = (fi, to) => { const r = odds(fi, to); if (live() && mark().guest === 'alghazali' && fi !== me() && S.pv[to].o === me() && (isCap(to) || isKey(to))) r[1]++; return r; };
  const portrait = g => `<span class="medal"><img src="${new URL(`../Agora/art/h/${g.face}.webp`, C.base).href}" alt=""></span>`;
  const strip = renderCouncilStrip, house = renderTreasury;
  renderCouncilStrip = () => {
    strip(); const g = live() && guest(), el = document.getElementById('councilStrip'); if (!g || el.hidden) return;
    const mine = [...el.children].find((b, i) => i === 2 && isGuest(personOf(me(), 'ch')));
    if (mine) { mine.classList.add('cguest'); mine.title += ` · Guest of the court: ${g.does}`; return; }
    el.insertAdjacentHTML('beforeend', `<button class="cm cguest" data-act="opencouncil" title="Guest of the court: ${g.name} · ${g.does}">${portrait(g)}<span><em>Guest</em>${g.name}</span></button>`); fitDock();
  };
  renderTreasury = () => {
    house(); const g = live() && guest(); if (!g) return;
    document.querySelector('#treasury .council')?.insertAdjacentHTML('beforeend', `<div class="councilrow cguest">${portrait(g)}<div><span class="seat">Guest of the court</span><b>${g.name}</b><span class="ab">${g.ab}</span><span class="mut small">${g.does}</span></div></div>`);
  };

  // The water. Named lands pay nothing for one round, whoever holds them. Then it goes down, and the silt pays.
  const names = ps => ps.map(p => P[p].n).join(' and ');
  function flood(stage) {
    C.flood?.(stage); // seen in every window (link/flood.js)
    const ps = (C.TIDES[S.map]?.[stage] || []).map(n => P.findIndex(x => x.n === n)).filter(p => p >= 0); if (!ps.length) return;
    mark().wet = { ps, r: S.round };
    log(-1, `The water rose over ${names(ps)}.`); C.slip(`${names(ps)} ${ps.length > 1 ? 'are' : 'is'} under water`, `Pay${ps.length > 1 ? '' : 's'} nothing for a round`, 'wave');
    if (V3.on && V3.ring) for (const p of ps) V3.ring(p, '#5fc6e8', 4, 2.4);
    waves();
  }
  function ebb() {
    const w = mark().wet; if (!w || S.round <= w.r) return;
    for (const p of w.ps) if (S.pv[p].o >= 0) S.f[S.pv[p].o].res.F += 2;
    const extra = fx().flood || {}, own = S.f[me()]; own.res.F += extra.F || 0; if (extra.army) muster(extra.army);
    const mine = w.ps.filter(p => S.pv[p].o === me());
    mark().wet = null; log(-1, `The water left ${names(w.ps)}, and left silt behind.`);
    C.slip(`The water leaves ${names(w.ps)}`, [2 * mine.length + (extra.F || 0) ? `${2 * mine.length + (extra.F || 0)} Food` : '', extra.army ? '1 army' : ''].filter(Boolean).join(', '), 'wave'); waves();
  }
  const pay = produce; // land under water pays nobody: it is hidden from the roll for a moment, as unsettled land is
  produce = t => { const w = S.concord?.wet?.ps || [], was = w.map(p => S.pv[p].o); w.forEach(p => { S.pv[p].o = -1; }); const g = pay(t); w.forEach((p, i) => { S.pv[p].o = was[i]; }); return g; };
  // the water on the board, drawn over the land it covers
  let sea = null, going = 0; C.spotOf = p => spot(p);
  const spot = p => { if (V3.on) return V3.project ? V3.project(p, 1) : null; const c = $('#map').getBoundingClientRect(), w = $('#mapwrap').getBoundingClientRect(); return [c.left - w.left + (P[p].lx + .5) * Cpx, c.top - w.top + (P[p].ly + .5) * Cpx]; };
  function waves() {
    const w = S?.concord?.wet?.ps || []; sea?.remove(); sea = null; cancelAnimationFrame(going); if (!w.length) return;
    sea = document.createElement('div'); sea.id = 'concordSea'; sea.setAttribute('aria-hidden', 'true');
    sea.innerHTML = w.map(() => '<svg viewBox="-60 -34 120 68"><ellipse rx="58" ry="30" fill="#0d5f86" fill-opacity=".62"/><g fill="none" stroke="#c9f1ff" stroke-width="2.6" stroke-linecap="round"><path d="M-40-8q8-8 16 0t16 0 16 0 16 0 16 0"/><path d="M-46 5q8-8 16 0t16 0 16 0 16 0 16 0 12-3"/><path d="M-30 17q8-8 16 0t16 0 16 0"/></g></svg>').join('');
    $('#mapwrap').append(sea);
    const go = () => { going = requestAnimationFrame(go); w.forEach((p, i) => { const q = spot(p), e = sea.children[i]; e.style.display = q ? '' : 'none'; if (q) e.style.transform = `translate(${q[0].toFixed(1)}px,${q[1].toFixed(1)}px) translate(-50%,-50%)`; }); }; go();
  }
  // An empty chair at court: the rival with the most land beside yours lets one attack go. Kept until the rivals start raiding.
  // Someone from the cast who lost their seat holds back too, but only they do.
  const begun = EASY_RULES.turnBegun;
  EASY_RULES.turnBegun = fi => {
    begun(fi); if (!live() || fi === me() || !mark().chairs && !mark().hold?.length || S.round < DIFF.gentle.start) return;
    const beside = i => ownList(i).filter(p => P[p].adj.some(q => S.pv[q].o === me())).length, near = S.f.map((f, i) => i).filter(i => i !== me() && S.f[i].alive).sort((a, b) => beside(b) - beside(a))[0];
    const own = (mark().hold || []).indexOf(fi); if (!beside(fi) || own < 0 && (fi !== near || !mark().chairs)) return;
    if (own >= 0) mark().hold.splice(own, 1); else mark().chairs--; S.f[fi].bc.atk = 6; C.slip(`${S.f[fi].name} hold back`, 'An empty chair at court', 'chair');
  };

  // Match 1 has the Hint Council instead (council/): it starts at 1, Plain, which is all the help there is, and never goes under it.
  // 2 is Clear and 3 Far-sighted. Everywhere else 0 is low, 1 steady and 2 bright.
  const council = () => !!C.council && (set.n || 1) === 1, LEVEL = ['', 'Plain', 'Clear', 'Far-sighted'];
  const DIM = 0, RUN = 2; // the lamp: two fights lost in a row lower it a step, one won raises it
  function lampLight(fresh) {
    const m = mark(), was = m.sight; if (council()) return void counsel(fresh);
    for (const e of fresh) { if (e.type === 'won') { m.run = 0; m.sight = Math.min(2, m.sight + 1); } else if (e.type === 'lost' && ++m.run >= RUN) { m.run = 0; m.sight = Math.max(DIM, m.sight - 1); } }
    m.dim = m.sight ? 0 : m.dim + 1; if (m.dim > 2) { m.sight = 1; m.dim = 0; } // never low for more than two turns
    if (fx().bright) m.sight = 2;
    if (S.round <= 2 || fx().floor) m.sight = Math.max(1, m.sight);
    if (was !== m.sight && m.sight !== 1) C.slip(m.sight ? 'The lamp burns bright' : 'The lamp gutters', m.sight ? 'Hints give their reasons' : 'Hints are vaguer, never wrong', 'lamp');
  }
  function counsel(fresh) {
    const m = mark(), was = Math.max(1, m.sight), low = fx().floor ? 2 : 1; m.sight = was;
    for (const e of fresh) { if (e.type === 'won') { m.run = 0; m.sight = Math.min(3, m.sight + 1); } else if (e.type === 'lost' && ++m.run >= RUN) { m.run = 0; m.sight = Math.max(low, m.sight - 1); } }
    m.sight = Math.max(low, m.sight);
    if (m.sight !== was) C.slip(`Your council is ${LEVEL[m.sight].toLowerCase()}`, ['', 'The same advice, with less detail', m.sight > was ? 'Hints say what a move should earn' : 'No more forecasts for now', 'Hints forecast the rivals’ next turn'][m.sight], 'lamp');
  }
  const begin = beginTurn;
  beginTurn = () => {
    const t = begin();
    if (live() && S.turn === me() && !S.over) {
      mark().begun = S.round;
      const rk = ranking(), mine = rk.find(x => x.i === me()).s.total, lead = mine - rk.find(x => x.i !== me()).s.total;
      mark().last = mark().taken || []; mark().taken = [];
      ebb(); counselled();
      const post = C.post('vassalia', mark().seen, { behind: lead <= -3, lead });
      for (const x of post) land(aim(x, post.fresh));
      lampLight(post.fresh);
      const f = S.f[me()]; for (const [r, n] of Object.entries(fx().each || {})) f.res[r] = Math.max(0, f.res[r] + n);
      if (fx().trail && lead <= 0) f.res[least(f)]++;
      C.send('turn', { round: S.round, of: S.maxRounds });
      setTimeout(() => { stand(); ask(); }, 0);
    }
    return t;
  };

  // When two rivals took land from you in one round, the game's notice gives it all to the first of them. This names each one.
  const race = document.getElementById('race'), some = a => a.length < 3 ? a.join(' and ') : `${a.slice(0, 2).join(', ')} and ${a.length - 2} more`;
  if (race) new MutationObserver(() => {
    const b = race.querySelector('p > b'), by = {}; if (!b || b.dataset.told || !live() || race.className !== 'bad') return; b.dataset.told = 1;
    for (const p of new Set(mark().last || [])) if (S.pv[p].o >= 0 && S.pv[p].o !== me()) (by[S.pv[p].o] ||= []).push(P[p].n);
    const say = Object.entries(by).map(([o, ps]) => `${COACH.the(S.f[o].name)} took ${some(ps)}`); if (say.length > 1) b.textContent = `${say.join(', and ').replace(/^./, c => c.toUpperCase())}.`;
  }).observe(race, { childList: true });

  // ---------- meeting the court when the tide rises (link/meet.js) ----------
  // The turn that comes in with the tide does not begin until Agora has reached that stage. By then the rivals have moved and
  // your last turn is over, so there is nothing left undone here while you are over there.
  const stageDue = () => [2, 3, 4].find(s => C.meet.turnFor(s, S.maxRounds) === S.round) || 0;
  const early = () => {
    if (!live() || S.over || S.turn !== me() || mark().begun >= S.round) return null;
    const stage = stageDue(), a = C.standing('agora'); return stage && C.meet.joined() && (a.stage || 1) < stage && (mark().alone || 0) < stage ? { stage, now: a.round } : null;
  };
  const run = runTurn;
  runTurn = async () => {
    if (live() && !S.over && S.turn === me() && stageDue()) {
      const game = S; await C.meet.look();
      const waited = !!early(); if (waited) { renderHeader(); stand({ waits: true }); C.waits = true; }
      while (S === game && early()) {
        const h = early(), b = document.querySelector('.endturn span'); if (b) b.textContent = 'Waiting'; C.meet.show('Waiting for the tide', `Agora is at ${h.now || '1-1'}. The tide comes in at ${h.stage}-1.`, 'Don’t wait', () => { mark().alone = h.stage; });
        await new Promise(r => { const off = C.on(done), t = setTimeout(done, 700); function done() { off(); clearTimeout(t); r(); } });
      }
      // The court ended while you were over there. Its last page is playing, so this turn waits for you to come back and does
      // not begin behind it. It begins by itself after a while, so nobody can be left waiting.
      if (waited && S === game && C.standing('agora')?.over && !set.watch) {
        const until = Date.now() + 25000; let go = false; C.meet.hide();
        while (S === game && !go && !document.hasFocus() && Date.now() < until) { C.meet.show('The court has risen', `Turn ${S.round} of ${S.maxRounds} is yours.`, 'Begin', () => { go = true; }, true); await new Promise(r => setTimeout(r, 200)); }
      }
      C.waits = false; C.meet.hide(); if (S !== game) return;
    }
    return run();
  };

  // ---------- the question ----------
  // Asked once, past the middle of the game. It comes from a real thinker's own thought experiment, never in their voice, and
  // no answer is marked right. Each one asks for a different way of playing the rest.
  const ASK = C.ASKS[set.n] || C.ASKS[1];
  function ask() {
    if (!live() || S.over || mark().said || S.turn !== me() || S.round < Math.ceil(S.maxRounds / 2)) return;
    if (document.getElementById('concordAsk')) return;
    if (modalOpen()) return void setTimeout(ask, 1500);
    const d = document.body.appendChild(Object.assign(document.createElement('div'), { id: 'concordAsk' }));
    d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', ASK.q);
    d.innerHTML = `<style>
      @font-face{font-family:ConcordShow;src:url(${C.base}shell/fonts/forum-latin-400-normal.woff2) format("woff2")}@font-face{font-family:ConcordText;src:url(${C.base}shell/fonts/alegreya-sans-latin-400-normal.woff2) format("woff2")}
      #concordAsk{position:fixed;inset:0;z-index:2147482000;display:grid;place-items:center;overflow:auto;background:linear-gradient(#05080be0,#071c2aed 60%,#0b4a68f2);font:19px/1.35 ConcordText,"Gill Sans",sans-serif}
      #concordAsk::before{content:"";position:absolute;inset:auto 0 0;height:34%;background:repeating-radial-gradient(120% 60px at 50% 0,#7fd0e62e 0 2px,#0000 3px 26px);animation:caRise 9s ease-in-out infinite alternate;pointer-events:none}
      #concordAsk .in{position:relative;width:min(92vw,820px);padding:24px 0;text-align:center;color:#f6e6c8;animation:caIn .9s cubic-bezier(.2,.8,.2,1) both}
      #concordAsk small{color:#e6b566;font-size:20px}#concordAsk h2{font:400 clamp(32px,5.4vw,52px)/1.1 ConcordShow,Palatino,serif;margin:10px 0 34px;color:#fff3da;text-wrap:balance}
      #concordAsk .as{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
      #concordAsk button{all:unset;box-sizing:border-box;cursor:pointer;padding:24px 18px 26px;border-radius:5px;color:#3a2416;background:linear-gradient(160deg,#d8b288,#b58a60);box-shadow:inset 0 2px 1px #ffe9c8aa,inset 0 -3px 5px #5a37207a,0 12px 28px #0009;transition:transform .2s,filter .2s}
      #concordAsk button:hover,#concordAsk button:focus-visible{transform:translateY(-4px);filter:brightness(1.12)}#concordAsk button:focus-visible{outline:3px solid #7fd0e6;outline-offset:4px}
      #concordAsk button b{display:block;font:400 28px/1.05 ConcordShow,Palatino,serif;margin-bottom:10px;color:#24140b;text-shadow:0 1px 0 #ffe9c880}
      html[data-look] #concordAsk button b{color:inherit;text-shadow:none}
      @keyframes caIn{from{opacity:0;transform:translateY(20px)}}@keyframes caRise{from{transform:translateY(34%)}}
      @media (max-width:560px){#concordAsk .as{grid-template-columns:1fr;gap:10px}#concordAsk button{padding:14px}#concordAsk h2{margin-bottom:20px}}@media (prefers-reduced-motion:reduce){#concordAsk *,#concordAsk::before{animation:none!important;transition:none!important}}</style>
      <div class="in"><small>${ASK.who}</small><h2>${ASK.q}</h2><div class="as">${ASK.a.map(([k, t, w]) => `<button data-k="${k}"><b>${t}</b>${w}</button>`).join('')}</div></div>`;
    d.addEventListener('keydown', e => { e.stopPropagation(); const i = '123'.indexOf(e.key); if (e.key && i >= 0) d.querySelectorAll('button')[i]?.click(); });
    d.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      const k = b.dataset.k, x = ASK.a.find(a => a[0] === k)[3], now = x.now || {}, f = S.f[me()];
      Object.assign(mark(), { said: k, fx: x, skip: x.skip || 0 }); if (x.bright) mark().sight = 2; if (x.floor) mark().sight = Math.max(council() ? 2 : 1, mark().sight);
      if (now.F) f.res.F += now.F; if (now.army) muster(now.army);
      C.send('answered', { what: k, part: now.part || 0, lost: x.lost || 0 }); EASY.save(); d.remove(); renderAll();
    });
    d.querySelector('button').focus({ preventScroll: true });
  }

  // ---------- the hint: as clear as the advisers' lamp ----------
  // 2, bright: the move and the reason. 1: the move, as the game gives it. 0, low: only what kind of move, and roughly where.
  // All three come from the same pick, so a low lamp is vaguer and never wrong.
  const hint = HINT.show;
  HINT.show = () => {
    if (!live() || !myTurn() || S.over) return hint();
    if (council()) return C.council.preferred?.() === 'quick' ? hint() : C.council.open(hint); // the old hint is one press away inside it
    const m = mark(), h = HINT.pick(me()), near = p => p >= 0 && (p === S.f[me()].cap || S.crown?.p === p), s = m.sight || (/raise an army/.test(h.t) && near(h.p) ? 1 : 0);
    if (s === 1 || h.end && s === 0) return hint();
    if (s === 2) { hint(); return toast(h.t, 8000); }
    const where = h.p >= 0 ? MAPD.reg[P[h.p].r] : '';
    toast(/attack/i.test(h.t) && !/raise an army/.test(h.t) ? `The lamp is low. There is a fight worth having in ${where}.` : /market/.test(h.t) && !/settle/.test(h.t) ? `The lamp is low. Somewhere in ${where} would do well with a market.` : /settle/.test(h.t) ? `The lamp is low. There is good empty land in ${where}.` : `The lamp is low. A border in ${where} looks thin.`, 6000);
    SFX.play('click');
  };
  const lamp = () => {
    const b = document.getElementById('hintBtn'); if (!b || !S?.concord) return;
    if (council()) { C.council.modeButton?.(b); const n = Math.max(1, S.concord.sight); b.dataset.lamp = n > 1 ? 2 : 1; b.title = C.council.preferred?.()==='quick'?'Free quick hint (H)':`Ask your council (H). It is ${LEVEL[n].toLowerCase()}`; b.setAttribute('aria-expanded', C.council.shown()); return void C.council.again(); }
    b.dataset.lamp = S.concord.sight; b.title = ['The advisers’ lamp is low: hints are vague (H)', 'Show me a good move (H)', 'The advisers’ lamp is bright: hints give their reasons (H)'][S.concord.sight];
  };
  document.head.appendChild(Object.assign(document.createElement('style'), { textContent: `#concordSea{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:2}#concordSea svg{position:absolute;left:0;top:0;width:74px;animation:caSea 3.4s ease-in-out infinite alternate}@keyframes caSea{from{opacity:.72}to{opacity:1}}@media (prefers-reduced-motion:reduce){#concordSea svg{animation:none}}
  #councilStrip .cguest,#treasury .cguest{position:relative}.cguest .medal{box-shadow:0 0 0 2px #7fd0e6,0 0 14px #2e93b0aa!important;overflow:hidden;border-radius:50%}.cguest .medal img{width:100%;height:100%;object-fit:cover;display:block}#treasury .councilrow.cguest>.medal{width:56px;height:56px}
  #hintBtn[data-lamp="2"]{box-shadow:0 0 0 1px #ffd98a,0 0 22px #ffb84a99}#hintBtn[data-lamp="0"]{filter:saturate(.35) brightness(.78)}
  /* in a window under 860 px the game means its turn buttons to sit at the top, but a later rule stretches them down the board */
  @media (max-width:860px){html[data-campaign] .turnctl{bottom:auto}}
  /* starting another game from here would leave the session, so Concord's own way back is the only one */
  #over .btns{display:none!important}
  /* half a laptop screen is too narrow for the map's name as well as the goods and the points */
  @media (max-width:1000px){.topbar .brand>div{display:none}}` }));

  // ---------- the end ----------
  // If the court is still sitting when the last round is over, the score waits under a seal, because the court's points belong
  // in it. It opens by itself when Agora ends. It can be broken early: the court then counts as it stands at that moment.
  const end = finish;
  const sealed = () => { const a = C.standing('agora'); return live() && S.over?.type === 'rounds' && C.others().includes('agora') && !mark().ended && !mark().broke && !!a && !a.over; };
  function seal() {
    busy = false; EASY.save(); renderAll(); stand();
    if (document.getElementById('concordSeal')) return;
    const rk = ranking(), i = rk.findIndex(x => x.i === me()), mine = rk[i].s.total, top = rk[0].s.total, by = i ? top - mine : mine - (rk[1]?.s.total || 0), n = k => `${k} point${k === 1 ? '' : 's'}`;
    const d = document.body.appendChild(Object.assign(document.createElement('div'), { id: 'concordSeal' })); d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'The count is sealed');
    d.innerHTML = `<style>#concordSeal{position:fixed;inset:0;z-index:2147481000;display:grid;place-items:center;overflow:auto;background:radial-gradient(#1c120cd9,#0a0705f2);font:19px/1.4 ConcordText,"Gill Sans",sans-serif;color:#f6e6c8;text-align:center}
      @font-face{font-family:ConcordShow;src:url(${C.base}shell/fonts/forum-latin-400-normal.woff2) format("woff2")}@font-face{font-family:ConcordText;src:url(${C.base}shell/fonts/alegreya-sans-latin-400-normal.woff2) format("woff2")}
      #concordSeal .in{width:min(88vw,460px);padding:24px 0}#concordSeal svg{width:92px;filter:drop-shadow(0 8px 14px #0009)}#concordSeal h2{font:400 clamp(32px,5vw,46px)/1.1 ConcordShow,Palatino,serif;margin:16px 0 12px;color:#fff3da}#concordSeal p{margin:0 0 10px;text-wrap:balance}
      #concordSeal .seal-actions{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:18px}#concordSeal button{all:unset;box-sizing:border-box;cursor:pointer;padding:12px 18px;min-height:44px;color:#7fd0e6;border-radius:4px}#concordSeal button[data-continue]{background:#d8b288;color:#24140b;font-weight:700;border:1px solid #f2d4a1}#concordSeal button:hover{text-decoration:underline}#concordSeal button:focus-visible{outline:3px solid #7fd0e6;outline-offset:2px}</style>
      <div class="in"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 4c9 0 12 6 20 9s15 3 19 11 1 14 3 23 6 13 2 21-12 9-18 15-8 13-17 13-13-5-22-5-15 3-22-3-6-13-9-21-7-13-4-22 10-11 15-18S26 4 35 5s8-1 15-1z" fill="#9b2f1f"/><circle cx="50" cy="49" r="29" fill="none" stroke="#6d1c11" stroke-width="3"/><path d="M50 27l5 13 13-5-5 13 13 5-13 5 5 13-13-5-5 13-5-13-13 5 5-13-13-5 13-5-5-13 13 5z" fill="#c4523c" stroke="#6d1c11" stroke-width="1.5"/></svg>
      <h2>The count is sealed</h2><p>${by ? `You are ${n(by)} ${i ? 'behind' : 'ahead'}.` : 'It is level.'} The court is still sitting, and it can add up to 2.</p><p>Finish in Agora and the seal opens.</p><div class="seal-actions"><button type="button" data-continue>Continue in Agora</button><button type="button" data-break>Break it now</button></div></div>`;
    d.querySelector('[data-continue]').onclick = () => { const i = (C.session_()?.games || []).indexOf('agora'); if (i >= 0) C.ring({ key: 'Digit' + (i + 1) }); };
    d.querySelector('[data-break]').onclick = () => {
      const a = C.standing('agora') || {}, got = [0, 2, 1, 1][a.rank] || 0; mark().broke = 1; mark().court = a.rank || 0; mark().renown += got;
      if (got) C.slip('The court as it stands', `${n(got)} at the end`, 'laurel'); finish();
    };
  }
  finish = () => {
    if (live()) { // anything still in the post counts before the scores are read
      for (const x of C.post('vassalia', mark().seen)) if (x.give.renown) land(x);
    }
    if (sealed()) return seal();
    document.getElementById('concordSeal')?.remove();
    const r = end();
    if (live() && !mark().ended) { mark().ended = 1; const k = ranking(); C.send('over', { won: k[0].i === me() || S.over?.fi === me(), place: k.findIndex(x => x.i === me()) + 1, score: scoreOf(me()).total }); waves(); }
    keep(); stand(); return r;
  };
  // the game clears its save when it ends; while another game in the session is still going, the result is kept so that
  // coming back finds it and not a new campaign
  const keep = () => { if (live() && S.over && C.others().some(g => !C.standing(g)?.over)) EASY.save(); };
  const draw = renderAll;
  // the first time you hold the crown, say what it does over there: it is worth fighting for twice
  const crowned = () => { if (live() && S.crown && S.pv[S.crown.p].o === me() && !mark().crowned && C.others().includes('agora') && !C.standing('agora')?.over) { mark().crowned = 1; C.slip('You hold the crown', 'A free look at every Agora shop', 'crown'); } };
  let told = 0; renderAll = () => { draw(); lamp(); crowned(); clearTimeout(told); told = setTimeout(stand, 120); };

  // the other games may finish after this one: renown still arrives, and can change who won
  C.on(() => {
    if (!live() || !S.over) return;
    const rows = C.post('vassalia', mark().seen).filter(x => x.give.renown);
    if (mark().broke) return; // the seal was broken: the court has been counted
    for (const x of rows) land(x);
    if (rows.length || document.getElementById('concordSeal') && !sealed()) { if (mark().ended) { end(); stand(); } else finish(); }
  });

  // ---------- opening the match ----------
  // Once, when the map's models are here, so the board is built once and not twice. If they are slow it opens without them, and
  // the game builds the board again when they come. The game's own menu is skipped (link/straight.js).
  const setup = EASY_RULES.setup; EASY_RULES.setup = (...a) => { const r = setup(...a); C.open3d?.(); return r; };
  const cry = herald; herald = (...a) => C.lifted(() => cry(...a)); // news waits until there is someone to read it
  const pickUp = () => { // a game left half way (play/door.js has seen the save)
    // the game will not open a match whose rounds are over, so that part is lifted out while it opens, then put back
    const slot = 'vassalia.easy.v1', o = JSON.parse(localStorage.getItem(slot)), over = o.over;
    if (over) { o.over = null; localStorage.setItem(slot, JSON.stringify(o)); }
    EASY.resume(); waves(); if (!over) return void C.lifted(() => setTimeout(ask, 1500));
    S.over = over; EASY.save(); finish(); keep();
  };
  const play = C.play, models = play && typeof MODELS3D !== 'undefined' && V3.ok ? MODELS3D.need(play.map) : null;
  if (play) Promise.race([Promise.resolve(models).catch(() => {}), new Promise(r => setTimeout(r, 12000))]).then(() => C.resume ? pickUp() : EASY.start(play.map, play.watch));
  C.ready = true; C.ring('here');
})();
