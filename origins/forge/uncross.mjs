// node uncross.mjs <light.glb> <settings.json> <out.glb>   Runs uncross.py and packs its skin back with the same pictures. Needs what rig.mjs needs.
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';

const [src, conf, out] = process.argv.slice(2), here = dirname(fileURLToPath(import.meta.url)), py = process.env.PYTHON ?? 'python3';
const from = createRequire(process.env.NODE_MODULES_DIR.replace(/node_modules\/?$/, '') + '/x.js'), load = n => import(pathToFileURL(from.resolve(n)).href);
const { NodeIO } = await load('@gltf-transform/core'), { ALL_EXTENSIONS } = await load('@gltf-transform/extensions'), { weld, prune } = await load('@gltf-transform/functions');
const dir = mkdtempSync(join(tmpdir(), 'uncross-'));
try {
  const run = (...a) => { const r = spawnSync(py, a, { encoding: 'utf8' }); if (r.status) throw Error((r.stdout + r.stderr).slice(-2500)); return r.stdout; };
  console.log(run('-I', join(here, 'uncross.py'), '--', src, conf, join(dir, 'p.npz')).split('\n').filter(l => /^[A-Z]+ /.test(l)).join('\n'));
  run('-I', '-c', `import numpy as np\nd=np.load(${JSON.stringify(join(dir, 'p.npz'))})\nfor k in d: d[k].tofile(${JSON.stringify(dir + '/')}+k)`);
  const io = new NodeIO().registerExtensions(ALL_EXTENSIONS), doc = await io.read(src), root = doc.getRoot(), read = k => { const b = readFileSync(join(dir, k)); return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); };
  const prim = root.listMeshes()[0].listPrimitives()[0], buffer = root.listBuffers()[0], put = (n, k, type) => prim.setAttribute(n, doc.createAccessor().setType(type).setArray(read(k)).setBuffer(buffer));
  for (const n of prim.listSemantics()) prim.setAttribute(n, null);
  put('POSITION', 'pos', 'VEC3'); put('NORMAL', 'nrm', 'VEC3'); put('TEXCOORD_0', 'uv', 'VEC2'); prim.setIndices(null);
  for (const n of root.listNodes()) n.setMatrix([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]); // the skin is already in place
  await doc.transform(weld(), prune()); await io.write(out, doc);
} finally { rmSync(dir, { recursive: true, force: true }); }
