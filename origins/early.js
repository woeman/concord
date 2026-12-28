// Agora asks for a champion's figure and voice by name, from its own folders. The ones Concord adds are kept here.
(() => {
  const own = new Set(['shahmaran', 'karakoncolos', 'twineagle', 'vishap', 'tepegoz', 'ullikummi']);
  // Agora's own champions that Concord has carved again: the same skeleton and clips, a new body
  const again = new Set(['kusarikku', 'humbaba', 'karkadann']);
  const base = window.CONCORD.base + 'origins/', real = window.fetch;
  window.fetch = function (what, ...rest) {
    const url = typeof what === 'string' ? what : what?.url || String(what), path = new URL(url, document.baseURI).pathname,
      m = /\/bestiary\/((?:models|sounds)\/([\w-]+)\.\w+)$/.exec(path), r = /\/bestiary\/(ranks\/nocturne\/(\w+)-[123]\.glb)$/.exec(path),
      one = path.endsWith('/bestiary/models/karkadann.glb');   // his first star has its own place in Agora
    return real.call(this, m && own.has(m[2]) ? base + m[1] : r && again.has(r[2]) ? base + r[1] : one ? base + 'ranks/nocturne/karkadann-1.glb' : what, ...rest);
  };
})();
