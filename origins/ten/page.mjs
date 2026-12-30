// The one page of Agora's guide that explains a bonus names two Assassins. They are Hunters now, and the next step is at three.
import {BASICS} from '../../../Agora/bestiary/modes/js/agora/howto.js';
import {bondExample} from '../../../Agora/bestiary/js/synergies.js';
const p = BASICS.find(x => x.title === 'Reading a synergy');
if (p) Object.assign(p, {text: 'A shared homeland, kind or calling can unlock a bonus. Peri and Nasnas are both Hunters. Together they can hit twice as hard.', dia: bondExample([{cid: 'peri'}, {cid: 'nasnas'}], 'hunter'),
  list: [['✓', 'Active · 2', 'means the first bonus is already working.'], ['↗', '2/3', 'means you have two of the three needed for the next bonus. A second Peri adds nothing to this count.']]});

// The ten peoples (lands.js): Agora's pages still say Mesopotamian here and there. Its guide is put right once, and the sentences it writes about the
// Ishtar Gate as they appear.
import {on} from './lands.js';
import * as guide from '../../../Agora/bestiary/modes/js/agora/howto.js';
if (on) {
  const gate = t => t.replace(/Mesopotamian creature/g, 'Babylonian creature'), both = t => t.replace(/Mesopotamian creatures/g, 'Sumerian and Babylonian creatures'), seen = new Set();
  (function mend(o) { if (!o || typeof o !== 'object' || seen.has(o) || Object.isFrozen(o)) return; seen.add(o); const brick = /brick/i.test(JSON.stringify(o)); for (const k of Object.keys(o)) if (typeof o[k] === 'string') { if (/Mesopotamian creature/.test(o[k])) o[k] = brick && !/power|god/i.test(o[k]) ? gate(o[k]) : both(o[k]); } else mend(o[k]); })({...guide});
  const box = document.getElementById('box');
  if (box) new MutationObserver(() => { const w = document.createTreeWalker(box, NodeFilter.SHOW_TEXT); for (let t; t = w.nextNode();) if (t.data.includes('Mesopotamian creature')) t.data = gate(t.data); }).observe(box, {childList: true, subtree: true});
}
