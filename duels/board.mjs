import {Board as NativeBoard} from '../../Agora/bestiary/js/board.js?concord-duel-native';
import {byId} from '../../Agora/bestiary/js/data.js';
import {moveOf} from '../../Agora/bestiary/js/formation.js';
import {prepare,state,cue,contactSample,contactLock,family,restoreUpperContact} from './dispatch.mjs';
import {beginCrowd,beforeCrowdEvents,afterCrowdEvents,withNativeWait,finishCrowd} from './crowd-contact.mjs';
import {wingReach} from './free/wing-reach.mjs';
import {secondaryWinged,restoreSecondary,animateSecondary} from './secondary-wing-motion.mjs';
import {restoreZiz} from './ziz-flight.mjs';
export * from '../../Agora/bestiary/js/board.js?concord-duel-native';
const grounded=f=>!!byId[f.cid]&&moveOf(byId[f.cid])!=='flier'&&!f.air;
export class Board extends NativeBoard {
  frame(){
    if(this.figs)for(const f of this.figs.values())if(f.cid==='ziz')restoreZiz(f);
    if(this.figs)for(const f of this.figs.values())if(secondaryWinged(f))restoreSecondary(f);
    restoreUpperContact(this);prepare(this,grounded);beginCrowd(this,!family(this));
    const paint=this.paintFrame;
    this.paintFrame=(...args)=>{contactLock(this);finishCrowd(this,wingReach);if(this.figs)for(const f of this.figs.values())if(secondaryWinged(f))animateSecondary(this,f,!f.concordDuel);return paint.apply(this,args);};
    try{const out=super.frame();if(this.duelTrace){const frame=contactSample(this);if(frame)this.duelTrace(frame);}return out;}
    finally{this.paintFrame=paint;}
  }
  awaitFliers(list){
    const s=state(this),mode=family(this);
    const deliver=out=>{const f=this._concordEventFrames?.at(-1);if(f)f.delivered=out;return out;};
    if(s&&!s.closing){
      if((mode==='free'||mode==='semi')&&s.profile.air&&s.roamer.air){
        // Ordinary landed/evaded swings never queue a return to the remote
        // tile. An actual native special is different: preserve its existing
        // visual serialization for a simultaneous incoming strike. The
        // special path itself remains native, and meetGround does not perform
        // a podium reset for the private matched pair.
        const nativeSpecial=!!s.roamer.air.strike?.special||
          (s.roamer.cid==='roc'&&list.some(e=>e.t==='cast'&&this.byUid(e.u)===s.roamer));
        const pass=list.map(e=>e.t==='atk'&&!e.ranged&&!e.clash&&this.byUid(e.a)===s.melee&&this.byUid(e.b)===s.roamer&&!nativeSpecial?{...e,landed:true}:e);
        return deliver(super.awaitFliers(pass));
      }
      if(mode==='semi'&&(s.roamer.cid==='peri'||s.roamer.air))return deliver(list);
      if((mode==='ground'||mode==='special')&&s.roamer.cid==='peri')return deliver(list);
    }
    return deliver(withNativeWait(this,()=>super.awaitFliers(list)));
  }
  events(list){
    const current=state(this);if(current)current.nativeContact=null;
    // Use only events actually delivered by the native renderer. A native
    // delayed hit must not get a duplicate or stale-lunge cue before delivery.
    const frame={delivered:list};(this._concordEventFrames??=[]).push(frame);
    const crowd=family(this)?[]:beforeCrowdEvents(this,list,grounded);
    let out;try{out=super.events(list);}finally{this._concordEventFrames.pop();}
    list=frame.delivered;
    afterCrowdEvents(this,list,crowd);
    for(let i=0;i<list.length;i++){
      const e=list[i];if(e.t!=='atk'||e.ranged||e.ruby||e.clash)continue;
      // The simulation already states whether the actual blow landed. Huma's
      // dodge/miss must never be turned into an apparent physical grab.
      let landed=false;
      for(let j=i+1;j<list.length&&!['atk','cast','stomp','hop','sortie','move','lock','grab','sky','zap','end'].includes(list[j].t);j++){
        const v=list[j];if((v.t==='dodge'&&v.u===e.b)||(v.t==='miss'&&v.u===e.a)){landed=false;break;}
        if((v.t==='dmg'||v.t==='block')&&v.u===e.b)landed=true;
      }
      cue(this,this.byUid(e.a),this.byUid(e.b),{...e,visualLanded:landed});
    }
    return out;
  }
}
