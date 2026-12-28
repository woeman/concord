// The one page of Agora's guide that explains a bonus names two Assassins. They are Hunters now, and the next step is at three.
import {BASICS} from '../../../Agora/bestiary/modes/js/agora/howto.js';
import {bondExample} from '../../../Agora/bestiary/js/synergies.js';
const p = BASICS.find(x => x.title === 'Reading a synergy');
if (p) Object.assign(p, {text: 'A shared homeland, kind or calling can unlock a bonus. Peri and Nasnas are both Hunters. Together they can hit twice as hard.', dia: bondExample([{cid: 'peri'}, {cid: 'nasnas'}], 'hunter'),
  list: [['✓', 'Active · 2', 'means the first bonus is already working.'], ['↗', '2/3', 'means you have two of the three needed for the next bonus. A second Peri adds nothing to this count.']]});
