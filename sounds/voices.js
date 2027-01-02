// The sound of Agora's fights, from real recordings (sounds/SOURCES.md). Agora draws its fights by computer: every champion's blow, spell and
// fall (Agora/bestiary/js/creature-voices.js), and a few pure notes for a heavy blow, a critical one and a parry. Here the champions strike,
// roar, cast and fall with recorded blows, blades, beasts and thunder, never the same one twice running, and Agora's own are heard only until
// these are loaded. The lighter blows give way for a moment so that a great one is heard. In a window Concord opens this file stands in for
// Agora's (play/door.js). The film of a finishing move keeps its own sound.
import { createVoices as theirs, hasVoice } from '../../Agora/bestiary/js/creature-voices.js?own';
import { SOUNDS } from '../../Agora/bestiary/js/creature-sounds.js';
import { Board } from '../../Agora/bestiary/js/board.js';
import { BLOWS, LAND } from './index.js';
export { hasVoice };
export { meet } from '../../Agora/bestiary/js/creature-voices.js?own';

// How each strikes, what it is made of, the element of its spell and the beast it roars like. A champion's own file can say it:
// sounds: { feel: ['claw', 'rock', 'fire_', 'lion'], ... }
const words = t => Object.fromEntries(t.trim().split('\n').map(l => { const [id, ...f] = l.trim().split(/\s+/); return [id, f]; }));
export const FEEL = words(`
  girtablilu pierce scale light_ giant
  anzu claw flesh storm_ bird
  mushussu bite scale venom_ dragon
  humbaba maul flesh earth_ giant
  lamassu stone rock light_ bull
  tiamat bite scale water_ dragon
  kusarikku maul flesh earth_ bull
  pazuzu claw flesh wind_ demon
  peri force spirit wind_ spirit
  shahmaran lash scale venom_ snake
  manticore claw flesh venom_ lion
  simurgh claw flesh light_ bird
  zahhak bite scale venom_ snake
  huma claw flesh light_ bird
  karkadann pierce flesh earth_ bull
  whitediv maul flesh dark_ giant
  ghoul claw flesh dark_ demon
  nasnas claw flesh dark_ demon
  djinn force spirit storm_ spirit
  bahamut maul scale water_ dragon
  roc claw flesh wind_ bird
  ifrit force spirit fire_ demon
  marid force water water_ spirit
  falak bite scale dark_ snake
  kingsgate blade bronze storm_ giant
  tomblion claw rock earth_ lion
  illuyanka bite scale storm_ dragon
  baaras lash clay fire_ demon
  gugalanna maul flesh water_ bull
  seahorse maul scale water_ bull
  asag stone rock earth_ giant
  bee pierce scale venom_ snake
  haftvad bite flesh venom_ dragon
  allatlion claw rock light_ lion
  sherihurri maul flesh storm_ bull
  tombface stone rock earth_ giant
  ramthicket maul bronze light_ bull
  gallu maul clay fire_ demon
  incense bite scale venom_ snake
  shamir stone rock earth_ snake
  tyredog bite flesh water_ beast
  eagle claw flesh wind_ bird
  phoenix claw flesh fire_ bird
  ziz claw flesh storm_ bird
  og maul flesh earth_ giant
  timnasnake bite bronze venom_ snake
  ibex pierce flesh light_ bull
  shihan blade bronze dark_ giant
  reem pierce flesh earth_ bull
  litan bite scale water_ dragon
  camel maul flesh wind_ beast
  scorpionbird pierce rock venom_ giant
  pataikos maul clay light_ giant
  fountaincat claw rock water_ lion
  ghassul force spirit light_ spirit
  belserpent lash scale earth_ snake
  lamashtu claw flesh dark_ demon
  twins maul clay earth_ giant
  behemoth maul flesh earth_ bull
  kulullu force scale water_ spirit
  damrat bite flesh water_ beast
  mummy maul clay dark_ giant
  scarab maul scale light_ snake
  sphinx claw rock light_ lion
  anansi pierce scale venom_ snake
  banshee force spirit wind_ spirit
  fafnir bite scale fire_ dragon
  bennu claw flesh fire_ bird
  kraken lash flesh water_ dragon
  jormungandr bite scale water_ dragon
  garuda claw flesh wind_ bird
  fenrir bite flesh dark_ beast`);
