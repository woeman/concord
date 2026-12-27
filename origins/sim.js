// Agora's own fight, with the Headwaters' bonus added. play/door.js points every part of Agora at this file in place of its own
// js/sim.js, so there is one fight and everybody sees the same one. All it changes is what a Headwaters team was promised.
import * as own from '../../Agora/bestiary/js/sim.js?own';
import {SPRING} from './spring.js';
export * from '../../Agora/bestiary/js/sim.js?own';
export function createBattle(...a){
  const B=own.createBattle(...a),wells=[];
  for(const side of ['A','B']){const mine=B.units.filter(u=>u.side===side&&u.d.realm==='headwaters');if(!mine.length||(a[3]?.boss&&side==='B'))continue;
    const t=own.tierOf('headwaters',own.traitCounts(B.units.filter(u=>u.side===side)).headwaters||0);if(t)for(const u of mine)wells.push([u,SPRING[t]])}
  if(!wells.length)return B;
  const step=B.step;
  B.step=dt=>{const r=step(dt);
    for(const w of wells){const [u,share]=w;if(!share||!u.alive||u.hp>=u.maxhp*.5)continue;
      const h=Math.min(u.maxhp-u.hp,Math.round(u.maxhp*share*(B.side[u.side].healMul||1)));w[1]=0;u.hp+=h;u.healed=(u.healed||0)+h;B.events.push({t:'heal',u:u.uid,n:h})}
    return r};
  return B;
}
export function runBattle(a,b,seed){const B=createBattle(a,b,seed);while(!B.over)B.step(.05);return B}
