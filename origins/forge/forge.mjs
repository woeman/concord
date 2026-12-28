// Pictures and 3D figures for new champions, made with Agora's own tool (Agora/tools/creature-forge.js) and the words in looks.json.
// It spends Meshy credits: 9 a picture, 35 a figure. It stops at the limit Will agreed to on 27 Dec 2026: 220 for five creatures.
//   node origins/forge/forge.mjs concept vishap,tepegoz
//   node origins/forge/forge.mjs model vishap
// Agora's file is only read: it is copied to a temporary folder beside our own looks. A finished stage is never paid for twice.
import { cpSync, mkdtempSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const here = dirname(fileURLToPath(import.meta.url));
const agora = process.env.AGORA || ['Agora', 'agora'].map(n => resolve(here, '../../..', n)).find(existsSync);
const OUT = process.env.OUT || '/mnt/project-files/origins/forge', dir = mkdtempSync(join(tmpdir(), 'forge-'));
try {
  mkdirSync(join(dir, 'tools')); mkdirSync(OUT, { recursive: true });
  cpSync(join(agora, 'tools/creature-forge.js'), join(dir, 'tools/creature-forge.js')); cpSync(join(here, 'looks.json'), join(dir, 'tools/creature-looks.json'));
  process.exitCode = spawnSync(process.execPath, [join(dir, 'tools/creature-forge.js'), ...process.argv.slice(2)], { stdio: 'inherit', env: { ...process.env, OUT, CAP: '220' } }).status ?? 1;
} finally { rmSync(dir, { recursive: true, force: true }); }
