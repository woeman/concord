// One local server for Concord and the three games, at the same paths they have on GitHub Pages.
// Clone the games beside this repo, then: node tools/serve.mjs [port]
// Folders can be set with ANATOLIA, AGORA and YEW, for instance to the output of each game's own site builder.
// Yew must be a checkout of its gh-pages branch.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const beside = (...names) => names.map(n => path.resolve(HERE, '..', n)).find(d => fs.existsSync(path.join(d, 'index.html')));
const ROOTS = {
  concord: HERE,
  Anatolia: process.env.ANATOLIA || beside('Anatolia', 'anatolia'),
  Agora: process.env.AGORA || beside('agora', 'Agora'),
  yew: process.env.YEW || beside('yew-live', 'yew'),
};
const TYPES = { html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', mjs: 'text/javascript; charset=utf-8', css: 'text/css; charset=utf-8', json: 'application/json', webmanifest: 'application/manifest+json', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', gif: 'image/gif', ico: 'image/x-icon', mp3: 'audio/mpeg', ogg: 'audio/ogg', m4a: 'audio/mp4', wav: 'audio/wav', mp4: 'video/mp4', webm: 'video/webm', woff: 'font/woff', woff2: 'font/woff2', ttf: 'font/ttf', wasm: 'application/wasm', glb: 'model/gltf-binary', md: 'text/plain; charset=utf-8', txt: 'text/plain; charset=utf-8' };

const port = +process.argv[2] || 8100;
http.createServer((req, res) => {
  const end = (code, text) => { res.writeHead(code, { 'content-type': 'text/plain' }); res.end(text); };
  let url;
  try { url = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch { return end(400, 'Bad address'); }
  if (url === '/') { res.writeHead(302, { location: '/concord/' }); return res.end(); }
  const [, site, ...rest] = url.split('/'), root = ROOTS[site];
  if (!root) return end(404, 'Not found');
  if (!rest.length) { res.writeHead(302, { location: `/${site}/` }); return res.end(); }
  // Vassalia's site puts the game itself under play/; its repo keeps the game at the top
  if (site === 'Anatolia' && rest[0] === 'play' && !fs.existsSync(path.join(root, 'play'))) {
    if (rest.length < 2) { res.writeHead(302, { location: '/Anatolia/play/' }); return res.end(); }
    rest.shift();
  }
  let file = path.join(root, ...rest);
  if (file !== root && !file.startsWith(root + path.sep) || rest.some(p => p === '.git')) return end(403, 'No');
  let st = fs.statSync(file, { throwIfNoEntry: false });
  if (st?.isDirectory()) { file = path.join(file, 'index.html'); st = fs.statSync(file, { throwIfNoEntry: false }); }
  if (!st) return end(404, 'Not found');
  const head = { 'content-type': TYPES[path.extname(file).slice(1).toLowerCase()] || 'application/octet-stream', 'cache-control': 'no-cache', 'accept-ranges': 'bytes', 'last-modified': st.mtime.toUTCString() };
  const range = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || '');
  let from = 0, to = st.size - 1, code = 200;
  if (range && (range[1] || range[2])) {
    from = range[1] ? +range[1] : Math.max(0, st.size - +range[2]);
    to = range[1] && range[2] ? Math.min(+range[2], to) : to;
    if (from > to) { res.writeHead(416, { 'content-range': `bytes */${st.size}` }); return res.end(); }
    code = 206; head['content-range'] = `bytes ${from}-${to}/${st.size}`;
  }
  head['content-length'] = st.size ? to - from + 1 : 0;
  res.writeHead(code, head);
  if (req.method === 'HEAD' || !st.size) return res.end();
  fs.createReadStream(file, { start: from, end: to }).on('error', () => res.destroy()).pipe(res);
}).listen(port, '127.0.0.1', () => {
  console.log(`Concord: http://127.0.0.1:${port}/concord/`);
  for (const [k, v] of Object.entries(ROOTS)) console.log(`  /${k}/  ${v || 'NOT FOUND: clone it beside this folder'}`);
});
