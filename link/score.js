// One music for all the games: Vassalia's. Vassalia, Agora and Yew each used to play their own, so two or three pieces could sound
// at once. Now their own players are kept silent (link/score-vassalia.js, score-agora.mjs, score-yew.mjs) and this plays instead.
// Every window of the browser runs it, and a lock lets only one of them play. If that window is closed or hidden, another picks the
// same piece up where it was. Off is off everywhere, and so is the loudness: the settings of all three games turn the same knob.
//   CONCORD.score.set({on, vol})   a player changed a setting. vol is 0 to 1, .35 unless they moved it
//   CONCORD.score.ear(f)           f({on, vol}) is called when it was changed in another game
//   CONCORD.score.duck(v)          compatibility for old scene adapters; the shared score has one steady user-controlled level
//   CONCORD.score.end(won)         Vassalia is over: its closing piece, once
(() => {
  const C = window.CONCORD; if (!C) return;
  // Vassalia's own recordings, with the gain in dB it gives each (Anatolia/js/music.js), and the pieces for each map (the maps' look.js say the same)
  const GAIN = { 'irq-1': -4.8, 'irq-2': -4.6, 'irq-3': -4.7, 'irq-4': -4.8, 'irq-5': -5.4, 'turk-1': -4.4, 'turk-2': -4.9, 'tur-peace': -.8, 'tur-peace-02': 0, 'tur-peace-03': -3.1, 'tur-victory': -1.1, 'tur-defeat': 0 };
  const SETS = {
    irq: ['irq-1', 'irq-2', 'irq-3', 'irq-4', 'irq-5'], sau: ['irq-3', 'irq-5', 'irq-1', 'irq-4', 'irq-2'], bab: ['irq-2', 'irq-4', 'irq-1', 'irq-5', 'irq-3'], ahw: ['irq-4', 'irq-2', 'irq-5', 'irq-3', 'irq-1'],
    irn: ['tur-peace-02', 'irq-2', 'turk-1', 'irq-4', 'tur-peace-03'], tig: ['tur-peace-03', 'turk-1', 'tur-peace-02', 'irq-2'], tur: ['tur-peace', 'tur-peace-02', 'tur-peace-03', 'turk-1', 'turk-2'],
    jor: ['irq-5', 'irq-3', 'tur-peace-02', 'irq-1', 'irq-4'], syr: ['irq-4', 'tur-peace-03', 'irq-2', 'turk-1', 'irq-5'], isr: ['tur-peace', 'irq-1', 'tur-peace-02', 'irq-3', 'tur-peace-03'],
  };
  const KEY = 'concord.music', PLACE = `concord.${C.session}.score`, FADE = 3, get = (k, or) => { try { return JSON.parse(localStorage.getItem(k)) ?? or; } catch { return or; } };
  const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* full, or a private window */ } };
  const post = 'BroadcastChannel' in window ? new BroadcastChannel('concord-score') : null, ears = new Set();
  const valid = v => ({ on: v?.on !== false, vol: Number.isFinite(v?.vol) ? Math.max(0, Math.min(1, v.vol)) : .35 });
  let want = valid(get(KEY, {})), open = false, refused = false, give = null, ask = null, voices = [], beat = 0, wrote = 0, ticked = 0;
  const list = () => SETS[C.play?.map || C.session_?.()?.map] || SETS.irq, bad = new Set();
  const wanted = () => open && !document.hidden && want.on && want.vol > 0 && !refused;

  // Some browsers only let a player start that was itself started by a click, and a new piece begins long after one. So the same few are used again
  // and again, and the first click in a window starts each of them for a moment on nothing.
  const NOTHING = 'data:audio/wav;base64,UklGRiwAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQgAAACAgICAgICAgA==', players = []; let blessed = false;
  function player() { const el = new Audio(); el.concordScore = true; el.preload = 'auto'; players.push(el); return el; } // early.js leaves these alone when you go to another game
  const spare = () => players.find(el => !voices.some(v => v.el === el)) || player();
  function bless() { if (blessed) return; blessed = true; while (players.length < 3) player(); for (const el of players) if (!voices.some(v => v.el === el)) { el.src = NOTHING; el.play().catch(() => { }); } }

  function voice(id, at = 0, once = false) {
    const el = spare(); el.volume = 0;
    el.src = new URL(`../Anatolia/play/audio/music/${id}.mp3`, C.base).href;
    const v = { id, el, once, fade: 0, to: 1 }; voices.push(v);
    el.onloadedmetadata = () => { if (at > 1 && at < el.duration - 8) el.currentTime = at; };
    el.onerror = () => { if (!voices.includes(v)) return; bad.add(id); stop(v); if (give) next(); };
    el.play().catch(e => { if (e?.name === 'NotAllowedError' && give) { refused = true; settle(); } }); // no click here yet: another window may have had one
    return v;
  }
  const stop = v => { voices = voices.filter(x => x !== v); v.el.onerror = v.el.onloadedmetadata = null; v.el.pause(); v.el.removeAttribute('src'); v.el.load(); };
  function next() {
    const all = list().filter(id => !bad.has(id)), last = get(PLACE, {}).id, pool = all.filter(id => id !== last), from = pool.length ? pool : all;
    for (const v of voices) v.to = 0; if (from.length) voice(from[Math.floor(Math.random() * from.length)]);
  }
  function tick() {
    const dt = Math.min(2, (performance.now() - ticked) / 1000); ticked = performance.now(); // by the clock: a busy machine ticks late
    for (const v of [...voices]) {
      v.fade = v.to ? Math.min(1, v.fade + dt / FADE) : Math.max(0, v.fade - dt / FADE);
      if (!v.to && !v.fade) { stop(v); continue; }
      v.el.volume = Math.min(1, want.vol * 10 ** ((GAIN[v.id] || 0) / 20) * v.fade);
      if (v.to && (v.el.ended || v.el.duration && v.el.duration - v.el.currentTime < FADE)) next();
    }
    const t = performance.now(), v = voices.at(-1); if (v && t - wrote > 1000) { wrote = t; put(PLACE, { id: v.id, t: v.el.currentTime }); }
  }
  function begin() {
    const was = get(PLACE, {}); clearInterval(beat); ticked = performance.now(); beat = setInterval(tick, 50);
    if (list().includes(was.id) && !bad.has(was.id)) voice(was.id, was.t); else next();
  }
  function hush() { clearInterval(beat); const v = voices.at(-1); if (v?.el.currentTime > 0) put(PLACE, { id: v.id, t: v.el.currentTime }); for (const x of [...voices]) stop(x); }
  // Asks for the lock when this window could play, and gives it back when it no longer can.
  function settle() {
    if (!wanted()) { ask?.abort(); ask = null; give?.(); return; }
    if (give || ask) return;
    const hold = () => new Promise(done => { ask = null; give = () => { give = null; hush(); done(); }; if (wanted()) begin(); else give(); });
    if (!navigator.locks) { if (C.game === (C.session_?.()?.games?.[0] || 'vassalia')) void hold(); return; }
    const mine = ask = new AbortController(); navigator.locks.request('concord-music', { signal: mine.signal }, hold).catch(() => { }).finally(() => { if (ask === mine) ask = null; });
  }
  const tell = m => post?.postMessage(m);
  const receive = v => { const o = valid(v); if (o.on === want.on && o.vol === want.vol) return; want = o; settle(); for (const f of ears) f({ ...want }); };
  if (post) post.onmessage = ({ data: m }) => {
    if (m.want) receive(m.want);
    if ('end' in m && m.s === C.session) close(m.end);
  };
  // The shell does not play a second score; it only writes the same preference and broadcasts it.
  // Storage also keeps the settings in sync if BroadcastChannel is unavailable.
  addEventListener('storage', e => { if (e.key === KEY) receive(get(KEY, {})); });
  function close(won) { if (!give) return; for (const v of voices) v.to = 0; voice(won ? 'tur-victory' : 'tur-defeat', 0, true); }
  for (const e of ['pointerdown', 'pointerup', 'keydown', 'click']) addEventListener(e, ev => { if (ev.isTrusted && e !== 'pointerdown') bless(); if (refused) { refused = false; settle(); } }, true);
  document.addEventListener('visibilitychange', settle);
  addEventListener('pagehide', () => { open = false; settle(); }); addEventListener('pageshow', e => { if (e.persisted) { open = true; settle(); } });
  C.score = {
    get want() { return { ...want }; }, chosen: !!get(KEY, null),
    set(v) { const o = valid({ ...want, ...v }); if (o.on === want.on && o.vol === want.vol) return; want = o; put(KEY, want); tell({ want }); settle(); },
    ear: f => ears.add(f), duck() { /* a focus switch or scene never changes the shared user volume */ }, end(won) { close(won); tell({ end: won, s: C.session }); },
    state: () => ({ holds: !!give, refused, ...want, heard: 1, voices: voices.map(v => ({ id: v.id, t: +v.el.currentTime.toFixed(1), vol: +v.el.volume.toFixed(3), paused: v.el.paused })) }),
  };
  const go = () => { open = true; settle(); }; // not while the game is still being built
  addEventListener('DOMContentLoaded', () => C.lifted ? C.lifted(go) : go());
})();
