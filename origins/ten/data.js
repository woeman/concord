// Agora's own list of creatures and bonuses, with the eleven classes in place of its six kinds' and ten roles' bonuses. The page's import map
// (play/door.js) and trial/hook.mjs hand this out wherever Agora asks for its js/data.js, so every panel, shop and rival counts the same way.
// A creature keeps the role Agora gave it, which Agora still uses to suggest items and to say whom a philosopher suits.
import * as own from '../../../Agora/bestiary/js/data.js?own';
import {CLASSES, CALLING, STEPS, words} from './classes.js';
import {registerIraq} from './iraq.js';
import {register} from './lands.js';
export * from '../../../Agora/bestiary/js/data.js?own';
const {TRAITS, ROLES} = own;
registerIraq(own.REALMS, TRAITS, own.CREATURES);
register(own.REALMS, TRAITS, own.CREATURES); // the ten peoples, in a match that opens them
for (const k in CLASSES) { const c = CLASSES[k]; TRAITS[k] = Object.assign(TRAITS[k], {name: c.tag, col: c.col, about: c.about, th: STEPS, txt: STEPS.map((_, i) => words(k, i + 1))}); }
for (const r in CALLING) { if (CALLING[r] !== r) delete TRAITS[r]; ROLES[r] = TRAITS[CALLING[r]]; } // the five callings take the ten roles' place
export const traitsOf = d => own.traitsOf(d).map(k => CALLING[k] || k);
export const hasTrait = (d, k) => traitsOf(d).includes(k) || d.kinds.includes(k); // Agora lets a second kind count here