const LIKE = { claw: 'lion', bite: 'dragon', maul: 'beast', blade: 'giant', pierce: 'snake', lash: 'demon', stone: 'giant', force: 'spirit' }; // when nobody has said
export const feel = cid => { const f = SOUNDS[cid]?.feel || FEEL[cid] || ['maul', 'flesh', 'dark_']; return f[3] ? f : [...f, LIKE[f[0]] || 'beast']; };

const MOST = 14, CROWD = 5, TALL = [1, 1, .93, .86]; // sounds of ours at once; past CROWD the light ones stay out; higher ranks are deeper
const LEVEL = { strike: .59, body: .27, big: .62, crit: .68, cast: .69, cry: .28, fall: .56, die: .34, crash: .72, meet: .52, guard: .47 };
let clip = null, coming = null, clipOf = null;
function fetchBank(ctx) { // once, and decoded away from the drawing. The same few hundred KB serve every champion
  coming ||= fetch(new URL('./blows.mp3', import.meta.url)).then(r => r.ok ? r.arrayBuffer() : Promise.reject(Error(r.status))).catch(() => { coming = null; });
  if (ctx && clipOf !== ctx) { clipOf = ctx; clip = null; coming?.then(b => b && ctx.decodeAudioData(b.slice(0))).then(b => { if (b) clip = b; else clipOf = null; }, () => { }); }
}

