import {byId} from '../../Agora/bestiary/js/data.js';
import {moveOf} from '../../Agora/bestiary/js/formation.js';
import {before,after,restore,poseBank} from './cue.mjs';
import {clashBefore,clashAfter,clashPaint} from './clash-contact.mjs';
// Composable with either the native Board or a separately reviewed private
// movement Board. This pilot's actual matched proof uses native Board only.
export function withGrounding(Base){
 return class GroundingBoard extends Base{
  events(list){restore(this);const clashes=clashBefore(this,list);const pairs=before(this,list,f=>!!byId[f.cid]&&moveOf(byId[f.cid])==='flier');const result=super.events(list);after(this,pairs);clashAfter(this,clashes);return result;}
  frame(){restore(this);return super.frame();}
  paintFrame(...args){poseBank(this);try{return clashPaint(this,()=>super.paintFrame(...args));}finally{restore(this);}}
 };
}
