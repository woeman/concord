// The finished new champions' figures, voices, cards and moves, handed to Agora before it opens. It runs only in an Agora window
// that Concord opens (play/door.js puts it in front of Agora's own script), so Agora on its own page is not touched.
// Every import below is the very file Agora itself uses, so what is added here is there for all of it.
import {added} from './newcomers.js'; // first: see the note there
import {TextureLoader} from 'three';
import {Board} from '../../Agora/bestiary/js/board.js';
import {LORE} from '../../Agora/bestiary/js/lore.js';
import {spells} from '../../Agora/bestiary/js/nocturne-combat.js';
import {signatures} from '../../Agora/bestiary/js/signatures.js';
import {SOUNDS} from '../../Agora/bestiary/js/creature-sounds.js';
import {atlas} from '../../Agora/bestiary/modes/js/agora/equipment.js';
import {cardCatalogue} from '../../Agora/bestiary/modes/js/portraits.js';
import {begin} from './solids.js';
import {addForms} from './forms.js';

const here=f=>new URL(f,import.meta.url).href,css=[],own=new Map(added.map(c=>[c.id,c]));
for(const c of added){
  addForms(c.id,c.forms);spells[c.id]=c.spell;signatures[c.id]=c.signature;SOUNDS[c.id]=c.sounds;LORE[c.id]=c.lore;
  cardCatalogue[c.id]=[{x:c.focus[0],y:c.focus[1],ratio:1,zoom:1,limit:1.35,file:here(c.card)}];
  atlas.set(c.id,['own-'+c.id,0]);css.push(`.relic-art[data-sheet="own-${c.id}"]{background-image:url("${here(c.icon)}");background-size:100% 100%!important;background-position:0 0!important}`);
}
document.head.append(Object.assign(document.createElement('style'),{textContent:css.join('\n')}));
// Agora asks for a figure and a voice by name, from its own folders. Theirs are kept here.
const real=window.fetch;
window.fetch=function(what,...rest){
  const url=typeof what==='string'?what:what?.url||String(what),m=/\/bestiary\/((?:models|ranks|sounds)\/([a-z]+)(?:-[123])?\.(?:glb|mp3))$/.exec(new URL(url,document.baseURI).pathname);
  return real.call(this,m&&own.has(m[2])?here(m[1]):what,...rest);
};
// Until a figure has loaded, Agora stands a painted cut-out in its place, and asks for it by name.
const load=TextureLoader.prototype.load;
TextureLoader.prototype.load=function(url,...a){const id=/\/?art\/([\w-]+)\.webp$/.exec(url)?.[1];return load.call(this,own.has(id)?here(`art/${id}.webp`):url,...a)};
// How each stands on its square: Agora fits every figure to the same box, which makes a long serpent small and wide wings enormous.
const swap=Board.prototype.swap;
Board.prototype.swap=function(f){
  const s=own.get(f.cid)?.stance,m=s&&this.models[f.modelKey||f.cid],body=m?.scene?.children[0];
  if(body&&!m.stood){const size=[s.size||1].flat(),k=size[Math.min(f.star||1,size.length)-1];m.stood=true;body.scale.multiplyScalar(k);body.position.multiplyScalar(k);body.position.z+=s.z||0;if(s.turn)body.rotation.y+=s.turn;if('y' in s)body.position.y=s.y;
    const seen=new Set();body.traverse(o=>{for(const t of [o.material].flat())if(t?.color&&!seen.has(t)){seen.add(t);t.color.multiplyScalar(s.light||1)}})}
  return swap.call(this,f);
};
// A healing spell of ours is told who was healed, at the moment Agora shows the number.
const num=Board.prototype.num,healers=added.map(c=>c.signature?.cast).filter(c=>c?.healed);
Board.prototype.num=function(f,text,kind){if(kind==='he')for(const c of healers)c.healed(this,f);return num.apply(this,arguments)};
// The solid pieces of their moves are drawn afresh in every frame.
const paint=Board.prototype.paintFrame;
Board.prototype.paintFrame=function(...a){begin(this.S);return paint.apply(this,a)};
