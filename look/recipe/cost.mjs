import {fitItem} from '../../../Agora/bestiary/modes/js/agora/equipment.js';
import {giveItem,itemName} from '../../../Agora/bestiary/js/items.js';
export const escape=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
export function selectedAfter(items,tray,plan){
 if(!plan?.ready)return null;
 const remaining=tray.slice();
 for(const i of plan.indexes)remaining.splice(i,1);
 return {items:plan.items,tray:remaining};
}
function why(plan){
 return plan.blocked?'finish equipped '+itemName(plan.blocked)+' first':plan.full?'no slot left':plan.missing.length?'needs '+plan.missing.map(itemName).join(' + '):'not ready';
}
export function losses(items,tray,chosen,recs){
 const after=selectedAfter(items,tray,fitItem(items,tray,chosen));if(!after)return [];
 return recs.filter(o=>o.id!==chosen&&!o.equipped&&o.ready).flatMap(o=>{
  const p=fitItem(after.items,after.tray,o.id);
  return p.ready?[]:[{id:o.id,why:why(p)}];
 });
}
export function useLosses(p,index,use,others){
 const plan=use.kind==='forge'?fitItem(use.u.items,p.tray,use.id):null;
 const next=plan?selectedAfter(use.u.items,p.tray,plan):(()=>{const g=giveItem(use.u.items,p.tray[index]);if(!g)return null;const tray=p.tray.slice();tray.splice(index,1);return {items:g.items,tray};})();
 if(!next)return [];
 return others.filter(o=>o!==use&&o.kind==='forge').flatMap(o=>{
  const before=fitItem(o.u.items,p.tray,o.id);
  if(!before.ready)return [];
  const after=fitItem(o.u===use.u?next.items:o.u.items,next.tray,o.id);
  return after.ready?[]:[{id:o.id,uid:o.u.uid,cid:o.u.cid,why:why(after)}];
 });
}
export const warningText=(lost,label=o=>itemName(o.id))=>lost.length?'If you choose this: '+lost.map(o=>label(o)+' ('+o.why+')').join('; ')+' unavailable now.':'';
export const badge=lost=>lost.length?'<small class="recipe-choice-cost" style="display:block;color:#e9bd7c;font-size:10px;line-height:1.1">Blocks '+lost.length+' now</small>':'';
export function summary(lost,label=o=>itemName(o.id)){
 return lost.length?'<small class="recipe-choice-cost" style="display:block;color:#e9bd7c;line-height:1.25;margin:3px 0">If you choose this: '+lost.map(o=>escape(label(o))+' ('+escape(o.why)+')').join('; ')+' unavailable now.</small>':'';
}

// Condense identical recipes in tray suggestions; retain every affected target.
export function trayWarningText(lost,name){
 if(!lost.length)return '';
 const groups=new Map();
 for(const o of lost){const key=o.id+'|'+o.why,g=groups.get(key)||{id:o.id,why:o.why,names:[]};g.names.push(name(o));groups.set(key,g);}
 return 'If you choose this: '+[...groups.values()].map(g=>itemName(g.id)+' for '+g.names.join(' & ')+' ('+g.why+')').join('; ')+' unavailable now.';
}
export function traySummary(lost,name){const text=trayWarningText(lost,name);return text?'<small class="recipe-choice-cost" style="display:block;color:#e9bd7c;line-height:1.25;margin:3px 0">'+escape(text)+'</small>':'';}
