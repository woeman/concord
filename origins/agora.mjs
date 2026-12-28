// Concord's own champions and their homeland, added to Agora before its rules count who is playable. It runs only in an Agora
// window that Concord opens (play/door.js puts it in front of Agora's own script), so Agora on its own page is not touched.
// Every import below is the very file Agora itself uses, so what is added here is there for all of it.
import {added} from './playable.js'; // first: see the note there
import {TextureLoader} from 'three';
import {Board} from '../../Agora/bestiary/js/board.js';
import {LORE} from '../../Agora/bestiary/js/lore.js';
import {spells} from '../../Agora/bestiary/js/nocturne-combat.js';
import {signatures} from '../../Agora/bestiary/js/signatures.js';
import {SOUNDS} from '../../Agora/bestiary/js/creature-sounds.js';
import kusarikku from './champions/kusarikku.js';
import simurgh from './champions/simurgh.js';
import girtablilu from './champions/girtablilu.js';
import {begin} from './solids.js';
import {addForms} from './forms.js';
import {atlas} from '../../Agora/bestiary/modes/js/agora/equipment.js';
import {cardCatalogue} from '../../Agora/bestiary/modes/js/portraits.js';

const here=f=>new URL(f,import.meta.url).href,css=[];
for(const c of added){
  if(c.forms)addForms(c.id,c.forms);
  spells[c.id]=c.spell;signatures[c.id]=c.signature;SOUNDS[c.id]=c.sounds;if(c.lore)LORE[c.id]=c.lore;
  cardCatalogue[c.id]=[{...(cardCatalogue[c.id]?.[0]||{x:c.focus[0],y:c.focus[1],ratio:1,zoom:1,limit:1.35}),file:here(c.card)}];
  atlas.set(c.id,['own-'+c.id,0]);css.push(`.relic-art[data-sheet="own-${c.id}"]{background-image:url("${here(c.icon)}");background-size:100% 100%!important;background-position:0 0!important}`);
}
// Agora's own champions, carved again: only what is named here changes, and the rest stays Agora's.
const again=[kusarikku,simurgh,girtablilu],dress=new Map(again.filter(c=>c.dress).map(c=>[c.id,c.dress]));
for(const c of again)signatures[c.id]={...signatures[c.id],...c.moves};
// The Headwaters' crest: Agora's own sheets have no place for it, so it is asked for by the number of a sheet that isn't there.
css.push(`.trait-art[data-crest="-1"]{background-image:url("${here('art/headwaters.webp')}");background-size:100% 100%!important;background-position:0 0!important}`);
document.head.append(Object.assign(document.createElement('style'),{textContent:css.join('\n')}));
// Its small emblem: a peak, and two rivers leaving it.
const peak='M2 13 9 3l4 5 2-2 7 7M9 3v4M7 13q-3 3 0 5t-1 4M14 13q4 3 0 5t2 4';
const mend=n=>{for(const p of n.querySelectorAll?.('.sigil path[d="undefined"]')||[])p.setAttribute('d',peak)};
mend(document);new MutationObserver(l=>{for(const m of l)for(const n of m.addedNodes)mend(n)}).observe(document.documentElement,{childList:true,subtree:true});
// Until a figure has loaded, Agora stands a painted cut-out in its place, and asks for it by name.
const own=new Set(added.filter(c=>c.data).map(c=>c.id)),load=TextureLoader.prototype.load;
TextureLoader.prototype.load=function(url,...a){const id=/\/?art\/([\w-]+)\.webp$/.exec(url)?.[1];return load.call(this,own.has(id)?here(`art/${id}.webp`):url,...a)};
// How each stands on its square: Agora fits every figure to the same box, which makes a long serpent small and wide wings enormous.
const stance=new Map([...added,...again].filter(c=>c.stance).map(c=>[c.id,c.stance])),swap=Board.prototype.swap;
Board.prototype.swap=function(f){
  const s=stance.get(f.cid),m=s&&this.models[f.modelKey||f.cid],body=m?.scene?.children[0];
  if(body&&!m.stood){const size=[s.size||1].flat(),k=size[Math.min(f.star||1,size.length)-1];m.stood=true;body.scale.multiplyScalar(k);body.position.multiplyScalar(k);body.position.z+=s.z||0;if(s.turn)body.rotation.y+=s.turn;if('y' in s)body.position.y=s.y;
    const seen=new Set();body.traverse(o=>{for(const t of [o.material].flat())if(t?.color&&!seen.has(t)){seen.add(t);t.color.multiplyScalar(s.light||1)}})}
  const out=swap.call(this,f);
  // Some of ours put on more as they gain stars: a part named at2 or at3 is worn from that star on
  if(own.has(f.cid))f.body.traverse(o=>{const n=/^at([23])/.exec(o.name)?.[1];if(n)o.visible=f.star>=+n});
  dress.get(f.cid)?.(f);
  // Agora changes from standing to flying in a sixth of a second; a bird this size needs longer to open or fold her wings.
  if(s?.settle)for(const n of ['idle','flight']){const a=f.acts?.[n];if(a)a.fadeIn=t=>Object.getPrototypeOf(a).fadeIn.call(a,Math.max(t,s.settle)),a.fadeOut=t=>Object.getPrototypeOf(a).fadeOut.call(a,Math.max(t,f.active?t:s.settle))}
  return out;
};
// A healing spell of ours is told who was healed, at the moment Agora shows the number.
const num=Board.prototype.num,healers=added.map(c=>c.signature?.cast).filter(c=>c?.healed);
Board.prototype.num=function(f,text,kind){if(kind==='he')for(const c of healers)c.healed(this,f);return num.apply(this,arguments)};
// The solid pieces of their moves are drawn afresh in every frame.
const paint=Board.prototype.paintFrame;
Board.prototype.paintFrame=function(...a){begin(this.S);return paint.apply(this,a)};
