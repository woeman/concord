// Stands in for Agora's own music player (Agora/bestiary/js/music.js) in a window Concord opens, with the same doors in it. The songs of
// the regions, the carousel and the win are not played: the music is Vassalia's, for every window (link/score.js).
// Agora's note button still silences all of Agora, and the music with it. Its Music slider turns the shared knob: 70 there is .35 here.
const KEY = 'agora-bestiary-music-v1', MIX = 'nocturne-mix', score = window.CONCORD?.score;
const mix = () => { try { return JSON.parse(localStorage.getItem(MIX)) || {}; } catch { return {}; } };
let on = localStorage.getItem(KEY) !== 'off', slid;
const show = () => { try { localStorage.setItem(MIX, JSON.stringify({ court: 65, effects: 85, ...mix(), music: slid })); } catch { /* private window */ } };
if (score) { slid = Math.min(100, Math.round(score.want.vol * 200)); show(); } // so that its slider starts where the music is
export const musicBase = () => {}, playFor = () => {}, cue = () => {}, resume = () => {}, musicOn = () => on;
// Agora calls this whenever its balance changes: with its slider's value at court, and with 0 for a scene that has sound of its own.
export function scoreVolume(v = 1) {
  if (!score) return;
  const m = mix().music ?? slid;
  if (m !== slid) { slid = m; score.set({ vol: m / 200, on: m > 0 || score.want.on }); }
  score.duck(v === 0 && slid > 0 && !document.hidden ? .12 : 1);
}
export function toggleMusic() { on = !on; localStorage.setItem(KEY, on ? 'on' : 'off'); score?.set({ on }); return on; }
