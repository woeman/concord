// The land under each of the five battles: how it lies, what it is painted with, and the light over it. The keys are the
// `look` names in the data. What stands on it is in places/.
//   bank(x, z, h)   height of the ground near the fight. Men are drawn at height 0, so it stays flat where they go.
//   far(x, z, roll) height of the country beyond, out to the skyline.
//   wild            how the far country is painted: 1 bare earth and rock, 2 the same with snow on the heights.
//   moods           the light at the start, in the middle and at the end.
import { FLATS } from './places/flats.js';
import { HEGRA } from './places/hegra.js';
import { COURTYARD } from './places/court.js';
import { GORGE } from './places/gorge.js';
import { MARSH } from './places/marsh.js';

export const LANDS = { flats: FLATS, gorge: GORGE, hegra: HEGRA, court: COURTYARD, marsh: MARSH };
export const PAINTS = Object.values(LANDS).map(l => `if(place>${(l.place - .5).toFixed(1)}&&place<${(l.place + .5).toFixed(1)}){ ${l.paint} }`).join('\n');
