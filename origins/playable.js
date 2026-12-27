// Runs before anything that reads Agora's rules: they count who is playable once, as they load.
import {byId} from '../../Agora/bestiary/js/data.js';
import {RIGGED} from '../../Agora/bestiary/js/roster.js';
import shahmaran from './champions/shahmaran.js';

// If Agora has dropped a creature, or has finished it itself, Agora's own stands.
export const added=[shahmaran].filter(c=>byId[c.id] && !RIGGED.has(c.id));
for(const c of added)RIGGED.add(c.id);
