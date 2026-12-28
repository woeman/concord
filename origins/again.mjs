// Five of Agora's own champions, carved again: the Simurgh, Girtablilu, Kusarikku, Humbaba and the Karkadann. New bodies on Agora's
// own bones; their numbers, voices and cards stay Agora's. It runs only in an Agora window that Concord opens (play/door.js), beside
// again.js, whose list says whose figures are ours. Humbaba and the Karkadann need nothing more than that; the others are named here.
// To take one back, take its name out of again.js, and out of the list below if it is there.
// How they were made, and the headwaters creatures still waiting for Will's yes, are on the branch claude/project-thread-utu3xu, whose
// agora.mjs and early.js do this same work for all of them. Run one pair or the other, never both: each would size the figures again.
import {Board} from '../../Agora/bestiary/js/board.js';
import {signatures} from '../../Agora/bestiary/js/signatures.js';
import simurgh from './champions/simurgh.js';
import girtablilu from './champions/girtablilu.js';
import kusarikku from './champions/kusarikku.js';
import {begin} from './solids.js';

const again=new Map([simurgh,girtablilu,kusarikku].map(c=>[c.id,c])),{swap,paintFrame}=Board.prototype;
for(const c of again.values())signatures[c.id]={...signatures[c.id],...c.moves}; // only the moves it names are changed
Board.prototype.swap=function(f){
  const c=again.get(f.cid),s=c?.stance,m=s&&this.models[f.modelKey||f.cid],body=m?.scene?.children[0];
  // Agora fits every figure to the same box; these are set to their own size at each star, once for each model
  if(body&&!m.stood){m.stood=true;const k=s.size[Math.min(f.star||1,s.size.length)-1];body.scale.multiplyScalar(k);body.position.multiplyScalar(k);if('y' in s)body.position.y=s.y}
  const out=swap.call(this,f);
  c?.dress?.(f);
  // Agora changes from standing to flying in a sixth of a second; a bird this size needs longer to open or fold its wings.
  if(s?.settle)for(const n of ['idle','flight']){const a=f.acts?.[n];if(a)a.fadeIn=t=>Object.getPrototypeOf(a).fadeIn.call(a,Math.max(t,s.settle)),a.fadeOut=t=>Object.getPrototypeOf(a).fadeOut.call(a,Math.max(t,f.active?t:s.settle))}
  return out;
};
// The gateposts of Kusarikku's charge are solid, and drawn afresh in every frame
Board.prototype.paintFrame=function(...a){begin(this.S);return paintFrame.apply(this,a)};
