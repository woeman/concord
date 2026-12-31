import {balanceState} from './balance-model.js';
const row=document.createElement('section');row.id='concordBalance';row.hidden=true;
row.setAttribute('aria-label','Land and court standing');
const svg=p=>'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+p+'"/></svg>';
row.innerHTML='<button type="button" data-side="land" aria-expanded="false">'+svg('M3 19h18M5 17V7l7-4 7 4v10M9 8h6v9H9z')+'<span>Land</span><strong></strong><i aria-hidden="true"></i></button><button type="button" data-side="seal" aria-expanded="false">'+svg('M12 2l9 5v10l-9 5-9-5V7zM8 12h8')+'<strong>Pending</strong></button><button type="button" data-side="court" aria-expanded="false">'+svg('M2 19h20M5 15h14M7 15V8h10v7M12 3l7 4H5z')+'<span>Court</span><strong></strong><small class="courtThreat"></small><i aria-hidden="true"></i></button><p class="balanceDetail" role="status" hidden></p>';
document.getElementById('frames').before(row);
let session=null,active=null,cache='',visible=true;
const sub=k=>row.querySelector('[data-side="'+k+'"]');
const render=()=>{
  const C=window.CONCORD;if(C?.game==='table'&&!session)session=C.session_?.();
  if(document.getElementById('table').hidden||C?.game!=='table'||!session){row.hidden=true;return}
  const s=balanceState(C.standing?.('vassalia'),C.standing?.('agora'),session.games);
  const was=row.hidden;row.hidden=!visible||!s;if(was!==row.hidden)queueMicrotask(()=>dispatchEvent(new Event('resize')));if(row.hidden)return;
  const next=JSON.stringify([s,active]);if(next===cache)return;cache=next;
  for(const side of ['land','court']){const b=sub(side),v=s[side];b.dataset.tone=v.tone;b.querySelector('strong').textContent=v.main;b.querySelector('i').textContent=v.tone==='ahead'?'▲':v.tone==='behind'?'▼':'◆';b.setAttribute('aria-label',side+': '+v.detail);b.setAttribute('aria-expanded',String(active===side))}
  sub('court').querySelector('.courtThreat').textContent=s.court.rivals===null?'—':s.court.rivals+' rival'+(s.court.rivals===1?'':'s');
  const seal=sub('seal');seal.dataset.tone=s.known?(s.verdict==='Victory'?'ahead':s.verdict==='Defeat'?'behind':'level'):'pending';seal.querySelector('strong').textContent=s.verdict;seal.setAttribute('aria-label',s.known?'Concord result: '+s.verdict:'Combined result pending until both games end');seal.setAttribute('aria-expanded',String(active==='seal'));
  const detail=row.querySelector('.balanceDetail');detail.hidden=!active;
  detail.textContent=active==='seal'?(s.known?'Both games have ended: '+s.verdict+'.':'The combined result stays pending until both games finish.'):(s[active]?.detail||'');
};
row.onclick=e=>{const b=e.target.closest('[data-side]');if(!b)return;active=active===b.dataset.side?null:b.dataset.side;cache='';render();dispatchEvent(new Event('resize'))};
addEventListener('concord-sit',e=>{session=e.detail;active=null;cache='';setTimeout(render,0)});
addEventListener('concord-balance-toggle',()=>{visible=!visible;cache='';render();dispatchEvent(new Event('resize'))});
document.getElementById('home').addEventListener('click',()=>{row.hidden=true;session=null;active=null;cache=''});
setInterval(render,650);
