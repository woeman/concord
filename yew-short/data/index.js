// The five short battles. The page picks one with ?battle=; the tests ask for each by name.
import { SUNDERING } from './sundering.js';
import { SHRINE } from './shrine.js';
import { TREASURY } from './treasury.js';
import { COURT } from './court.js';
import { CONFLUENCE } from './confluence.js';

export const BATTLES = { sundering: SUNDERING, shrine: SHRINE, treasury: TREASURY, court: COURT, confluence: CONFLUENCE };
const asked = typeof location === 'undefined' ? '' : new URLSearchParams(location.search).get('battle');
// The Ishtar Gate has its own data and rules in yew-mideast/, but its men are drawn with render/ here, which asks for these.
const GATE = { id: 'gate', foe: { light: 'raw', heavy: 'fired', shield: 'wall', carry: 'jar' } };
export const HERE = typeof location !== 'undefined' && location.pathname.includes('/yew-mideast/') ? GATE : BATTLES[asked] || SUNDERING;
// Yew's rules know the other side by names of their own. This gives each kind the name and manner it has in this battle.
export function cast(FRENCH, data = HERE) { for (const k in data.types) Object.assign(FRENCH[k], data.types[k]); }
