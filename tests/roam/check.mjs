// Do the six maps decode, and do the flight numbers stay as the page promises?
//   node tests/roam/check.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const bad = [];
const no = (ok, words) => { if (!ok) bad.push(words); };

const load = file => {
  const MAPS = {};
  new Function('MAPS', fs.readFileSync(file, 'utf8'))(MAPS);
  return Object.values(MAPS)[0];
};
const decode = M => {
  const b = Buffer.from(M.g, 'base64'), G = [];
  for (let i = 0; i < b.length; i += 2) for (let k = 0; k < b[i + 1]; k++) G.push(b[i]);
  return G;
};

const files = {
  irq: 'roam/irq.js',
  tig: 'maps/tigris/map.js',
  sau: 'maps/saudi/map.js',
  irn: 'maps/iran/map.js',
  bab: 'maps/babylon/map.js',
  ahw: 'maps/marshes/map.js',
};

for (const [id, file] of Object.entries(files)) {
  const M = load(path.join(HERE, file));
  no(M && M.id === id, `${file} is not ${id}`);
  if (!M) continue;
  const G = decode(M);
  no(G.length === M.W * M.H, `${M.name}: the grid has ${G.length} cells, not ${M.W * M.H}`);
  no(M.p.length >= 19, `${M.name} has too few provinces`);
  no(M.p.every(p => p.n && Number.isFinite(p.lx) && Number.isFinite(p.ly)), `${M.name} has a province with no place`);
}

const page = fs.readFileSync(path.join(HERE, 'roam/roam.js'), 'utf8');
no(page.includes('2: 2') && page.includes('5: 5') && page.includes('10: 10'), 'hyperspeed is not 2, 5 and 10');
no(page.includes('KeyZ') && page.includes('KeyX') && page.includes('KeyC') && page.includes('KeyV'), 'the air tricks are missing');
no(page.includes('loop') && page.includes('left') && page.includes('right') && page.includes('leaf'), 'a loop, both rolls, or the falling leaf is missing');
no(fs.existsSync(path.join(HERE, 'roam/three.module.min.js')), 'three.js is missing');
no(fs.existsSync(path.join(HERE, 'roam/index.html')), 'the flight page is missing');

console.log(bad.length ? bad.join('\n') : 'Six maps decode. Hyperspeed is 2, 5 and 10. The air tricks are named.');
process.exit(bad.length ? 1 : 0);
