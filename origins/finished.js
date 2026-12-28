// The new champions that are in the live game. To take one out, take its line out of this list: nothing else names it.
// Each comes from a file of its own in champions/, and was checked against forge/maker/GUIDE.md before it was put here.
import kingsgate from './champions/kingsgate.js';
import tomblion from './champions/tomblion.js';

export const finished=[kingsgate,tomblion];
// Most of their own lands are still to come. Until then each stands with the nearest land the Middle East already has, and its
// card says who its people were. When a land arrives, take its line out here.
const until={headwaters:'mesopotamia',sumer:'mesopotamia',hittites:'mesopotamia',phoenicia:'mesopotamia',moab:'mesopotamia',palmyra:'mesopotamia',israel:'mesopotamia',babylon:'mesopotamia',nabataeans:'arabia',sheba:'arabia'};
export const home=(realm,lands)=>lands[realm]?realm:until[realm]||realm;
