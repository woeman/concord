// What another page may do with these battles. It asks nothing of anyone, and works the same when no one is there.
//   window.Yew.b        the battle itself, as in Yew: .phase, .wave, .result ('victory' or 'defeat')
//   window.Yew.short    this object. state() gives {id, phase, wave, waves, result, men, start, choice, calm, chests}
// Events on window: 'yew:wave' {wave}, 'yew:waveover' {wave}, 'yew:over' {won, ...state}, 'yew:leave'. The same are
// posted to the page this one sits in, as {yew: 'wave', ...}, when that page is on the same site.
export const shortLink = (() => {
  let b = null, was = {};
  const state = () => b && { id: b.data.id, phase: b.phase, wave: b.wave, waves: b.data.waves.length, result: b.result || null, choice: b.pick ?? null, calm: !!b.parted, chests: b.chests ? b.chests.filter(c => !c.gone).length : null,
    men: b.companies.reduce((n, c) => n + Math.max(0, c.men), 0), start: b.companies.reduce((n, c) => n + c.start, 0) };
  function tell(type, detail = {}) { dispatchEvent(new CustomEvent('yew:' + type, { detail })); if (parent !== window) parent.postMessage({ yew: type, ...detail }, location.origin); }
  function look() {
    const now = { phase: b.phase, wave: b.wave, result: b.result };
    if (now.phase === 'battle' && (was.phase !== 'battle' || was.wave !== now.wave)) tell('wave', { wave: now.wave });
    if (was.phase === 'battle' && now.phase === 'between') tell('waveover', { wave: now.wave });
    if (now.result && !was.result) tell('over', { won: now.result === 'victory', ...state() });
    was = now;
  }
  return {
    state,
    start(battle) { b = battle; window.Yew.short = this; document.title = `Yew • ${b.data.name}`; setInterval(look, 250); tell('ready'); },
    leave(dark) {
      if (!dispatchEvent(new CustomEvent('yew:leave', { cancelable: true, detail: state() }))) return;
      if (parent !== window) return parent.postMessage({ yew: 'leave', ...state() }, location.origin);
      dark(() => { location.href = new URL('../', window.GATE_HERE).href; });
    },
  };
})();
