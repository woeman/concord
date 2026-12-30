import * as native from '../../Agora/bestiary/js/winged-flight.js?concord-duel-native';
import {matched,roamerPose} from './motion.mjs';
export * from '../../Agora/bestiary/js/winged-flight.js?concord-duel-native';
// Native landings, aerial clashes and control effects remain unchanged
// outside the narrow two-unit trial. A basic close hit no longer calls the
// targeted Peri back to the logical cell.
export function meetGround(f,delay){if(!matched(f))return native.meetGround(f,delay);}
export function fly(board,f,dt){
  if(matched(f) && f.air){f.air.approach=0;f.air.drop=0;}
  native.fly(board,f,dt);
  if(f.cid==='peri' && f.air)roamerPose(board,f,dt);
}
