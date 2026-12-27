// The ribbon over a game's window: what you are here to do, how you are doing, and a small picture of it. It stands above the
// game and never on it. Each game says how it stands (`stand` in link/<game>.js); the words are in link/words.js.
const PLAIN = window.CONCORD_PLAIN, nth = n => ['1st', '2nd', '3rd'][n - 1] || `${n}th`, many = (n, one) => `${n} ${one}${n === 1 ? '' : 's'}`;
// how each game stands: [in words, how far along, the little picture]
const HOW = {
  vassalia(s) {
    const by = Math.abs(s.lead), ahead = by ? `${many(by, 'point')} ${s.lead > 0 ? 'ahead' : 'behind'}` : 'level', how = s.sealed ? `Sealed, ${ahead}` : s.over ? (s.over.won ? 'Won' : `Finished ${nth(s.place)}`) : by ? `${nth(s.place)}, ${many(by, 'point')} ${s.lead > 0 ? 'ahead' : 'behind'}` : `Level on ${many(s.score, 'point')}`, top = Math.max(1, ...(s.all || []).map(x => x[0]));
    return [how, s.over ? '' : `Round ${s.round} of ${s.of}`, (s.all || []).map(([n, me]) => `<i class="bar${me ? ' me' : ''}" style="height:${Math.round(3 + 15 * Math.max(0, n) / top)}px"></i>`).join('')];
  },
  agora(s) {
    const rivals = s.left - 1, how = s.over ? (s.over.won ? 'The last one standing' : `Out in ${nth(s.over.place)}`) : `${s.hp} health, ${many(rivals, 'rival')} left`;
    return [how, '', s.of ? Array.from({ length: s.of }, (_, i) => `<i class="lamp${i ? '' : ' me'}${i < s.left && !(s.over && !s.over.won && !i) ? '' : ' out'}"></i>`).join('') : ''];
  },
  yew(s) { return [s.over ? (s.over.won ? 'The line held' : 'The line broke') : s.phase === 'battle' ? `Wave ${s.wave} of ${s.of}` : `${many(s.of - s.wave + 1, 'wave')} to come`, '', Array.from({ length: s.of }, (_, i) => `<i class="pip${i < s.wave - (s.over?.won ? 0 : 1) ? ' me' : ''}"></i>`).join('')]; },
};
export function makeRibbon(g, onclick) {
  const w = PLAIN.goals[g], el = document.createElement('button'); el.type = 'button'; el.className = 'ribbon'; el.title = w.line; el.tabIndex = -1;
  el.innerHTML = `<b>${w.verb}</b><span class="how"></span><span class="far"></span><span class="tick" aria-hidden="true"></span>`; el.onclick = onclick; let was = '';
  return { el, show(s) {
    const [how, far, tick] = s ? HOW[g](s) : [w.line, '', ''], now = how + far + tick; if (now === was) return; const first = !was; was = now;
    el.querySelector('.how').textContent = how; el.querySelector('.far').textContent = far; el.querySelector('.tick').innerHTML = tick; el.setAttribute('aria-label', `${w.verb}: ${how}`);
    if (!first) { el.classList.remove('new'); void el.offsetWidth; el.classList.add('new'); }
  } };
}
