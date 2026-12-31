import * as native from '../../Agora/bestiary/js/footwork.js?concord-duel-native';
import {roamerPose,meleePose,resetMelee,family} from './dispatch.mjs';
export * from '../../Agora/bestiary/js/footwork.js?concord-duel-native';
export function footwork(board,f,dt,cy,sy,T){
  native.footwork(board,f,dt,cy,sy,T);
  const mode=family(board);
  if((mode==='free'&&!f.air&&f.cid!=='peri')||(mode==='semi'&&!f.air)||
     (mode==='ground'&&(f.cid==='mushussu'||!f.air))||
     (mode==='special'&&f.concordDuel?.roamer===f&&f.concordDuel?.profile?.pattern))roamerPose(board,f,dt);
  resetMelee(board,f);meleePose(board,f,dt);
}
