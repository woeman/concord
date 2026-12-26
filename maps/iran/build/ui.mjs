// Makes a map's own frames, tiles and buttons with Vassalia's own drawing tools (tools/ui-*.js and .py).
// The tools only know Vassalia's eight countries, so this copies them to a temporary folder, adds one more, and runs the copies.
// Vassalia itself is only read.
//   node ui.mjs ui-design.mjs ../ui [temporary folder]        needs playwright, and python3 with numpy, scipy and pillow
//   the game folder is ../../../../Anatolia, or set VASSALIA
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { execFileSync } from 'node:child_process'; import { pathToFileURL, fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url)), [design, out, work] = process.argv.slice(2);
if (!design || !out) { console.error('node ui.mjs <design.mjs> <output folder> [temporary folder]'); process.exit(1); }
const game = process.env.VASSALIA || path.resolve(here, '../../../../Anatolia'), D = (await import(pathToFileURL(path.resolve(design)))).default, id = D.id;
const tmp = work ? path.resolve(work) : fs.mkdtempSync(path.join(os.tmpdir(), 'map-ui-')), masks = path.join(tmp, 'masks'), made = path.join(tmp, 'assets/ui', id);
for (const d of ['tools', 'js']) fs.mkdirSync(path.join(tmp, d), { recursive: true });
fs.mkdirSync(made, { recursive: true });

// copy a tool, putting our country in front of each of its lists
const copy = (file, edits) => {
  let s = fs.readFileSync(path.join(game, file), 'utf8');
  for (const [find, put] of edits) { if (!s.includes(find)) throw new Error(`${file} has changed: cannot find "${find}"`); s = s.replace(find, () => put); }
  fs.writeFileSync(path.join(tmp, file), s);
};
const after = (find, text) => [find, find + text];
copy('js/motifs.js', []);
copy('tools/ui-ornament.js', [
  after("split('// ---------- skylines')[0] + '", `\\n' + ${JSON.stringify(D.motif(fs, path.resolve(path.dirname(design))))} + '`),
  after('const FIL = {', `\n  ${id}: ${D.corner},`), after('const FILS = {', `\n  ${id}: ${D.smallCorner},`), after('const CANOPY = {', `\n  ${id}: ${D.canopy},`),
  ['{ tur: tulip(0, -16', `{ ${id}: ${D.crest}, tur: tulip(0, -16`],
]);
copy('tools/ui-worlds.js', [after('const TEX = {', `\n  ${id}() { ${D.tile} },`), after('const SH = {', `\n  ${id}: {${Object.entries(D.shapes).map(([k, v]) => `${k}: ${v}`).join(', ')}},`)]);
copy('tools/ui-relief.py', [after('NATIONS = {', `\n    '${id}': ${D.colours},`), ["'irl': 'globe'}[id]", `'irl': 'globe', '${id}': '${D.lamp}'}[id]`]]);
copy('tools/ui-worlds.py', [
  after('WORLD = {', `\n    '${id}': ${D.metal},`), ["if id in ('tur', 'pak'", `if id in ('${id}', 'tur', 'pak'`], ["in {'tur': ((160, 16", `in {'${id}': ${D.jewels}, 'tur': ((160, 16`],
  ["{'tur': np.hypot(X, Y) - 8", `{'${id}': ${D.cut}, 'tur': np.hypot(X, Y) - 8`], after('PLATE = {', `'${id}': ${D.plate || 'None'}, `),
]);

const tool = f => path.join(tmp, 'tools', f), run = (cmd, ...a) => execFileSync(cmd, a, { stdio: 'inherit' });
await Promise.all(['ui-ornament.js', 'ui-worlds.js'].map(async f => run('node', tool(f), masks, id)));
run('python3', tool('ui-relief.py'), masks, id); run('python3', tool('ui-worlds.py'), masks, id);
fs.mkdirSync(out, { recursive: true });
for (const f of fs.readdirSync(made)) fs.copyFileSync(path.join(made, f), path.join(out, f));
console.log(fs.readdirSync(made).length, 'pictures in', out);
