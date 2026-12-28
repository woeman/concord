// Battles on Vassalia's map with weight in them. Vassalia draws all its sounds itself, and a battle was a few clicks over a low note. Here
// hooves come in, two lines meet, and a town falls with a crash. Its own sounds for everything else are untouched. It follows Vassalia's
// Sound setting and its loudness (play/door.js puts this after Vassalia's own js/audio.js).
(() => {
  const C = window.CONCORD; if (!C || typeof SFX === 'undefined' || !SFX.ok) return;
  const own = SFX.play, here = new URL('sounds/', C.base).href, past = {}, INSTEAD = new Set(['battle']); let ctx, out, clip, FIELD, last = -9, asked = false;
  const LEVEL = { battle: .85, conquer: .9, lose: .9, revolt: .75, last: .8 };
  async function open() {
    if (asked || !CFG.sound) return; asked = true;
    try {
      ctx = new (window.AudioContext || window.webkitAudioContext)(); out = ctx.createGain(); out.connect(ctx.destination);
      const [m, b] = await Promise.all([import(here + 'index.js'), fetch(here + 'field.mp3').then(r => r.ok ? r.arrayBuffer() : Promise.reject(Error(r.status)))]); FIELD = m.FIELD; clip = await ctx.decodeAudioData(b);
    } catch (e) { console.warn('Concord: Vassalia keeps its own battle sounds.', e); }
  }
  for (const e of ['pointerdown', 'keydown']) addEventListener(e, () => { if (ctx?.state === 'suspended') ctx.resume().catch(() => { }); open(); }, { capture: true });
  SFX.play = name => {
    const all = LEVEL[name] && clip && CFG.sound && ctx.state === 'running' && FIELD[name]; if (!all) return own(name);
    if (!INSTEAD.has(name)) own(name); // its few notes of triumph or loss still say who won
    const t = ctx.currentTime; if (t - last < .25) return; last = t;
    let i = Math.floor(Math.random() * all.length); if (i === past[name] && all.length > 1) i = (i + 1) % all.length; past[name] = i;
    const [at, long] = all[i], src = ctx.createBufferSource(), g = ctx.createGain(); src.buffer = clip; src.playbackRate.value = .95 + Math.random() * .1; g.gain.value = LEVEL[name] * CFG.volume; src.connect(g); g.connect(out);
    src.onended = () => { src.disconnect(); g.disconnect(); }; src.start(t, at, long);
  };
})();
