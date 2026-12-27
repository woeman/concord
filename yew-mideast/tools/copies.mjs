// Makes the patched copies of Yew's own files that this battle needs (yew-mideast/over/). Run it again when Yew changes:
//   node yew-mideast/tools/copies.mjs [path to a checkout of Yew's gh-pages branch]
// Each change is a piece of the original and what goes in its place. If Yew has moved on and a piece is no longer there,
// this stops and says which. Everything not listed here is loaded from Yew itself, unchanged.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { execSync } from 'node:child_process';
import { CHANGES as GATE } from './changes.mjs';
import { MEN } from './men.mjs';
import { light } from '../../yew-short/tools/light.mjs';

// The light, the sky and the last stage of the picture are shared with the short battles.
const LIGHT = light('@/../yew-short/render'), CHANGES = { ...GATE, ...MEN };
// (render/battle3d.js has its rows already, by way of men.mjs.)
for (const [file, rows] of Object.entries(LIGHT)) if (!MEN[file]) CHANGES[file] = [...(CHANGES[file] || []), ...rows.map(([from, to, all]) => [from, to.replaceAll('tide>-9000.', 'false'), all])];      // no tide here

const HERE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const YEW = [process.argv[2], process.env.YEW, path.resolve(HERE, '../../yew'), path.resolve(HERE, '../../yew-live')].find(d => d && fs.existsSync(path.join(d, 'play.html')));
if (!YEW) throw Error('Yew was not found. Give the path to a checkout of its gh-pages branch.');
const commit = execSync('git rev-parse --short HEAD', { cwd: YEW }).toString().trim();
const own = new Set(Object.keys(CHANGES));

for (const [file, changes] of Object.entries(CHANGES)) {
  let s = fs.readFileSync(path.join(YEW, file), 'utf8');
  for (const [from, to, all] of changes) {
    const n = s.split(from).length - 1;
    if (!n || (n > 1 && !all)) throw Error(`${file}: found ${n} times: ${from.slice(0, 90)}`);
    s = s.split(from).join(to);
  }
  // What it imports comes from Yew, unless there is a copy here too.
  const at = path.posix.dirname(file), out = path.posix.join('over', file), up = '../'.repeat(out.split('/').length - 1);
  s = s.replace(/((?:from|import)\s*\(?\s*)'(\.{1,2}\/[^']+)'/g, (all, head, to) => {
    if (to.startsWith('#')) return all;
    const [name, query = ''] = to.split('?'), full = path.posix.join(at, name);
    if (own.has(full)) return all;
    return `${head}'${up}../../yew/${full}${query && '?' + query}'`;
  });
  s = s.replace(/'@\/([^']+)'/g, (_, to) => `'${up}${to}'`);         // '@/x' in a change means yew-mideast/x
  s = s.replace(/new URL\('\.\.\/assets\/([^']+)', import\.meta\.url\)/g, (_, f) => `new URL('./assets/${f}', document.baseURI)`)
    .replace(/new URL\(`\.\.\/assets\/([^`]+)`, import\.meta\.url\)/g, (_, f) => `new URL(\`./assets/${f}\`, document.baseURI)`);
  const to = path.join(HERE, out);
  fs.mkdirSync(path.dirname(to), { recursive: true });
  fs.writeFileSync(to, `// COPY, made by yew-mideast/tools/copies.mjs. Do not edit it: change tools/changes.mjs and run that again.\n// From woeman/yew, branch gh-pages, commit ${commit}, file ${file}, with ${changes.length} changes for the Ishtar Gate.\n${s}`);
  console.log(`${out}  ${changes.length} changes`);
}

// The page: the body of Yew's own play.html, with the words that name France changed.
const html = fs.readFileSync(path.join(YEW, 'play.html'), 'utf8');
let body = html.slice(html.indexOf('<main id="game">'), html.indexOf('</main>') + 7);
const words = [
  ['The field at Agincourt seen from above.', 'The road inside the Ishtar Gate seen from above.'], ['<h1>Yew</h1><p id="loading" role="status">Mustering the army</p>', '<h1>Yew</h1><p id="loading" role="status">Lighting the kiln</p>'],
  ['title="Crowns"', 'title="Bricks"'], ['French still fighting', 'Clay still coming'], ['Historical layout', 'Set them out for me'], ['<figcaption class="overline">From the history</figcaption>', '<figcaption class="overline">On record</figcaption>'],
  ['<svg viewBox="0 0 24 24"><path d="M4 18h16M4 15l-1-8 5 4 4-6 4 6 5-4-1 8z"/></svg>', '<svg viewBox="0 0 24 24"><path d="M3 18h8v-5H3zM13 18h8v-5h-8zM8 11h8V6H8z"/></svg>'],
  ['<button id="head" title="Arrowhead">Broadhead</button>', '<button id="head" title="Arrowhead">Broadhead</button>\n      <button id="sluice">Open the sluice</button>'],
];
for (const [a, b] of words) { if (!body.includes(a)) throw Error('play.html: not found: ' + a); body = body.replace(a, b); }
body = body.replace(/  <section id="menu"[\s\S]*?<\/section>\n\n/, '  <section id="menu" class="screen" hidden><div id="again"></div></section>\n\n');
const page = fs.readFileSync(path.join(HERE, 'tools/page.html'), 'utf8').replace('<!-- BODY -->', () => body).replace('COMMIT', commit);
fs.writeFileSync(path.join(HERE, 'index.html'), page);
console.log('index.html');
