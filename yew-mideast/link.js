// What another page may do with this battle. It asks nothing of anyone, and works the same when no one is there.
//   window.Yew.b          the battle itself, as in Yew: .phase, .wave, .result ('victory' or 'defeat')
//   window.Yew.gate       this object
//   gate.gift('lions')    a course finished in another game: 'lions', 'bulls' or 'dragons'. Safe at any time, once each.
//   gate.state()          {phase, wave, waves, result, courses, sluices, melted, men, start, choice}
// Events on window: 'yew:wave' {wave}, 'yew:waveover' {wave, courses}, 'yew:over' {won, ...state}, 'yew:leave'. The same
// are posted to the page this one sits in, as {yew: 'wave', ...}, when that page is on the same site.
export const gateLink = (() => {
  let b = null, was = {};
  const state = () => b && { phase: b.phase, wave: b.wave, waves: b.data.waves.length, result: b.result || null, courses: [...(b.laid || [])], sluices: b.sluices || 0, melted: b.melted || 0,
    men: b.companies.reduce((n, c) => n + Math.max(0, c.men), 0), start: b.companies.reduce((n, c) => n + c.start, 0), choice: b.chosen?.carry ?? null };
  function tell(type, detail = {}) {
    dispatchEvent(new CustomEvent('yew:' + type, { detail }));
    if (parent !== window) parent.postMessage({ yew: type, ...detail }, location.origin);
  }
  function look() {
    const now = { phase: b.phase, wave: b.wave, result: b.result };
    if (now.phase === 'battle' && (was.phase !== 'battle' || was.wave !== now.wave)) tell('wave', { wave: now.wave });
    if (was.phase === 'battle' && now.phase === 'between') tell('waveover', { wave: now.wave, courses: [...(b.laid || [])] });
    if (now.result && !was.result) tell('over', { won: now.result === 'victory', ...state() });
    was = now;
  }
  return {
    state,
    start(battle) { b = battle; b.gifts ||= []; window.Yew.gate = this; for (const id of (new URLSearchParams(location.search).get('gifts') || '').split(',')) this.gift(id); setInterval(look, 250); tell('ready'); },
    gift(id) { if (!['lions', 'bulls', 'dragons'].includes(id) || b.gifts.includes(id)) return false; b.gifts.push(id); return true; },
    // Leaving goes to whoever is listening, or back to Concord's front page.
    leave(dark) {
      const e = new CustomEvent('yew:leave', { cancelable: true, detail: state() });
      if (!dispatchEvent(e)) return;
      if (parent !== window) return parent.postMessage({ yew: 'leave', ...state() }, location.origin);
      dark(() => { location.href = new URL('../', window.GATE_HERE).href; });
    },
  };
})();
