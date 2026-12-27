// Agora asks for a champion's figure and voice by name, from its own folders. The ones Concord adds are kept here.
(() => {
  const own = { 'models/shahmaran.glb': 'models/shahmaran.glb', 'sounds/shahmaran.mp3': 'sounds/shahmaran.mp3' };
  const base = window.CONCORD.base + 'origins/', real = window.fetch;
  window.fetch = function (what, ...rest) {
    const url = typeof what === 'string' ? what : what?.url || String(what), f = own[/\/bestiary\/((?:models|sounds)\/[\w-]+\.\w+)/.exec(new URL(url, document.baseURI).pathname)?.[1]];
    return real.call(this, f ? base + f : what, ...rest);
  };
})();
