const actions=new Set(['atk','cast','stomp','hop','sortie','move','lock','grab','sky','zap','end']);
export function landedPairs(list,lookup,eligible){
 const out=[];
 for(let i=0;i<list.length;i++){
  const e=list[i];if(e.t!=='atk'||e.ranged||e.ruby)continue;
  const a=lookup(e.a),b=lookup(e.b);if(!a||!b||!eligible(a,b,e))continue;
  let landed=false;
  for(let j=i+1;j<list.length&&!actions.has(list[j].t);j++){
    const n=list[j];
    if((n.t==='dodge'&&n.u===e.b)||(n.t==='miss'&&n.u===e.a)){landed=false;break;}
    if((n.t==='dmg'||n.t==='block')&&n.u===e.b)landed=true;
  }
  if(landed)out.push({a,b,e});
 }return out;
}
export const supported=new Set(['lamassu','manticore']);
export const activeFigure=f=>!!f?.unit?.alive&&!f.dead&&!f.unit.hidden&&!f.unit.big&&f.g.visible!==false;
export function duelPair(figs){
 const live=[...figs].filter(activeFigure);
 return live.length===2&&live[0].side!==live[1].side?live:null;
}
