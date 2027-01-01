// Ordinary crowd contact only. Never change a simulation coordinate, event,
// roll, targeting choice, clip time or scheduled effect. The proven two-body
// dispatch remains the sole owner of last-survivor fights.
import {pose,place,approach} from './free/motion.mjs';

const states=new WeakMap();
const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(b,n));
const smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
const wrap=x=>Math.atan2(Math.sin(x),Math.cos(x));
const planar=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z);
const gap=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y,a.z-b.z);
const zero=()=>({x:0,y:0,z:0});
const mix=(a,b,k)=>({x:a.x+(b.x-a.x)*k,y:a.y+(b.y-a.y)*k,z:a.z+(b.z-a.z)*k});
const cap=(x,z,max)=>{const n=Math.hypot(x,z),k=n>0?Math.min(1,max/n):0;return {x:x*k,y:0,z:z*k}};
const present=f=>f?.unit&&!f.dead&&!f.unit.hidden&&!f.unit.big&&f.g.visible!==false;
const living=f=>present(f)&&f.unit.alive;
const owns=(b,f)=>present(f)&&b.figs?.get(f.key)===f;
const authored=f=>!!(f?.gateTips||f?.bullStrike||f?.ossuaryStrike||f?.performance?.damavand||f?.performance?.ossuary||f?.hollow||f?.tide||f?.voidFx||f?.eclipse||f?.seaFx||f?.reach||f?.rubyLock||f?.cid==='kusarikku'&&f?.modelKey==='ranks/nocturne/kusarikku-'+f.star&&f.acts?.cast||f?.cid==='fafnir'&&f.combat);
const displaced=f=>!!(f?.sortie||f?.leap||f?.pushed>0||f?.pulled>0||f?.unit?.stun>0);
const flightAction=f=>!!(f.air?.strike?.special||f.air?.strike?.meet||f.air?.strike&&!f.air.strike.ranged||f.air?.pin>.1);
const profiles=Object.freeze({
  huma:{height:.19,speed:7.0,arc:.22,miss:.63},
  peri:{height:.15,speed:7.5,arc:.19,miss:.51},
  simurgh:{height:.22,speed:6.5,arc:.24,miss:.68},
  roc:{height:.26,speed:6.7,arc:.26,miss:.72}
});
const endEvents=new Set(['atk','cast','stomp','hop','sortie','move','lock','grab','sky','zap','end']);
function outcome(list,i,e){
  let hit=false;
  for(let j=i+1;j<list.length&&!endEvents.has(list[j].t);j++){
    const v=list[j];
    if((v.t==='dodge'&&v.u===e.b)||(v.t==='miss'&&v.u===e.a))return false;
    if((v.t==='dmg'||v.t==='block')&&v.u===e.b)hit=true;
  }
  return hit;
}
function battleState(board){
  let s=states.get(board);
  if(!board.battle||board.battle.over||board.still||board.finishers?.on||!board.figs){states.delete(board);return null;}
  // Count the same alive roster as the established duel adapter; never
  // allow its two-body choreography and this crowd layer to run together.
  let n=0;for(const f of board.figs.values())if(living(f))n++;
  if(n<3){states.delete(board);return null;}
  if(!s||s.battle!==board.battle){
    s={battle:board.battle,targets:new Map(),actors:new Map()};
    states.set(board,s);
  }
  return s;
}
function unlink(s,b){
  if(s.targets.get(b.target)===b)s.targets.delete(b.target);
  if(s.actors.get(b.actor)===b)s.actors.delete(b.actor);
}
export function beginCrowd(board,enabled=true){
  if(!enabled){states.delete(board);return;}
  const s=battleState(board);
  if(!s){states.delete(board);return;}
  for(const b of s.targets.values()){
    if(!owns(board,b.target)||!owns(board,b.actor)||!living(b.target)||!living(b.actor))unlink(s,b);
  }
}
function eligible(board,a,b,grounded){
  if(!living(a)||!living(b)||a.side===b.side||a===b||!grounded(a)||a.unit.range>2||
     (a.star||a.unit.star||1)!==1||(b.star||b.unit.star||1)!==1||
     displaced(a)||displaced(b)||authored(a)||['mushussu','manticore','lamassu'].includes(a.cid))return null;
  // Native long-range creatures, authored attacks, casts and aerial clashes
  // never enter the crowd layer.
  if(!a.mixer||!b.mixer||planar(a.g.position,b.g.position)>2.22)return null;
  if(profiles[b.cid]&&b.air&&!flightAction(b)&&!(b.air.strike&&!b.air.strike.ranged))return profiles[b.cid];
  if(b.cid==='mushussu'&&!b.air&&!b.sortie)return {ground:true,arc:0};
  return null;
}
export function beforeCrowdEvents(board,list,grounded){
  const s=battleState(board),tokens=[];
  if(!s)return tokens;
  for(let i=0;i<list.length;i++){
    const e=list[i];
    if(e.t!=='atk'||e.ranged||e.ruby||e.clash)continue;
    const a=board.byUid(e.a),b=board.byUid(e.b),old=s.targets.get(b);
    // The native renderer's delayed ordinary hit is delivered again with
    // landed:true. It belongs to the existing reservation, not a new motion.
    if(e.landed&&old?.actor===a&&old.waiting){
      tokens.push(old);continue;
    }
    const profile=eligible(board,a,b,grounded);
    if(!profile||old||s.actors.has(a))continue;
    const o={actor:a,target:b,profile,battle:board.battle,landed:outcome(list,i,e),age:0,
      waiting:true,delivered:false,retiring:false,position:pose(b),native:pose(b),
      offset:zero(),actorNative:pose(a),lastActor:pose(a),lastPhase:0,originalTarget:pose(b),
      tag:{a:e.a,b:e.b},reason:null,impact:null};
    s.targets.set(b,o);s.actors.set(a,o);tokens.push(o);
  }
  return tokens;
}
export function afterCrowdEvents(board,list,tokens){
  const s=states.get(board);
  if(!s||s.battle!==board.battle)return;
  for(const o of tokens){
    if(s.targets.get(o.target)!==o)continue;
    const i=list.findIndex(e=>e.t==='atk'&&e.a===o.tag.a&&e.b===o.tag.b&&!e.ranged&&!e.ruby&&!e.clash);
    if(i<0)continue; // native awaitFliers has reserved the descent; preserve delay
    const a=o.actor,b=o.target;
    const replaced=list.slice(i+1).some(e=>(e.t==='atk'&&e.a===o.tag.a)||(e.t==='cast'&&e.u===o.tag.a));
    if(replaced||!owns(board,a)||!owns(board,b)||authored(a)||displaced(a)||!(a.lunge>0&&a.lungeT>0&&a.lungeK>0)){
      o.waiting=false;o.retiring=true;o.reason='native-authored-or-replaced';continue;
    }
    o.waiting=false;o.delivered=true;o.landed=outcome(list,i,list[i]);
    o.total=a.lungeT;o.impact=.4*a.lungeT;o.lastPhase=0;
    o.deliveredAt=o.age;
  }
}
// The native airborne wait still uses the unmodified native pose in its
// existing airGap predicate. Scope it to awaitFliers and restore immediately;
// the delivered list and native scheduling are untouched.
export function withNativeWait(board,run){
  const s=states.get(board),restore=[];
  if(s?.battle===board.battle)for(const o of s.targets.values()){
    if(o.profile.ground||!owns(board,o.target)||!o.target.air)continue;
    const f=o.target,p=pose(f);restore.push([f,p]);place(f,o.native);
    f.body.updateWorldMatrix?.(true,false);
  }
  try{return run()}finally{for(const [f,p] of restore){place(f,p);f.body.updateWorldMatrix?.(true,false);}}
}
function phase(o){
  const a=o.actor;
  if(!o.delivered||o.retiring)return -1;
  // Never drive timing from a separate animation clock: use the lunge phase
  // the native renderer already advanced, including pause and hit-stop.
  if(!(a.lunge>0)||a.lungeT!==o.total)return o.total;
  const t=clamp(o.total-a.lunge,0,o.total);
  if(t+.04<o.lastPhase)return o.total;
  o.lastPhase=t;return t;
}
function targetLane(board,o,native){
  const a=o.actor,f=o.target,p=o.profile,home=f.g.position,actual=pose(a);
  // Keep room for the attack's native lunge, without chasing the last
  // centimetre of the preceding correction. Landed contact interpolates
  // the logical stance and the live body; a dodge gives the flyer more air.
  const base=o.landed?mix(a.g.position,actual,.55):actual;
  let dx=home.x-a.g.position.x,dz=home.z-a.g.position.z;
  const d=Math.max(.001,Math.hypot(dx,dz));dx/=d;dz/=d;
  if(d<.08){dx=Math.sin(a.g.rotation.y);dz=Math.cos(a.g.rotation.y);}
  const from=o.originalTarget,side=(from.x-home.x)*dz-(from.z-home.z)*dx>=0?1:-1;
  // Set the contact beside the actual attacker, within the original tile's
  // neighbourhood; the real circuit is still visible before and afterward.
  const reach=clamp(.42*(a.size+f.size),.59,1.05);
  const shift=cap(base.x+dx*reach-home.x,base.z+dz*reach-home.z,.72);
  const arc=p.arc*(o.landed?1:2.30),sx=dz*arc*side,sz=-dx*arc*side;
  let x=home.x+shift.x+sx,z=home.z+shift.z+sz;
  // If that shallow bank crosses an unrelated model, use the same local lane
  // without lateral flourish. Never reposition or push the third figure.
  for(const q of board.figs.values()){
    if(q===a||q===f||!living(q)||q.air)continue;
    const live=pose(q);
    if(Math.hypot(x-live.x,z-live.z)<.30*(q.size+f.size)){
      x=home.x+shift.x;z=home.z+shift.z;break;
    }
  }
  return {x:clamp(x,-3.4,3.4),y:o.landed?p.height:Math.max(p.miss,native.y*.80),z:clamp(z,-3.9,3.9)};
}
export function crowdFlight(board,f,dt){
  if(board.finishers?.on){states.delete(board);return;}
  const s=states.get(board),o=s?.targets.get(f);
  if(!o||o.profile.ground||s.battle!==board.battle||!f.air||!owns(board,f))return;
  dt=clamp(dt,0,.2);
  const native=pose(f);o.native=native;o.age+=dt;
  // A higher-priority native move takes over. Native airStrike starts at the
  // actual visual body; only a short recovery is retained before its contact.
  if(displaced(f)||flightAction(f)||!owns(board,o.actor)||o.age>3.0||o.waiting&&o.age>.95){
    o.retiring=true;o.waiting=false;o.reason='native-priority-or-timeout';
  }
  const cue=f.air.strike;
  // An authored pass or special may arrive during recovery. Start directly
  // from the visible prior pose; it is entirely native by its contact beat.
  if(cue&&(cue.special||cue.meet||!cue.ranged)){
    if(!o.priorityCue||o.priorityCue!==cue){o.priorityCue=cue;o.priorityFrom={...o.position};}
    const span=Math.max(.04,Math.min(.18,(cue.delay||.4)*.42)),k=smooth((cue.t||0)/span);
    o.position=mix(o.priorityFrom,native,k);
    place(f,o.position);f.air.point?.set(o.position.x,o.position.y,o.position.z);f.air.last?.copy(f.body.position);
    if(k>=1){o.retiring=true;o.weight=0;if(Math.hypot(o.offset.x,o.offset.z)<.025)unlink(s,o);}
    return;
  }
  const t=phase(o);
  if(o.delivered&&t>=o.total){o.retiring=true;o.reason??='recover';}
  const p=o.profile;
  let goal=native,weight=0;
  if(!o.retiring){
    const lead=smooth(o.age/.32);
    // Arrive by the existing impact beat. Then start climbing into the live
    // circuit, rather than taking a detour to the logical home tile.
    const retreat=o.delivered?smooth((t-o.impact-.05)/Math.max(.18,o.total-o.impact-.05)):0;
    weight=lead*(1-retreat*(1-clamp(f.air.drop||0)));
    const lane=targetLane(board,o,native);
    if(o.landed&&retreat>0)lane.y+=.32*retreat; // begin climb in the contact lane
    goal=mix(native,lane,weight);
    // Native arrival can begin before the delayed swing. On a real miss,
    // retain flight height instead of faking a physical pin.
    if(!o.landed)goal.y=Math.max(goal.y,p.miss*lead);
  }else if(o.reason==='recover'&&o.age<2.8&&(f.air.drop||0)>.13){
    // The native descent clock may outlast the final lunge frame. Keep a
    // small lift-off lane during that tail; avoid a late detour to the tile.
    weight=smooth(((f.air.drop||0)-.13)/.65);
    const lane=targetLane(board,o,native);lane.y=Math.max(lane.y,.42);
    goal=mix(native,lane,weight);
  }
  const max=dt*(o.retiring?Math.max(7.8,p.speed):p.speed);
  o.position=approach(o.position,goal,max);
  place(f,o.position);
  const yaw=Math.atan2(o.actor.g.position.x-o.position.x,o.actor.g.position.z-o.position.z);
  f.body.rotation.y+=clamp(wrap(yaw-f.g.rotation.y-f.body.rotation.y),-.85,.85)*weight*.72;
  f.air.point?.set(o.position.x,o.position.y,o.position.z);
  f.air.last?.copy(f.body.position);
  o.weight=weight;
  if(o.retiring&&weight<.01&&gap(o.position,native)<.035&&Math.hypot(o.offset.x,o.offset.z)<.025)unlink(s,o);
}
export function finishCrowd(board,reachContact){
  if(board.finishers?.on){states.delete(board);return;}
  const s=states.get(board);if(!s||s.battle!==board.battle)return;
  let contact=null;
  for(const o of s.targets.values()){
    const a=o.actor,b=o.target;
    const dt=clamp(a.dtLast??board.lastDt??0,0,.2);
    if(!owns(board,a)||!owns(board,b)){unlink(s,o);continue}
    if(displaced(a)||authored(a)||a.acts?.cast?.isRunning?.()){
      o.retiring=true;o.offset=zero();continue; // no competed-with native special/knock/leg path
    }
    if(o.profile.ground){o.age+=dt;o.position=pose(b);o.native=o.position;if(o.age>1.8)o.retiring=true;}
    const t=phase(o);
    if(o.delivered&&t>=o.total)o.retiring=true;
    const base=pose(a),q=pose(b);o.actorNative=base;
    let w=0,want=zero();
    if(!o.retiring&&o.delivered&&t>=0&&!displaced(a)&&!authored(a)){
      w=smooth(t/o.impact)*(1-smooth((t-o.impact-.025)/Math.max(.16,o.total-o.impact-.025)));
      const dx=q.x-base.x,dz=q.z-base.z,d=Math.max(.001,Math.hypot(dx,dz));
      const reach=clamp(.40*(a.size+b.size),.56,1.03);
      // The visible target may bank toward an already lunging actor. In
      // that case hold the attacker back rather than overlap torsos.
      const travel=clamp(d-reach,-.38,o.landed?.62:.12)*w;
      want=cap(dx/d*travel,dz/d*travel,.62);
      // Don't walk through a third unit to achieve a prettier contact.
      for(const q of board.figs.values()){
        if(q===a||q===b||!living(q)||q.air)continue;
        const live=pose(q);
        if(Math.hypot(base.x+want.x-live.x,base.z+want.z-live.z)<.30*(q.size+a.size)){want=zero();break;}
      }
    }
    const speed=dt*3.6;
    o.offset=approach(o.offset,want,speed);
    const p={x:base.x+o.offset.x,y:base.y,z:base.z+o.offset.z};
    place(a,p);o.lastActor=p;
    const yaw=Math.atan2(q.x-p.x,q.z-p.z);
    a.body.rotation.y+=clamp(wrap(yaw-a.g.rotation.y-a.body.rotation.y),-.65,.65)*w*.8;
    // Exactly the previously measured rank-one White Div/Huma/Peri rig
    // combinations only. At most one actual skinned-surface solve per
    // frame, in a narrow impact band, never during a dodge or another cast.
    const err=Math.abs(t-o.impact);
    if(reachContact&&o.landed&&!o.retiring&&o.delivered&&a.cid==='whitediv'&&a.star===1&&['huma','peri'].includes(b.cid)&&b.star===1&&err<=.115&&(!contact||err<contact.err))contact={o,t,err};
    if(o.profile.ground&&o.retiring&&Math.hypot(o.offset.x,o.offset.z)<.025)unlink(s,o);
    if(board.crowdContactTrace){
      board.crowdContactTrace({actor:a.cid,target:b.cid,uid:[a.unit.uid,b.unit.uid],landed:o.landed,
         waiting:o.waiting,retiring:o.retiring,age:o.age,phase:t,impact:o.impact,total:o.total,
         actorRoot:p,targetRoot:q,nativeActor:base,nativeTarget:o.native,
         gap:gap(p,q),planar:planar(p,q),actorLift:p.y-base.y,offset:Math.hypot(o.offset.x,o.offset.z),
         logical:[{c:a.unit.c,r:a.unit.r},{c:b.unit.c,r:b.unit.r}],weight:o.weight||0});
    }
  }
  if(contact){
    const {o,t}=contact,clip=o.actor.active?.getClip()?.name,role=clip==='attack4'?'left':'club';
    if(['attack','attack2','attack3','attack4'].includes(clip)){
      const upper=reachContact(board,o.actor,o.target,role,t,o.impact);
      if(upper&&board.crowdReachTrace)board.crowdReachTrace({a:o.actor.cid,b:o.target.cid,...upper});
    }
  }
}
