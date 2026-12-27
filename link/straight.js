// Straight to the match. On its own page Vassalia opens on a menu: it builds the whole of Turkey behind it, and a harbour in 3D
// in front, and only then the map you asked for. At Concord's table nobody sees either, so neither is built. This stands after
// the game's drawing and before its first page. link/vassalia.js opens the match once the map's models are here, so the board
// is built once and not twice. Nothing is stored, and the menu's harbour is there again for anyone who opens the menu.
(() => {
  const C = window.CONCORD; if (!C?.session || typeof TITLE3D === 'undefined' || typeof V3 === 'undefined') return;
  const VIEW = 'anatolia81.view', get = Storage.prototype.getItem, mount = TITLE3D.mount; let shut = true;
  Storage.prototype.getItem = function (k, ...a) { return shut && k === VIEW ? 'flat' : get.call(this, k, ...a); }; // the board is not drawn yet
  TITLE3D.mount = () => true;
  C.open3d = () => { if (!shut) return; shut = false; Storage.prototype.getItem = get; TITLE3D.mount = mount; if (V3.ok && localStorage.getItem(VIEW) !== 'flat') set3d(true); };
})();
