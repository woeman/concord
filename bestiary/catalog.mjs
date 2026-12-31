// Read the exact live source roster, not the randomized shop or a draft list.
// Imported only in this isolated archive page; no game rules or saves run.
import {CREATURES,byId,STAR} from '../../Agora/bestiary/js/data.js';
import {RIGGED} from '../../Agora/bestiary/js/roster.js';
import {statsOf} from '../../Agora/bestiary/js/sim.js';
import {rankForm,modelFile} from '../../Agora/bestiary/js/rank-forms.js';
import {finished} from '../origins/finished.js';
import {ORIGINS} from '../origins/ten/origins.js';
import {PEOPLE} from '../origins/ten/lands.js';
import {CLASSES,CALLING} from '../origins/ten/classes.js';
const base=new URL('../../Agora/bestiary/',import.meta.url),local=new URL('../origins/',import.meta.url);
export const origins=ORIGINS, classes=CLASSES;
const origin=k=>k==='persia'?'persians':k;
const actual=CREATURES.filter(c=>PEOPLE[c.id]&&RIGGED.has(c.id));
const own=new Map(finished.filter(c=>!byId[c.id]).map(c=>[c.id,c]));
const extras=[...own.values()].map(c=>({id:c.id,...c.data}));
// statsOf is the original simulator's read-only calculation, which consults
// byId. In this archive's separate document only, register the live additions.
for(const c of extras)byId[c.id]=c;
const art=(id,n)=>new URL('art/paintings/'+id+'-'+n+'.jpg',base).href;
export const catalogue=[...actual,...extras].map(c=>{
 const ours=own.get(c.id),culture=origin(ours?c.realm:PEOPLE[c.id]),traits=[c.kinds[0],CALLING[c.role]||c.role,...(c.dragonkin?['dragonkin']:[])].filter(Boolean);
 const ranks=[1,2,3].map(n=>{
  const form=ours?null:rankForm(c.id,n),title=ours?.forms?.[n-1]?.[0]||form?.title||c.name;
  return {star:n,title,art:ours?new URL('art/'+c.id+'-'+n+'.jpg',local).href:form?.image||art(c.id,n),fallbackArt:ours?new URL(ours.card,local).href:art(c.id,n),
   model:ours?new URL(n===1?ours.model:'ranks/'+c.id+'-'+n+'.glb',local).href:new URL(modelFile(form?.key||c.id),base).href,
   stats:statsOf(c.id,n),abilityText:(c.ab?.txt||'').replace(/\{(\w+)\}/g,(_,k)=>k==='p'?String(Math.round((c.ab.p||0)*STAR.ab[n])):c.ab[k]===undefined?'—':String(c.ab[k]))};
 });
 return {id:c.id,name:c.name,culture,originName:ORIGINS[culture]?.name||culture,originColor:ORIGINS[culture]?.col||'#b49362',traits,traitNames:traits.map(k=>CLASSES[k]?.tag|| (k==='dragonkin'?'Dragonkin':k)),cost:c.cost,legendary:!!c.dragon,ability:c.ab?.name||'Unknown ability',ranks};
}).sort((a,b)=>a.legendary-b.legendary||a.name.localeCompare(b.name));
export const counts={champions:catalogue.filter(c=>!c.legendary).length,legendary:catalogue.filter(c=>c.legendary).length,origins:new Set(catalogue.map(c=>c.culture)).size};
