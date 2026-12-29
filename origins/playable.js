// Runs before anything that reads Agora's rules: they count who is playable, and which land each comes from, once, as they load.
// It adds Concord's champions and the Headwaters, and opens three of the Middle East's four homelands for this match. With all four
// open the shop is spread so thin that nobody finds three of a kind (DESIGN.md has the numbers).
import {CREATURES,REALMS,TRAITS,byId} from '../../Agora/bestiary/js/data.js';
import {MOVES} from '../../Agora/bestiary/js/formation.js';
import {RIGGED} from '../../Agora/bestiary/js/roster.js';
import {arriving,leftBehind} from '../../Agora/bestiary/modes/js/saga-progress.js';
import {SPRING} from './spring.js';
import shahmaran from './champions/shahmaran.js';
import karakoncolos from './champions/karakoncolos.js';
import twineagle from './champions/twineagle.js';
import vishap from './champions/vishap.js';
import tepegoz from './champions/tepegoz.js';
import ullikummi from './champions/ullikummi.js';
import {home} from './finished.js';
import kingsgate from './champions/kingsgate.js';
import tomblion from './champions/tomblion.js';
import wanderrocks from './champions/wanderrocks.js';
import twins from './champions/twins.js';
import grinmask from './champions/grinmask.js';
import kulullu from './champions/kulullu.js';
import ugallu from './champions/ugallu.js';
import damrat from './champions/damrat.js';
import behemoth from './champions/behemoth.js';
import belserpent from './champions/belserpent.js';
import ghassul from './champions/ghassul.js';
import ashmedai from './champions/ashmedai.js';
import cherub from './champions/cherub.js';
import camel from './champions/camel.js';
import scorpionbird from './champions/scorpionbird.js';
import reem from './champions/reem.js';
import fountaincat from './champions/fountaincat.js';
import pataikos from './champions/pataikos.js';
import ziz from './champions/ziz.js';
import timnasnake from './champions/timnasnake.js';
import litan from './champions/litan.js';
import phoenix from './champions/phoenix.js';
import eagle from './champions/eagle.js';
import tyredog from './champions/tyredog.js';
import shamir from './champions/shamir.js';
import allatlion from './champions/allatlion.js';
import haftvad from './champions/haftvad.js';
import sherihurri from './champions/sherihurri.js';
import bee from './champions/bee.js';
import asag from './champions/asag.js';
import ginnaye from './champions/ginnaye.js';
import lamashtu from './champions/lamashtu.js';
import og from './champions/og.js';
import shihan from './champions/shihan.js';
import incense from './champions/incense.js';
import seahorse from './champions/seahorse.js';
import gugalanna from './champions/gugalanna.js';
import baaras from './champions/baaras.js';
import ramthicket from './champions/ramthicket.js';
import ibex from './champions/ibex.js';
import illuyanka from './champions/illuyanka.js';
import gallu from './champions/gallu.js';
import tombface from './champions/tombface.js';

const H='headwaters',M='mesopotamia',P='persia',A='arabia';
// which three are open in each match, the match's own first
export const OPEN={quick:[M,H,A],1:[M,H,A],2:[H,M,A],3:[A,M,P],4:[P,H,A],5:[M,H,A],6:[M,P,H]};

// Samples wait for Will's word, behind a switch of their own (samples.html). They stand with the Headwaters until the Hittites have a land.
const trying=(()=>{try{return localStorage.getItem('concord.samples')==='1'}catch{return false}})(),samples=trying?[litan,kingsgate,ramthicket,ibex,tomblion,gallu,illuyanka,baaras,gugalanna,seahorse,incense,asag,bee,sherihurri,haftvad,allatlion,tombface,shamir,tyredog,eagle,shihan,phoenix,timnasnake,og,ziz,pataikos,fountaincat,reem,scorpionbird,camel,cherub,lamashtu,ashmedai,ghassul,belserpent,damrat,behemoth,ugallu,kulullu,twins,grinmask,ginnaye,wanderrocks]:[];
// If Agora has dropped a creature, or has finished it itself, Agora's own stands.
for(const c of [karakoncolos,twineagle,vishap,tepegoz,ullikummi,...samples])if(!byId[c.id]){const d={id:c.id,...c.data,realm:c.data.realm===H?H:home(c.data.realm,REALMS)};CREATURES.push(d);byId[c.id]=d;if(c.move)MOVES[c.id]=c.move}
export const added=[shahmaran,karakoncolos,twineagle,vishap,tepegoz,ullikummi,...samples].filter(c=>byId[c.id] && !RIGGED.has(c.id));
for(const c of added)RIGGED.add(c.id);
if(!REALMS[H]){
  const share=SPRING.slice(1).map(x=>Math.round(x*100)+'%');
  REALMS[H]=TRAITS[H]={region:'mideast',name:'Headwaters',col:'#8fd0dc',th:[2,4,6],txt:share.map((n,i)=>i?n:'The Spring: the first time a Headwaters creature falls below half health, it heals '+n+' of its health')};
  const s=byId.shahmaran;s.realm=H; // told in Tarsus and Mardin
  // Agora never finished her, and with its numbers she lost to nearly everyone of her cost (trial/, DESIGN.md)
  s.hpMul=(s.hpMul||1)*1.35;s.atkMul=(s.atkMul||1)*1.15;s.ab={...s.ab,p:Math.round(s.ab.p*1.35)};
}

const q=new URLSearchParams(globalThis.location?.search||''),mode=q.get('mode')||'';
// A match picked up again keeps the shop it began with: its own list of creatures says which lands were open.
function saved(){try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(!k.startsWith(`concord.${globalThis.CONCORD.session}.save.agora-court`))continue;const g=JSON.parse(globalThis.Storage.prototype.getItem.call(localStorage,k)||'null')?.game;if(g?.pool)return g}}catch{/* nothing kept */}return null}
const lands=[M,H,P,A],folk=k=>CREATURES.filter(c=>c.realm===k&&RIGGED.has(c.id));
export function choose(mode,game){
  if(game){const held=new Set(Object.keys(game.pool));return lands.filter(k=>folk(k).filter(c=>held.has(c.id)).length>=5)}
  const n=/^saga([2-6]?)$/.exec(mode)?.[1]||(mode==='saga'?1:mode==='quick'?'quick':0);if(!n)return lands; // any other match is left whole
  const open=[...OPEN[n]],mine=n==='quick'?null:byId[arriving(+n)?.cid]?.realm; // the champion who travels with you brings their land
  if(lands.includes(mine)&&!open.includes(mine))open[2]=mine;
  return open;
}
export const game=mode==='resume'?saved():null,open=choose(mode,game);
if(open.length>=2&&open.length<lands.length){
  const keep=new Set(game?Object.keys(game.pool):[]);
  if(!game){const n=+(/^saga(\d?)$/.exec(mode)?.[1]||1);try{for(const t of [arriving(n),...leftBehind(n)])if(t?.cid)keep.add(t.cid)}catch{/* nobody travels */}}
  for(const k of lands)if(!open.includes(k)){for(const c of folk(k))if(!keep.has(c.id))RIGGED.delete(c.id);REALMS[k].region='closed'}
}
