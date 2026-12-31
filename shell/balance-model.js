const int=n=>Number.isFinite(n)?Math.round(n):null;
const done=x=>typeof x?.over?.won==='boolean';
const ordinal=n=>n===1?'1st':n===2?'2nd':n===3?'3rd':n!=null?n+'th':'—';
export function balanceState(v,a,games=['vassalia','agora']){
  if(!games.includes('vassalia')||!games.includes('agora')||games.length!==2)return null;
  const score=int(v?.score),lead=int(v?.lead),round=int(v?.round),of=int(v?.of),hp=int(a?.hp),full=int(a?.full),left=int(a?.left),foe=int(a?.foe?.hp);
  const landDone=done(v)&&!v?.sealed;
  const both=landDone&&done(a),wins=both?Number(v.over.won)+Number(a.over.won):null;
  const verdict=both?(wins===2?'Victory':wins===1?'Partial victory':'Defeat'):'Pending';
  const landTone=landDone?(v.over.won?'ahead':'behind'):lead===null||lead===0?'level':lead>0?'ahead':'behind';
  const courtTone=done(a)?(a.over.won?'ahead':'behind'):hp===null||foe===null||hp===foe?'level':hp>foe?'ahead':'behind';
  const landMain=landDone?(v.over.won?'Won':'Lost'):lead===null?'—':lead>0?'+'+lead:lead<0?'−'+Math.abs(lead):'Level';
  const courtMain=done(a)?(a.over.won?'Won':'Lost'):hp===null?'—':hp+' HP';
  const rivalCount=left===null?null:Math.max(0,left-(hp>0?1:0));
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
    done(a)?'Finished '+ordinal(int(a.over.place)):'Last keeper standing wins.'
  ].join(' · '):'Waiting for the court.';
  return {land:{tone:landTone,main:landMain,detail:landDetail},court:{tone:courtTone,main:courtMain,detail:courtDetail,rivals:rivalCount,hp,full},verdict,known:both};
}
