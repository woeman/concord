// Shared read-only formations. No actions, RNG, save changes, or simulated estimates.
import {byId} from '../../Agora/bestiary/js/data.js';
import {COLS,ROWS} from '../../Agora/bestiary/js/sim.js';
import {portrait} from '../../Agora/bestiary/modes/js/portraits.js';
import {icon} from '../../Agora/bestiary/modes/js/agora/equipment.js';
import {itemName} from '../../Agora/bestiary/js/items.js';
export const escapeHTML=s=>String(s??'').replace(/[&<>"]/g,x=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[x]));
const safe=escapeHTML, art=u=>portrait(byId[u.cid]||{id:u.cid},undefined,u.star||1);
const copy=u=>Object.freeze({uid:u.uid,cid:u.cid,star:Math.max(1,u.star||1),r:u.r,c:u.c,items:Object.freeze([...(u.items||[])]),plat:!!u.plat});
let opening=null;
export function openingOf(B){
 if(!B||B.t!==0)return null;
 const units=B.units.filter(u=>!u.clone);
 opening={B,A:Object.freeze(units.filter(u=>u.side==='A').map(copy)),Bside:Object.freeze(units.filter(u=>u.side==='B').map(copy))};
 return opening;
}
export function snapshotFor(G){return opening?.B===G?.fight?.B?opening:null}
export function releaseOpening(B){if(opening?.B===B)opening=null}
const coord=(u,side)=>side==='A'?[u.r-ROWS/2,u.c]:[ROWS/2-1-u.r,COLS-1-u.c];
export function token(u,showItems=false){
 const name=byId[u.cid]?.name||u.cid,stars='★'.repeat((u.star||1)+(u.plat?1:0));
 return '<span class="mf-token'+(u.plat?' plat':'')+'" data-uid="'+safe(u.uid)+'" title="'+safe(name+' · '+stars)+'">'+art(u)+'<b class="mf-stars">'+stars+'</b>'+(showItems&&u.items?.length?'<span class="mf-itemmarks">'+u.items.map(it=>icon(it)).join('')+'</span>':'')+'</span>';
}
export function formation(units,side,label){
 if(!units)return '<p class="mf-none">Opening formation unavailable</p>';
 const cells=[],outliers=[];
 const placed=new Map();
 for(const u of units){let [r,c]=coord(u,side);if(!Number.isInteger(r)||!Number.isInteger(c)||r<0||r>=ROWS/2||c<0||c>=COLS||placed.has(r*COLS+c)){outliers.push(u);continue}placed.set(r*COLS+c,u)}
 for(let r=0;r<ROWS/2;r++)for(let c=0;c<COLS;c++){
  const u=placed.get(r*COLS+c);
  cells.push('<span class="mf-cell'+(u?' occupied':'')+'" data-row="'+r+'" data-col="'+c+'"'+(u?' data-world-r="'+u.r+'" data-world-c="'+u.c+'"':'')+'>'+ (u?token(u):'')+'</span>');
 }
 return '<div class="mf-formation" data-side="'+side+'" aria-label="'+safe(label+' · '+units.length+' champions')+'"><div class="mf-orient"><span>Front</span><span>'+units.length+' deployed</span></div><div class="mf-board" style="--cols:'+COLS+'">'+cells.join('')+'</div><div class="mf-orient"><span>Back</span><span>Own view</span></div>'+(outliers.length?'<div class="mf-extra"><small>Other opening positions</small>'+outliers.map(u=>token(u)).join('')+'</div>':'')+'</div>';
}
export function gearOf(units){return units==null?null:units.flatMap(u=>(u.items||[]).map(it=>({it,name:byId[u.cid]?.name||u.cid})))}
export function equipment(gear){return gear==null?'<p class="mf-none">Unavailable</p>':gear.length?'<div class="mf-gear">'+gear.map(x=>'<span title="'+safe(x.name+' · '+itemName(x.it))+'" aria-label="'+safe(itemName(x.it))+'">'+icon(x.it)+'</span>').join('')+'</div>':'<p class="mf-none">None equipped</p>'}
export function reserves(units,length=9){return units==null?'<p class="mf-none">Unavailable</p>':'<div class="mf-reserves" aria-label="'+units.length+' reserves">'+Array.from({length:Math.max(length,units.length)},(_,i)=>'<span class="slot'+(units[i]?'':' empty')+'">'+(units[i]?token(units[i],true):'<i aria-hidden="true">◇</i>')+'</span>').join('')+'</div>'}
