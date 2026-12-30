import {Board as NativeBoard} from '../../Agora/bestiary/js/board.js?concord-duel-native';
import {byId} from '../../Agora/bestiary/js/data.js';
import {moveOf} from '../../Agora/bestiary/js/formation.js';
import {prepare,state,cue} from './motion.mjs';
export * from '../../Agora/bestiary/js/board.js?concord-duel-native';
const grounded=f=>!!byId[f.cid] && moveOf(byId[f.cid])!=='flier' && !f.air;
export class Board extends NativeBoard {
  frame(){prepare(this,grounded);return super.frame();}
  awaitFliers(list){
    const s=state(this);
    // The old visual scheduler explicitly called Peri down and delayed every
    // following melee strike. In this trial the ordinary attack's own contact
    // scheduler still runs; the extra forced landing is omitted.
    if(s && !s.closing && s.roamer.cid==='peri')return list;
    return super.awaitFliers(list);
  }
  events(list){
    const out=super.events(list);
    for(const e of list)if(e.t==='atk'&&!e.ranged&&!e.ruby&&!e.clash)cue(this,this.byUid(e.a),this.byUid(e.b),e);
    return out;
  }
}
