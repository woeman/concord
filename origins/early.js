// Agora asks for a champion's figure and voice by name, from its own folders. The ones Concord adds are kept here.
(() => {
  const own = new Set(['shahmaran', 'karakoncolos', 'twineagle', 'vishap', 'tepegoz', 'ullikummi']);
  const base = window.CONCORD.base + 'origins/', real = window.fetch;
  window.fetch = function (what, ...rest) {
    const url = typeof what === 'string' ? what : what?.url || String(what), m = /\/bestiary\/((?:models|sounds)\/([\w-]+)\.\w+)$/.exec(new URL(url, document.baseURI).pathname);
    return real.call(this, m && own.has(m[2]) ? base + m[1] : what, ...rest);
  };
})();
