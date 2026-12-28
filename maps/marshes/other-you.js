// The Other You. In the last match the last rival is the one who made every choice you did not (DESIGN.md, section 9).
// Loaded after js/easy-rules.js. At the end of a match 1 game in Iraq it keeps a short note: which southern governorates you let go,
// what you carried out of Ur, and whether the land was yours. In the marshes it reads the note. Each governorate you let go gives the
// last rival a territory there. If you held Basra or Maysan they have more men instead, and if you held both they
// start with a stretch of open marsh, so a good match 1 meets a rival as strong as a poor one does (build/other-you.test.mjs). With no note it is as if you had
// let Basra and Maysan go. It never takes land you or another house start with, or a key territory.
// It works on two boards: the southern marshes, and Babylon when that is match 10, the finale of the ten encounters. In Babylon each
// southern governorate you let go gives them a town on the road north from it. Babylon as match 5 is left alone.
(() => {
  const NOTE = 'concord.remembers.south', SOUTH = { 'Dhi Qar': 'Dhi Qar', Maysan: 'Maysan', Basra: 'Basra' }, NAME = 'The Other You', C = typeof window !== 'undefined' && window.CONCORD;
  const note = () => { try { const o = JSON.parse(localStorage.getItem(NOTE)); return Array.isArray(o?.lost) ? { ...o, lost: o.lost.filter(g => SOUTH[g]) } : null; } catch { return null; } };
  const read = () => note()?.lost || null, list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a.at(-1), own = p => S.otherYou?.from[p] || P[p].a.split('· ').pop();

  // ---------- match 1: remember ----------
  const match = (C && C.session_ && C.session_() || {}).n, NORTH = { 'Dhi Qar': 'Diwaniyah', Maysan: 'Kut', Basra: 'Numaniyah' };
  if (typeof finish === 'function') { const was = finish; finish = function () {
    try { if (match === 1 && S && S.map === 'irq' && S.hi >= 0 && !S.watched) localStorage.setItem(NOTE, JSON.stringify({ lost: Object.keys(SOUTH).filter(g => { const p = P.findIndex(q => q.n === g); return p >= 0 && S.pv[p].o !== S.hi; }), said: S.concord?.said || null, won: ranking()[0].i === S.hi })); } catch { /* no room to remember */ }
    return was.apply(this, arguments);
  }; }

  // ---------- match 6: meet yourself ----------
  if (typeof EMBLEM !== 'undefined') EMBLEM[NAME] = 'mirror';
  if (typeof HERALD !== 'undefined' && HERALD.H) HERALD.H[NAME] = ['#2b3840', 'chevron', 'star8']; // your own arms, with the colour gone
  const last = () => S.map === 'ahw' || S.map === 'bab' && match === 10, where = g => P.map((_, p) => p).filter(p => S.map === 'bab' ? P[p].n === NORTH[g] : (P[p].a || '').endsWith('· ' + g));
  function meet(lost = read() || ['Maysan', 'Basra']) {
    if (!S || !last() || S.hi < 0 || !S.f[S.hi].human) return null;
    const j = S.f.length - 1; if (j === S.hi) return null; const f = S.f[j], got = [], from = {};
    const steps = from => { const d = P.map(() => 99), q = [from]; d[from] = 0; for (const a of q) for (const b of P[a].adj) if (d[b] > d[a] + 1) { d[b] = d[a] + 1; q.push(b); } return d; }, D = steps(f.cap), Y = steps(S.f[S.hi].cap);
    const open = a => a.filter(p => S.pv[p].o < 0 && !isKey(p) && Y[p] > 2).sort((a, b) => D[a] - D[b] || Y[b] - Y[a])[0], take = p => { if (p !== undefined) { Object.assign(S.pv[p], { o: j, a: 1, un: 0 }); got.push(p); } };
    for (const g of lost) { const p = open(where(g)) ?? (S.map === 'bab' ? open(P.map((_, p) => p)) : undefined); take(p); if (p !== undefined) from[p] = g; } // if someone already stands in that town of Babylon's, the next one along
    const near = lost.filter(g => g !== 'Dhi Qar').length; // Dhi Qar is a long way from them, so on its own it is little help
    if (!near) take(open(P.map((_, p) => p))); // you held Basra and Maysan, so they had to start somewhere else
    S.pv[f.cap].a += 3 - near;
    Object.assign(f, { name: NAME, col: '#5d7080', dk: '#222c34' }); S.otherYou = { j, got, from, lost, back: [], said: note()?.said || null, known: !!note() }; return got;
  }
  if (typeof EASY_RULES !== 'undefined') { const was = EASY_RULES.headStart; EASY_RULES.headStart = function () {
    const r = was.apply(this, arguments), g = meet(); // the last thing done before a quick game begins
    if (g && typeof addEventListener === 'function') { const [say, why] = told(); if (typeof log === 'function') log(S.f.length - 1, `${say}. ${why}.`); addEventListener('pointerdown', () => setTimeout(() => window.CONCORD?.slip?.(say, why, 'seal'), 900), { once: true }); } // at the first touch: until then the goals may be standing in front
    return r;
  }; }
  // why they stand where they do, in two short lines
  function told() {
    const o = S.otherYou, at = list(o.got.map(p => P[p].n));
    return [`${NAME} ${at ? `holds ${at}` : 'is here'}`, !o.known ? `They kept ${list(o.lost)}` : o.lost.length ? `The first time, you let ${list(o.lost)} go. They did not${S.map === 'bab' ? ', and they have come north' : ''}` : 'The first time, you kept the south. They had to start again, with more men'];
  }
  // taking back the land you let go is worth a word
  if (typeof doAttack === 'function') { const was = doAttack; doAttack = function (fi, a, b) {
    const r = was.apply(this, arguments), o = S && S.otherYou;
    if (r?.won && o?.got && fi === S.hi && o.got.includes(b) && !o.back.includes(b)) { o.back.push(b); const g = own(b); if (o.known && o.lost.includes(g)) setTimeout(() => window.CONCORD?.slip?.(`${P[b].n} is yours`, `You let ${g} go once`, 'seal'), 600); }
    return r;
  }; }
  // how it stands with them, for the last page
  const stand = () => { const o = S && S.otherYou; if (!o?.got) return null; const rk = ranking(), i = rk.findIndex(x => x.i === o.j); return { place: i + 1, of: rk.length, score: rk[i]?.s.total, lost: o.lost, back: [...new Set(o.back.filter(p => S.pv[p].o === S.hi).map(own))], known: o.known, said: o.said }; };
  if (typeof window !== 'undefined') window.OTHER_YOU = { meet, read, told, stand };
})();
