// Read-only projection of the two games. Points and health are different units;
// never turn their sizes into an invented probability or a hidden campaign rule.
const int=n=>Number.isFinite(n)?Math.round(n):null;
const done=x=>typeof x?.over?.won==='boolean'&&!x?.sealed;
const ordinal=n=>n===1?'1st':n===2?'2nd':n===3?'3rd':n!=null?n+'th':'—';
const compare=n=>n===null?'pending':n===0?'level':n>0?'ahead':'behind';
const shape={ahead:'▲',behind:'▼',level:'◆',pending:'·',won:'✓',lost:'×'};
function joint(v,a,landTone,courtTone){
  const landDone=done(v),courtDone=done(a),known=landDone&&courtDone;
  const status=[landDone?(v.over.won?'won':'lost'):landTone,courtDone?(a.over.won?'won':'lost'):courtTone];
  const cells=status.map((state,i)=>({state,mark:shape[state],name:["Vassalia","Agora"][i]}));
  const words=c=>c.name+' '+({won:'won',lost:'lost',ahead:'is ahead',behind:'is behind',level:'is level',pending:'is pending'}[c.state]);
  const relation=cells.map(words).join('; '),wins=known?Number(v.over.won)+Number(a.over.won):null;
  const verdict=known?(wins===2?'Victory':wins===1?'Partial victory':'Defeat'):'Pending';
  let main='Pending',tone='pending';
  if(known){main=verdict;tone=wins===2?'ahead':wins===0?'behind':'level'}
  else if(landDone||courtDone){main=status.includes('won')?'1 won':'1 lost';tone=status.includes('won')?'ahead':'behind'}
  else if(status.includes('pending')){main='Pending'}
  else if(status.every(s=>s==='ahead')){main='2 ahead';tone='ahead'}
  else if(status.every(s=>s==='behind')){main='2 behind';tone='behind'}
  else if(status.includes('ahead')&&status.includes('behind')){main='Split';tone='level'}
  else if(status.includes('ahead')){main='1 ahead';tone='ahead'}
  else if(status.includes('behind')){main='1 behind';tone='behind'}
  else {main='Level';tone='level'}
  // Incomplete results remain incomplete even if both games are ahead.
  return {known,verdict,main,tone,cells,detail:known?`${relation}. Both games have ended: ${verdict}.`:`${relation}. Present standing, not a prediction. Final result when both games end.`};
}
export function balanceState(v,a,games=['vassalia','agora']){
  if(!Array.isArray(games)||!games.includes('vassalia')||!games.includes('agora')||games.length!==2)return null;
  const score=int(v?.score),lead=int(v?.lead),round=int(v?.round),of=int(v?.of),hp=int(a?.hp),full=int(a?.full),left=int(a?.left),foe=int(a?.foe?.hp);
  const landDone=done(v),courtDone=done(a),landTone=landDone?(v.over.won?'ahead':'behind'):compare(lead);
  const courtTone=courtDone?(a.over.won?'ahead':'behind'):compare(hp===null||foe===null?null:hp-foe);
  const landMain=landDone?(v.over.won?'Won':'Lost'):lead===null?'—':lead>0?'+'+lead:lead<0?'−'+Math.abs(lead):'Level';
  const courtMain=courtDone?(a.over.won?'Won':'Lost'):hp===null?'—':hp+' HP';
  const rivalCount=left===null||hp===null?null:Math.max(0,left-(hp>0?1:0));
  const landDetail=v?[
    score===null?'Score pending':score+' points',
    lead===null?'Standing pending':lead===0?'Level with nearest rival':Math.abs(lead)+' points '+(lead>0?'ahead of nearest rival':'behind leader'),
    round===null||of===null?'Round pending':'Round '+round+' / '+of,
    v.sealed?'Count sealed: court result still pending.':'Most points at the end wins.'
  ].join(' · '):'Waiting for the land.';
  const courtDetail=a?[
    hp===null||full===null?'Health pending':hp+' / '+full+' health',
    rivalCount===null?'Rivals pending':rivalCount+' rival'+(rivalCount===1?'':'s')+' still standing',
    foe===null?'No rival health available':'Strongest rival: '+foe+' HP',
    courtDone?'Finished '+ordinal(int(a.over.place)):'Last keeper standing wins.'
  ].join(' · '):'Waiting for the court.';
  const concord=joint(v,a,landTone,courtTone);
  return {land:{tone:landTone,main:landMain,detail:landDetail},court:{tone:courtTone,main:courtMain,detail: courtDetail,rivals:rivalCount,hp,full},verdict:concord.verdict,known:concord.known,concord};
}

// The recipient reports only its already-applied saved aid receipt and last
// read post number. Unread relevant letters are NOT promised rewards: the real
// rule can cap, group, or decline them, or direct a gain to a rival.
export function exchangeState(from,to,recipient,letters,links){
  const stamp=recipient?.bridge;if(!stamp||!Number.isInteger(stamp.read)||stamp.read<0)return {known:false,entries:[],unread:null};
  const last=stamp.last;
  const all=(Array.isArray(last?.entries)?last.entries:[]).map(x=>({say:x?.say??x?.from,gain:x?.gain??x?.received})).filter(x=>typeof x.say==='string'&&typeof x.gain==='string'&&x.gain.trim());
  const types=new Set((Array.isArray(links)?links:[]).filter(r=>r.from===from&&r.to===to).map(r=>r.on));
  const unread=Array.isArray(letters)?letters.filter(e=>e?.from===from&&Number.isInteger(e.n)&&e.n>stamp.read&&types.has(e.type)).length:null;
  return {known:true,entries:all.slice(-3),more:Math.max(0,all.length-3),unread:done(recipient)||recipient?.sealed?null:unread};
}

// Display exactly the same chapter boundaries as link/meet.js. No waiting or
// focus change is imposed here: its existing Go / Don't wait route is unchanged.
export function nextTide(v,a){
  if(!v||!a)return null;
  if(v.sealed)return {line:'Land count sealed. The court can finish.'};
  if(done(v)||done(a))return {line:done(v)&&done(a)?'The two games have finished.':done(v)?'Land finished. The court can finish.':'Court finished. The land can finish.'};
  const round=int(v.round),of=int(v.of),stage=int(a.stage);
  if(round===null||of===null||stage===null||of<1||round<1||stage<1||stage>4)return null;
  const next=[2,3,4].map(s=>({stage:s,turn:1+Math.round(of*(s-1)*2/7)})).find(x=>x.turn<=of&&(round<x.turn||stage<x.stage));
  if(!next)return {line:'All three tide crossings reached.'};
  const lead=round>=next.turn&&stage<next.stage?'Court next':stage>=next.stage&&round<next.turn?'Land next':'';
  return {line:`Tide ${next.stage-1} of 3 · Land turn ${round}/${next.turn} · Court stage ${stage}/${next.stage}`,lead};
}
