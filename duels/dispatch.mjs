// Private integration: each proven last-survivor presentation implementation
// remains isolated. No battle module, event, unit stat or hitbox is replaced.
import * as free from './free/motion.mjs';
import { profileFor as freeProfile } from './free/profiles.mjs';
import { contactLock as freeLock } from './free/contact-lock.mjs';
import * as semi from './semi/motion.mjs';
import { profileFor as semiProfile } from './semi/profiles.mjs';
import * as ground from './ground/motion.mjs';
import { groundProfileFor } from './ground/profiles.mjs';
import { contactLock as groundLock } from './ground/contact-lock.mjs';
import {restoreUpperContact as restoreGroundContact} from './ground/timna-reach.mjs';
import {restoreWingReach,wingReach} from './free/wing-reach.mjs';
export function restoreUpperContact(board){restoreGroundContact(board);restoreWingReach(board);}
import * as special from './special/motion.mjs';
import { groundSpecialProfile } from './special/ground-special.mjs';

const families={free,semi,ground,special},active=new WeakMap();
const alive=f=>f?.unit?.alive&&!f.dead&&!f.unit.hidden&&!f.unit.big&&f.g.visible!==false;
export function familyFor(f){
  if(!f)return null;
  if(freeProfile(f))return 'free';
  if(semiProfile(f))return 'semi';
  if(groundProfileFor(f))return 'ground';
  if(groundSpecialProfile(f))return 'special';
  return null;
}
export function family(board){return active.get(board)||null;}
export function state(board){return families[family(board)]?.state(board)||null;}
export function release(board){
  const prev=family(board);if(prev)families[prev].release(board);
  active.delete(board);
}
export function prepare(board,grounded){
  if(!board.battle||board.still||!board.figs){release(board);return null;}
  const prev=family(board),old=state(board);
  if(old&&old.battle!==board.battle)release(board);
  const pair=[...board.figs.values()].filter(alive);
  // All four original variants were validated in 1v1 endgames only.
  // Never select two special-profile opponents, including cross-family pairs.
  const profiles=pair.filter(f=>familyFor(f));
  // A lone true winged target can duel an ordinary grounded melee even
  // when that attacker happens to have its own private ground profile.
  // Do not combine two roaming/flight families in the same duel.
  const wings=pair.filter(f=>freeProfile(f)?.air||semiProfile(f)?.air);
  const wing=wings.length===1?wings[0]:null,other=pair.find(f=>f!==wing);
  const wingPair=wing&&other&&other.unit.range<=1&&grounded(other)&&!['mushussu','manticore'].includes(other.cid)&&!(freeProfile(other)?.air||semiProfile(other)?.air);
  const r=wingPair?wing:profiles.length===1?profiles[0]:null,m=pair.find(f=>f!==r);
  const want=!board.battle.over&&pair.length===2&&r&&m&&r.side!==m.side&&grounded(m)&&m.unit.range<=2&&m.cid!=='manticore'?familyFor(r):null;
  if(want&&want!==family(board)){release(board);active.set(board,want);}
  if(!want&&!state(board)){release(board);return null;}
  const now=family(board),mod=families[now];
  if(!mod)return null;
  // Don't re-select a different profile while the pair dissolves. Allow a
  // previous matching family to perform its authored closing/recovery logic.
  if(!want&&state(board)){
    const oldstate=state(board);
    // The native module handles end-of-fight/two-or-more survivor transitions.
    // A cross-family pairing never existed in prior trials: mark it closing
    // immediately rather than let an old module assert an unintended pair.
    if(profiles.length>1&&pair.length===2&&!wingPair){oldstate.closing=true;oldstate.frame++;return oldstate;}
  }
  const s=mod.prepare(board,grounded);
  if(s)s.family=now;
  else if(!want)active.delete(board);
  return s;
}
export function matched(f){return !!(f?.concordDuel&&f.concordDuel.roamer===f&&!f.concordDuel.closing);}
export function contactLock(board){
  const mode=family(board);
  if(mode==='free')freeLock(board);
  else if(mode==='ground')groundLock(board);
  else if(mode==='semi'){
    // Semi-winged paths keep their own body/root motion. Only a measured
    // contact arm may reach toward the actual skinned target after the mixer.
    const s=state(board),a=s?.melee,r=s?.roamer;
    if(!s||s.closing||!s.profile?.air||s.authoredCue||a?.dead||r?.dead||s.strike?.landed!==true||!(a?.lunge>0&&a.lungeT>0))return;
    const phase=a.lungeT-a.lunge,clip=a.active?.getClip()?.name,role=clip==='attack4'?'left':'club';
    s.upperContact=wingReach(board,a,r,role,phase,.4*a.lungeT);
  }
}
export function cue(board,actor,target,e){if(actor&&target)families[family(board)]?.cue(board,actor,target,e);}
export function roamerPose(board,f,dt){families[family(board)]?.roamerPose(board,f,dt);}
export function meleePose(board,f,dt){families[family(board)]?.meleePose(board,f,dt);}
export function resetMelee(board,f){families[family(board)]?.resetMelee(board,f);}
export function pose(f){return free.pose(f);}
export function contactSample(board){
  const mode=family(board),s=state(board),sample=families[mode]?.contactSample?.(board);
  if(sample)return {...sample,family:mode,socketTrace:s?.socketTrace||null,upperContact:s?.upperContact||null};
  if(!s||s.closing)return null;
  return {family:mode,clock:s.clock,actor:s.melee.cid,target:s.roamer.cid,phase:s.strike?s.clock-s.strike.at:null,actorRoot:pose(s.melee),targetRoot:pose(s.roamer)};
}
