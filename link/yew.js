// Concord inside Yew. Yew hands out its battle as window.Yew.b, so nothing in the game needs wrapping: this looks at the
// battle four times a second, tells the others what changed, and lands what they sent between waves, never during one.
(() => {
  const C = window.CONCORD; if (!C?.session) return;
  let b = null, was = null, slow = 0;
  const lines = () => b.companies.filter(c => !c.household && c.men > 0).length;
  const mark = () => (b.concord ||= { seen: {} });
  function stand() { C.stand({ name: b.data.name, wave: Math.max(1, Math.min(b.wave + 1, b.data.waves.length)), of: b.data.waves.length, phase: b.phase, over: b.phase === 'over' ? { won: b.result === 'victory' } : null }); }

  const coin = n => `${n} ${b.data.id === 'ishtar' ? 'bricks' : 'crowns'}`;
  function land() {
    if (!['deploy', 'between'].includes(b.phase)) return;
    for (const x of C.post('yew', mark().seen)) {
      const g = x.give, got = [];
      if (g.crowns) { b.gold += g.crowns; got.push(coin(g.crowns)); }
      if (g.stakes) { if (b.stakeTotal) { b.stakeTotal += g.stakes; got.push(`${g.stakes} stakes`); } else { b.gold += 5; got.push(coin(5)); } }
      if (g.heart) { const c = b.companies.filter(c => c.men > 0).sort((p, q) => p.morale - q.morale)[0]; if (c) { c.morale = 1; c.stamina = Math.max(c.stamina, 100); } b.gold += 5; got.push(coin(5)); }
      if (g.course && !window.Yew.gate?.gift(g.course)) { b.gold += 10; got.push(coin(10)); }
      C.slip(x.say, got.join(', '), x.link.art);
    }
  }
  setInterval(() => {
    const now = window.Yew?.b; if (!now) return;
    if (now !== b) { b = now; was = { phase: b.phase, wave: b.wave, lines: 0 }; stand(); }
    if (b.phase === 'battle' && was.phase !== 'battle') { was.lines = lines(); C.send('wave', { wave: b.wave + 1 }); }
    if (was.phase === 'battle' && b.phase !== 'battle') {
      const held = b.phase === 'between' || b.result === 'victory';
      if (held) { C.send('held', { wave: b.wave + 1 }); if (lines() >= was.lines) C.send('whole', { wave: b.wave + 1 }); }
      if (b.phase === 'over') C.send('over', { won: b.result === 'victory' });
    }
    if (b.phase !== was.phase || b.wave !== was.wave || ++slow > 12) { slow = 0; stand(); }
    was.phase = b.phase; was.wave = b.wave;
    land();
  }, 250);
  // A wave runs in real time. Look away in the middle of one and it waits for you, on the game's own pause card.
  addEventListener('blur', () => setTimeout(() => { if (!document.hasFocus() && b?.phase === 'battle' && document.getElementById('card')?.hidden) document.getElementById('pause-btn')?.click(); }, 150));
  C.ready = true; C.ring('here');
})();
