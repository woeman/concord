// Finds what in a picture costs the most. Used by hand from the console, with one game open through lab/speed.js.
const mid = a => [...a].sort((x, y) => x - y)[a.length >> 1], r1 = v => Math.round(v * 10) / 10;
// A fixed piece of work for the card. If this number moves between two measurements, something else was using the card.
let yard = null;
export function calibrate() {
  if (!yard) { const c = document.createElement('canvas'); c.width = 1600; c.height = 900; const g = c.getContext('webgl2'), p = g.createProgram(), s = (t, x) => { const o = g.createShader(t); g.shaderSource(o, x); g.compileShader(o); g.attachShader(p, o); };
    s(g.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'); s(g.FRAGMENT_SHADER, 'precision highp float;uniform float t;void main(){vec2 z=gl_FragCoord.xy/900.-.8;float s=0.;for(int i=0;i<160;i++){z=vec2(z.x*z.x-z.y*z.y,2.*z.x*z.y)*.7+vec2(.2,.3)+t;s+=sin(z.x*3.);}gl_FragColor=vec4(s);}'); g.linkProgram(p); g.useProgram(p);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); yard = { g, t: g.getUniformLocation(p, 't') }; }
  const { g, t } = yard, px = new Uint8Array(4), one = i => { const a = performance.now(); g.uniform1f(t, i * 1e-4); g.drawArrays(g.TRIANGLES, 0, 3); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px); return performance.now() - a; };
  for (let i = 0; i < 6; i++) one(i); return r1(mid(Array.from({ length: 9 }, (_, i) => one(i))));
}
// How long one whole picture takes, card and all.
export function cost(gl, draw, n = 9, warm = 4) {
  const px = new Uint8Array(4), one = () => { const a = performance.now(); draw(); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return performance.now() - a; };
  for (let i = 0; i < warm; i++) one(); return r1(mid(Array.from({ length: n }, one)));
}
// The things in a Vassalia board, dearest first: each is left out in turn and the saving noted.
export function board(w, least = 20000) {
  const v = w.eval('__v3()'), V3 = w.eval('V3'), gl = v.renderer.getContext(); let t = performance.now(); const draw = () => V3.step(t += 16), out = { yard: calibrate(), size: `${gl.drawingBufferWidth}x${gl.drawingBufferHeight}`, whole: cost(gl, draw) };
  const top = new Map(); v.scene.traverse(o => { if (!(o.isMesh || o.isPoints || o.isSprite) || !o.visible) return; const g = o.geometry, n = (g.index ? g.index.count : g.attributes.position.count) / 3 * (o.isInstancedMesh ? o.count : g.instanceCount !== undefined && isFinite(g.instanceCount) ? g.instanceCount : 1);
    const m = [].concat(o.material)[0], k = o.userData.key || (m.userData.sea ? 'sea' : o.userData.p >= 0 ? 'land tile' : m.type + (o.isInstancedMesh ? ' many' : '') + (m.map ? ' map' : '') + ' ' + (o.name || o.parent?.name || '')); const e = top.get(k) || { k, n: 0, list: [] }; e.n += n; e.list.push(o); top.set(k, e); });
  const of = [...top.values()].filter(e => e.n > least || /sea|land/.test(e.k)).sort((a, b) => b.n - a.n).slice(0, 16);
  out.parts = of.map(e => { const l = e.list.map(o => [o, o.visible]); for (const [o] of l) o.visible = false; const c = cost(gl, draw, 5, 2); for (const [o, x] of l) o.visible = x; return [e.k, e.list.length, Math.round(e.n / 1000) + 'k', r1(out.whole - c)]; }).sort((a, b) => b[3] - a[3]);
  const ms = v.q.msaa; v.q.msaa = 2; out.msaa2 = cost(gl, draw); v.q.msaa = 0; out.msaa0 = cost(gl, draw); v.q.msaa = ms;
  const pr = v.renderer.getPixelRatio(), s = [v.renderer.domElement.clientWidth, v.renderer.domElement.clientHeight]; for (const r of [1.5, 1.25, 1]) { v.renderer.setPixelRatio(r); v.renderer.setSize(...s, false); out['at' + r] = cost(gl, draw); } v.renderer.setPixelRatio(pr); v.renderer.setSize(...s, false);
  out.again = cost(gl, draw); out.yardAfter = calibrate(); return out;
}
