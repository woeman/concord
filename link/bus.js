// The post between the games. Each game writes what happened to it under its own keys, and reads what the others wrote.
// Nothing is lost if a window is closed or asleep: a letter waits in the browser until its reader is back.
//   concord.<session>            the session: {id, games, match, map, made}
//   concord.<session>.ev.<game>  the letters that game has sent, oldest first
//   concord.<session>.st.<game>  how that game stands now
// Every game has a single writer per key, so two windows never write over each other.
(() => {
  const C = window.CONCORD, base = 'concord.' + C.session, get = (k, or) => { try { return JSON.parse(localStorage.getItem(k)) ?? or; } catch { return or; } };
  const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } };
  const line = 'BroadcastChannel' in window ? new BroadcastChannel('concord') : null, ears = new Set();
  const ring = what => { line?.postMessage({ s: C.session, from: C.game, what }); };
  const hear = what => { for (const f of ears) try { f(what); } catch (e) { console.error('Concord:', e); } };
  if (line) line.onmessage = e => { if (e.data?.s === C.session) hear(e.data); };
  addEventListener('storage', e => { if (e.key?.startsWith(base + '.') && !line) hear({ from: e.key.split('.').pop(), what: 'storage' }); });

  C.session_ = () => get(base, null);
  C.keep = v => put(base, v);
  C.letters = game => get(`${base}.ev.${game}`, []);
  C.standing = game => get(`${base}.st.${game}`, null);
  C.on = f => { ears.add(f); return () => ears.delete(f); };
  C.ring = ring;
  // Send one letter. `n` is its number, so a reader can tell which it has had.
  C.send = (type, data = {}) => {
    const all = C.letters(C.game), n = (all.at(-1)?.n || 0) + 1, letter = { n, from: C.game, type, at: Date.now(), ...data };
    all.push(letter); put(`${base}.ev.${C.game}`, all.slice(-400)); ring('letter');
    return letter;
  };
  // One resolved court round is one durable batch. The post and its stable source marker
  // are committed in the same storage write, so a pending-choice rollback cannot re-award it.
  // Read old, unmarked round/over letters too; never rewrite those or the recipient's saved marks.
  C.sendBatch = (source, rows, {after = 0, legacy} = {}) => {
    const all = C.letters(C.game);
    if (all.some(e => e.n > after && (e.source === source || (!e.source && legacy?.(e))))) return false;
    let n = all.at(-1)?.n || 0;
    const sent = rows.map(([type, data = {}]) => ({ ...data, n: ++n, from: C.game, type, at: Date.now(), source }));
    if (!sent.length || !put(`${base}.ev.${C.game}`, [...all, ...sent].slice(-400))) return false;
    ring('letter'); return true;
  };
  C.stand = st => { put(`${base}.st.${C.game}`, { ...st, at: Date.now() }); ring('standing'); };
  // Where every reader's mark would be if it had read everything so far: for a second game begun in the same window.
  C.caughtUp = () => ({ got: Object.fromEntries(C.others().map(g => [g, C.letters(g).at(-1)?.n || 0])), all: {} });
  // A new match in the same session starts its post afresh; the readers' own marks are kept inside each game.
  C.others = () => (C.session_()?.games || []).filter(g => g !== C.game);
})();
