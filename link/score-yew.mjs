// Stands in for Yew's own music player (yew/sound/music.js) in a window Concord opens. Yew's pieces are not played: the music is
// Vassalia's, for every window (link/score.js). It still sinks under a battle, a captain's voice and the pause card, as Yew's did.
const score = window.CONCORD?.score;
export const MUSIC = {}, pieceFor = () => null;
export function makeMusic(sound, D, where) {
  setInterval(() => { if (!sound.disposed) score?.duck(Math.max(.35, (sound.paused ? .5 : 1) * (where() === 'battle' ? .7 : 1) * (sound.talking ? .5 : 1))); }, 200);
  function slider() { // on the pause card: 70 here is .35 there
    const row = document.createElement('label'), input = document.createElement('input'); row.className = 'volume'; row.textContent = 'Music';
    Object.assign(input, { type: 'range', min: 0, max: 100, step: 5, value: score?.want.on ? Math.min(100, Math.round(score.want.vol * 200)) : 0 });
    input.oninput = () => score?.set({ vol: input.value / 200, on: +input.value > 0 || score.want.on }); row.append(input); return row;
  }
  return { slider, state: () => score?.state() };
}
