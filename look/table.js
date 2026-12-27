// The table's part of the shared look: Concord's own strip is cut from the same wall as the windows under it, and a button
// there turns the look on and off. The games hear the change by themselves (look.js).
const table = document.getElementById('table'), KEY = 'concord.look', on = () => { try { return localStorage.getItem(KEY) !== 'off'; } catch { return true; } };
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(',');
let place = null;
const button = Object.assign(document.createElement('button'), { id: 'lookBtn', type: 'button', innerHTML: '<svg viewBox="0 0 26 18" aria-hidden="true"><path d="M1 17V8h3V5h3V2h4v3h3v3h3V5h3V2h2v3h2v3h1v9z"/></svg>' });
function dress() {
  const yes = on() && place; button.setAttribute('aria-pressed', !!yes); button.title = yes ? 'One look for every window. Press for each game’s own' : 'Each game’s own look. Press for one look'; button.setAttribute('aria-label', 'One look for every window');
  if (!yes) { delete table.dataset.look; return; }
  const at = f => `url("${CONCORD_FRAME(place, f, document.baseURI)}")`, set = (k, v) => table.style.setProperty('--l-' + k, v);
  for (const [k, f] of Object.entries({ top: 'w-top', end: 'w-end', tile: 'w-tile', cloth: 'cloth', panel: 'panel' })) set(k, at(f));
  for (const k of ['dark', 'deep', 'metal', 'shine', 'worn', 'accent', 'ink', 'muted']) set(k, place[k]);
  set('shade', rgb(place.dark)); table.dataset.look = place.name;
}
button.onclick = () => { try { localStorage.setItem(KEY, on() ? 'off' : 'on'); } catch { /* closed */ } dress(); };
addEventListener('storage', e => { if (e.key === KEY) dress(); });
addEventListener('concord-sit', e => { place = CONCORD_PLACES[e.detail.n] || CONCORD_PLACES[1]; document.getElementById('views').before(button); dress(); });
