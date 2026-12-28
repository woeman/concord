// Saga IV at Susa: the court before Inshushinak's temple a little after sunrise, with the stone of the law standing where Elam stood it. The set is courts/build/susa.py.
import { place } from './place.js';
export const { prepare, cameraPose, makeArena } = place({
  id: 'susa', name: 'Susa',
  A: { fog: [0xb4c4cc, 60, 220], hemi: [0xcfdcec, 0xa8855c, 1.15], sun: [0xffe4be, 2.8, 10.4, 13.1, 11.0], exposure: 1, dais: 0x5a452e }, // the sun stands where susa.py has it
  fires: [[-6.1, 1.42, -7.55, .74], [6.1, 1.42, -7.55, .74], [-7.35, 1.36, 5.0, .72], [7.35, 1.36, 5.0, .72]],                     // in the four bronze bowls
  fire: .24, shade: [0x1f150c, .50], motes: { n: 70, low: [-7, .2, -8], size: [14, 5, 14], tone: 0xffdca0 },
}, 'sun-court.js');
