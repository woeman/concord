// Deterministic shared-score contract: no audio download, snapshots or game state changed.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
const source = readFileSync(new URL('../../link/score.js', import.meta.url), 'utf8');
const html = readFileSync(new URL('../../index.html', import.meta.url), 'utf8');
const ui = readFileSync(new URL('../../shell/shared-ui.js', import.meta.url), 'utf8');
const adapter = readFileSync(new URL('../../link/score-vassalia.js', import.meta.url), 'utf8');
assert.match(html, /id="sharedControlBtn"[^>]+aria-controls="concordControls"/);
assert.match(html, /id="concordMusicVolume" type="range"/); assert.match(ui, /postMessage\(\{ want \}\)/);
assert.match(adapter, /!window.parent.CONCORD_ALONE/); assert.match(adapter, /#musicBtn,#setBtn/);
const pref = new Map(), listeners = [], requests = []; let live = false, now = 0;
const next = () => { if (live) return; const item = requests.shift(); if (!item) return;
  if (item.signal.aborted) return item.reject(Error('aborted')), next();
  live = true; Promise.resolve(item.hold()).then(() => { live = false; item.resolve(); next(); }); };
const locks = { request: (key, opts, hold) => new Promise((resolve,reject) => {
  assert.equal(key, 'concord-music'); requests.push({ signal: opts.signal, hold, resolve, reject }); next();
}) };
class Channel {
  constructor(name) { assert.equal(name, 'concord-score'); listeners.push(this); }
  postMessage(data) { for (const c of listeners) if (c !== this) c.onmessage?.({ data }); }
}
class AudioMock {
  constructor() { this.paused = true; this.currentTime = 0; this.duration = 120; this.volume = 1; }
  play() { this.paused = false; return Promise.resolve(); }
  pause() { this.paused = true; } removeAttribute() {} load() {}
}
function install(game) {
  const events = new Map(), intervals = new Map(); let serial = 0;
  const register = (e,f) => events.set(e,[...(events.get(e) || []),f]);
  const ctx = { CONCORD: { game, session:'regression', base:'https://example.com/concord/', session_: () => ({ map:'irq', games:['vassalia','agora']}) },
    localStorage: { getItem:k => pref.get(k) ?? null, setItem:(k,v)=>pref.set(k,v) },
    navigator: { locks }, Audio: AudioMock, URL, BroadcastChannel: Channel,
    AbortController, performance:{now:()=>now}, document:{hidden:false,hasFocus:()=>true,addEventListener:register},
    setInterval:f=>{intervals.set(++serial,f);return serial}, clearInterval:i=>intervals.delete(i), addEventListener:register };
  ctx.window = ctx; runInNewContext(source,ctx);
  const emit=(e,a={})=>{for(const f of events.get(e)||[])f(a)};
  emit('DOMContentLoaded'); return { score:ctx.CONCORD.score, emit, tick:()=>{for(const f of intervals.values())f()} };
}
const a = install('vassalia'), b = install('agora');
const pump = () => { for(let i=0;i<8;i++){now+=500;a.tick();b.tick()} };
const active = () => [a,b].filter(p=>p.score.state().holds);
assert.equal(active().length,1); pump();
const before = active()[0].score.state().voices.at(-1).vol;
assert(before>0);
b.score.duck(.12); a.emit('blur'); b.emit('focus'); pump();
assert.equal(active().length,1); assert.equal(active()[0].score.state().voices.at(-1).vol,before);
a.emit('focus'); b.emit('blur'); pump(); assert.equal(active()[0].score.state().voices.at(-1).vol,before);
new Channel('concord-score').postMessage({ want: { on:true,vol:.7 } }); pump();
assert.equal(a.score.want.vol,.7); assert.equal(b.score.want.vol,.7);
assert(Math.abs(active()[0].score.state().voices.at(-1).vol - before*2)<.002);
new Channel('concord-score').postMessage({ want: { on:false,vol:.7 } }); await Promise.resolve(); await Promise.resolve();
assert.equal(active().length,0);
new Channel('concord-score').postMessage({ want: { on:true,vol:.7 } }); await Promise.resolve(); await Promise.resolve(); pump();
assert.equal(active().length,1); assert.equal(a.score.want.vol,.7);
pref.set('concord.music',JSON.stringify({on:true,vol:.3})); a.emit('storage',{key:'concord.music'}); b.emit('storage',{key:'concord.music'}); pump();
assert.equal(a.score.want.vol,.3); assert.equal(b.score.want.vol,.3);
console.log('Shared-score contract passed: focus/scene independent, one lease, global mute/volume, storage fallback and embedded controls.');
