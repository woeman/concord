// Agora's marks beside each bonus, with one for each of the ten peoples (lands.js). Agora has none for them and would draw nothing.
import * as own from '../../../Agora/bestiary/js/synergies.js?own';
import {MARKS} from './lands.js';
export * from '../../../Agora/bestiary/js/synergies.js?own';
const draw = (k, html) => MARKS[k] ? html.replace('d="undefined"', `d="${MARKS[k]}"`) : html;
export const emblem = k => draw(k, own.emblem(k));
export const bondButton = e => draw(e.k, own.bondButton(e));
export const bondExample = (board, k) => draw(k, own.bondExample(board, k));
