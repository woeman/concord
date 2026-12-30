// Stands in for Agora's own music player (Agora/bestiary/js/music.js) in a window Concord opens, with the same doors in it. The songs of
// the regions, the carousel and the win are not played: the music is Vassalia's, for every window (link/score.js).
// Its local Music slider still turns the shared knob: 70 there is .35 here. The tiny note is hidden only at Concord's shared table.
const KEY = 'agora-bestiary-music-v1', MIX = 'nocturne-mix', score = window.CONCORD?.score;
const mix = () => { try { return JSON.parse(localStorage.getItem(MIX)) || {}; } catch { return {}; } };
let on = localStorage.getItem(KEY) !== 'off', slid;
const show = () => { try { localStorage.setItem(MIX, JSON.stringify({ court: 65, effects: 85, ...mix(), music: slid })); } catch { /* private window */ } };
if (score) {
  const sync = v => {
    on = v.on; slid = Math.min(100, Math.round(v.vol * 200)); show();
    try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch { /* private window */ }
    window.agoraMusicSync?.();
  };
  sync(score.want); score.ear(sync);
  try {
    if (window.parent !== window && window.parent.document.getElementById('sharedControlBtn') && !window.parent.CONCORD_ALONE) {
      const style = document.createElement('style'); style.textContent = '#musicChip{display:none!important}'; document.head.append(style);
    }
  } catch { /* another origin: leave the native note visible */ }
}
export const musicBase = () => {}, playFor = () => {}, cue = () => {}, resume = () => {}, musicOn = () => on;
// Agora calls this when its mix changes. Only an explicit change to the stored slider may set the shared music volume.
export function scoreVolume(v = 1) {
  if (!score) return;
  const m = mix().music ?? slid;
  if (m !== slid) { slid = m; score.set({ vol: m / 200, on: m > 0 || score.want.on }); }
}
export function toggleMusic() { on = !(score?.want.on ?? on); localStorage.setItem(KEY, on ? 'on' : 'off'); score?.set({ on }); return on; }
