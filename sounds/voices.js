// The weight in Agora's fights. Every champion already has a voice of its own (Agora/bestiary/js/creature-voices.js). Here each of its
// blows also lands on something: claw, jaw, blade or club on flesh, stone, bronze or scale, never the same one twice running. A great
// blow shakes, a critical one cracks, a spell gathers and bursts in its own element, a body falls. The lighter blows give way for a moment
// so that the great one is heard. In a window Concord opens this file stands in for Agora's (play/door.js), and passes everything on to it.
import { createVoices as theirs, hasVoice } from '../../Agora/bestiary/js/creature-voices.js?own';
import { SOUNDS } from '../../Agora/bestiary/js/creature-sounds.js';
import { Board } from '../../Agora/bestiary/js/board.js';
import { BLOWS, LAND } from './index.js';
export { hasVoice };
export { meet } from '../../Agora/bestiary/js/creature-voices.js?own';

// How each strikes, what it is made of, and the element of its spell. A champion's own file can say it: sounds: { feel: ['claw', 'rock', 'fire_'], ... }
const words = t => Object.fromEntries(t.trim().split('\n').map(l => { const [id, ...f] = l.trim().split(/\s+/); return [id, f]; }));
export const FEEL = words(`
  girtablilu pierce scale light_
  anzu claw flesh storm_
  mushussu bite scale venom_
  humbaba maul flesh earth_
  lamassu stone rock light_
  tiamat bite scale water_
  kusarikku maul flesh earth_
  pazuzu claw flesh wind_
  peri force spirit wind_
  shahmaran lash scale venom_
  manticore claw flesh venom_
  simurgh claw flesh light_
  zahhak bite scale venom_
  huma claw flesh light_
  karkadann pierce flesh earth_
  whitediv maul flesh dark_
  ghoul claw flesh dark_
  nasnas claw flesh dark_
  djinn force spirit storm_
  bahamut maul scale water_
  roc claw flesh wind_
  ifrit force spirit fire_
  marid force water water_
  falak bite scale dark_
  kingsgate blade bronze storm_
  tomblion claw rock earth_
  illuyanka bite scale storm_
  baaras lash clay fire_
  gugalanna maul flesh water_
  seahorse maul scale water_
  asag stone rock earth_
  bee pierce scale venom_
  haftvad bite flesh venom_
  allatlion claw rock light_
  sherihurri maul flesh storm_
  tombface stone rock earth_
  ramthicket maul bronze light_
  gallu maul clay fire_
  incense bite scale venom_
  mummy maul clay dark_
  scarab maul scale light_
  sphinx claw rock light_
  anansi pierce scale venom_
  banshee force spirit wind_
  fafnir bite scale fire_
  bennu claw flesh fire_
  kraken lash flesh water_
  jormungandr bite scale water_
  garuda claw flesh wind_
  fenrir bite flesh dark_`);
export const feel = cid => SOUNDS[cid]?.feel || FEEL[cid] || ['maul', 'flesh', 'dark_'];

const MOST = 16, CROWD = 6, TALL = [1, 1, .93, .86]; // sounds of ours at once; past CROWD the light ones stay out; higher ranks are deeper
const LEVEL = { strike: .42, body: .22, big: .56, crit: .62, cast: .66, fall: .5, crash: .68, meet: .66 };
let clip = null, coming = null, clipOf = null;
function fetchBank(ctx) { // once, and decoded away from the drawing. The same few hundred KB serve every champion
  coming ||= fetch(new URL('./blows.mp3', import.meta.url)).then(r => r.ok ? r.arrayBuffer() : Promise.reject(Error(r.status))).catch(() => { coming = null; });
  if (ctx && clipOf !== ctx) { clipOf = ctx; clip = null; coming?.then(b => b && ctx.decodeAudioData(b.slice(0))).then(b => { if (b) clip = b; else clipOf = null; }, () => { }); }
}

