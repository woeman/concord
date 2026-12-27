// Builds the scene for the battle at hand and hands it back to Yew's scenery.js.
import { LANDS } from './lands.js';
export const build = o => LANDS[o.look.name].build(o);
