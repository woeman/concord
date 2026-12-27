// Gives a still champion a skeleton and clips with Agora's own free tools (Agora/tools/rig-creature.mjs), plus the body plans
// Concord needs that Agora does not have yet (plans.py, people.py and soften.py here). Agora's files are only read: they are copied to a temporary folder.
//   node origins/forge/rig.mjs probe <still.glb> <yaw> <picture.png>
//   node origins/forge/rig.mjs rig <still.glb> <settings.json> <out.glb> [skeleton.png]
// Needs what Agora/blender/creatures/README.md lists: NODE_MODULES_DIR, and a Python with bpy, numpy, scipy and pillow.
import { cpSync, mkdtempSync, mkdirSync, readFileSync, writeFileSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const here = dirname(fileURLToPath(import.meta.url));
const agora = process.env.AGORA || ['Agora', 'agora'].map(n => resolve(here, '../../..', n)).find(existsSync);
const dir = mkdtempSync(join(tmpdir(), 'champion-'));
try {
  mkdirSync(join(dir, 'tools')); mkdirSync(join(dir, 'blender'));
  cpSync(join(agora, 'tools/rig-creature.mjs'), join(dir, 'tools/rig-creature.mjs'));
  for (const f of ['rig-creature.py', 'rig-beast.py', 'rig-people.py', 'rig-hop.py']) cpSync(join(agora, 'blender', f), join(dir, 'blender', f));
  const special = readFileSync(join(agora, 'blender/rig_plans_special.py'), 'utf8'), was = "SPECIAL, ROLL = {'insect', 'serpent', 'winged'}, {}";
  if (!special.includes(was)) throw Error('Agora’s rig_plans_special.py has changed: look at how plans.py joins it');
  writeFileSync(join(dir, 'blender/rig_plans_special.py'), special.replace(was, "SPECIAL, ROLL = {'insect', 'serpent', 'winged', 'queen'}, {}") + '\n' + readFileSync(join(here, 'plans.py'), 'utf8'));
  const main = join(dir, 'blender/rig-creature.py'), skinned = 'MAIN = np.array(NAMES)[UWEIGHT.argmax(1)]', body = readFileSync(main, 'utf8');
  if (!body.includes(skinned)) throw Error('Agora’s rig-creature.py has changed: look at how soften.py joins it');
  writeFileSync(main, body.replace(skinned, () => readFileSync(join(here, 'soften.py'), 'utf8') + skinned));
  const men = join(dir, 'blender/rig-people.py'); writeFileSync(men, readFileSync(men, 'utf8') + '\n' + readFileSync(join(here, 'people.py'), 'utf8'));
  const r = spawnSync(process.execPath, [join(dir, 'tools/rig-creature.mjs'), ...process.argv.slice(2).map((a, i) => i && /[/.]/.test(a) ? resolve(a) : a)], { stdio: 'inherit' });
  process.exitCode = r.status ?? 1;
} finally { rmSync(dir, { recursive: true, force: true }); }
