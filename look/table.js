// The table's part of the shared look: Concord's own strip is cut from the same stone as the windows under it, and a button there
// opens the row of stones. The games hear a change by themselves (look.js).
import { stones, on } from './pick.js';
const table = document.getElementById('table'), rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(',');
let n = 0;
const button = Object.assign(document.createElement('button'), { id: 'lookBtn', type: 'button', title: 'Change the stone', innerHTML: '<svg viewBox="0 0 26 18" aria-hidden="true"><path d="M1 17V8h3V5h3V2h4v3h3v3h3V5h3V2h2v3h2v3h1v9z"/></svg>' });
const box = Object.assign(document.createElement('div'), { id: 'lookBox', hidden: true }), row = document.createElement('div'); box.append(row); table.append(box);
button.setAttribute('aria-label', 'Change the stone the frames are cut from'); button.setAttribute('aria-expanded', 'false');
function dress() {
  if (!n || !on()) { delete table.dataset.look; delete table.dataset.day; return; }
  const p = CONCORD_WEAR(n), set = (k, v) => table.style.setProperty('--l-' + k, v);
  for (const [k, f] of Object.entries({ slab: 'slab', end: 'w-end', tile: 'w-tile', panel: 'panel' })) set(k, `url("${CONCORD_FRAME(p, f, document.baseURI)}")`);
  for (const k of ['dark', 'deep', 'mid', 'metal', 'shine', 'worn', 'accent', 'ink', 'muted', 'letter']) set(k, p[k]);
  set('shade', rgb(p.dark)); table.dataset.look = p.name; if (p.day) table.dataset.day = ''; else delete table.dataset.day;
}
function open(yes) { box.hidden = !yes; button.setAttribute('aria-expanded', yes); if (yes) { stones(row, n, true); const r = button.getBoundingClientRect(); box.style.right = Math.max(8, innerWidth - r.right - 60) + 'px'; row.querySelector('[aria-checked=true]')?.focus(); } }
button.onclick = () => open(box.hidden);
addEventListener('pointerdown', e => { if (!box.hidden && !box.contains(e.target) && !button.contains(e.target)) open(false); });
addEventListener('blur', () => open(false)); // a press inside a game
addEventListener('keydown', e => { if (e.key === 'Escape' && !box.hidden) { open(false); button.focus(); } });
addEventListener('concord-theme', dress);
addEventListener('storage', e => { if (e.key === 'concord.look' || e.key === 'concord.theme') dress(); });
addEventListener('concord-sit', e => { n = e.detail.n; document.getElementById('views').before(button); open(false); dress(); });
