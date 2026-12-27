// Nothing hangs over an edge. The lands stand apart with a gap between them, and a house or tree laid near a border could reach out over it.
// Each piece is measured as it really stands against the flat top of its own land. If any of it is outside, it steps inward, and shrinks a
// little only if stepping is not enough. Hills may move less than the rest. Boats, bridges and the like are left at the water's edge.
//   Loaded by play/door.js after maps/light.js. tests/footing.mjs checks the result on the board itself.
(() => {
  const T = window.THREE; if (!T || !T.InstancedMesh) return;
  const SHORE = /dhow|boat|lenj|ship|heron|bridge|barrage|weir|harbour|noria|siosepol/, PLANT = /^tree-|palm|acacia|juniper|shrub/, STEP = 0.12, FAR = 2.4;
  let tops = {}; const hulls = new WeakMap();

  // the flat top of a land, as triangles seen from above
  function top(mesh) {
    const g = mesh.geometry, q = g.attributes.position.array, ix = g.index && g.index.array, n = ix ? ix.length : q.length / 3, out = []; let high = -Infinity;
    for (let k = 1; k < q.length; k += 3) if (q[k] > high) high = q[k];
    for (let k = 0; k < n; k += 3) { const a = [0, 1, 2].map(c => (ix ? ix[k + c] : k + c) * 3); if (a.every(c => q[c + 1] > high - 0.02)) out.push(a.flatMap(c => [q[c], q[c + 2]])); }
    return out;
  }
  const on = (tris, x, z) => { for (const [a, b, c, d, e, f] of tris) { const s = (x - c) * (b - d) - (a - c) * (z - d), t = (x - e) * (d - f) - (c - e) * (z - f), u = (x - a) * (f - b) - (e - a) * (z - b); if ((s >= 0 && t >= 0 && u >= 0) || (s <= 0 && t <= 0 && u <= 0)) return true; } return false; };
  // the outermost points of a model, 32 ways round
  function hull(g) {
    let h = hulls.get(g); if (h) return h;
    const q = g.attributes.position.array; h = Array.from({ length: 32 }, (_, i) => [Math.cos(i * Math.PI / 16), Math.sin(i * Math.PI / 16), -Infinity, 0]);
    for (let k = 0; k < q.length; k += 3) for (const f of h) { const d = q[k] * f[0] + q[k + 2] * f[1]; if (d > f[2]) { f[2] = d; f[3] = k; } }
    h = h.map(f => [q[f[3]], q[f[3] + 1], q[f[3] + 2]]); hulls.set(g, h); return h;
  }

  // how far to move a piece, and how much of its size to keep
  function settle(key, g, e, land) {
    const tris = tops[land], still = { x: 0, z: 0, k: 1 }; if (!tris || !tris.length) return still;
    const plant = PLANT.test(key), hill = key.startsWith('mt-'); // a plant is judged by its trunk: leaves may reach over
    const pts = plant ? [[0.1, 0], [-0.1, 0], [0, 0.1], [0, -0.1]] : hull(g).map(([x, y, z]) => [e[0] * x + e[4] * y + e[8] * z, e[2] * x + e[6] * y + e[10] * z]);
    let best = still, least = Infinity;
    for (const k of plant ? [1] : hill ? [1, 0.92, 0.84, 0.76, 0.68] : [1, 0.9, 0.8, 0.7]) {
      let x = 0, z = 0;
      for (let far = 0; far <= (plant ? 6 : hill ? 1.8 : FAR); far += STEP) {
        let miss = 0, ox = 0, oz = 0; for (const [px, pz] of pts) if (!on(tris, e[12] + x + px * k, e[14] + z + pz * k)) { miss++; ox += px; oz += pz; }
        if (miss < least) { least = miss; best = { x, z, k }; }
        if (!miss) return best;
        let l = Math.hypot(ox, oz); if (miss === pts.length || l < 1e-6) { const [a, b, c, d, r, f] = tris.reduce((m, t) => { const w = Math.hypot((t[0] + t[2] + t[4]) / 3 - e[12] - x, (t[1] + t[3] + t[5]) / 3 - e[14] - z); return w < m[6] ? [...t, w] : m; }, [0, 0, 0, 0, 0, 0, Infinity]); ox = e[12] + x - (a + c + r) / 3; oz = e[14] + z - (b + d + f) / 3; l = Math.hypot(ox, oz) || 1; } // wholly outside: head for the nearest ground
        x -= ox / l * STEP; z -= oz / l * STEP;
      }
    }
    return best;
  }

  const set = T.InstancedMesh.prototype.setMatrixAt, M = new T.Matrix4();
  T.InstancedMesh.prototype.setMatrixAt = function (j, m) {
    const key = this.userData.key, e = m.elements;
    if (!key || SHORE.test(key) || typeof G === 'undefined' || Math.abs(e[5]) < 1e-4) return set.call(this, j, m);
    const kept = this.userData.footing ||= []; let c = kept[j];
    if (!c || c.at[0] !== e[12] || c.at[1] !== e[14] || c.at[2] !== e[0] || c.at[3] !== e[8]) { // pieces are laid again as lands rise and fall, and each is worked out once
      const land = this.userData.ps ? this.userData.ps[j] : G[Math.floor(e[14]) * W + Math.floor(e[12])] - 1;
      c = kept[j] = settle(key, this.geometry, e, land); c.at = [e[12], e[14], e[0], e[8]];
    }
    if (!c.x && !c.z && c.k === 1) return set.call(this, j, m);
    M.copy(m); for (const i of [0, 1, 2, 4, 5, 6, 8, 9, 10]) M.elements[i] *= c.k; M.elements[12] += c.x; M.elements[14] += c.z;
    return set.call(this, j, M);
  };

  const add = T.Object3D.prototype.add, V = new T.Matrix4();
  T.Object3D.prototype.add = function (...o) {
    const r = add.apply(this, o), m = o[0];
    if (o.length === 1 && m && m.isMesh) try {
      if (!m.isInstancedMesh && m.userData.p >= 0 && m.geometry.type === 'ExtrudeGeometry') { if (m.userData.p === 0) tops = {}; tops[m.userData.p] = top(m); }
      else if (m.isInstancedMesh && m.userData.key && m.userData.ps) for (let j = 0; j < m.count; j++) { m.getMatrixAt(j, V); m.setMatrixAt(j, V); }
    } catch (e) { console.warn('Footing', e); }
    return r;
  };
})();
