// The names play.js asks Yew's modes.js for. This page has one battle at a time, named in its address.
import { FRENCH } from '../../../yew/data/agincourt.js';
import { OPENINGS } from '../../../yew/data/openings.js';
import { HERE, cast } from './index.js';

cast(FRENCH); OPENINGS[HERE.id] = HERE.film;
export const isMode = () => true, battleFor = () => HERE;
export const showBattles = () => {}, keepBest = () => null, bestOf = () => null, marchesFirst = () => false;
