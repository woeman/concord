// Agora asks for a champion's figure and voice by name, from its own folders. The ones Concord adds are kept here.
(() => {
  const own = new Set(['shahmaran', 'karakoncolos', 'twineagle', 'vishap', 'tepegoz', 'ullikummi', 'kingsgate', 'tomblion', 'wanderrocks', 'twins', 'grinmask', 'kulullu', 'ugallu', 'damrat', 'behemoth', 'belserpent', 'ghassul', 'ashmedai', 'cherub', 'camel', 'scorpionbird', 'reem', 'fountaincat', 'pataikos', 'ziz', 'timnasnake', 'litan', 'phoenix', 'eagle', 'tyredog', 'shamir', 'allatlion', 'haftvad', 'sherihurri', 'bee', 'asag', 'incense', 'seahorse', 'gugalanna', 'ramthicket', 'ibex', 'baaras', 'illuyanka', 'gallu', 'ginnaye', 'lamashtu', 'og', 'shihan', 'tombface']);
  // Agora's own champions that Concord has carved again: the same skeleton and clips, a new body
  const again = new Set(['kusarikku', 'humbaba', 'karkadann', 'simurgh', 'girtablilu', 'kingsgate', 'tomblion', 'wanderrocks', 'twins', 'grinmask', 'kulullu', 'ugallu', 'damrat', 'behemoth', 'belserpent', 'ghassul', 'ashmedai', 'cherub', 'camel', 'scorpionbird', 'reem', 'fountaincat', 'pataikos', 'ziz', 'timnasnake', 'litan', 'phoenix', 'eagle', 'tyredog', 'shamir', 'allatlion', 'haftvad', 'sherihurri', 'bee', 'asag', 'incense', 'seahorse', 'gugalanna', 'ramthicket', 'ibex', 'baaras', 'illuyanka', 'gallu', 'ginnaye', 'lamashtu', 'og', 'shihan', 'tombface']); // and the samples, with a figure for each star
  const base = window.CONCORD.base + 'origins/', real = window.fetch;
  window.fetch = function (what, ...rest) {
    const url = typeof what === 'string' ? what : what?.url || String(what), path = new URL(url, document.baseURI).pathname,
      m = /\/bestiary\/((?:models|sounds)\/([\w-]+)\.\w+)$/.exec(path), r = /\/bestiary\/((?:models|ranks(?:\/nocturne)?)\/([a-z]+)(?:-[123])?\.glb)$/.exec(path);
    return real.call(this, m && own.has(m[2]) ? base + m[1] : r && again.has(r[2]) ? base + r[1] : what, ...rest);
  };
})();
