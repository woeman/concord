// Compact local land standings and actual cross-game effects. Read only.
(() => {
  const C=window.CONCORD;if(!C?.session||typeof renderHud!=='function')return;
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const svg=art=>'<svg viewBox="0 0 24 24" aria-hidden="true">'+(C.ART[art]||C.ART.seal)+'</svg>';
  const style=document.createElement('style');style.textContent=`
  #concordLandHud{display:inline-flex;align-items:center;gap:4px;flex:none;margin-left:auto;color:#f6dfb5;font:500 11px/1.1 Georgia,serif;max-width:100%;z-index:2}
  #concordLandHud button{height:44px;min-width:44px;padding:2px 4px;border:1px solid #95724188;border-radius:3px;background:#221a14e8;color:inherit;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:3px;box-shadow:0 1px 2px #0008}
  #concordLandHud button[aria-current="true"]{border-color:#e9ba72;color:#fff2cb}
  #concordLandHud .land-ranks,#concordLandHud .land-effects{display:flex;gap:2px;align-items:center}
  #concordLandHud .land-ranks small{display:inline!important;padding:0;font-size:9px;top:0}#concordLandHud .land-ranks svg{width:25px;height:30px}#concordLandHud .land-ranks b{font-size:12px}
  #concordLandHud .land-effects button{min-width:44px;flex-direction:column;gap:0}
  #concordLandHud .land-effects svg{width:17px;height:17px;fill:none;stroke:#daba83;stroke-width:1.5;stroke-linecap:round}
  #concordLandHud .land-effects .land-all{display:none}
  #concordLandHud[data-compact="1"] .land-effects button:not(.land-all){display:none}
  #concordLandHud[data-compact="1"] .land-effects .land-all{display:flex}
  #concordLandHud[data-compact="1"] .land-ranks button:not([aria-current=true]){display:none}
  #concordLandDetail{position:fixed;z-index:31;right:8px;max-width:min(94vw,370px);color:#f5e3bd;background:#241c14;border:1px solid #ad8758;padding:7px 10px;font:500 13px/1.4 Georgia,serif;box-shadow:0 8px 16px #0008;border-radius:3px}
  #concordLandDetail[hidden]{display:none}
  @media(max-width:860px){#concordLandHud{margin-left:auto}#concordLandHud button{height:34px;min-width:42px}.hud{overflow-y:hidden}}
  @media(pointer:coarse){#concordLandHud button{min-width:44px;min-height:44px}}
  `;document.head.append(style);
  const hud=document.createElement('div');hud.id='concordLandHud';hud.setAttribute('aria-label','House standings and Agora effects');
  const detail=document.createElement('div');detail.id='concordLandDetail';detail.hidden=true;detail.setAttribute('role','status');
  let sig='',items=[],allRanks='',allEffects='';
  const show=(txt)=>{detail.textContent=txt;detail.hidden=false;detail.style.top=(document.querySelector('.topbar').getBoundingClientRect().bottom+3)+'px'};
  hud.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const txt=b.dataset.detail; if(!detail.hidden&&detail.textContent===txt){detail.hidden=true;return}show(txt)});
  document.addEventListener('pointerdown',e=>{if(!hud.contains(e.target)&&!detail.contains(e.target))detail.hidden=true});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')detail.hidden=true});
  function update(){
    const h=document.querySelector('#hud');if(!h||typeof S==='undefined'||!S||S.hi<0||!S.easy)return;
    if(hud.parentElement!==h)h.append(hud);
    if(!detail.isConnected)document.body.append(detail);
    const rk=ranking(),m=S.concord||{},receipt=m.aidReceipt,guest=C.GUESTS[m.guest],sight=m.sight??1;
    allRanks=rk.map((x,i)=>(i+1)+'. '+S.f[x.i].name+' '+x.s.total).join(' · ');
    items=[{id:'sight',art:'lamp',label:C.council?(['','Plain','Clear','Foresight'][sight]||'Plain'):(['Dim','Steady','Bright'][sight]||'Steady'),desc:'Council insight: '+(C.council?['','Plain','Clear','Far-sighted'][sight]||'Plain':['Low','Steady','Bright'][sight]||'Steady')}];
    if(guest)items.push({id:'guest',art:'chair',label:'Guest',desc:guest.name+' — '+guest.does});
    if(m.renown>0)items.push({id:'renown',art:'laurel',label:'+'+m.renown,desc:m.renown+' points at the end'});
    const chairs=(m.chairs||0)+(m.hold?.length||0);if(chairs)items.push({id:'chair',art:'chair',label:chairs+' hold',desc:chairs+' eligible rival attack'+(chairs===1?'':'s')+' held back'});
    if(m.wet)items.push({id:'flood',art:'wave',label:'Flood',desc:'Inundated land: this round'});
    if(receipt?.entries?.length)items.push({id:'received',art:receipt.entries.at(-1).art,label:'Received',desc:receipt.entries.map(r=>r.say+' — '+r.gain).join(' · ')+' (turn '+receipt.round+')'});
    allEffects=items.map(x=>x.desc).join(' · ');
    const markup='<div class="land-ranks">'+rk.map((x,i)=>'<button type="button" aria-current="'+(x.i===S.hi)+'" data-detail="'+esc(allRanks)+'" aria-label="'+esc(S.f[x.i].name+', rank '+(i+1)+', '+x.s.total+' points')+'">'+crest(S.f[x.i],28,S.map)+'<span><small>#'+(i+1)+'</small><br><b>'+x.s.total+'</b></span></button>').join('')+'</div><div class="land-effects">'+items.map(x=>'<button type="button" data-receipt-target="'+x.id+'" data-detail="'+esc(x.desc)+'" aria-label="'+esc(x.desc)+'">'+svg(x.art)+'<span>'+esc(x.label)+'</span></button>').join('')+'<button class="land-all" type="button" data-receipt-target="all" data-detail="'+esc(allEffects)+'" aria-label="Agora effects">'+svg('seal')+'<span>Aid</span></button></div>';
    if(sig!==markup){hud.innerHTML=markup;sig=markup}
    // The resource bar is the actual header's free horizontal rail. Never cover native controls;
    // reserve the space used by existing resource and score blocks; collapse before scrolling.
    hud.dataset.compact='0';
    if(h.scrollWidth>h.clientWidth+1)hud.dataset.compact='1';
  }
  const native=renderHud;renderHud=function(...a){const r=native.apply(this,a);update();return r};
  addEventListener('resize',update);addEventListener('concord-receipt-recorded',update);
  setTimeout(update,0);
})();
