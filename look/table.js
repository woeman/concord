// The table's part of the shared look: Concord's own strip is cut from the same stone as the windows under it, and a button there
// opens the row of stones. The games hear a change by themselves (look.js).
import { stones, on } from './pick.js';
const table = document.getElementById('table'), rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(',');
let n = 0;
const button = Object.assign(document.createElement('button'), { id: 'lookBtn', type: 'button', title: 'Change the stone', innerHTML: '<svg viewBox="0 0 26 18" aria-hidden="true"><g stroke-linejoin="round" stroke-linecap="round"><path d="M2 5.5 13 1.5l11 4L13 10z" fill="currentColor" fill-opacity=".10" stroke-width="1.1"/><path d="M2 5.5v4L13 14l11-4.5v-4M2.5 11.1v2.1L13 17l10.5-3.8v-2.1M13 10v7" stroke-width="1" fill="none"/><path d="m7.5 5.5 5.5-2 5.5 2L13 8zM5.2 8.2l4.2 1.6m8.3 1.9 3.3-1.3" stroke-width=".65" fill="none"/></g></svg>' });
const box = Object.assign(document.createElement('div'), { id: 'lookBox', hidden: true }), row = document.createElement('div'); box.append(row); table.append(box);
button.setAttribute('aria-label', 'Change the stone the frames are cut from'); button.setAttribute('aria-expanded', 'false');
function dress() {
  if (!n || !on()) { delete table.dataset.look; delete table.dataset.day; return; }
  const p = CONCORD_WEAR(n), set = (k, v) => table.style.setProperty('--l-' + k, v);
  for (const [k, f] of Object.entries({ slab: 'slab', end: 'w-end', tile: 'w-tile', panel: 'panel' })) set(k, `url("${CONCORD_FRAME(p, f, document.baseURI)}")`);
  for (const k of ['dark', 'deep', 'mid', 'metal', 'shine', 'worn', 'accent', 'ink', 'muted', 'letter']) set(k, p[k]);
  set('shade', rgb(p.dark)); table.dataset.look = p.name; if (p.day) table.dataset.day = ''; else delete table.dataset.day;
}
function open(yes) { box.hidden = !yes; button.setAttribute('aria-expanded', yes); if (yes) { stones(row, n, true); const r = (document.getElementById('sharedControlBtn')||button).getBoundingClientRect(); box.style.right = Math.max(8, innerWidth - r.right - 60) + 'px'; row.querySelector('[aria-checked=true]')?.focus(); } }
button.onclick = () => open(box.hidden);
addEventListener('pointerdown', e => { if (!box.hidden && !box.contains(e.target) && !button.contains(e.target)) open(false); });
addEventListener('blur', () => open(false)); // a press inside a game
addEventListener('keydown', e => { if (e.key === 'Escape' && !box.hidden) { open(false); (document.getElementById('sharedControlBtn')||button).focus(); } });
addEventListener('concord-theme', dress);
addEventListener('storage', e => { if (e.key === 'concord.look' || e.key === 'concord.theme') dress(); });
addEventListener('concord-sit', e => { n = e.detail.n; document.getElementById('views').before(button); open(false); dress(); });
