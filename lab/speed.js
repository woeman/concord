// Measures what Concord costs the machine it is opened on: loading, frames, memory. lab/speed.html is the page for it.
// A game is opened through Concord's own door in a frame. Before its first script runs, its drawing calls are counted and its
// frames are timed. Two numbers matter:
//   rate   frames really drawn each second, as the player gets them (only while the page is in view)
//   cost   milliseconds one frame takes: the script alone, then script and graphics card together. The card is made to finish
//          each frame before the clock stops, so this is the true cost, even when the screen holds the rate at 60.
export const wait = ms => new Promise(r => setTimeout(r, ms));
const mid = a => a.length ? [...a].sort((x, y) => x - y)[a.length >> 1] : 0, high = a => a.length ? [...a].sort((x, y) => x - y)[Math.min(a.length - 1, Math.floor(a.length * .95))] : 0, r1 = v => Math.round(v * 10) / 10;

// Put the counters into a window. It must happen before the game makes its canvas.
export function tap(w, { dpr = 0, pump = false } = {}) {
  if (w.SPEED) return w.SPEED;
  if (dpr) Object.defineProperty(w, 'devicePixelRatio', { value: dpr, configurable: true });
  const M = w.SPEED = { gls: new Set(), draws: 0, tris: 0, tex: 0, sync: false, frames: [], last: 0 }, bytes = new WeakMap();
  const hold = (gl, o, n) => { if (!o) return; M.tex += n - (bytes.get(o) || 0); bytes.set(o, n); };
  for (const K of ['WebGLRenderingContext', 'WebGL2RenderingContext']) {
    const P = w[K]?.prototype; if (!P) continue;
    const on = (f, g) => { const was = P[f]; if (was) P[f] = function (...a) { M.gls.add(this); g.call(this, a); return was.apply(this, a); }; };
    const count = (n, k = 1) => { M.draws++; M.tris += n * k / 3; };
    on('drawArrays', a => count(a[2])); on('drawElements', a => count(a[1])); on('drawArraysInstanced', a => count(a[2], a[3])); on('drawElementsInstanced', a => count(a[1], a[4])); on('drawRangeElements', a => count(a[3]));
    const bound = (gl, t) => gl.getParameter(t === gl.TEXTURE_2D ? gl.TEXTURE_BINDING_2D : t === gl.TEXTURE_3D ? gl.TEXTURE_BINDING_3D : t === gl.TEXTURE_2D_ARRAY ? gl.TEXTURE_BINDING_2D_ARRAY : gl.TEXTURE_BINDING_CUBE_MAP);
    const px = (gl, f) => f === gl.RGBA16F || f === gl.DEPTH32F_STENCIL8 ? 8 : f === gl.RGBA32F ? 16 : f === gl.R8 ? 1 : 4;
    on('texStorage2D', function (a) { const cube = a[0] === this.TEXTURE_CUBE_MAP; hold(this, bound(this, a[0]), a[3] * a[4] * px(this, a[2]) * (cube ? 6 : 1) * (a[1] > 1 ? 1.33 : 1)); });
    on('texImage2D', function (a) { if (a[1]) return; const s = a.length > 6 ? [a[3], a[4]] : [a[5]?.width || a[5]?.videoWidth || 0, a[5]?.height || a[5]?.videoHeight || 0]; hold(this, bound(this, a[0]), s[0] * s[1] * px(this, a[2])); });
    on('renderbufferStorage', function (a) { hold(this, this.getParameter(this.RENDERBUFFER_BINDING), a[2] * a[3] * px(this, a[1])); });
    on('renderbufferStorageMultisample', function (a) { hold(this, this.getParameter(this.RENDERBUFFER_BINDING), a[1] * a[3] * a[4] * px(this, a[2])); });
    for (const f of ['deleteTexture', 'deleteRenderbuffer']) on(f, a => { if (a[0]) { M.tex -= bytes.get(a[0]) || 0; bytes.delete(a[0]); } });
  }
  // pump: keep time with the page's own timers, for a page that is out of sight, where the browser all but stops its frames
  let due = 0, line = []; const own = f => { if (!line.length) { const now = w.performance.now(); due = Math.max(now, due + 1000 / 60); w.setTimeout(() => { const l = line, t = w.performance.now(); line = []; for (const g of l) try { g.f(t); } catch (e) { w.console.error(e); } }, due - now); } line.push({ f, id: ++M.id }); return M.id; };
  if (pump) { M.id = 0; const cut = w.cancelAnimationFrame.bind(w); w.cancelAnimationFrame = id => { line = line.filter(g => g.id !== id); cut(id); }; }
  const raf = pump ? own : w.requestAnimationFrame.bind(w), one = new Uint8Array(4), after = new w.MessageChannel(); let stamp = -1, cur = null;
  // The card works behind the script's back. Asking for one pixel makes the script wait until it is done.
  const finish = () => { for (const gl of M.gls) if (!gl.isContextLost()) { const f = gl.getParameter(gl.FRAMEBUFFER_BINDING); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, one); gl.bindFramebuffer(gl.FRAMEBUFFER, f); } };
  after.port1.onmessage = () => { // everything the window drew for one picture is one frame
    const c = cur, now = w.performance.now(); cur = null; if (!c || M.draws === c.draws) return;
    M.frames.push({ gap: M.last ? now - M.last : 0, cpu: c.cpu, all: c.all, draws: M.draws - c.draws, tris: M.tris - c.tris }); M.last = now; if (M.frames.length > 2000) M.frames.shift();
  };
  w.requestAnimationFrame = f => raf(t => {
    if (t !== stamp || !cur) { stamp = t; cur = { cpu: 0, all: 0, draws: M.draws, tris: M.tris }; after.port2.postMessage(0); }
    const c = cur, n = M.draws, a = w.performance.now();
    try { f(t); } finally { const b = w.performance.now(); c.cpu += b - a; if (M.sync && M.draws !== n) finish(); c.all += w.performance.now() - a; }
  });
  return M;
}

