// One original, quiet landscape bed in a visible linked Court. No music or live DSP.
// Shared combat-sound volume is already applied by link/early.js to HTMLMediaElement.
(() => {
  const C = window.CONCORD;
  if (!C?.session || C.game !== 'agora' || !C.campaignAccess || !navigator.locks) return;
  const place = ['ur','birkleyn','hegra','susa','babylon','qurna','marib','hegra','marib','birkleyn'][C.campaignAccess.n-1];
  if (!place) return;
  let opened = false, armed = false, page = true, refused = false, pending = null, release = null, bed = null, playing = false, fade = 0, timer = 0;
  const visible = () => {
    if (document.hidden || C.covered?.()) return false;
    try {
      const seat = window.frameElement?.parentElement;
      if (seat?.classList.contains('seat') && seat.hidden) return false;
      const ending = window.parent !== window && window.parent.document.getElementById('ending');
      if (ending && !ending.hidden) return false;
    } catch { /* separate window */ }
    return true;
  };
  const wanted = () => page && opened && armed && !refused && visible() && C.combatSound?.level() > 0 && !!C.match?.() && !C.standing?.('agora')?.over;
  const stop = () => {
    fade = 0; playing = false;
    if (bed) { bed.volume = 0; bed.pause(); }
  };
  function start() {
    if (!bed) {
      bed = new Audio();
      bed.preload = 'none'; bed.loop = true; bed.volume = 0;
      const ext = bed.canPlayType('audio/ogg; codecs=opus') ? 'ogg' : 'mp3';
      bed.src = new URL('sounds/ambience/' + place + '.' + ext, C.base).href;
      bed.onerror = () => { refused = true; settle(); };
    }
    playing = true;
    bed.play().catch(() => { if (!playing) return; refused = true; settle(); });
  }
  function settle() {
    if (!wanted()) {
      pending?.abort(); pending = null;
      release?.(); stop(); return;
    }
    if (!release && !pending) {
      const mine = pending = new AbortController();
      navigator.locks.request('concord-court-ambience', {signal:mine.signal}, () =>
        new Promise(done => {
          pending = null;
          release = () => { release = null; stop(); done(); };
          if (wanted()) start(); else release();
        })
      ).catch(() => {}).finally(() => { if (pending === mine) pending = null; });
    }
    if (release && playing && bed) {
      // A slower bed when a fight begins leaves headroom for impacts and dialogue.
      const target = C.match?.()?.fight ? .21 : .32;
      fade += Math.max(-.03, Math.min(.03, target - fade));
      bed.volume = fade;
    }
  }
  const unlock = e => { if (e.isTrusted) { armed = true; refused = false; settle(); } };
  for (const e of ['pointerdown','pointerup','keydown','click']) addEventListener(e,unlock,true);
  document.addEventListener('visibilitychange',settle);
  addEventListener('storage',e => { if (e.key === 'concord.combat-sound') settle(); });
  C.on?.(settle); // linked state changes can close the court
  function begin() { opened = true; if (!timer) timer = setInterval(settle,250); settle(); }
  addEventListener('DOMContentLoaded',() => C.lifted ? C.lifted(begin) : begin());
  addEventListener('pagehide',() => { page = false; clearInterval(timer); timer=0; settle(); });
  addEventListener('pageshow',e => { if (e.persisted) { page = true; if (opened) begin(); } });
})();
