// The new champions that are in the live game. To take one out, take its line out of this list: nothing else names it.
// Each comes from a file of its own in champions/, and was checked against forge/maker/GUIDE.md before it was put here.
import kingsgate from './champions/kingsgate.js';
import tomblion from './champions/tomblion.js';
import illuyanka from './champions/illuyanka.js';
import baaras from './champions/baaras.js';
import gugalanna from './champions/gugalanna.js';
import seahorse from './champions/seahorse.js';
import asag from './champions/asag.js';
import bee from './champions/bee.js';
import haftvad from './champions/haftvad.js';
import allatlion from './champions/allatlion.js';
import sherihurri from './champions/sherihurri.js';
import tombface from './champions/tombface.js';
import ramthicket from './champions/ramthicket.js';
import tyredog from './champions/tyredog.js';
import shamir from './champions/shamir.js';
import eagle from './champions/eagle.js';
import phoenix from './champions/phoenix.js';
import ziz from './champions/ziz.js';
import og from './champions/og.js';
import timnasnake from './champions/timnasnake.js';
import shihan from './champions/shihan.js';
import litan from './champions/litan.js';
import camel from './champions/camel.js';
import scorpionbird from './champions/scorpionbird.js';
import pataikos from './champions/pataikos.js';
import fountaincat from './champions/fountaincat.js';
import ghassul from './champions/ghassul.js';
import belserpent from './champions/belserpent.js';
import reem from './champions/reem.js';
import ibex from './champions/ibex.js';
import lamashtu from './champions/lamashtu.js';
import twins from './champions/twins.js';
import behemoth from './champions/behemoth.js';
import ashmedai from './champions/ashmedai.js';
import kulullu from './champions/kulullu.js';
import damrat from './champions/damrat.js';
import ugallu from './champions/ugallu.js';
import ginnaye from './champions/ginnaye.js';
import grinmask from './champions/grinmask.js';
import gallu from './champions/gallu.js';
import incense from './champions/incense.js';

import wanderrocks from './champions/wanderrocks.js';
export const finished=[wanderrocks,grinmask,ginnaye,ugallu,damrat,kulullu,ashmedai,behemoth,twins,lamashtu,ibex,reem,belserpent,ghassul,fountaincat,pataikos,scorpionbird,camel,litan,shihan,timnasnake,og,ziz,phoenix,eagle,shamir,tyredog,ramthicket,tombface,sherihurri,asag,bee,haftvad,allatlion,gallu,incense,baaras,illuyanka,kingsgate,seahorse,gugalanna,tomblion]; // newest first: the first three are in every match (newcomers.js)
// Most of their own lands are still to come. Until then each stands with the nearest land the Middle East already has, and its
// card says who its people were. When a land arrives, take its line out here.
const until={headwaters:'mesopotamia',sumer:'mesopotamia',hittites:'mesopotamia',phoenicia:'mesopotamia',moab:'mesopotamia',palmyra:'mesopotamia',israel:'mesopotamia',babylon:'mesopotamia',nabataeans:'arabia',sheba:'arabia'};
export const home=(realm,lands)=>lands.persians&&realm==='persia'?'persians':lands[realm]?realm:until[realm]||realm; // with the ten peoples open (ten/lands.js) everyone is at home
