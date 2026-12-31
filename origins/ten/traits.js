// Agora's panel of team traits, saying what the eleven classes do. Agora writes the kinds' and roles' sentences itself, from its own
// numbers, so its page is left as it is and only the words of a class are put right as they appear.
import * as own from '../../../Agora/bestiary/modes/js/agora/traits.js?own';
import {CLASSES, STEPS, words} from './classes.js';
import {iraqEnabled, IRAQ, originWords as iraqWords} from './iraq.js';
import {isLand, originWords as landWords, MARKS} from './lands.js';
import {ORIGINS, STEPS as ORIGIN_STEPS} from './origins.js';
import {pairCards} from './pair-ui.js';
const fine = k => isLand(k) || iraqEnabled && IRAQ.includes(k), originWords = (k, i) => isLand(k) ? landWords(k, i) : iraqWords(k, i);
export function crest(k){return fine(k)?`<svg class="sigil" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="${MARKS[k]}"/></svg>`:own.crest(k)}
export * from '../../../Agora/bestiary/modes/js/agora/traits.js?own';
const by = Object.fromEntries(Object.entries(CLASSES).map(([k, c]) => [c.tag, k]));
function mend(root, G) {
  for (const x of root.querySelectorAll('[data-pick] small, .trait-head small')) if (x.textContent === 'Role') x.textContent = 'Calling';
  for (const steps of root.querySelectorAll('.trait-steps')) {
    const head = steps.parentElement?.querySelector('.trait-head'), name=head?.querySelector('h3')?.textContent, fk=Object.keys(ORIGINS).find(k=>ORIGINS[k].name===name&&fine(k)), k = by[name]||fk; if (!k) continue;
    if(fine(k)){
      const icon=head.querySelector('i.trait-art'); if(icon)icon.outerHTML=crest(k);
      const x = G && isLand(k) ? own.traitData(G,k) : null;
      for(const step of steps.children){const i=ORIGIN_STEPS.indexOf(+step.querySelector('b')?.textContent); if(i>=0){
        const line=step.querySelector('div'), unavailable=x && ORIGIN_STEPS[i]>x.cap;
        const t=originWords(k,i);if(line.textContent!==t)line.textContent=t;
        if(unavailable){ const badge=step.querySelector('small'); if(badge.textContent!=='Not here')badge.textContent='Not here'; step.dataset.step='Unavailable'; }
      }}
      if(x && x.cap < x.T.th.at(-1)){const note=steps.parentElement?.querySelector('.trait-note'), max=x.T.th.filter(v=>v<=x.cap).at(-1)||0, say=`Match maximum ${max}; higher steps unavailable in this pool`; if(note && note.textContent!==say)note.textContent=say; const count=head.querySelector('strong'), score=max ? `${x.n}/${max} max` : 'Outside pool'; if(count&&count.textContent!==score)count.textContent=score;}
      continue;
    }
    for (const step of steps.children) { const i = STEPS.indexOf(+step.querySelector('b')?.textContent), line = step.querySelector('div'), say = i < 0 ? '' : words(k, i + 1); if (say && line.textContent !== say) line.textContent = say; }
  }
  // The compact screen opens this exact book; its pair list includes dragon/carry edges,
  // not only the named local shop origins. Never add a gameplay trait or change its threshold.
  const list=root.querySelector('.trait-book .trait-list'), cards=G && pairCards(G,own.traitData);
  if(list && G) for(const b of list.querySelectorAll('[data-pick]')){const k=b.dataset.pick;if(!isLand(k))continue;const x=own.traitData(G,k), max=x.T.th.filter(v=>v<=x.cap).at(-1)||0;
    if(max&&max<x.T.th.at(-1)){const q=b.querySelector('strong'), t=`${x.n}/${max} max`;if(q&&q.textContent!==t)q.textContent=t;}
  }
  if(list && cards){let p=list.querySelector('.ten-pairs'); if(!p){ p=document.createElement('section'); p.className='ten-pairs'; p.setAttribute('aria-label','Paired origins'); list.prepend(p); list.scrollTop=0; }
    const html='<h3>Paired origins</h3><small>A dragon counts as three towards its origin.</small>'+cards;
    if(p.dataset.said!==html){p.dataset.said=html;p.innerHTML=html;}
  }
}
export function traitPreview(...a) { const t = document.createElement('template'); t.innerHTML = own.traitPreview(...a); mend(t.content, a[0]); return t.innerHTML; }
let watch;
export function openTraits(o) {
  watch?.disconnect(); own.openTraits(o); mend(o.box, o.G);
  watch = new MutationObserver(() => o.box.querySelector('.trait-book') ? mend(o.box, o.G) : watch.disconnect()); watch.observe(o.box, {childList: true, subtree: true});
}
// For the list that is always in sight (traits/): what a step does, and the four parts of a class, each at every step it is there for.
export const effect = (k, i) => fine(k) ? originWords(k,i) : CLASSES[k] ? words(k, i + 1) : own.effect(k, i);
export const parts = k => { const c = CLASSES[k], up = s => s[0].toUpperCase() + s.slice(1); return c && [[1, 2, 3, 4].map(t => `${c.name} ${c.own(c.v[t])}`), [2, 3, 4].map(t => up(c.all(c.side[t]))), [c.four], [c.five]]; };
