// Agora's layers with the ten peoples in mind (lands.js). It stands in for Agora's js/agora/layers.js. What favoured Mesopotamia favours Sumer and
// Babylon (battle.js does that), and says so. The Ishtar Gate is Babylon's own, so there it is Babylonians who lay the free bricks.
import * as own from '../../../Agora/bestiary/modes/js/agora/layers.js?own';
import {on} from './lands.js';
export * from '../../../Agora/bestiary/modes/js/agora/layers.js?own';
export const both = t => t.replace(/Mesopotamian creatures/g, 'Sumerian and Babylonian creatures');
if (on) {
  for (const x of [own.BLESSING_BY.ishtar, own.BLESSING_BY.marduk]) { x.realms = ['babylon', 'sumer']; x.txt = both(x.txt); }
  for (const x of own.STATESMEN || []) if (x.txt) x.txt = both(x.txt);
}
export const MASON = on ? 'babylon' : own.MASON;
export const TABLET_TXT = on ? both(own.TABLET_TXT) : own.TABLET_TXT;