export function createVoices(o) {
  const { context, level } = o, voices = theirs(o), live = new Set(), past = {}, last = new Map(), run = new Map();
  let ctxOf = null, light, great, quiet = 0; // quiet: until when a finishing move's film has the floor
  function bus(ctx) {
    if (ctxOf === ctx) return; ctxOf = ctx;
    const squeeze = ctx.createDynamicsCompressor(), soft = ctx.createWaveShaper(), curve = new Float32Array(1025);
    squeeze.threshold.value = -15; squeeze.knee.value = 10; squeeze.ratio.value = 3.5; squeeze.attack.value = .004; squeeze.release.value = .16; // slow enough to let the crack of a blow through
    for (let i = 0; i < 1025; i++) { const x = (i - 512) / 512, a = Math.abs(x); curve[i] = Math.sign(x) * (a < .7 ? a : .7 + .26 * Math.tanh((a - .7) / .26)); }
    soft.curve = curve; light = ctx.createGain(); great = ctx.createGain(); const all = ctx.createGain(); all.gain.value = .84; light.connect(squeeze); great.connect(squeeze); squeeze.connect(soft); soft.connect(all); all.connect(ctx.destination);
  }
  const ready = ctx => { if (!ctx || ctx.state !== 'running') return false; if (!clip || clipOf !== ctx) { fetchBank(ctx); return false; } bus(ctx); return true; };
  function pick(kind) { const n = BLOWS[kind].length; let i = Math.floor(Math.random() * n); if (i === past[kind]) i = (i + 1) % n; past[kind] = i; return BLOWS[kind][i]; }
  // One sound. wait: seconds from now; from: how far into it to begin.
  function sound(ctx, kind, v, { pan = 0, rate = 1, wait = 0, from = 0, speed = 1, matters = false } = {}) {
    if (live.size >= MOST && !matters || live.size >= MOST + 6) return;
    const [at, long] = pick(kind), r = rate * (.94 + Math.random() * .12), t = ctx.currentTime + wait, skip = Math.min(from * r, long * .6), full = (long - skip) / r, len = speed > 1 ? Math.max(.16, full / Math.sqrt(speed)) : full;
    const src = ctx.createBufferSource(), g = ctx.createGain(), side = pan && ctx.createStereoPanner ? ctx.createStereoPanner() : null, one = { ctx, src, g };
    src.buffer = clip; src.playbackRate.value = r; const top = v * (.9 + Math.random() * .2);
    g.gain.setValueAtTime(skip ? 0 : top, t); if (skip) g.gain.linearRampToValueAtTime(top, t + .015); g.gain.setValueAtTime(top, t + Math.max(.02, len - .07)); g.gain.linearRampToValueAtTime(0, t + len);
    src.connect(g); if (side) { side.pan.value = Math.max(-.65, Math.min(.65, pan * 1.25)); g.connect(side); side.connect(matters ? great : light); } else g.connect(matters ? great : light);
    live.add(one); src.onended = () => { live.delete(one); src.disconnect(); g.disconnect(); side?.disconnect(); };
    src.start(t, at + skip); src.stop(t + len + .01);
  }
  function dip(ctx, wait = 0, deep = .5) { const t = ctx.currentTime + wait; light.gain.cancelScheduledValues(ctx.currentTime); light.gain.setTargetAtTime(deep, t, .012); light.gain.setTargetAtTime(1, t + .16, .09); }

  function weigh(cid, part, { star = 1, pan = 0, contact = 0, speed = 1, gain = 1 } = {}) {
    const ctx = context(), vol = level(); if (!vol || !ready(ctx) || ctx.currentTime < quiet) return false;
    const now = ctx.currentTime, key = cid + part, [how, body, element] = feel(cid), tall = TALL[star] || 1, fast = speed > 1 ? 1 + Math.min(.12, (speed - 1) * .04) : 1;
    if (now - (last.get(key) ?? -9) < (part === 'death' ? 0 : part === 'cast' ? .12 : .075)) return false; last.set(key, now);
    if (part === 'strike') { // gain says how hard, in Agora's own numbers: 1.25 a critical blow, 1.1 a great one
      const crit = gain >= 1.2, big = gain >= 1.05; if (!big && live.size >= CROWD) return true;
      const was = run.get(cid), n = was && now - was.at < 1.7 ? Math.min(5, was.n + 1) : 0; run.set(cid, { at: now, n }); // one who keeps hitting winds up
      sound(ctx, how, LEVEL.strike * vol * (big ? 1.15 : .75) * (1 + n * .03), { pan, speed, rate: tall * fast * (1 + n * .018), matters: big });
      if (crit) sound(ctx, 'crit', LEVEL.crit * vol, { pan, speed, rate: tall, matters: true }); else if (big) sound(ctx, 'big', LEVEL.big * vol, { pan, speed, rate: tall, matters: true });
      if (big) dip(ctx, 0, crit ? .4 : .55);
    } else if (part === 'hit') { if (live.size < CROWD || gain > 1) sound(ctx, body, LEVEL.body * vol * gain, { pan, speed, rate: tall * fast }); }
    else if (part === 'cast') {
      const land = LAND / tall, meets = contact / speed, early = land - meets; // the burst falls on the very frame the spell lands
      sound(ctx, element, LEVEL.cast * vol * Math.min(1.25, gain) * (1 + (star - 1) * .06), { pan, speed: 1, rate: tall, from: Math.max(0, early), wait: Math.max(0, -early), matters: true }); dip(ctx, Math.max(0, meets), .45);
    } else if (part === 'death') { const huge = star > 2; sound(ctx, huge ? 'crash' : 'fall', LEVEL[huge ? 'crash' : 'fall'] * vol, { pan, rate: tall, matters: true, wait: .05 }); if (body !== 'flesh') sound(ctx, body, LEVEL.body * vol * 1.3, { pan, rate: .82, wait: .16 }); }
    return true;
  }
  // The two sides meet: drums and a shout, once a fight, on its first event.
  let fight = null; const events = Board.prototype.events; Board.prototype.events = function (list) {
    if (list?.length && this.battle && this.battle !== fight) { fight = this.battle; const ctx = context(), vol = level(); if (vol && !this.battle.over && ready(ctx)) { sound(ctx, 'meet', LEVEL.meet * vol, { matters: true }); dip(ctx, 0, .7); } }
    return events.apply(this, arguments);
  };
  const hush = () => { for (const v of [...live]) { const t = v.ctx.currentTime; v.g.gain.cancelScheduledValues(t); v.g.gain.setTargetAtTime(0, t, .025); try { v.src.stop(t + .1); } catch { /* over */ } } };
  return Object.assign(Object.create(voices), {
    ready(cids) { fetchBank(context()); return voices.ready(cids); },
    // its answer decides whether Agora adds its old plain thud: not once ours is there
    play(cid, part, how) { const a = weigh(cid, part, how), b = voices.play(cid, part, how); return b || a; },
    playFilm(cid, how) { const is = voices.playFilm(cid, how), ctx = context(); if (is && ctx) { hush(); quiet = ctx.currentTime + 6; } return is; },
    stopFilm() { quiet = 0; return voices.stopFilm(); },
    hush() { hush(); return voices.hush(); }, get weight() { return { live: live.size, ready: !!clip }; },
  });
}
