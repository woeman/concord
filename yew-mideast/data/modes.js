// This page has one battle. The names are the ones play.js asks Yew's modes.js for.
import { FRENCH } from '../../../yew/data/agincourt.js';
import { OPENINGS } from '../../../yew/data/openings.js';
import { ISHTAR, castInClay } from './ishtar.js';
import { FILM } from './film.js';

castInClay(FRENCH); OPENINGS.ishtar = FILM;
export const isMode = () => true;
export const battleFor = () => ISHTAR;
export const showBattles = () => {}, keepBest = () => null, bestOf = () => null, marchesFirst = () => false;