// Open an address in a frame of a given size, with the counters in from the start.
export async function seat(box, src, { w, h, x = 0, y = 0, k = 1, ...how }) {
  const f = document.createElement('iframe'); f.allow = 'autoplay'; Object.assign(f.style, { position: 'absolute', border: 0, left: x + 'px', top: y + 'px', width: w / k + 'px', height: h / k + 'px', transform: `scale(${k})`, transformOrigin: '0 0' });
  const t0 = performance.now(); box.append(f); f.src = src;
  let M = null; while (!M) { await wait(0); const c = f.contentWindow; try { if (c && c.location.href !== 'about:blank' && c.document && c.document.readyState) M = tap(c, how); } catch { /* not yet */ } if (performance.now() - t0 > 30000) throw Error('did not open'); }
  return { f, M, t0, get w() { return f.contentWindow; } };
}
// Wait until it has drawn steadily for a second.
export async function steady(s, limit = 90000) {
  let first = 0; for (;;) { await wait(100); const n = s.M.frames.length; if (!first && n && s.M.frames.at(-1).draws > 12) first = performance.now() - s.t0; if (first && performance.now() - s.t0 - first > 1500) break; if (performance.now() - s.t0 > limit) break; }
  return Math.round(first);
}
export function weigh(w) { let sent = 0, size = 0, n = 0; for (const e of w.performance.getEntriesByType('resource')) { n++; sent += e.transferSize; size += e.decodedBodySize; } return { files: n, sentMB: r1(sent / 1048576), sizeMB: r1(size / 1048576) }; }
// Watch some seats for a while. With sync on, each frame's true cost is taken.
export async function watch(seats, ms, sync) {
  for (const s of seats) { s.M.frames.length = 0; s.M.last = 0; s.M.sync = sync; } await wait(ms); 
  const out = seats.map(s => { const F = s.M.frames.slice(1); s.M.sync = false; const gl = [...s.M.gls].sort((a, b) => b.drawingBufferWidth - a.drawingBufferWidth)[0];
    return { rate: r1(F.length / ms * 1000), gap95: r1(high(F.map(f => f.gap))), worst: r1(Math.max(0, ...F.map(f => f.gap))), script: r1(mid(F.map(f => f.cpu))), ...sync && { cost: r1(mid(F.map(f => f.all))), cost95: r1(high(F.map(f => f.all))) }, draws: Math.round(mid(F.map(f => f.draws))), ktris: Math.round(mid(F.map(f => f.tris)) / 1000), card: Math.round(s.M.tex / 1048576), size: gl ? `${gl.drawingBufferWidth}x${gl.drawingBufferHeight}` : '' }; });
  return out;
}