export function createVoices(o) {
  const { context, level } = o, voices = theirs(o), live = new Set(), past = {}, last = new Map(), run = new Map(), roared = new Map();
  let ctxOf = null, light, great, quiet = 0; // quiet: until when a finishing move's film has the floor
  function bus(ctx) {
    if (ctxOf === ctx) return; ctxOf = ctx;
    const squeeze = ctx.createDynamicsCompressor(), soft = ctx.createWaveShaper(), curve = new Float32Array(1025);
    squeeze.threshold.value = -14; squeeze.knee.value = 10; squeeze.ratio.value = 3; squeeze.attack.value = .008; squeeze.release.value = .16; // slow enough to let the crack of a blow through
    for (let i = 0; i < 1025; i++) { const x = (i - 512) / 512, a = Math.abs(x); curve[i] = Math.sign(x) * (a < .7 ? a : .7 + .26 * Math.tanh((a - .7) / .26)); }
    soft.curve = curve; light = ctx.createGain(); great = ctx.createGain(); const all = ctx.createGain(); all.gain.value = .92; light.connect(squeeze); great.connect(squeeze); squeeze.connect(soft); soft.connect(all); all.connect(ctx.destination);
  }
  const ready = ctx => { if (!ctx || ctx.state !== 'running') return false; if (!clip || clipOf !== ctx) { fetchBank(ctx); return false; } bus(ctx); instead(ctx); return true; };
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
  // A champion opens its mouth: not again for a while, however fast it fights.
  function roar(ctx, cid, voice, v, how) { const now = ctx.currentTime; if (now - (roared.get(cid) ?? -9) < 2.15) return; roared.set(cid, now); sound(ctx, voice + '_cry', v, how); }
  // Agora's fight draws its heavy blow, critical blow, finishing blow and parry as pure notes (moveSound and accent in its fight3d.js), straight
  // into the same sound card. They are known by their pitch, and a recording is played for them. Its other notes, the court's among them, are let be.
  function instead(ctx) {
    if (ctx.concordNotes) return; ctx.concordNotes = true; const make = ctx.createOscillator; let same = false;
    ctx.createOscillator = function () {
      const o = make.call(ctx), set = o.frequency.setValueAtTime, go = o.start; let hz = 0;
      o.frequency.setValueAtTime = function (v, t) { hz ||= v; return set.call(this, v, t); };
      o.start = function (...a) {
        const f = hz || o.frequency.value, near = x => Math.abs(f / x - 1) < .065, tri = o.type === 'triangle', sine = o.type === 'sine';
        const kind = !level() || !clip || clipOf !== ctx ? '' : sine && f === 120 ? 'heavy' : sine && f === 88 ? 'finish' : sine && (f === 660 || f === 988) ? 'crit' : tri && f === 440 ? 'guard' : tri && hz && near(560) ? 'guard' : tri && hz && near(430) ? 'lock' : '';
        if (kind || same) o.disconnect(); if (kind && !same) { same = true; queueMicrotask(() => { same = false; }); }
        if (kind && ready(ctx)) stand(ctx, kind);
        return go.apply(this, a);
      };
      return o;
    };
  }
  let heavy = -9, guard = -9;
  function stand(ctx, kind) {
    const now = ctx.currentTime, vol = level(); if (now < quiet) return;
    if (kind === 'finish') sound(ctx, 'crash', LEVEL.crash * vol, { matters: true });
    else if (kind === 'heavy' && now - heavy > .09) { heavy = now; sound(ctx, 'big', LEVEL.big * vol * .9, { matters: true }); dip(ctx, 0, .55); }
    else if ((kind === 'guard' || kind === 'lock') && now - guard > .12) { guard = now; sound(ctx, 'guard', LEVEL.guard * vol, { rate: kind === 'lock' ? .82 : 1 }); }
  }
  function dip(ctx, wait = 0, deep = .5) { const t = ctx.currentTime + wait; light.gain.cancelScheduledValues(ctx.currentTime); light.gain.setTargetAtTime(deep, t, .012); light.gain.setTargetAtTime(1, t + .16, .09); }

  function weigh(cid, part, { star = 1, pan = 0, contact = 0, speed = 1, gain = 1 } = {}) {
    const ctx = context(), vol = level(); if (!vol || !ready(ctx) || ctx.currentTime < quiet) return false;
    const now = ctx.currentTime, key = cid + part, [how, body, element, voice] = feel(cid), tall = TALL[star] || 1, fast = speed > 1 ? 1 + Math.min(.12, (speed - 1) * .04) : 1;
    if (now - (last.get(key) ?? -9) < (part === 'death' ? 0 : part === 'cast' ? .12 : .075)) return false; last.set(key, now);
    if (part === 'strike') { // gain says how hard, in Agora's own numbers: 1.25 a critical blow, 1.1 a great one
      const crit = gain >= 1.2, big = gain >= 1.05; if (!big && live.size >= CROWD) return true;
      const was = run.get(cid), n = was && now - was.at < 1.7 ? Math.min(5, was.n + 1) : 0; run.set(cid, { at: now, n }); // one who keeps hitting winds up
      sound(ctx, how, LEVEL.strike * vol * (big ? 1.15 : .75) * (1 + n * .03), { pan, speed, rate: tall * fast * (1 + n * .018), matters: big });
      if (crit) sound(ctx, 'crit', LEVEL.crit * vol, { pan, speed, rate: tall, matters: true }); else if (big) sound(ctx, 'big', LEVEL.big * vol, { pan, speed, rate: tall, matters: true });
      if (big) { dip(ctx, 0, crit ? .4 : .55); heavy = now; }
      if (crit || big && Math.random() < .2) roar(ctx, cid, voice, LEVEL.cry * vol * .8, { pan, rate: tall, wait: .02 });
    } else if (part === 'hit') { if (live.size < CROWD || gain > 1) sound(ctx, body, LEVEL.body * vol * gain, { pan, speed, rate: tall * fast }); }
    else if (part === 'cast') {
      const land = LAND / tall, meets = contact / speed, early = land - meets, late = Math.max(0, Math.min(.1, early)); // the burst falls as the spell lands, or a tenth of a second behind it so that more of the rush is heard
      sound(ctx, element, LEVEL.cast * vol * Math.min(1.25, gain) * (1 + (star - 1) * .06), { pan, speed: 1, rate: tall, from: Math.max(0, early - late), wait: Math.max(0, -early), matters: true }); dip(ctx, Math.max(0, meets + late), .45);
      roar(ctx, cid, voice, LEVEL.cry * vol, { pan, rate: tall, matters: true });
    } else if (part === 'death') { const huge = star > 2; sound(ctx, huge ? 'crash' : 'fall', LEVEL[huge ? 'crash' : 'fall'] * vol, { pan, rate: tall, matters: true, wait: .05 }); sound(ctx, voice + '_die', LEVEL.die * vol, { pan, rate: tall, matters: true }); if (body !== 'flesh') sound(ctx, body, LEVEL.body * vol * 1.3, { pan, rate: .82, wait: .16 }); }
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
    // what it answers decides whether Agora adds a plain thud of its own: not once these are there
    play(cid, part, how) { const ctx = context(); return level() && ready(ctx) ? (weigh(cid, part, how), true) : voices.play(cid, part, how); },
    playFilm(cid, how) { const is = voices.playFilm(cid, how), ctx = context(); if (is && ctx) { hush(); quiet = ctx.currentTime + 6; } return is; },
    stopFilm() { quiet = 0; return voices.stopFilm(); },
    hush() { hush(); return voices.hush(); },
  }, { weight: () => ({ live: live.size, ready: !!clip }) });
}
