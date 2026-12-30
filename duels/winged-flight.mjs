import * as native from '../../Agora/bestiary/js/winged-flight.js?concord-duel-native';
import {Vector3} from 'three';
import {matched,roamerPose,pose} from './motion.mjs';
export * from '../../Agora/bestiary/js/winged-flight.js?concord-duel-native';
// Native landings, aerial clashes and control effects remain unchanged
// outside the narrow two-unit trial. A basic close hit no longer calls the
// targeted Peri back to the logical cell.
export function meetGround(f,delay){if(!matched(f))return native.meetGround(f,delay);}
export function fly(board,f,dt){
  if(matched(f) && f.air){f.air.approach=0;f.air.drop=0;}
  native.fly(board,f,dt);
  if(f.air)roamerPose(board,f,dt);
}

// Native ground renderer otherwise drops body height when targeting or
// projecting labels on visually airborne (but logically ground) newcomers.
// Use actual presented roots in that narrow state; preserve native rays,
// damage timing, targeting and native f.air handling.
export function airPoint(f,out=new Vector3(),height=.48){
 if(matched(f)&&f.concordDuel.profile.air&&!f.air){
  const p=pose(f);return out.set(p.x,p.y+height*(f.size||1),p.z);
 }
 return native.airPoint(f,out,height);
}
