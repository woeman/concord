// Copies the places of the sights (seats.json, written by seats.py) into look.js. Run after seats.py: node maps/israel/build/join-seats.mjs
import fs from 'node:fs'; const at = new URL('../look.js', import.meta.url), seats = JSON.parse(fs.readFileSync(new URL('seats.json', import.meta.url))), s = fs.readFileSync(at, 'utf8');
const list = '{\n' + Object.entries(seats).filter(([, l]) => l.length).map(([n, l]) => `    ${JSON.stringify(n)}: ${JSON.stringify(l)},`).join('\n') + '\n  }'; fs.writeFileSync(at, s.replace(/\/\*seats\*\/[\s\S]*?\/\*end\*\//, `/*seats*/${list}/*end*/`));
