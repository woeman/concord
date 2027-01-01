// The waterline: one river along the foot of the strip, across every window. It has a mark for each tide, a boat for the land
// and a boat for the court, so you can see who is behind and how far off the next tide is. When both have reached a mark the
// water comes up to it. No words on it: the same facts are in the strip beside it, and in its label for a screen reader.
// Only the land and the court meet at the tide, so it is there only when both are at the table.
// Two miniature engraved vessels, not pictograms dropped over the map.
// Bronze sail: triangular linen, curved plank hull. Lapis barge: sheltered lamp.
const SAIL = '<svg viewBox="0 0 22 17" aria-hidden="true"><g stroke="currentColor" stroke-linejoin="round" stroke-linecap="round"><path d="M1.5 11.9c3 .9 13.7 1 19-.6l-3.2 4H5.7z" fill="currentColor" fill-opacity=".28" stroke-width=".85"/><path d="M3 13.4c4.1.5 10.3.4 15-.4M10.8 2.1v10.3M10.8 2.4l-6.2 8.3h6.2zM11.8 4.6l3.9 5.4h-3.9" fill="currentColor" fill-opacity=".12" stroke-width=".9"/><path d="M5.9 9.5l3.3-4.5M6 14.6h11" fill="none" stroke-width=".55" opacity=".8"/></g></svg>',
 LAMP = '<svg viewBox="0 0 22 17" aria-hidden="true"><g stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 11.7c4.5 1 14.4.8 19-.5l-3.1 4H5.4z" fill="currentColor" fill-opacity=".24" stroke-width=".85"/><path d="M5.7 12.1V8.3h10.5v3.8M7.2 8.3l3.8-3.1 3.8 3.1M10.1 5.8c-1.3-1.4.7-2.8 1.1-4.3 1.5 2 1.7 3.3.3 4.4" fill="none" stroke-width=".9"/><path d="M7.1 9.4v2.5m2.6-2.5v2.5m2.6-2.5v2.5m2.6-2.5v2.5M4.8 13.7h13.4" fill="none" opacity=".8" stroke-width=".55"/></g></svg>';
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
    el.setAttribute('aria-label', `Bronze sail: Vassalia. Lapis lamp barge: Agora. ${in_} of 3 tides are in. ${in_ < 3 && !v.over && !a.over ? x < y - .001 ? 'The land is behind the court.' : y < x - .001 ? 'The court is behind the land.' : 'Land and court are level.' : ''}`.trim());
  };
}
