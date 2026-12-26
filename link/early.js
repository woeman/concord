// Runs before anything else in a game opened by Concord. It gives this game its own places to save, so a Concord session
// can never touch a game saved on the game's own page. Reading and writing one of the keys below goes to Concord's copy.
(() => {
  const C = window.CONCORD, mine = {
    vassalia: k => k === 'vassalia.easy.v1' || /^anatolia81\.(v1|map|rules)$/.test(k),
    agora: k => /^agora-(court|modes-records|rigs-records)/.test(k),
    yew: k => /^yew-/.test(k) && !/speed|sound|mute|music/.test(k),
  }[C.game] || (() => false);
  const at = k => mine(String(k)) ? `concord.${C.session || 'loose'}.save.${k}` : k;
  for (const f of ['getItem', 'setItem', 'removeItem']) {
    const was = Storage.prototype[f];
    Storage.prototype[f] = function (k, ...a) { return was.call(this, this === window.sessionStorage ? k : at(k), ...a); };
  }
})();
