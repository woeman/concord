import {balanceState,exchangeState,nextTide} from './balance-model.js';
import {forPair,scoreMini,scoreLabel,scorePanel} from './score-view.mjs';
const row=document.createElement('section');row.id='concordBalance';row.hidden=true;
row.setAttribute('aria-label','Land and court standing');
const svg=p=>'<svg viewBox="0 0 24 24" aria-hidden="true"><g stroke-linecap="round" stroke-linejoin="round">'+p+'</g></svg>';
// Engraved reliefs: river terraces/field furrows and a fluted royal court.
const LAND='<path d="M2.5 19 6.8 12.4l4.6 2.5L16.8 7l4.7 11.8z" fill="currentColor" fill-opacity=".10" stroke-width="1.1"/><path d="M3 20.5h18M6.5 16.2l4.5 2.2m1.3-3.4 3.7 1.9m1.2-4.9 2 3.2M5 9.4V5.2m0 1.1L3 4.8m2 2.9 2-2" stroke-width=".85" fill="none"/>';
const COURT='<path d="M2.5 7.2 12 2.5l9.5 4.7zM3.5 8.6h17M3 19.3h18M2 21h20" fill="currentColor" fill-opacity=".11" stroke-width="1.1"/><path d="M5.3 9.2v8.7m3.1-8.7v8.7m7.2-8.7v8.7m3.1-8.7v8.7M9.5 18v-5.6c0-2.6 5-2.6 5 0V18M5.2 10.8h3.3m7 0h3.2m-13.5 5.5h3.3m7 0h3.2" stroke-width=".85" fill="none"/>';
row.innerHTML='<button type="button" data-side="land" aria-expanded="false" aria-controls="balanceDetail">'+svg(LAND)+'<span>Land</span><strong></strong><small class="scoreSide" hidden></small><i aria-hidden="true"></i></button><button type="button" data-side="seal" aria-expanded="false" aria-controls="balanceDetail"><span class="jointSeals" aria-hidden="true"><i data-track="land">·</i><i data-track="court">·</i></span><strong>Pending</strong><small class="scoreMini" hidden></small></button><button type="button" data-side="court" aria-expanded="false" aria-controls="balanceDetail">'+svg(COURT)+'<span>Court</span><strong></strong><small class="courtThreat"></small><small class="scoreSide" hidden></small><i aria-hidden="true"></i></button><section class="balanceDetail" id="balanceDetail" aria-label="Concord standing and effects" hidden><header><b>Concord</b><button type="button" class="balanceClose" aria-label="Close standing details">×</button></header><div class="balanceBody"></div></section>';
document.getElementById('frames').before(row);
let session=null,active=null,cache='',visible=true;
const sub=k=>row.querySelector('[data-side="'+k+'"]'),panel=row.querySelector('.balanceDetail'),body=panel.querySelector('.balanceBody');
const make=(tag,cls,txt)=>{let e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e};
function exchange(title,x){
  const div=make('section','crossReceipt');div.append(make('h3','',title));
  if(!x.known){div.append(make('p','crossEmpty','Waiting for this game’s saved record.'));return div}
  if(!x.entries.length)div.append(make('p','crossEmpty','No applied effect recorded in this save.'));
  for(const e of x.entries){const p=make('p');p.append(make('span','crossCause',e.say),make('b','crossGain',e.gain));div.append(p)}
  if(x.more)div.append(make('small','crossEmpty',`${x.more} more effect${x.more===1?'':'s'} in the last record.`));
  if(x.unread>0)div.append(make('small','crossUnread',`${x.unread} unread letter${x.unread===1?'':'s'} · effect not yet known`));
  return div;
}
function details(s,v,a,C){
  panel.hidden=!active;if(!active)return;
  panel.querySelector('header > b').textContent=active==='seal'?'Concord':active==='land'?'Vassalia':'Agora';
  body.replaceChildren(make('p','balanceLine',active==='seal'?s.concord.detail:s[active].detail));
  if(active==='seal'){
    const tide=nextTide(v,a);if(tide){const line=make('p','nextTide',tide.line);if(tide.lead)line.append(make('b','',tide.lead));body.append(line)}
    const score=scorePanel(forPair(session.games,v,a));if(score)body.append(score);
    body.append(make('h2','recordTitle','Last applied effects'));
    const cols=make('div','crossReceipts');cols.append(exchange('Land → Court',exchangeState('vassalia','agora',a,C.letters?.('vassalia'),C.LINKS)),exchange('Court → Land',exchangeState('agora','vassalia',v,C.letters?.('agora'),C.LINKS)));body.append(cols);
  }
}
const blocked=()=>!!document.querySelector('#goals:not(.out),#cover:not(.out)');
const render=()=>{
  const C=window.CONCORD;if(C?.game==='table'&&!session)session=C.session_?.();
  if(document.getElementById('table').hidden||C?.game!=='table'||!session){row.hidden=true;panel.hidden=true;return}
  const v=C.standing?.('vassalia'),a=C.standing?.('agora'),s=balanceState(v,a,session.games);
  const tally=forPair(session.games,v,a);
  const cinematic=blocked();row.inert=cinematic;if(cinematic)active=null;
  const was=row.hidden;row.hidden=!visible||!s;if(was!==row.hidden)queueMicrotask(()=>dispatchEvent(new Event('resize')));if(row.hidden){panel.hidden=true;return}
  // Only compute the contents of the open ledger, not a history scan on every tick.
  const next=JSON.stringify([s,tally,active,active==='seal'?[v?.round,v?.of,v?.sealed,a?.stage,v?.bridge,a?.bridge,C.letters?.('vassalia')?.at(-1)?.n,C.letters?.('agora')?.at(-1)?.n]:null]);if(next===cache)return;cache=next;
  for(const side of ['land','court']){const b=sub(side),item=s[side];b.dataset.tone=item.tone;b.querySelector('strong').textContent=item.main;b.querySelector('i').textContent=item.tone==='ahead'?'▲':item.tone==='behind'?'▼':item.tone==='level'?'◆':'·';b.setAttribute('aria-label',side+': '+item.detail);b.setAttribute('aria-expanded',String(active===side))}
  for(const side of ['land','court']){
    const b=sub(side),marker=b.querySelector('.scoreSide'),half=tally?.[side];
    marker.hidden=!half;
    if(half){
      marker.textContent=(half.score===null?'—':half.score)+'/500';
      marker.dataset.status=half.status;
      marker.title='Concord score / 500: '+half.status;
      marker.setAttribute('aria-label','Concord score '+(half.score===null?'pending':half.score+' of 500')+', '+half.status);
      b.setAttribute('aria-label',b.getAttribute('aria-label')+' '+marker.getAttribute('aria-label'));
    }
  }
  sub('court').querySelector('.courtThreat').textContent=s.court.rivals===null?'—':s.court.rivals+' rival'+(s.court.rivals===1?'':'s');
  const seal=sub('seal'),joint=s.concord;seal.dataset.tone=joint.tone;seal.dataset.phase=joint.known?'final':'now';seal.querySelector('strong').textContent=joint.main;seal.setAttribute('aria-label',`Concord: ${joint.detail} Show the link between your games.`);seal.setAttribute('aria-expanded',String(active==='seal'));const mini=seal.querySelector('.scoreMini');mini.hidden=!tally;mini.textContent=scoreMini(tally);if(tally)seal.setAttribute('aria-label',seal.getAttribute('aria-label')+' '+scoreLabel(tally));
  const cells=seal.querySelectorAll('.jointSeals i');joint.cells.forEach((c,i)=>{cells[i].dataset.state=c.state;cells[i].textContent=c.mark});
  details(s,v,a,C);
};
function close(focus=false){if(!active)return;const b=sub(active);active=null;cache='';render();if(focus)b.focus()}
row.onclick=e=>{if(blocked())return;if(e.target.closest('.balanceClose'))return close(true);const b=e.target.closest('[data-side]');if(!b)return;active=active===b.dataset.side?null:b.dataset.side;cache='';render()};
addEventListener('pointerdown',e=>{if(active&&!row.contains(e.target))close()},true);
addEventListener('keydown',e=>{if(active&&e.key==='Escape'){e.preventDefault();close(true)}});
addEventListener('concord-sit',e=>{session=e.detail;active=null;cache='';setTimeout(render,0)});
addEventListener('concord-balance-toggle',()=>{visible=!visible;active=null;cache='';render();dispatchEvent(new Event('resize'))});
document.getElementById('home').addEventListener('click',()=>{row.hidden=true;panel.hidden=true;session=null;active=null;cache=''});
setInterval(render,650);
