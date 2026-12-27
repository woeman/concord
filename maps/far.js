// From the whole-map view a house is twenty dots wide, and the card was still drawing all of its three thousand faces, for
// every house. This gives each kind of thing on the board a few plainer copies and draws the plainest one whose edges stay
// within about a dot of the real shape. Move in and the full shape is back. Things outside the picture
// are not sent to the card at all. Nothing is taken off the board and nothing moves.
// A plain script for Vassalia's page, straight after js/look3d.js. docs/SPEED.md has the measurements.
const MAPFAR = window.THREE && (() => {
  const T = THREE, STEPS = [56, 36, 24, 15, 9], LEAF = [0.6, 0.4, 0.25, 0.15], LEAST = 120, DOTS = +(/[?&]dots=([\d.]+)/.exec(location.search)?.[1] || 1.3); // cells along a thing's longest side; share of leaves kept; fewest faces worth the trouble; how many dots an edge may be out by
  const off = /[?&]far=0/.test(location.search), kept = new WeakMap(), _m = new T.Matrix4(), _v = new T.Vector3(), _d = new T.Vector3();
  const faces = g => (g.index ? g.index.count : g.attributes.position.count) / 3;
  // The same shape on a coarser grid: corners that fall in one cell become one corner, and faces that close up are dropped.
  function coarse(g, n) {
    const P = g.attributes.position, I = g.index, B = g.boundingBox, c = Math.max(B.max.x - B.min.x, B.max.y - B.min.y, B.max.z - B.min.z) / n, cell = new Map(), at = new Int32Array(P.count), to = new Float32Array(P.count * 3);
    for (let i = 0; i < P.count; i++) {
      const k = Math.floor((P.getX(i) - B.min.x) / c + 0.5) + ',' + Math.floor((P.getY(i) - B.min.y) / c + 0.5) + ',' + Math.floor((P.getZ(i) - B.min.z) / c + 0.5); let j = cell.get(k); if (j === undefined) cell.set(k, j = i);
      at[i] = j; to[i * 3] = P.getX(j); to[i * 3 + 1] = P.getY(j); to[i * 3 + 2] = P.getZ(j);
    }
    const out = [], had = new Set(), N = I ? I.count : P.count;
    for (let i = 0; i < N; i += 3) {
      const a = I ? I.getX(i) : i, b = I ? I.getX(i + 1) : i + 1, d = I ? I.getX(i + 2) : i + 2, x = at[a], y = at[b], z = at[d]; if (x === y || y === z || x === z) continue;
      const lo = Math.min(x, y, z), key = lo === x ? x + ',' + y + ',' + z : lo === y ? y + ',' + z + ',' + x : z + ',' + x + ',' + y; if (had.has(key)) continue; had.add(key); out.push(a, b, d);
    }
    return made(g, to, out);
  }
  // Leaves are too thin for a grid. A share of them is kept, and each one kept grows to cover for those left out.
  function sparse(g, share) {
    const P = g.attributes.position, N = P.count, to = new Float32Array(P.array), out = [], grow = Math.min(2.2, 1 / Math.sqrt(share)); let e = 0;
    for (let i = 0; i < N; i += 3) {
      e += share; if (e < 1) continue; e -= 1; const t = [i, i + 1, i + 2];
      for (const k of [0, 1, 2]) { const m = (to[t[0] * 3 + k] + to[t[1] * 3 + k] + to[t[2] * 3 + k]) / 3; for (const q of t) to[q * 3 + k] = m + (to[q * 3 + k] - m) * grow; }
      out.push(...t);
    }
    return made(g, to, out);
  }
  function made(g, to, out) {
    const f = new T.BufferGeometry(); for (const k in g.attributes) if (k !== 'position') f.setAttribute(k, g.attributes[k]);
    f.setAttribute('position', new T.BufferAttribute(to, 3)); f.setIndex(new T.BufferAttribute(g.attributes.position.count > 65535 ? new Uint32Array(out) : new Uint16Array(out), 1));
    f.boundingBox = g.boundingBox; f.boundingSphere = g.boundingSphere; f.userData.far = true; return f;
  }
  function plan(o) { // what this thing can be drawn as, from full to plain
    const g = o.geometry; let k = kept.get(g); if (k) return k; if (!g.boundingBox) g.computeBoundingBox(); if (!g.boundingSphere) g.computeBoundingSphere();
    const B = g.boundingBox, long = Math.max(B.max.x - B.min.x, B.max.y - B.min.y, B.max.z - B.min.z), leaf = !g.index && /^tree-/.test(o.userData.key || ''), n = faces(g);
    k = { g, n, leaf, long, made: [] }; kept.set(g, k); g.addEventListener('dispose', () => { for (const f of k.made) if (f) f.dispose(); k.made = []; kept.delete(g); });
    return k;
  }
  let list = [], count = 0, seen = null, spare = 0;
  // The walking and flying things of alive.js know themselves by their place in the list, so their list is left as it is.
  const moves = o => { for (; o; o = o.parent) if (o.userData.alive) return true; return false; };
  function gather(scene) {
    list = []; scene.traverse(o => {
      if (!o.isInstancedMesh || !o.geometry.attributes.position || !o.material.isMeshStandardMaterial) return; if (moves(o)) return; if (o.geometry.userData.far) { const f = o.userData.near; if (!f) return; list.push(o); return; }
      if (o.geometry.groups.length || o.geometry.morphAttributes.position || faces(o.geometry) < LEAST || o.geometry.drawRange.start) return; list.push(o);
    });
    for (const o of list) { let s = 0; for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, _m); s = Math.max(s, _m.getMaxScaleOnAxis()); } o.updateWorldMatrix(true, false); o.userData.farS = s * o.matrixWorld.getMaxScaleOnAxis(); }
  }
  // How many dots one board unit covers at the nearest ground in the picture
  function dots(camera, high) { const half = camera.fov * Math.PI / 360, down = Math.asin(Math.min(1, Math.max(0.05, -camera.getWorldDirection(_d).y))), a = Math.min(Math.PI / 2, down + half); camera.getWorldPosition(_v); return high / (2 * Math.tan(half) * Math.max(1, (_v.y - 2) / Math.sin(a))); }
  function choose(scene, camera, high) {
    if (seen !== scene || count++ % 90 === 0) { gather(scene); seen = scene; } const per = dots(camera, high); spare = 1; // at most one new shape a frame, so making them is never felt
    for (const o of list) {
      const now = o.geometry, k = plan(now.userData.far ? { geometry: o.userData.near, userData: o.userData } : o), size = k.long * o.userData.farS * per; let want = -1; // -1 is the full shape
      if (k.leaf) { const each = size * size * 0.8 / k.n; LEAF.forEach((s, i) => { if (each / s < DOTS * 4) want = i; }); } else STEPS.forEach((n, i) => { if (size / n < DOTS) want = i; });
      while (want >= 0 && !k.made[want]) { if (spare > 0) { spare--; const f = k.leaf ? sparse(k.g, LEAF[want]) : coarse(k.g, STEPS[want]); k.made[want] = f; } else want--; }
      const g = want < 0 ? k.g : k.made[want]; if (g !== now) { if (want >= 0) o.userData.near = k.g; o.geometry = g; }
    }
  }
  // Of the many copies of one thing, send only those in the picture. The board's own list is put back as soon as the picture
  // is drawn, so the game never sees the short one. It is made again only when the camera or the list has moved.
  const _p = new T.Matrix4(), _f = new T.Frustum(), _s = new T.Sphere(), eye = new Float64Array(16), short = []; let look = 0;
  function trim(camera) {
    _p.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse); if (_p.elements.some((v, i) => Math.abs(v - eye[i]) > 1e-6)) { eye.set(_p.elements); look++; } _f.setFromProjectionMatrix(_p);
    for (const o of list) {
      if (!o.visible || !o.count) continue; const all = o.instanceMatrix, u = o.userData, g = o.geometry.userData.far ? u.near : o.geometry, tint = o.instanceColor; let c = u.short;
      if (!c || c.all !== all || c.room < o.count) { c = u.short = { all, room: all.count, at: new T.InstancedBufferAttribute(new Float32Array(all.count * 16), 16), tint: tint && new T.InstancedBufferAttribute(new Float32Array(all.count * 3), 3), look: -1 }; c.at.setUsage(T.DynamicDrawUsage); }
      if (c.look !== look || c.v !== all.version || c.of !== o.count || tint && c.tv !== tint.version) {
        c.look = look; c.v = all.version; c.of = o.count; c.tv = tint && tint.version; let n = 0; const from = all.array, to = c.at.array;
        for (let i = 0; i < o.count; i++) { _m.fromArray(from, i * 16); if (!o.matrixWorld.equals(ONE)) _m.premultiply(o.matrixWorld); _s.copy(g.boundingSphere).applyMatrix4(_m); _s.radius = _s.radius * 1.1 + 0.05; if (!_f.intersectsSphere(_s)) continue;
          for (let k = 0; k < 16; k++) to[n * 16 + k] = from[i * 16 + k]; if (tint) for (let k = 0; k < 3; k++) c.tint.array[n * 3 + k] = tint.array[i * 3 + k]; n++; }
        c.n = n; if (n < o.count) { c.at.needsUpdate = true; if (tint) c.tint.needsUpdate = true; }
      }
      if (c.n === o.count) continue; short.push([o, all, tint, o.count]); if (!c.n) { o.visible = false; continue; } o.instanceMatrix = c.at; if (tint) o.instanceColor = c.tint; o.count = c.n;
    }
  }
  const ONE = new T.Matrix4(), mend = () => { for (const [o, all, tint, n] of short) { o.instanceMatrix = all; o.instanceColor = tint; o.count = n; o.visible = true; } short.length = 0; };
  if (!off) T.Scene.prototype.onAfterRender = mend;
  if (!off) T.Scene.prototype.onBeforeRender = function (renderer, scene, camera) {
    if (!camera.isPerspectiveCamera || camera.layers.mask === 2 || typeof V3 === 'undefined' || window.__v3?.().scene !== scene) return;
    mend(); try { choose(scene, camera, renderer.domElement.height); if (!renderer.shadowMap.needsUpdate) trim(camera); } catch (e) { mend(); console.warn('Far shapes', e); T.Scene.prototype.onBeforeRender = () => {}; }
  };
  // On a sharp screen the dots are too small to see a stair in an edge smoothed twice instead of four times, and the canvas
  // itself needs no smoothing, since the lens has done it. Between them they were a quarter of the work.
  const fine = () => (window.devicePixelRatio || 1) >= 1.5;
  if (!off && typeof LOOK3D !== 'undefined') {
    const lens = LOOK3D.lens; LOOK3D.lens = r => { const L = lens(r); if (!L) return L; const draw = L.render; L.render = (s, c, o) => draw(s, c, r.getPixelRatio() >= 1.25 && o.samples > 2 ? { ...o, samples: 2 } : o); return L; };
    const P = HTMLCanvasElement.prototype, get = P.getContext; P.getContext = function (t, o) { return get.call(this, t, this.id === 'map3' && o && fine() && typeof qualityNow === 'function' && qualityNow() !== 'low' ? { ...o, antialias: false } : o); };
  }
  return { coarse, sparse, info: () => list.map(o => [o.userData.key || '', o.count, Math.round(faces(plan(o.geometry.userData.far ? { geometry: o.userData.near, userData: o.userData } : o).g)), Math.round(faces(o.geometry))]) };
})();
