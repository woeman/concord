import * as native from '../../Agora/bestiary/js/winged-flight.js?concord-duel-native';
import {Vector3} from 'three';
import {matched,roamerPose,pose,family} from './dispatch.mjs';
import {crowdFlight} from './crowd-contact.mjs';
import {followSecondary} from './secondary-wing-motion.mjs';
import {soarZiz,followZiz} from './ziz-flight.mjs';
export * from '../../Agora/bestiary/js/winged-flight.js?concord-duel-native';
export function meetGround(f,delay){
  if(!matched(f))return native.meetGround(f,delay);
  const state=f.concordDuel;
  // Gate-like native melee animations report their exact strike delay. Store
  // that presentation timing only; ordinary native calls without a delay and
  // unrelated authored paths are not reconstructed as a generic lunge.
  if(state?.profile?.air&&Number.isFinite(delay))state.nativeContact={delay,clock:state.clock};
}
export function fly(board,f,dt){
  if(matched(f)&&f.air){f.air.approach=0;f.air.drop=0;}
  native.fly(board,f,dt);
  const mode=family(board);
  if(f.air&&(mode==='free'||mode==='semi'||f.cid==='peri'))roamerPose(board,f,dt);
  if(!mode)crowdFlight(board,f,dt);
  soarZiz(board,f,dt);
}
export function airPoint(f,out=new Vector3(),height=.48){
  if(matched(f)&&f.concordDuel.family==='free'&&f.concordDuel.profile.air&&!f.air){
    const p=pose(f);return out.set(p.x,p.y+height*(f.size||1),p.z);
  }
  if(matched(f)&&f.concordDuel.family==='semi'&&f.concordDuel.profile){
    f.body.getWorldPosition(out);out.y+=height*(f.size||1);return out;
  }
  return followSecondary(f,followZiz(f,native.airPoint(f,out,height)));
}
