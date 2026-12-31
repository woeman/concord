// Saga III at Hegra: a court before the rock tombs, in hard sun. The set is courts/build/hegra.py.
import { place } from './place.js';
import { dressHegra } from './hegra-materials.js';
const native = place({
  id: 'hegra', name: 'Hegra',
  A: { fog: [0xb9b0a8, 60, 220], hemi: [0xb9cbe6, 0xa8663c, 1.10], sun: [0xffe6c2, 3.0, -12, 13.6, 8.4], exposure: 1, dais: 0x5a3320 }, // the sun stands where hegra.py has it
  fires: [[-1.78, 1.42, -8.35, .50], [1.78, 1.42, -8.35, .50], [-5.0, .75, 5.1, .66], [5.0, .75, 5.1, .66]],                     // on the four horned altars
  fire: .24, shade: [0x3a1408, .52], motes: { n: 110, low: [-7, .2, -8], size: [14, 5, 14], tone: 0xe0a060 },
}, 'buried-treasury.js');

export const { prepare, cameraPose } = native;
export const makeArena = (...a) => dressHegra(native.makeArena(...a));
