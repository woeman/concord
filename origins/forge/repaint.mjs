// Agora's tools/creature-bake.mjs keeps a sculpture's own texture layout. When that layout is cut into thousands of scraps (fur beside cloth),
// thinning the figure smears one scrap over the next. This thins the bare shape instead, lays the skin out afresh and paints it again from
// the dense sculpture: colour, shine and fine shape (repaint.py).
//   node origins/forge/repaint.mjs <dense.glb> <out.glb> <settings.json>
// settings: "bake": {"fine": triangles, "rest": triangles, "boxes": [[[forward], [left], [up]], ...]}, where the boxes say which part gets the "fine" share. "sheer": cloth of one skin, seen from both sides.
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, readFileSync, statSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
const [src, out, conf] = process.argv.slice(2), here = dirname(fileURLToPath(import.meta.url)), B = JSON.parse(readFileSync(conf, 'utf8')).bake;
const from = createRequire(process.env.NODE_MODULES_DIR.replace(/node_modules\/?$/, '') + '/x.js'), load = n => import(pathToFileURL(from.resolve(n)).href);
const { NodeIO } = await load('@gltf-transform/core'), { ALL_EXTENSIONS } = await load('@gltf-transform/extensions'), { weld, prune, dedup, compactPrimitive } = await load('@gltf-transform/functions');
const { MeshoptSimplifier: M } = await load('meshoptimizer'), sharp = (await load('sharp')).default; await M.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS), dir = mkdtempSync(join(tmpdir(), 'repaint-'));
try {
  const doc = await io.read(src), root = doc.getRoot(), prim = root.listMeshes()[0].listPrimitives()[0], old = prim.getMaterial();
  for (const s of prim.listSemantics()) if (s !== 'POSITION') prim.setAttribute(s, null);
  await doc.transform(weld());
  const P = Float32Array.from(prim.getAttribute('POSITION').getArray()), lo = [9, 9, 9], hi = [-9, -9, -9]; let I = Uint32Array.from(prim.getIndices().getArray());
  for (let i = 0; i < P.length; i++) { lo[i % 3] = Math.min(lo[i % 3], P[i]); hi[i % 3] = Math.max(hi[i % 3], P[i]); }
  const before = I.length / 3; [I] = M.simplify(I, P, 3, 500000 * 3, .01, []);
  const at = v => [P[v * 3 + 2] - (lo[2] + hi[2]) / 2, P[v * 3] - (lo[0] + hi[0]) / 2, P[v * 3 + 1] - lo[1]], parts = [[], []];
  for (let t = 0; t < I.length; t += 3) { const q = at(I[t]); parts[B.boxes.some(b => b.every((r, k) => !r || (r[0] ?? -9) <= q[k] && q[k] <= (r[1] ?? 9))) ? 0 : 1].push(I[t], I[t + 1], I[t + 2]); }
  const cut = parts.map((p, k) => { const [ix, e] = M.simplify(Uint32Array.from(p), P, 3, (k ? B.rest : B.fine) * 3, .05, ['LockBorder', 'Prune']); console.log(k ? 'rest' : 'fine', p.length / 3, '->', ix.length / 3, 'error', e.toFixed(4)); return ix; });
  const all = new Uint32Array(cut[0].length + cut[1].length); all.set(cut[0]); all.set(cut[1], cut[0].length); prim.getIndices().setArray(all); prim.setMaterial(doc.createMaterial('skin')); compactPrimitive(prim); old.dispose();
  await doc.transform(prune()); await io.write(join(dir, 'light.glb'), doc);
  const run = spawnSync(process.env.PYTHON ?? 'python3', ['-I', join(here, 'repaint.py'), '--', src, join(dir, 'light.glb'), dir], { encoding: 'utf8', maxBuffer: 1 << 28 });
  if (run.status || !/^PAINTED/m.test(run.stdout)) throw Error((run.stdout + run.stderr).slice(-2500));
  const done = await io.read(join(dir, 'painted.glb')), mat = done.getRoot().listMaterials()[0], q = { colour: [1536, 86], surface: [512, 84], normal: [1024, 88] };
  const tex = async n => done.createTexture(n).setImage(new Uint8Array(await sharp(join(dir, n + '.png')).removeAlpha().resize(q[n][0], q[n][0], { kernel: 'lanczos3' }).jpeg({ quality: q[n][1], chromaSubsampling: '4:4:4' }).toBuffer())).setMimeType('image/jpeg');
  mat.setBaseColorTexture(await tex('colour')).setBaseColorFactor([1, 1, 1, 1]).setMetallicRoughnessTexture(await tex('surface')).setMetallicFactor(1).setRoughnessFactor(1).setNormalTexture(await tex('normal')).setNormalScale(1).setEmissiveTexture(null).setEmissiveFactor([0, 0, 0]).setDoubleSided(!!B.sheer);
  await done.transform(prune(), dedup()); await io.write(out, done);
  console.log(`${out}: ${before} -> ${all.length / 3} triangles, ${(statSync(out).size / 1048576).toFixed(1)} MB`);
} finally { rmSync(dir, { recursive: true, force: true }); }
