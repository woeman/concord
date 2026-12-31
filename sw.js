// Concord installation support, NOT a full offline game cache.
// Always fetch the network: the individual games and their saves are untouched.
// Scope is relative to this file, never the shared GitHub Pages origin.
const scope = new URL(self.registration.scope);
self.addEventListener('activate', event => event.waitUntil(self.clients.claim()));
self.addEventListener('fetch', event => {
  const request = event.request;
  const url = new URL(request.url);
  // Only handle Concord's entry navigation. Scripts, game frames, assets and
  // all paths outside Concord use their usual network and browser cache policy.
  const entry = url.pathname === scope.pathname || url.pathname === scope.pathname + 'index.html';
  if (request.method !== 'GET' || request.mode !== 'navigate' || url.origin !== scope.origin || !entry) return;
  event.respondWith(fetch(request, { cache: 'no-cache' }).catch(() => new Response(
    '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<title>Concord — connection needed</title><style>body{margin:0;background:#080b10;color:#e4c993;font:18px Georgia,serif;display:grid;min-height:100vh;place-items:center}main{max-width:28rem;padding:2rem;text-align:center}a{color:#9ebcdd}</style>' +
    '<main><h1>Concord</h1><p>Reconnect to the internet to continue.</p><p>Your campaign saves are not changed by this screen.</p><p><a href="./">Try again</a></p></main>',
    { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' } }
  )));
});
