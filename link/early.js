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

  // ---------- sound: the game you are in is at full voice, the others drop to a murmur ----------
  const LOW = .16, gains = new Set(), media = new Set(); let loud = document.hasFocus() ? 1 : LOW;
  const vol = Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype, 'volume'), asked = new WeakMap();
  Object.defineProperty(HTMLMediaElement.prototype, 'volume', { configurable: true, enumerable: true, get() { return asked.get(this) ?? vol.get.call(this); }, set(v) { if (this.concordScore) return vol.set.call(this, v); // the one music is not any one game's (link/score.js)
    asked.set(this, v); media.add(this); vol.set.call(this, Math.max(0, Math.min(1, v * loud))); } });
  const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { this.volume = this.volume; return play.call(this); };
  const join = AudioNode.prototype.connect, masters = new WeakMap();
  AudioNode.prototype.connect = function (to, ...a) {
    const c = this.context;
    if (to === c.destination && !(c instanceof OfflineAudioContext)) {
      let m = masters.get(c); if (!m) { m = c.createGain(); m.gain.value = loud; join.call(m, to); masters.set(c, m); gains.add(m); }
      join.call(this, m); return to;
    }
    return join.call(this, to, ...a);
  };
  const cut = AudioNode.prototype.disconnect; AudioNode.prototype.disconnect = function (to, ...a) { const m = to && to === this.context.destination && masters.get(this.context); return cut.call(this, ...(m ? [m] : arguments.length ? [to, ...a] : [])); };
  const level = v => { loud = v; for (const m of gains) try { m.gain.setTargetAtTime(v, m.context.currentTime, .15); } catch { /* closed */ } for (const e of media) vol.set.call(e, Math.max(0, Math.min(1, (asked.get(e) ?? 1) * v))); };
  addEventListener('focus', () => { level(1); C.ring?.({ focus: true }); });
  addEventListener('blur', () => level(LOW));
  addEventListener('pointerdown', () => { if (loud < 1) level(1); C.ring?.({ focus: true }); }, true);

  // ---------- keys that belong to Concord, passed to its page ----------
  addEventListener('keydown', e => {
    if (e.target?.closest?.('input,textarea,select') || !(e.code === 'Backquote' || e.altKey && /^Digit[0123]$/.test(e.code))) return;
    e.preventDefault(); e.stopImmediatePropagation(); C.ring?.({ key: e.code });
  }, true);
})();
