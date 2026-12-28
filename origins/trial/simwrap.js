import * as real from '../../../Agora/bestiary/js/sim.js?own';
import {TRAITS} from '../../../Agora/bestiary/js/data.js';
import {effects} from './candidates.js';
export * from '../../../Agora/bestiary/js/sim.js?own';
export function createBattle(a,b,seed,o){
 const B=real.createBattle(a,b,seed,o);if(o?.boss||!TRAITS.headwaters)return B;
 const springs=[],mud=[];
 for(const side of ['A','B']){const n=B.side[side].counts||{},mine=B.units.filter(u=>u.side===side),t=k=>TRAITS[k]?real.tierOf(k,n[k]||0):0;
  if(t('headwaters'))for(const u of mine)if(u.d.realm==='headwaters')springs.push([u,effects.headwaters[t('headwaters')]]);
  if(t('sumer'))for(const u of mine)if(u.d.realm==='sumer'){const s=Math.round(u.maxhp*effects.sumer[t('sumer')]);u.shield+=s;u.shielded=(u.shielded||0)+s}
  if(t('marshes'))for(const u of mine)if(u.d.realm==='marshes')mud.push([u,1-effects.marshes[t('marshes')]]);
 }
 if(!springs.length&&!mud.length)return B;
 const step=B.step,base=new Map(B.units.map(u=>[u,1]));
 B.step=dt=>{
  if(mud.length)for(const v of B.units){let m=1;if(v.alive)for(const [u,k] of mud)if(u.alive&&u.side!==v.side&&Math.max(Math.abs(u.c-v.c),Math.abs(u.r-v.r))<=1)m=Math.min(m,k);const was=base.get(v)||1;if(was!==m){v.asMul*=m/was;base.set(v,m)}}
  const r=step(dt);
  for(const s of springs)if(s[1]&&s[0].alive&&s[0].hp<s[0].maxhp*.5){const h=Math.min(s[0].maxhp-s[0].hp,Math.round(s[0].maxhp*s[1]*(B.side[s[0].side].healMul||1)));s[0].hp+=h;s[0].healed=(s[0].healed||0)+h;s[1]=0}
  return r};
 return B}
export function runBattle(a,b,seed){const B=createBattle(a,b,seed);while(!B.over)B.step(.05);return B}
