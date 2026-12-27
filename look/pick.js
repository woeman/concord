// The row of five stones: what the frames of every window are cut from. It stands on the page before each match, and behind the
// battlement button in the strip. The choice is kept in localStorage 'concord.theme', and every open window changes at once.
const KEY = 'concord.theme', OFF = 'concord.look', keep = (k, v) => { try { localStorage.setItem(k, v); } catch { /* closed */ } };
export const on = () => { try { return localStorage.getItem(OFF) !== 'off'; } catch { return true; } };

// n is the place, so each stone carries its sign. own adds a last choice: each game as it looks on its own page.
export function stones(el, n, own = false) {
  if (!el || !window.CONCORD_THEMES) return;
  el.className = 'stones'; el.setAttribute('role', 'radiogroup'); el.setAttribute('aria-label', 'What the frames are cut from');
  const at = () => own && !on() ? 'own' : CONCORD_THEME(), list = Object.keys(CONCORD_THEMES);
  const cut = t => { const p = CONCORD_WEAR(n, t), at = f => `url('${CONCORD_FRAME(p, f, document.baseURI)}')`; return `border-image-source:${at('w-tile')};--sign:${at('medal')}`; };
  el.innerHTML = list.map(t => `<button type="button" role="radio" data-t="${t}"><i style="${cut(t)}"></i><span>${CONCORD_THEMES[t].name}</span></button>`).join('') + (own ? '<button type="button" role="radio" class="own" data-t="own"><span>Each game’s own look</span></button>' : '');
  const mark = () => { for (const b of el.children) { const yes = b.dataset.t === at(); b.setAttribute('aria-checked', yes); b.tabIndex = yes ? 0 : -1; } };
  const take = t => { if (t === 'own') keep(OFF, 'off'); else { keep(KEY, t); keep(OFF, 'on'); } mark(); dispatchEvent(new CustomEvent('concord-theme')); };
  el.onclick = e => { const b = e.target.closest('button'); if (b) { e.stopPropagation(); take(b.dataset.t); } };
  el.onkeydown = e => { const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!d) return; e.preventDefault(); const all = [...el.children], b = all[(all.indexOf(document.activeElement) + d + all.length) % all.length]; take(b.dataset.t); b.focus(); };
  mark();
}
