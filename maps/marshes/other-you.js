// The Other You. In match 6 the last rival is you, holding the land you let go in match 1 (DESIGN.md, section 9).
// Loaded after link/vassalia.js. At the end of a match 1 game in Iraq it notes who held the three southern governorates. In the
// marshes it reads that note and gives the last rival one more territory in each governorate you did not hold. With no note, that
// is Basra and Maysan. It never takes land you or another house start with, or a key territory.
(() => {
  const NOTE = 'concord.remembers.south', SOUTH = { 'Dhi Qar': 'Dhi Qar', Maysan: 'Maysan', Basra: 'Basra' }, NAME = 'The Other You', C = typeof window !== 'undefined' && window.CONCORD;
  const read = () => { try { const o = JSON.parse(localStorage.getItem(NOTE)); return Array.isArray(o?.lost) ? o.lost.filter(g => SOUTH[g]) : null; } catch { return null; } };

  // ---------- match 1: remember ----------
  const match = (C && C.session_ && C.session_() || {}).n;
  if (typeof finish === 'function') { const was = finish; finish = function () {
    try { if (match === 1 && S && S.map === 'irq' && S.hi >= 0 && !S.watched) localStorage.setItem(NOTE, JSON.stringify({ lost: Object.keys(SOUTH).filter(g => { const p = P.findIndex(q => q.n === g); return p >= 0 && S.pv[p].o !== S.hi; }) })); } catch { /* no room to remember */ }
    return was.apply(this, arguments);
  }; }

  // ---------- match 6: meet yourself ----------
  if (typeof EMBLEM !== 'undefined') EMBLEM[NAME] = 'mirror';
  if (typeof HERALD !== 'undefined' && HERALD.H) HERALD.H[NAME] = ['#2b3840', 'chevron', 'star8']; // your own arms, with the colour gone
  const where = g => P.map((_, p) => p).filter(p => (P[p].a || '').endsWith('· ' + g));
  function meet(lost = read() || ['Maysan', 'Basra']) {
    if (!S || S.map !== 'ahw' || S.hi < 0 || !S.f[S.hi].human) return null;
    const j = S.f.length - 1; if (j === S.hi) return null; const f = S.f[j], got = [];
    const steps = from => { const d = P.map(() => 99), q = [from]; d[from] = 0; for (const a of q) for (const b of P[a].adj) if (d[b] > d[a] + 1) { d[b] = d[a] + 1; q.push(b); } return d; }, D = steps(f.cap), Y = steps(S.f[S.hi].cap);
    for (const g of lost) { const p = where(g).filter(p => S.pv[p].o < 0 && !isKey(p) && Y[p] > 2).sort((a, b) => D[a] - D[b] || Y[b] - Y[a])[0]; if (p === undefined) continue; Object.assign(S.pv[p], { o: j, a: 1, un: 0 }); got.push(p); }
    Object.assign(f, { name: NAME, col: '#5d7080', dk: '#222c34' }); S.otherYou = got; return got;
  }
  if (typeof EASY_RULES !== 'undefined') { const was = EASY_RULES.headStart; EASY_RULES.headStart = function () {
    const r = was.apply(this, arguments), g = meet(); // the last thing done before a quick game begins
    if (g && g.length && typeof log === 'function') log(S.f.length - 1, `${NAME} began with ${g.map(p => P[p].n).join(' and ')}: the south you let go.`);
    return r;
  }; }
  if (typeof window !== 'undefined') window.OTHER_YOU = { meet, read };
})();
