import * as native from '../../Agora/bestiary/js/footwork.js?concord-duel-native';
import {roamerPose,meleePose,resetMelee} from './motion.mjs';
export * from '../../Agora/bestiary/js/footwork.js?concord-duel-native';
export function footwork(board,f,dt,cy,sy,T){
  native.footwork(board,f,dt,cy,sy,T);
  // Mushussu's simulated sortie still returns to its ward. The display body
  // of the last-survivor duel keeps its own continuous ground arc instead.
  if(f.cid==='mushussu'||f.concordDuel?.roamer===f&&f.concordDuel?.profile?.pattern)roamerPose(board,f,dt);
  resetMelee(board,f);meleePose(board,f,dt);
}
