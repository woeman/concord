// Runs before anything else in a game opened by Concord. It gives this game its own places to save, so a Concord session
// can never touch a game saved on the game's own page. Reading and writing one of the keys below goes to Concord's copy.
(() => {
  const C = window.CONCORD, mine = {
    vassalia: k => k === 'vassalia.easy.v1' || /^anatolia81\.(v1|map|rules)$/.test(k),
    agora: k => /^agora-(court|modes-records|rigs-records)/.test(k),
    yew: k => /^yew-/.test(k) && !/speed|sound|mute|music/.test(k),
  }[C.game] || (() => false);
  const at = k => mine(String(k)) ? `concord.${C.session || 'loose'}.save.${k}` : k;
  for (const f of ['getItem', 'setItem', 'removeItem']) {
    const was = Storage.prototype[f];
    Storage.prototype[f] = function (k, ...a) { return was.call(this, this === window.sessionStorage ? k : at(k), ...a); };
  }

  // ---------- sound: combat & game effects have their own shared master, separate from the soundtrack ----------
  const LOW = .16, gains = new Set(), media = new Set(); let loud = document.hasFocus() ? 1 : LOW;
  const KEY = 'concord.combat-sound';
  const valid = v => ({ on: v?.on !== false, vol: Number.isFinite(v?.vol) ? Math.max(0, Math.min(1, v.vol)) : 1 });
  const read = () => { try { return valid(JSON.parse(localStorage.getItem(KEY))); } catch { return valid(null); } };
  let want = read();
  const scalar = () => want.on ? want.vol : 0;
  // The native Agora effect gates can consult this without altering the music setting.
  C.combatSound = { level: scalar, state: () => ({ ...want }) };
  const effective = () => loud * scalar();
  const vol = Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype, 'volume'), asked = new WeakMap();
  Object.defineProperty(HTMLMediaElement.prototype, 'volume', { configurable: true, enumerable: true, get() { return asked.get(this) ?? vol.get.call(this); }, set(v) { if (this.concordScore) return vol.set.call(this, v); // the one music is not any one game's (link/score.js)
    asked.set(this, v); media.add(this); vol.set.call(this, Math.max(0, Math.min(1, v * effective()))); } });
  const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { this.volume = this.volume; return play.call(this); };
  const join = AudioNode.prototype.connect, masters = new WeakMap();
  AudioNode.prototype.connect = function (to, ...a) {
    const c = this.context;
    if (to === c.destination && !(c instanceof OfflineAudioContext)) {
      let m = masters.get(c); if (!m) { m = c.createGain(); m.gain.value = effective(); join.call(m, to); masters.set(c, m); gains.add(m); }
      join.call(this, m); return to;
    }
    return join.call(this, to, ...a);
  };
  const cut = AudioNode.prototype.disconnect; AudioNode.prototype.disconnect = function (to, ...a) { const m = to && to === this.context.destination && masters.get(this.context); return cut.call(this, ...(m ? [m] : arguments.length ? [to, ...a] : [])); };
  function refresh(immediate = false) {
    const v = effective();
    for (const m of gains) try {
      const t = m.context.currentTime; m.gain.cancelScheduledValues(t);
      if (immediate || v === 0) m.gain.setValueAtTime(v, t);
      else m.gain.setTargetAtTime(v, t, .15);
    } catch { /* closed */ }
    for (const e of media) {
      if (!e.concordScore) vol.set.call(e, Math.max(0, Math.min(1, (asked.get(e) ?? 1) * v)));
    }
  }
  const level = v => { loud = v; refresh(); };
  const change = v => { want = valid(v); refresh(true); };
  const channel = 'BroadcastChannel' in window ? new BroadcastChannel('concord-combat-sound') : null;
  if (channel) channel.onmessage = ({ data }) => { if (data?.want) change(data.want); };
  addEventListener('storage', e => { if (e.key === KEY) change(read()); });
  addEventListener('pageshow', () => change(read()));
  addEventListener('focus', () => { level(1); C.ring?.({ focus: true }); });
  addEventListener('blur', () => level(LOW));
  addEventListener('pointerdown', () => { if (loud < 1) level(1); C.ring?.({ focus: true }); }, true);

  // ---------- keys that belong to Concord, passed to its page ----------
  addEventListener('keydown', e => {
    if (e.target?.closest?.('input,textarea,select') || !(e.code === 'Backquote' || e.altKey && /^Digit[0123]$/.test(e.code))) return;
    e.preventDefault(); e.stopImmediatePropagation(); C.ring?.({ key: e.code });
  }, true);
})();
