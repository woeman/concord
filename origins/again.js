// Agora asks for a champion's figure by name, from its own folder. The ones Concord has carved again are kept here instead.
(() => {
  const again = new Set(['simurgh', 'girtablilu', 'kusarikku', 'humbaba', 'karkadann']), base = window.CONCORD.base + 'origins/', real = window.fetch;
  window.fetch = function (what, ...rest) {
    const url = typeof what === 'string' ? what : what?.url || String(what), path = new URL(url, document.baseURI).pathname,
      m = /\/bestiary\/((?:models|ranks(?:\/nocturne)?)\/([a-z]+)(?:-[123])?\.glb)$/.exec(path);
    return real.call(this, m && again.has(m[2]) ? base + m[1] : what, ...rest);
  };
})();
