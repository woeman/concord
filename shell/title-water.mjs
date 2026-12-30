// Original procedural water sound: two decorrelated, slow-breaking noise beds.
// No recording, musical notes, sample file, third-party resource, or autoplay.
export function waterSamples(rate, seconds = 12, seed = 0x45ab) {
  const n = Math.round(rate * seconds), out = new Float32Array(n);
  let s = seed >>> 0, low = 0, mid = 0, mist = 0;
  const smooth = f => 1 - Math.exp(-2 * Math.PI * f / rate);
  const a = smooth(85), b = smooth(540), c = smooth(2200);
  for (let i = 0; i < n; i++) {
    s = (Math.imul(1664525, s) + 1013904223) >>> 0;
    const white = s / 0x80000000 - 1;
    low += (white - low) * a; mid += (white - mid) * b; mist += (white - mist) * c;
    const theta = i / n * Math.PI * 2;
    const wash = .48 + .27 * Math.sin(theta * 3 + seed) + .12 * Math.sin(theta * 5 + .7);
    const crest = Math.max(0, Math.sin(theta * 3 + seed - .7)) ** 3;
    out[i] = 1.7 * (low * .8 * wash + (mid - low) * .52 * wash + (mist - mid) * .17 * crest);
  }
  // A short circular crossfade removes the join between the deterministic beds.
  const fade = Math.min(Math.floor(rate * .12), Math.floor(n / 4));
  for (let i = 0; i < fade; i++) {
    const t = i / fade, end = n - fade + i;
    out[end] = out[end] * (1 - t) + out[i] * t;
  }
  // Start after the crossfade's source segment to avoid repeating that segment.
  return out.subarray(fade);
}

export function waterGain(setting, shown, documentHidden, unlocked) {
  const on = setting?.on !== false;
  const raw = Number(setting?.vol ?? .35);
  const vol = Number.isFinite(raw) ? Math.max(0, Math.min(1, raw)) : .35;
  return on && shown && !documentHidden && unlocked ? .22 * vol : 0;
}

export function installTitleWater(title) {
  if (!title) return;
  const key = 'concord.music', read = () => {
    try { return JSON.parse(localStorage.getItem(key)) || {}; } catch { return {}; }
  };
  let setting = read(), ctx = null, gain = null, unlocked = false, last = -1;
  let source = null, wasShown = !title.hidden;
  const target = () => waterGain(setting, !title.hidden, document.hidden, unlocked);
  function adjust() {
    if (!ctx || !gain) return;
    const v = target();
    if (v === last) return;
    last = v; const t = ctx.currentTime;
    gain.gain.cancelScheduledValues(t);
    if (!v) { gain.gain.setValueAtTime(0, t); ctx.suspend().catch(() => {}); return; }
    ctx.resume().catch(() => {});
    gain.gain.setTargetAtTime(v, t, .35);
  }
  function begin(e) {
    if (!e.isTrusted || title.hidden || document.hidden) return;
    unlocked = true; setting = read();
    if (!ctx) {
      const Audio = window.AudioContext || window.webkitAudioContext;
      if (!Audio) return;
      try {
        ctx = new Audio();
        const a = waterSamples(ctx.sampleRate, 12, 0x45ab), b = waterSamples(ctx.sampleRate, 12, 0x3dc0);
        const buffer = ctx.createBuffer(2, a.length, ctx.sampleRate);
        buffer.copyToChannel(a, 0); buffer.copyToChannel(b, 1);
        source = ctx.createBufferSource(); source.buffer = buffer; source.loop = true;
        gain = ctx.createGain(); gain.gain.value = 0;
        source.connect(gain); gain.connect(ctx.destination); source.start();
      } catch { ctx?.close().catch(() => {}); ctx = gain = null; return; }
    }
    if (target() && ctx.state !== 'running') ctx.resume().catch(() => {});
    adjust();
  }
  function sync() { setting = read(); adjust(); }
  // Do not change gain when the mouse moves or another control gets focus.
  // Pointer-up/keydown is the first trusted user activation on desktop or phone.
  addEventListener('pointerup', begin, {capture: true, passive: true});
  addEventListener('keydown', begin, {capture: true, passive: true});
  document.addEventListener('visibilitychange', sync);
  addEventListener('storage', e => { if (e.key === key || !e.key) sync(); });
  addEventListener('pagehide', () => { if (ctx) { last = 0; gain.gain.setValueAtTime(0, ctx.currentTime); ctx.suspend().catch(() => {}); } });
  addEventListener('pageshow', () => { last = -1; sync(); });
  new MutationObserver(() => {
    const shown = !title.hidden;
    if (shown !== wasShown) { wasShown = shown; sync(); }
  }).observe(title, {attributes: true, attributeFilter: ['hidden']});
  // Shared score already broadcasts preference changes across its windows.
  if ('BroadcastChannel' in window) {
    const bus = new BroadcastChannel('concord-score');
    bus.addEventListener('message', e => { if (e.data?.want) { setting = e.data.want; adjust(); } });
  }
  // Also cover a same-page control, where native storage events do not fire.
  setInterval(() => { if (ctx) sync(); }, 400);
}
