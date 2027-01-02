// Only a read-only view of the native saved standings, receipts and live
// waiting controls. No extra gate, score, transfer or save key belongs here.
import {exchangeState} from './balance-model.js';
const names={vassalia:'Vassalia',agora:'Agora',yew:'Yew'};
const done=s=>typeof s?.over?.won==='boolean'&&!s.sealed;
const rank=n=>Number.isInteger(n)&&n>0? n+(n===1?'st':n===2?'nd':n===3?'rd':'th'):'';
const points=n=>Number.isFinite(n)?n+' points':'';
const words=(g,s)=>[names[g]+' '+(s.over.won?'won':'lost'),g==='agora'?rank(s.over.place):g==='vassalia'?[rank(s.place),points(s.score)].filter(Boolean).join(' · '):''].filter(Boolean).join(' · ');
const verdict=(wins,total)=>wins===total?'Victory':wins===0?'Defeat':'Partial victory';

function effects(from,to,recipient,letters,links){
  // The current saved receipt is specifically the Land–Court bridge. Do
  // not misattribute it to a third player or infer an aggregate for Yew.
  if(!['vassalia','agora'].includes(from)||!['vassalia','agora'].includes(to))return null;
  const received=exchangeState(from,to,recipient,letters,links);
  const out={from:names[from],to:names[to],received,finish:null,signal:received.entries.length?'Applied: '+received.entries.at(-1).gain:null};
  const final=Array.isArray(letters)?letters.findLast(e=>e.from===from&&e.type==='over'):null;
  const rule=(links||[]).find(x=>x.from===from&&x.to===to&&x.on==='over');
  if(!rule){out.finish='No separate finish reward travels from '+names[from]+' to '+names[to]+'. Earlier linked actions still count.';out.signal ||= 'No final bonus';}
  else if(final&&rule.id==='laurels'){
    const n=typeof rule.give?.renown==='function'?rule.give.renown(final):null;
    const say=rule.say?.(final);
    const expected=n===null?null:n+' point'+(n===1?'':'s');
    const applied=n>0&&(recipient?.bridge?.last?.entries||[]).find(e=>e.say===say&&e.gain===expected+' at the end');
    if(applied){out.finish='Final court reward applied: '+applied.gain+'.';out.signal='Applied: '+applied.gain;}
    else if(received.known&&final.n>recipient.bridge.read){out.finish='Final court letter unread'+(expected?' (the placement rule allows '+expected+')':'')+'. Not yet recorded as applied.';out.signal=n===0?'0 Land points · unread':n>0?'+'+n+' Land point'+(n===1?'':'s')+' allowed · unread':'Final court letter unread';}
    else if(received.known&&n===0){out.finish='Final court letter read; this placement awards no points.';out.signal='No placement points';}
    else if(received.known){out.finish='Final court letter read. Its individual reward is not in the latest saved receipt.';out.signal='Final letter read';}
    else {out.finish='Final court letter sent. Waiting for the land’s saved receipt.';out.signal='Waiting for receipt';}
  }else if(rule){out.finish='Waiting for the final letter and its saved receipt.';out.signal='Waiting for final letter';}
  return out;
}
export function handoffState({games,standings,front,gates={},letters={},links=[],apart=false}={}){
  if(!Array.isArray(games)||games.length<2||!games.includes(front))return null;
  const pending=games.filter(g=>!done(standings[g]));
  if(!pending.length)return null;
  const completed=games.filter(g=>done(standings[g]));
  const wins=completed.filter(g=>standings[g].over.won).length,losses=completed.length-wins;
  const joint=[wins?wins+' won':'',losses?losses+' lost':'',pending.length+' unfinished'].filter(Boolean).join(' · ');
  const possible=[...new Set(Array.from({length:pending.length+1},(_,i)=>verdict(wins+i,games.length)))].join(' or ');
  // A sealed Land count is not a victory or loss. Native link/vassalia.js
  // deliberately waits to count the court. It stays reviewable.
  if(front==='vassalia'&&standings.vassalia?.sealed&&pending.includes('agora')){
    return {kind:'sealed',source:front,target:'agora',title:'Vassalia: count sealed',summary:'Finish Agora to settle the land’s count.',joint,possible:null,action:'Continue Agora',effects:null};
  }
  if(completed.includes(front)||(apart&&completed.length)){
    const source=completed.includes(front)?front:completed[0];
    const target=source==='vassalia'&&pending.includes('agora')?'agora':source==='agora'&&pending.includes('vassalia')&&!standings.vassalia?.sealed?'vassalia':pending.find(g=>!standings[g]?.sealed)||pending[0];
    if(target===source)return null;
    const e=effects(source,target,standings[target],letters[source],links);
    return {kind:'finished',source,target,title:words(source,standings[source]),summary:joint+' · '+possible+' possible',signal:e?.signal||null,joint,possible,action:'Continue '+names[target],effects:e};
  }
  // Only live native gate evidence, not a projected stage mismatch. A
  // skipped meeting must not repeat; ordinary planning/combat isn't locked.
  if(front==='agora'&&gates.agora&&pending.includes('vassalia')&&!standings.vassalia?.sealed){
    return {kind:'tide',source:front,target:'vassalia',title:'Tide '+(gates.agora.stage-1)+': Vassalia first',summary:'Land turn '+gates.agora.turn+' opens the next court chapter.',action:'Go to Vassalia',joint:null,possible:null,effects:null};
  }
  if(front==='vassalia'&&gates.vassalia&&pending.includes('agora')){
    return {kind:'tide',source:front,target:'agora',title:'Tide '+(gates.vassalia.stage-1)+': Agora first',summary:'Court stage '+gates.vassalia.stage+' opens this land turn.',action:'Go to Agora',joint:null,possible:null,effects:null};
  }
  return null;
}
