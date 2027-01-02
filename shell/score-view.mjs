// Optional display-only score sheet. Native wins, losses, seals and
// existing final ending words remain authoritative and unchanged.
import {concordScore,TIERS} from './concord-score.mjs';
const node=(tag,txt,cls)=>{const n=document.createElement(tag);if(txt!=null)n.textContent=txt;if(cls)n.className=cls;return n};
export function forPair(games,v,a){
  return games?.length===2&&games.includes('vassalia')&&games.includes('agora')?concordScore(v,a):null;
}
export function scoreMini(s){
  if(!s)return '';
  if(s.final)return 'Score '+s.score;
  if(s.score!==null)return s.score+' provisional';
  if(s.bankedMax)return s.banked+' banked';
  return 'Score —';
}
export function scoreLabel(s){
  if(!s)return '';
  const points=s.score===null?'not yet available':s.score+' out of 1,000';
  if(s.score===null&&typeof s.land.won==='boolean'&&typeof s.court.won==='boolean')return 'Historical result lacks complete score records; native result unchanged.';
  return s.label+': '+points+(s.final?', '+s.tier+'.':'. Tier is assigned only after both scores settle.')+(s.bankedMax?' '+s.banked+' of '+s.bankedMax+' banked.':'');
}
export function scorePanel(s,{tiers=true}={}){
  if(!s)return null;
  const root=node('section',null,'concordScoreSheet');
  const top=node('header',null,'scoreHeading'),heading=node('h3',s.label),number=node('strong',s.score===null?'— / 1,000':s.score+' / 1,000');
  top.append(heading,number);root.append(top);
  if(s.final)root.append(node('p','Tier: '+s.tier,'scoreTier'));
  else if(s.score===null&&typeof s.land.won==='boolean'&&typeof s.court.won==='boolean')root.append(node('p','Historical result lacks complete score records. Native outcome unchanged; no tier can be calculated.','scorePending'));
  else {const p=node('p',s.bankedMax?s.banked+' / '+s.bankedMax+' banked; remaining score not settled.':'No final score banked yet. Tier assigned after both games settle.','scorePending');root.append(p)}
  const grid=node('div',null,'scoreHalves');
  const half=(name,x,lines)=>{
    const card=node('section');card.append(node('h4',name+' · '+(x.score===null?'—':x.score)+'/500'),node('small',x.status));
    const list=node('dl');for(const [k,v] of lines){list.append(node('dt',k),node('dd',v))}card.append(list);return card;
  };
  const val=(x,max)=>x===null||x===undefined?'—':x+'/'+max;
  const rank=x=>x.rank===null||x.rank===undefined?'':(' ('+x.rank+(x.n?' of '+x.n:'')+')');
  grid.append(half('Vassalia',s.land,[['Placement'+rank(s.land),val(s.land.placement,400)],['Base score achievement'+(s.land.basePoints!==null&&s.land.basePoints!==undefined?' ('+s.land.basePoints+' / '+s.land.par+' par)':''),val(s.land.achievement,100)]]),
    half('Agora',s.court,[['Placement'+rank(s.court),val(s.court.placement,400)],['Rival fights'+(s.court.fought!==null&&s.court.fought!==undefined?' ('+s.court.wins+'/'+s.court.fought+' won)':''),val(s.court.victory,50)],['Remaining health',val(s.court.health,50)]]));
  root.append(grid,node('p','Separate from the native victory/defeat. Known bridge rewards already count in placement; they are not added again.','scoreNote'));
  if(tiers){const details=node('details',null,'scoreTiers'),summary=node('summary','15 score tiers'),list=node('ol');for(const [n,label] of [...TIERS].reverse()){
      const item=node('li');item.append(node('span',label),node('b',String(n)));if(s.final&&label===s.tier)item.dataset.current='true';list.append(item);
    } details.append(summary,list);root.append(details)}
  return root;
}
