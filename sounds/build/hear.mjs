// Draws the sound of one and the same fight, as Agora makes it and as Concord does, without a picture. Prints how loud and how crowded each
// is, and writes both to a folder.   node tools/serve.mjs &  then  node sounds/build/hear.mjs [out folder] [seed]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import { execFileSync, spawnSync } from 'node:child_process';
const out = process.argv[2] || '/tmp/hear', seed = +process.argv[3] || 7, base = process.env.BASE || 'http://127.0.0.1:8100'; fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ['--mute-audio'] }), p = await b.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
await p.route('**/concord/hear.html', r => r.fulfill({ contentType: 'text/html', body: '<script>window.CONCORD={game:"agora",session:"hear",base:"/concord/"}</script><script type="importmap">{"imports":{"three":"/Agora/bestiary/js/vendor/three.module.min.js","three/addons/":"/Agora/bestiary/js/vendor/addons/"}}</script>' }));
await p.goto(base + '/concord/hear.html');
const res = await p.evaluate(async seed => {
  const { finished } = await import('/concord/origins/finished.js'), { CREATURES, byId } = await import('/Agora/bestiary/js/data.js'), { SOUNDS } = await import('/Agora/bestiary/js/creature-sounds.js'), { RIGGED } = await import('/Agora/bestiary/js/roster.js'), { spells } = await import('/Agora/bestiary/js/nocturne-combat.js');
  for (const c of finished) if (!byId[c.id]) { const d = { id: c.id, ...c.data, realm: 'mesopotamia' }; CREATURES.push(d); byId[c.id] = d; RIGGED.add(c.id); SOUNDS[c.id] = c.sounds; spells[c.id] = c.spell; }
  const real = window.fetch, own = new Set(finished.map(c => c.id)); window.fetch = (u, ...a) => { const m = /sounds\/(\w+)\.mp3$/.exec(u); return real(m && own.has(m[1]) ? `/concord/origins/sounds/${m[1]}.mp3` : m && !/concord/.test(u) ? `/Agora/bestiary/sounds/${m[1]}.mp3` : u, ...a); };
  const { createBattle } = await import('/Agora/bestiary/js/sim.js'), side = (l, r) => l.map(([cid, star], i) => ({ cid, star, c: i + 1, r: r + (i % 2), items: [] }));
  const B = createBattle(side([['kingsgate', 2], ['humbaba', 2], ['manticore', 1], ['ifrit', 2], ['lamassu', 2], ['anzu', 3]], 4), side([['illuyanka', 2], ['tomblion', 2], ['marid', 2], ['zahhak', 1], ['karkadann', 2], ['gallu', 3]], 1), seed, { formation: true });
  const ev = [], byU = Object.fromEntries(B.units.map(u => [u.uid, u])); let act = null, t = 1.2;
  while (!B.over && t < 60) { B.step(.05); t += .05; for (const e of B.events.splice(0)) ev.push({ ...e, at: t }); }
  const plays = []; let caster = null, hitter = null; // the same choices as contactSound in Agora's fight3d.js
  for (const e of ev) {
    if (e.t === 'atk') hitter = byU[e.a]; if (e.t === 'cast') { caster = byU[e.u]; plays.push([e.at, caster, 'cast', { contact: spells[caster.cid]?.[3] || .55 }]); }
    const f = byU[e.u], wait = e.how === 'ab' ? spells[caster?.cid]?.[3] || .55 : .28; if (e.t === 'die') plays.push([e.at + .3, f, 'death', {}]);
    if (e.t === 'dmg' && f) { const spell = e.how === 'ab', big = e.n >= f.maxhp / 8, crit = ev.some(x => x.t === 'crit' && x.at === e.at && x.u === e.u); if (!spell && e.how === 'atk' && hitter) plays.push([e.at + wait, hitter, 'strike', { gain: crit ? 1.25 : big ? 1.1 : .85 }]); if (e.how !== 'poison') plays.push([e.at + wait, f, 'hit', { gain: big ? 1.15 : .8 }]); if (big || crit) plays.push([e.at + wait, f, 'heavy', {}]); }
  }
  plays.sort((a, b) => a[0] - b[0]); const long = t + 2.5, made = {}, count = {};
  for (const [name, file] of [['before', '/Agora/bestiary/js/creature-voices.js'], ['after', '/concord/sounds/voices.js']]) {
    const c = new OfflineAudioContext(2, long * 44100, 44100), face = new Proxy(c, { get: (o, k) => { if (k === 'state') return 'running'; const v = o[k]; return typeof v === 'function' ? v.bind(o) : v; } });
    const { createVoices } = await import(file), V = createVoices({ context: () => face, level: () => .85, base: '/Agora/bestiary/' }); V.ready(B.units.map(u => u.cid));
    for (let i = 0; i < 200 && !(B.units.every(u => V.loaded(u.cid)) && (name === 'before' || V.weight().ready)); i++) await new Promise(r => setTimeout(r, 50));
    const slots = new Map(); for (const x of plays) { const k = Math.round(x[0] * 44100 / 128) * 128 / 44100; slots.set(k, [...slots.get(k) || [], x]); }
    let most = 0; if (name === 'after') { const { Board } = await import('/Agora/bestiary/js/board.js'), k = Math.round(1.25 * 44100 / 128) * 128 / 44100; c.suspend(k).then(() => { try { Board.prototype.events.call({ battle: { }, awaitFliers: () => [] }, [{ t: 'x' }]); } finally { c.resume(); } }); slots.delete(k); }
    for (const [k, xs] of slots) if (k > 0 && k < long) c.suspend(k).then(() => { try { for (const [, u, part, how] of xs) {
      if (part !== 'heavy') { V.play(u.cid, part, { star: u.star || 1, pan: (u.x ?? 0) * .05, ...how }); most = Math.max(most, V.weight?.().live || V.sounding); continue; }
      const o = c.createOscillator(), g = c.createGain(), n = c.currentTime; o.frequency.setValueAtTime(120, n); o.frequency.exponentialRampToValueAtTime(42, n + .24); g.gain.setValueAtTime(0, n); g.gain.linearRampToValueAtTime(.34 * .85, n + .004); g.gain.exponentialRampToValueAtTime(.0001, n + .4); o.connect(g).connect(c.destination); o.start(n); o.stop(n + .42);
    } } finally { c.resume(); } });
    const buf = await c.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1), pcm = new Int16Array(L.length * 2); let over = 0; for (let i = 0; i < L.length; i++) { if (Math.abs(L[i]) > .999 || Math.abs(R[i]) > .999) over++; pcm[2 * i] = Math.max(-1, Math.min(1, L[i])) * 32767; pcm[2 * i + 1] = Math.max(-1, Math.min(1, R[i])) * 32767; }
    let s = ''; const u8 = new Uint8Array(pcm.buffer); for (let i = 0; i < u8.length; i += 32768) s += String.fromCharCode(...u8.subarray(i, i + 32768)); made[name] = btoa(s); count[name] = { most, over };
  }
  return { made, count, plays: plays.length, long, winner: B.winner };
}, seed);
for (const [k, v] of Object.entries(res.made)) {
  fs.writeFileSync(`/tmp/${k}.pcm`, Buffer.from(v, 'base64')); execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 's16le', '-ar', '44100', '-ac', '2', '-i', `/tmp/${k}.pcm`, '-b:a', '192k', `${out}/${k}.mp3`]);
  const r = spawnSync('ffmpeg', ['-hide_banner', '-i', `${out}/${k}.mp3`, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr.toString().split('Summary:')[1]; console.log(k, res.count[k], r.replace(/\s+/g, ' ').slice(0, 260));
}
console.log(res.plays, 'sounds in', res.long.toFixed(1), 's, won by', res.winner, 'errors', errs.slice(0, 5)); await b.close();
