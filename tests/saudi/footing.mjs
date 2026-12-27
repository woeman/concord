// Does every landmark on the Saudi Arabia board stand wholly on its own land?
//   node tests/saudi/footing.mjs [address=http://127.0.0.1:8100/concord/play/?game=vassalia&map=sau]
// Start tools/serve.mjs first. Needs Playwright. It opens the real board, takes every model as it is really placed, and drops a line from
// each outermost point of it (32 ways round) onto the board. The line must meet the flat top of that model's own territory. Boats at sea are left out.
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
const need = createRequire(import.meta.url); let pw; try { pw = need('playwright'); } catch { pw = need(execSync('npm root -g').toString().trim() + '/playwright'); }
const url = (process.argv[2] || 'http://127.0.0.1:8100/concord/play/?game=vassalia&map=sau') + '&s=foot' + Date.now();
const b = await pw.chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 900, height: 600 } });
let bad = 0; p.on('pageerror', e => { console.log('PAGE ERROR', e.message); bad++; });
await p.goto(url); await p.waitForFunction('typeof MODELS3D !== "undefined" && MODELS3D.done.sau === true', null, { timeout: 90000 }); await p.waitForTimeout(6000);
const look = () => p.evaluate(async () => {
  let scene = null; const up = THREE.Object3D.prototype.updateMatrixWorld;
  THREE.Object3D.prototype.updateMatrixWorld = function (f) { if (this.isScene && this.children.some(c => c.isGroup)) scene = this; return up.call(this, f); };
  THREE.Scene.prototype.updateMatrixWorld = THREE.Object3D.prototype.updateMatrixWorld; V3.zoomBy(0.98); for (let i = 0; i < 40 && !scene; i++) await new Promise(q => setTimeout(q, 250));
  if (!scene) return { error: 'the board was not found' };
  const tiles = {}, sets = []; scene.traverse(o => { if (o.isInstancedMesh && o.userData.key) sets.push(o); else if (o.isMesh && o.userData.p >= 0 && o.geometry.type === 'ExtrudeGeometry') tiles[o.userData.p] = o; });
  const ray = new THREE.Raycaster(), down = new THREE.Vector3(0, -1, 0), M = new THREE.Matrix4(), v = new THREE.Vector3(), out = []; let n = 0, trees = 0; const lands = new Set();
  // territory tops, as flat triangles in a grid, so that thousands of lines are quick
  const tops = {}; for (const [i, t] of Object.entries(tiles)) { const g = t.geometry, q = g.attributes.position.array, ix = g.index && g.index.array, N = ix ? ix.length : q.length / 3, top = Math.max(...Array.from({ length: q.length / 3 }, (_, k) => q[k * 3 + 1])), T = [];
    for (let k = 0; k < N; k += 3) { const a = [0, 1, 2].map(c => (ix ? ix[k + c] : k + c) * 3); if (a.every(c => q[c + 1] > top - 0.02)) T.push(a.flatMap(c => [q[c], q[c + 2]])); } tops[i] = T; }
  const on = (i, x, z) => tops[i].some(([a, b, c, d, e, f]) => { const s = (x - c) * (b - d) - (a - c) * (z - d), t = (x - e) * (d - f) - (c - e) * (z - f), u = (x - a) * (f - b) - (e - a) * (z - b); return (s >= 0 && t >= 0 && u >= 0) || (s <= 0 && t <= 0 && u <= 0); });
  for (const m of sets) {
    const key = m.userData.key, tree = /palm|acacia|juniper|shrub|^tree-/.test(key), q = m.geometry.attributes.position.array, far = Array.from({ length: 32 }, (_, i) => [Math.cos(i * Math.PI / 16), Math.sin(i * Math.PI / 16), -1e9, 0]);
    for (let k = 0; k < q.length; k += 3) for (const f of far) { const d = q[k] * f[0] + q[k + 2] * f[1]; if (d > f[2]) { f[2] = d; f[3] = k; } }
    for (let j = 0; j < m.count; j++) {
      m.getMatrixAt(j, M); v.setFromMatrixPosition(M); const x0 = v.x, z0 = v.z, land = m.userData.ps ? m.userData.ps[j] : G[Math.floor(z0) * W + Math.floor(x0)] - 1;
      if (key === 'sau-dhow' || !tops[land]) { if (key !== 'sau-dhow') out.push([key, 'no land', +x0.toFixed(1), +z0.toFixed(1)]); continue; }
      if (tree && MAPD.sanctuaries.some(h => Math.hypot(x0 - h.x - 0.5, z0 - h.y - 0.5) < 4)) continue; // the palms round Makkah and Madinah stand on those cities' own paving
      n++; lands.add(land); if (tree) trees++;
      const miss = tree ? (on(land, x0, z0) ? 0 : 1) : far.filter(f => { v.set(q[f[3]], q[f[3] + 1], q[f[3] + 2]).applyMatrix4(M); return !on(land, v.x, v.z); }).length; // a tree is judged by its trunk: leaves may reach over
      if (miss) out.push([key, P[land].n, +x0.toFixed(1), +z0.toFixed(1), miss]);
    }
  }
  return { n, trees, lands: lands.size, tiles: Object.keys(tiles).length, out };
});
// first the opening, then with every territory held, built up and garrisoned, since houses and castles grow with the game
for (const when of ['At the start', 'Every territory held']) {
  if (when !== 'At the start') { await p.evaluate(() => { S.pv.forEach((v, i) => { if (v.o < 0) v.o = i % S.f.length; v.mk = 1; if ('a' in v) v.a = Math.max(v.a, 5); }); renderAll(); }); await p.waitForTimeout(6000); }
  const r = await look(); if (r.error) { console.log(r.error); bad++; break; }
  const by = {}; for (const o of r.out) (by[o[0]] ??= []).push(o.slice(1).join(' ')); bad += r.out.length;
  for (const [k, l] of Object.entries(by)) console.log(`${k}: ${l.length} over the edge, such as ${l.slice(0, 4).join(' | ')}`);
  console.log(`${when}: ${r.n} pieces (${r.trees} plants) on ${r.lands} of ${r.tiles} territories. ${r.out.length ? r.out.length + ' OVER AN EDGE' : 'All stand wholly on their own land.'}`);
}
await b.close(); process.exit(bad ? 1 : 0);
