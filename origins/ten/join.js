// Puts the ten origins and their champions in place of Agora's three homelands. The classes are data.js's work. Like origins/playable.js, it must run before Agora's
// rules, which count who is playable once. Champions come from list.json; whatever that file leaves out is filled from bodies.js.
import {CREATURES, REALMS, TRAITS, byId} from '../../../Agora/bestiary/js/data.js';
import {RIGGED} from '../../../Agora/bestiary/js/roster.js';
import {NEMESES, threatOf} from '../../../Agora/bestiary/modes/js/agora/layers.js';
import {ORIGINS, STEPS, KEY} from './origins.js';
import {fill} from './bodies.js';
import twineagle from '../champions/twineagle.js';
import ullikummi from '../champions/ullikummi.js';
const OURS = {twineagle: twineagle.data, ullikummi: ullikummi.data};

const OLD = ['mesopotamia', 'persia', 'arabia'];
// which origin each of Agora's three dragons belongs to now, and what its egg asks for
export const DRAGONS = {tiamat: ['babylon', 'Win a rival fight with Babylon at 4', {babylon: 4}], falak: ['nabataeans', 'Win 2 rival fights with the Nabataeans at 4', {nabataeans: 4}], zahhak: ['persians']};
export function join(list, open = Object.keys(ORIGINS)) {
  for (const c of CREATURES) if (OLD.includes(c.realm) && !DRAGONS[c.id]) { RIGGED.delete(c.id); c.realm = 'before'; }
  REALMS.before = TRAITS.before = {region: 'closed', name: 'Before', col: '#888', th: [99], txt: ['']};
  for (const k of OLD) REALMS[k].region = 'closed';
  for (const [k, o] of Object.entries(ORIGINS)) REALMS[k] = TRAITS[k] = {region: open.includes(k) ? 'mideast' : 'closed', name: o.name, col: o.col, th: STEPS, txt: STEPS.map((_, i) => (i ? '' : o.bonus + ': ') + o.txt(o.v[i + 1], i + 1))};
  for (const [id, [k, txt, need]] of Object.entries(DRAGONS)) { byId[id].realm = k; if (need) byId[id].quest = {...byId[id].quest, txt, need}; }
  for (const x of list) {
    const was = byId[x.id], d = fill({...x, realm: KEY[x.realm] || x.realm}, was || OURS[x.id]);
    if (was) Object.assign(was, d); else { CREATURES.push(d); byId[d.id] = d; }
    if (open.includes(d.realm)) RIGGED.add(d.id); else RIGGED.delete(d.id);
  }
  // who can be sent against the champion you carry: Agora names its own, ours are sorted by its own rule (who leaps, who breaks armour, who holds)
  for (const c of list) { const d = byId[c.id], as = d.role === 'assassin' ? 'far' : ['sorcerer', 'hexer', 'hunter'].includes(d.role) ? 'tank' : ['bulwark', 'juggernaut'].includes(d.role) || threatOf(d) === 'tank' ? 'near' : null; if (as && !NEMESES[as].includes(d.id)) NEMESES[as].push(d.id); }
}
