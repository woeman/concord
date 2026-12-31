// Shared table master for combat, shop and other game sounds. The single score keeps its own setting.
const panel = document.getElementById('concordControls');
if (panel && !document.getElementById('concordCombatSound')) {
  const KEY = 'concord.combat-sound';
  const valid = v => ({ on: v?.on !== false, vol: Number.isFinite(v?.vol) ? Math.max(0, Math.min(1, v.vol)) : 1 });
  const read = () => { try { return valid(JSON.parse(localStorage.getItem(KEY))); } catch { return valid(null); } };
  const channel = 'BroadcastChannel' in window ? new BroadcastChannel('concord-combat-sound') : null;
  const group = document.createElement('section');
  group.id = 'concordCombatSound';
  group.setAttribute('aria-label', 'Combat and game sound effects');
  group.innerHTML = `<div class="score-control">
    <button type="button" id="concordCombatToggle" aria-pressed="true">Combat on</button>
    <label for="concordCombatVolume">Effects</label>
    <input id="concordCombatVolume" type="range" min="0" max="100" step="5" value="100" aria-label="Combat sound effects volume">
    <output id="concordCombatValue" for="concordCombatVolume">100%</output>
  </div><p class="score-note">Combat and game effects, independent of music.</p>`;
  const style = document.createElement('style');
  style.textContent = '#concordCombatSound{padding-top:10px;border-top:1px solid var(--l-worn,#746654)}#concordCombatToggle[aria-pressed=true]{color:var(--l-shine,#efd1a0);border-color:var(--l-metal,#9b8d77)}#concordCombatVolume{width:100%;min-width:30px;accent-color:var(--l-metal,#c8a066);touch-action:pan-y}#concordCombatValue{min-width:4ch;text-align:right;font-variant-numeric:tabular-nums}';
  document.head.append(style);
  const before = document.getElementById('concordVassaliaSettings');
  if (before) panel.insertBefore(group, before); else panel.append(group);
  const toggle = group.querySelector('#concordCombatToggle'), slider = group.querySelector('#concordCombatVolume'), value = group.querySelector('#concordCombatValue');
  let want = read();
  function paint() {
    toggle.textContent = want.on ? 'Combat on' : 'Combat off';
    toggle.setAttribute('aria-pressed', String(want.on));
    slider.value = String(Math.round(want.vol * 100));
    value.textContent = slider.value + '%';
  }
  function change(v) {
    want = valid({ ...want, ...v }); paint();
    try { localStorage.setItem(KEY, JSON.stringify(want)); } catch { /* private window */ }
    channel?.postMessage({ want });
  }
  toggle.onclick = () => change({ on: !want.on });
  slider.oninput = () => change({ vol: +slider.value / 100 });
  if (channel) channel.onmessage = ({ data }) => { if (data?.want) { want = valid(data.want); paint(); } };
  addEventListener('storage', e => { if (e.key === KEY) { want = read(); paint(); } });
  addEventListener('concord-sit', () => { want = read(); paint(); });
  paint();
}
