// The waterline: one river along the foot of the strip, across every window. It has a mark for each tide, a boat for the land
// and a boat for the court, so you can see who is behind and how far off the next tide is. When both have reached a mark the
// water comes up to it. No words on it: the same facts are in the strip beside it, and in its label for a screen reader.
// Only the land and the court meet at the tide, so it is there only when both are at the table.
const SAIL = '<svg viewBox="0 0 20 16" aria-hidden="true"><path d="M2 11h16l-3 4H5z"/><path d="M10 1v9H4C5 6 7 3 10 1z"/></svg>', LAMP = '<svg viewBox="0 0 20 16" aria-hidden="true"><path d="M2 11h16l-3 4H5z"/><path d="M10 1c3 3 3 5 2 7a2.6 2.6 0 0 1-4 0c-1-2 0-4 2-7z"/></svg>';
// the turn that begins with each tide, as link/meet.js has it
const turnFor = (stage, of) => 1 + Math.round(of * (stage - 1) * 2 / 7), ROUNDS = [3, 7, 7, 7];
const land = v => {
  if (v.over) return 1; const marks = [1, turnFor(2, v.of), turnFor(3, v.of), turnFor(4, v.of), v.of + 1]; let s = 0; while (s < 3 && v.round >= marks[s + 1]) s++;
  return Math.min(.985, (s + (v.round - marks[s]) / Math.max(1, marks[s + 1] - marks[s])) / 4);
};
const court = a => { if (a.over) return 1; const [s, k] = String(a.round || '1-1').split('-').map(n => parseInt(n, 10) || 1); return Math.min(.985, (s - 1 + (k - 1) / (ROUNDS[s - 1] || 7)) / 4); };

export function tideline(strip) {
  const el = document.createElement('div'); el.id = 'tideline'; el.setAttribute('role', 'img'); el.hidden = true;
  el.innerHTML = `<i class="water"></i>${[1, 2, 3].map(n => `<i class="mark" style="left:${n * 25}%"></i>`).join('')}<b class="land">${SAIL}</b><b class="court">${LAMP}</b>`; strip.append(el);
  const [water, m1, m2, m3, l, c] = el.children, marks = [m1, m2, m3];
  return (v, a) => {
    el.hidden = !(v && a); if (el.hidden) return;
    const x = land(v), y = court(a), in_ = Math.min(3, Math.floor(Math.min(x, y) * 4 + 1e-6));
    l.style.left = x * 100 + '%'; c.style.left = y * 100 + '%'; el.classList.toggle('close', Math.abs(x - y) < .02);
    water.style.width = (v.over && a.over ? 100 : in_ * 25) + '%'; marks.forEach((m, i) => m.classList.toggle('in', i < in_));
    el.setAttribute('aria-label', `${in_} of 3 tides are in. ${in_ < 3 && !v.over && !a.over ? x < y - .001 ? 'The land is behind the court.' : y < x - .001 ? 'The court is behind the land.' : 'Land and court are level.' : ''}`.trim());
  };
}
