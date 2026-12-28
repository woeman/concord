// Agora's panel of team traits, saying what the eleven classes do. Agora writes the kinds' and roles' sentences itself, from its own
// numbers, so its page is left as it is and only the words of a class are put right as they appear.
import * as own from '../../../Agora/bestiary/modes/js/agora/traits.js?own';
import {CLASSES, STEPS, words} from './classes.js';
export * from '../../../Agora/bestiary/modes/js/agora/traits.js?own';
const by = Object.fromEntries(Object.entries(CLASSES).map(([k, c]) => [c.tag, k]));
function mend(root) {
  for (const x of root.querySelectorAll('[data-pick] small, .trait-head small')) if (x.textContent === 'Role') x.textContent = 'Calling';
  for (const steps of root.querySelectorAll('.trait-steps')) {
    const head = steps.parentElement?.querySelector('.trait-head'), k = by[head?.querySelector('h3')?.textContent]; if (!k) continue;
    for (const step of steps.children) { const i = STEPS.indexOf(+step.querySelector('b')?.textContent), line = step.querySelector('div'), say = i < 0 ? '' : words(k, i + 1); if (say && line.textContent !== say) line.textContent = say; }
  }
}
export function traitPreview(...a) { const t = document.createElement('template'); t.innerHTML = own.traitPreview(...a); mend(t.content); return t.innerHTML; }
let watch;
export function openTraits(o) {
  watch?.disconnect(); own.openTraits(o); mend(o.box);
  watch = new MutationObserver(() => o.box.querySelector('.trait-book') ? mend(o.box) : watch.disconnect()); watch.observe(o.box, {childList: true, subtree: true});
}
// For the list that is always in sight (traits/): what a step does, and the four parts of a class, each at every step it is there for.
export const effect = (k, i) => CLASSES[k] ? words(k, i + 1) : own.effect(k, i);
export const parts = k => { const c = CLASSES[k], up = s => s[0].toUpperCase() + s.slice(1); return c && [[1, 2, 3, 4].map(t => `${c.name} ${c.own(c.v[t])}`), [2, 3, 4].map(t => up(c.all(c.side[t]))), [c.four], [c.five]]; };
