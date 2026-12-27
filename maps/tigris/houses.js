// The houses of the headwaters: black basalt banded with pale limestone, grey field stone and slate, last winter's snow on every roof.
// They stand in for the game's own towns, barns, castles and mines on this map only. A plain script for the game's page, after
// look.js and sights.js. If a model can't be fetched, the piece it replaces stays. How they are made: build/models/tigris.py.
(() => {
  const ID = 'tig', HERE = typeof document !== 'undefined' && document.currentScript ? new URL('.', document.currentScript.src).href : ''; if (!HERE || typeof MODELS3D === 'undefined' || typeof CONCORD_GLB === 'undefined') return;
  // the game's piece: how wide it stands, in the game's scenery units
  const M = MODELS3D, KEY = n => `${ID}-m-${n}`, SIZE = { house: 0.52, 'house~2': 0.5, 'house~3': 0.52, village: 1.05, town: 1.3, farm: 1.0, tractor: 0.42, mill: 0.75, mine: 0.9, castle: 1.2, stall: 0.36, shrine: 0.62, sign: 0.6 }, FILE = { 'house~2': 'house2', 'house~3': 'house3', tractor: 'hay' };
  const was = { need: M.need, versions: M.versions, get: M.get }, keys = Object.keys(SIZE), wide = Object.fromEntries(keys.map(k => [KEY(k), SIZE[k]])); let asked = null;
  M.need = id => id !== ID ? was.need(id) : asked || (asked = Promise.all(keys.map(k => CONCORD_GLB(`${HERE}models/tig-${FILE[k] || k}.glb`).then(({ g, tx }) => { M.geo[KEY(k)] = g; M.size[KEY(k)] = g.boundingBox.max.y; M.pic[KEY(k)] = tx; if (k === 'sign' || k === 'shrine') M.geo[`${ID}-${k}`] = g; }).catch(e => { M.failed.push(KEY(k)); console.warn('Headwaters model missing', e.message); })))
    .then(() => { if (keys.some(k => M.geo[KEY(k)])) { M.done[ID] = true; if (M.onReady) M.onReady(ID); } else return was.need(ID); }));
  // nothing is given out until every model is in: the game lays its board again only if it stood without any models before
  M.versions = (id, piece) => { if (id === ID && !M.done[ID]) return []; const mine = id === ID ? keys.filter(k => (k === piece || k.startsWith(piece + '~')) && M.geo[KEY(k)]).map(KEY) : []; return mine.length ? mine : was.versions(id, piece); };
  M.get = (key, s) => !(key in wide) ? was.get(key, s) : M.geo[key] ? { g: M.geo[key], k: 1.3 * wide[key] * s } : null;
})();
