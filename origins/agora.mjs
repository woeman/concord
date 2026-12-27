// Concord's own champions, added to Agora before its rules count who is playable. It runs only in an Agora window that
// Concord opens (play/door.js puts it in front of Agora's own script), so Agora on its own page is not touched.
// Every import below is the very file Agora itself uses, so what is added here is there for all of it.
import {added} from './playable.js'; // first: see the note there
import {spells} from '../../Agora/bestiary/js/nocturne-combat.js';
import {signatures} from '../../Agora/bestiary/js/signatures.js';
import {SOUNDS} from '../../Agora/bestiary/js/creature-sounds.js';
import {atlas} from '../../Agora/bestiary/modes/js/agora/equipment.js';
import {cardCatalogue} from '../../Agora/bestiary/modes/js/portraits.js';

const here=f=>new URL(f,import.meta.url).href,css=[];
for(const c of added){
  spells[c.id]=c.spell;signatures[c.id]=c.signature;SOUNDS[c.id]=c.sounds;
  Object.assign(cardCatalogue[c.id][0],{file:here(c.card)});
  atlas.set(c.id,['own-'+c.id,0]);css.push(`.relic-art[data-sheet="own-${c.id}"]{background-image:url("${here(c.icon)}");background-size:100% 100%!important;background-position:0 0!important}`);
}
document.head.append(Object.assign(document.createElement('style'),{textContent:css.join('\n')}));
