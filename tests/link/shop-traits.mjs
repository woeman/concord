// Focused checks for Concord's presentation helpers. Run after checkout:
//   node tests/link/shop-traits.mjs
// Real card rendering and input belong to the separate browser smoke test.
import assert from 'node:assert/strict';
import {offerTraits, readoutPosition} from '../../traits/shop.mjs';

const D = {
  byId: {
    girtablilu: {keys: ['babylon', 'guardian', 'bulwark', 'unknown']},
    anzu: {keys: ['sumer', 'winged', 'binder', 'winged']},
    djinn: {keys: ['arabia', 'trickster', 'conjurer']},
  },
  traitsOf: d => d.keys,
  TRAITS: Object.fromEntries([
    ['babylon', 'Babylon'], ['guardian', 'Guardian'], ['bulwark', 'Bulwark'],
    ['sumer', 'Sumer'], ['winged', 'Winged'], ['binder', 'Binder'],
    ['arabia', 'Arabia'], ['trickster', 'Trickster'], ['conjurer', 'Conjurer'],
  ].map(([key, name]) => [key, {name}])),
};
const names = cid => offerTraits(D, cid).map(t => t.name);
assert.deepEqual(names('girtablilu'), ['Babylon', 'Guardian', 'Bulwark']);
assert.deepEqual(names('anzu'), ['Sumer', 'Winged', 'Binder']);
assert.deepEqual(names('djinn'), ['Arabia', 'Trickster', 'Conjurer']);
assert.deepEqual(names('unknown'), []);
assert.deepEqual(names(null), []);
// A tooltip can be read without falling off desktop, narrow split or phone.
let n = 0;
for (const [vw, vh] of [[1440, 900], [1100, 720], [720, 844], [390, 844], [844, 390]]) {
  for (const left of [0, 90, vw / 2, vw - 100]) for (const top of [0, 100, vh / 2, vh - 100]) {
    const w = Math.min(270, vw - 16), h = 88;
    const p = readoutPosition({left, top, bottom: top + 80, width: 90, height: 80}, w, h, vw, vh);
    assert.ok(p.left >= 8 && p.left + w <= vw - 8 && p.top >= 8 && p.top + h <= vh - 8);
    n++;
  }
}
console.log('Shop trait labels and ' + n + ' tooltip placements passed.');
