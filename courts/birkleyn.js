// Saga II at Birkleyn: the cave where the Tigris comes out of the mountain, in snow light. The set is courts/build/birkleyn.py.
import { place } from './place.js';
export const { prepare, cameraPose, makeArena } = place({
  id: 'birkleyn', name: 'Birkleyn',
  A: { fog: [0x5f7486, 60, 220], hemi: [0xcfe2f4, 0x3c4650, 1.25], sun: [0xe6f1ff, 2.2, -5, 15, 3], exposure: 1, dais: 0x1c242c }, // day falling through the roof and in from the snow
  fires: [[-1.62, 1.12, -7.75, .46], [1.62, 1.12, -7.75, .46], ...[-1, 1].flatMap(x => [-5.15, 5.1].map(z => [x * 5.0, .86, z, .44])),                    // the bronze bowls
    [-8.98, .47, -.55, .26], [9.02, .04, .9, .26], [-8.93, .32, 4.3, .26], [9.07, .54, 5.2, .26], [-8.68, 0, -4.35, .22], [8.77, .44, -4.55, .22]],                 // the oil lamps on the stones
  fire: .26, shade: [0x05080c, .5], motes: { n: 130, low: [-7, .2, -11], size: [14, 7, 16], tone: 0xc8dcec },                                          // fine snow, blown in
}, 'sanctuary.js');
