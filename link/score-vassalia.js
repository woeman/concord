// Vassalia's own music player, straight after its file: its pieces are played by link/score.js for every window, so here they are given
// no file, which is the game's own way of saying a piece is not there. Its settings turn the shared knob.
(() => {
  const score = window.CONCORD?.score; if (!score || typeof MUSIC === 'undefined') return;
  for (const t of Object.values(MUSIC_TRACKS)) t.src = '';
  const total = MUSIC.total, ended = MUSIC.ended, title = () => { const id = score.state().voices.at(-1)?.id; return id ? MUSIC_TRACKS[id]?.title || '' : ''; };
  const take = v => { CFG.music = v.on; CFG.musicVolume = v.vol; if (typeof syncMusic === 'function') syncMusic(); };
  Object.assign(MUSIC, { total, available: () => total, nowPlaying: title, setVolume: () => score.set({ on: CFG.music, vol: CFG.musicVolume }), ended: won => { ended(won); score.end(won); } });
  if (score.chosen) { CFG.music = score.want.on; CFG.musicVolume = score.want.vol; } else MUSIC.setVolume(); // the first time, what the player already chose in Vassalia
  score.ear(take);
  // At Concord's table, music and settings live in its shared header. Standalone and separate-window pages keep their own controls.
  try {
    if (window.parent !== window && window.parent.document.getElementById('sharedControlBtn') && !window.parent.CONCORD_ALONE) {
      const style = document.createElement('style'); style.textContent = '#musicBtn,#setBtn,#settings .srow:has([data-k=music]),#settings .srow:has(#mvol){display:none!important}'; document.head.append(style);
    }
  } catch { /* another origin: leave native controls available */ }
})();
