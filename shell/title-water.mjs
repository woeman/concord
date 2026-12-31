// Original procedural water sound: two decorrelated, slow-breaking noise beds.
// No recording, musical notes, sample file, third-party resource, or autoplay.
import { makeTitleRitual } from './title-ritual.mjs';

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
  let source = null, wasShown = !title.hidden, ritual=null, ritualMaster=null, stage='opening', selected=false, preparing=false, suspendTimer;
  const target = () => waterGain(setting, !title.hidden, document.hidden, unlocked);
  // Prepare the original sample buffers off-thread; title lighting stays responsive.
  // This is only data, not an audio context or autoplay.
  let prepared=null, pending=null, offThread=false;
  if(typeof Worker==='function')try{
    const w=new Worker(new URL('./title-ritual-worker.mjs',import.meta.url),{type:'module'});
    pending=new Promise(resolve=>{const done=score=>{w.terminate();prepared=score||null;offThread=!!score;pending=null;resolve(prepared)};w.onmessage=e=>done(e.data.score);w.onerror=()=>done(null)});
  }catch{}
  function attachRitual(){if(!ctx||ritual||!ritualMaster)return;try{ritual=makeTitleRitual(ctx,ritualMaster,prepared||undefined);prepared=null;ritual.setStage(stage)}catch{}}
  function adjust() {
    if (!ctx || !gain) return;
    const v = target();
    if (v === last) return;
    last = v; const t = ctx.currentTime;
    clearTimeout(suspendTimer);
    gain.gain.cancelScheduledValues(t); ritualMaster?.gain.cancelScheduledValues(t);
    if (!v) { gain.gain.setTargetAtTime(0,t,.11); ritualMaster?.gain.setTargetAtTime(0,t,.11);
      suspendTimer=setTimeout(()=>{if(target()===0&&ctx){for(const a of [gain.gain,ritualMaster?.gain].filter(Boolean)){a.cancelScheduledValues(0);a.setValueAtTime(0,ctx.currentTime);a.value=0}ctx.suspend().catch(()=>{})}},750);return; }
    ctx.resume().catch(() => {});
    gain.gain.setTargetAtTime(v*.65, t, .35); ritualMaster?.gain.setTargetAtTime(v/.22*.82,t,.35);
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
        ritualMaster=ctx.createGain();ritualMaster.gain.value=0;ritualMaster.connect(ctx.destination);
        if(pending)pending.then(attachRitual);else attachRitual();
      } catch { ctx?.close().catch(() => {}); ctx = gain = null; return; }
    }
    if (target() && ctx.state !== 'running') ctx.resume().catch(() => {});
    adjust();
  }
  function phase(){const scene=title.dataset.scene;const next=preparing||scene==='brief'?'brief':scene==='opening'?'opening':selected?'selection':'opening';if(next!==stage){stage=next;ritual?.setStage(stage)}}
  function sync() { setting = read();phase();adjust(); }
  // Selection is a real title action; preparation is the guide's actual brief scene, not elapsed time.
  title.addEventListener('click',e=>{if(!e.isTrusted)return;if(e.target.closest('#rivers button,#marks button')){selected=true;phase()}else if(e.target.closest('#scene [data-begin],#firstStepsOffer [data-start]')){preparing=true;phase()}},true);
  // Do not change gain when the mouse moves or another control gets focus.
  // Pointer-up/keydown is the first trusted user activation on desktop or phone.
  addEventListener('pointerup', begin, {capture: true, passive: true});
  addEventListener('keydown', begin, {capture: true, passive: true});
  document.addEventListener('visibilitychange', sync);
  addEventListener('storage', e => { if (e.key === key || !e.key) sync(); });
  addEventListener('pagehide', () => { if (ctx) { clearTimeout(suspendTimer);last = 0; gain.gain.setValueAtTime(0, ctx.currentTime);ritualMaster?.gain.setValueAtTime(0,ctx.currentTime); ctx.suspend().catch(() => {}); } });
  addEventListener('pageshow', () => { last = -1; sync(); });
  new MutationObserver(() => {
    const shown = !title.hidden;
    if (shown !== wasShown) { wasShown = shown; if(shown){selected=false;preparing=false;stage='opening';ritual?.setStage(stage,(ritualMaster?.gain.value||0)<.005)} }
    sync();
  }).observe(title, {attributes: true, attributeFilter: ['hidden','data-scene']});
  // Shared score already broadcasts preference changes across its windows.
  if ('BroadcastChannel' in window) {
    const bus = new BroadcastChannel('concord-score');
    bus.addEventListener('message', e => { if (e.data?.want) { setting = e.data.want; adjust(); } });
  }
  // Also cover a same-page control, where native storage events do not fire.
  setInterval(() => { if (ctx) sync(); }, 400);
  // Read-only diagnostic; no trigger or control over playback.
  window.CONCORD_TITLE_AUDIO=()=>({unlocked,offThread,context:ctx?.state||'none',stage,master:ritualMaster?.gain.value||0,water:gain?.gain.value||0,shown:!title.hidden,stems:ritual?.state().stems||[]});
}
