// Shared controls at the Concord table. This page never owns an audio player.
const $ = id => document.getElementById(id);
const strip = $('strip'), button = $('sharedControlBtn'), panel = $('concordControls'), toggle = $('concordMusicToggle'), slider = $('concordMusicVolume'), value = $('concordMusicValue'), settings = $('concordVassaliaSettings');
const KEY = 'concord.music', valid = v => ({ on: v?.on !== false, vol: Number.isFinite(v?.vol) ? Math.min(1, Math.max(0, v.vol)) : .35 });
const read = () => { try { return valid(JSON.parse(localStorage.getItem(KEY))); } catch { return valid(null); } };
const channel = 'BroadcastChannel' in window ? new BroadcastChannel('concord-score') : null;
let want = read();
function paint() {
  toggle.textContent = want.on ? 'Music on' : 'Music off'; toggle.setAttribute('aria-pressed', String(want.on));
  slider.value = String(Math.round(want.vol * 100)); value.textContent = slider.value + '%';
  button.dataset.music = want.on ? 'on' : 'off';
}
function change(v) {
  want = valid({ ...want, ...v }); paint();
  try { localStorage.setItem(KEY, JSON.stringify(want)); } catch { /* private window */ }
  channel?.postMessage({ want });
}
toggle.onclick = () => change({ on: !want.on });
slider.oninput = () => change({ vol: +slider.value / 100 });
if (channel) channel.onmessage = ({ data: m }) => { if (m?.want) { want = valid(m.want); paint(); } };
addEventListener('storage', e => { if (e.key === KEY) { want = read(); paint(); } });
paint();
const seat = () => $('frames').querySelector('.seat[data-g=vassalia]');
const native = () => { try { return seat()?.querySelector('iframe')?.contentDocument?.getElementById('setBtn'); } catch { return null; } };
function syncSettings() {
  const apart = $('views').querySelector('[data-v=apart][aria-pressed=true]');
  settings.hidden = !seat() || !!apart; settings.disabled = !native();
}
function open(yes, restore = false) {
  panel.hidden = !yes; button.setAttribute('aria-expanded', String(yes));
  if (yes) { syncSettings(); toggle.focus(); } else if (restore) button.focus();
}
button.onclick = () => open(panel.hidden);
settings.onclick = () => {
  const btn = native(), s = seat(); if (!btn || !s) return;
  open(false); s.querySelector('.ribbon')?.click(); s.querySelector('iframe')?.contentWindow?.focus();
  btn.click(); btn.ownerDocument.querySelector('#settings [data-act=setclose]')?.focus();
};
addEventListener('pointerdown', e => { if (!panel.hidden && !panel.contains(e.target) && !button.contains(e.target)) open(false); });
addEventListener('blur', () => open(false)); // a pointer in either game closes this convenience panel
addEventListener('keydown', e => { if (!panel.hidden && e.key === 'Escape') { e.preventDefault(); open(false, true); } });
const compact = matchMedia('(max-width:760px), (hover:none) and (pointer:coarse) and (max-width:1099px)');
function place() {
  const views = $('views'), target = compact.matches ? $('compactViews') : strip;
  if (views.parentElement !== target) target.append(views);
  const look = $('lookBtn'); if (look) {
    if (look.nextElementSibling !== button) button.before(look);
    if (!look.querySelector('.theme-label')) {
      look.insertAdjacentHTML('beforeend','<span class="theme-label">Theme</span>');
      look.title = 'Theme · Change the stone'; look.setAttribute('aria-label','Theme · Change the stone');
    }
  }
}
compact.addEventListener('change', place);
addEventListener('concord-sit', () => { queueMicrotask(place); open(false); want = read(); paint(); });
$('views').addEventListener('click', () => queueMicrotask(syncSettings));
$('home').addEventListener('click', () => open(false));
place();
