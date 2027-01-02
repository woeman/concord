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

  /* Compact Concord-only map HUD. Resource counts are read, not pressed;
     leave all menu/standing/effect targets at least 44 CSS px on touch. */
  @media(max-width:860px){
    html[data-campaign][data-look]{--top:88px}
    html[data-campaign][data-look] .topbar{
      padding:0 6px;align-content:center;gap:0 6px;
      height:var(--top);min-height:var(--top)
    }
    html[data-campaign][data-look] .topbar::before{
      inset:0 0 -10px;background-size:160px 14px,100% calc(100% - 10px),300px
    }
    html[data-campaign][data-look] .topbar #menuBtn{min-width:44px;min-height:44px}
    html[data-campaign][data-look] .topbar .brand{gap:4px}
    html[data-campaign][data-look] .topbar #crestSlot :is(svg,img){width:32px;height:35px}
    html[data-campaign][data-look] .topbar .status{gap:4px;margin-left:0}
    html[data-campaign][data-look] .topbar #turn{padding:2px 5px;gap:4px;font-size:13px}
    html[data-campaign][data-look] .topbar #round{font-size:14px}
    html[data-campaign][data-look] .topbar #hud{min-width:0;gap:2px;align-items:center}
    html[data-campaign][data-look] #hud .res{padding:1px 5px 1px 4px;column-gap:4px}
    html[data-campaign][data-look] #hud .res .ic{width:18px;height:18px}
    html[data-campaign][data-look] #hud .res b{font-size:17px}
    html[data-campaign][data-look] #hud .sep{margin:0 1px;height:18px}
    html[data-campaign][data-look] #concordLandHud{gap:2px}
    html[data-campaign][data-look] #concordLandHud button{padding:0 3px;min-height:44px;height:44px;min-width:44px}
    html[data-campaign][data-look] #concordLandHud .land-ranks :is(svg,img){width:23px;height:26px}
    html[data-campaign][data-look] #concordLandHud .land-ranks b{font-size:11px}
    html[data-campaign][data-look] #concordLandHud .land-ranks small{font-size:9px}
    html[data-campaign][data-look] .turnctl{top:calc(var(--top) + 12px);padding-block:1px;gap:5px}
    html[data-campaign][data-look] .turnctl .hintbtn{min-height:44px}
    html[data-campaign][data-look] :is(.endturn,.endturn:disabled){height:54px;min-height:54px;width:clamp(124px,28vw,205px);min-width:0;padding:1px 20px;font-size:15px;letter-spacing:.04em;border-width:5px}
    html[data-campaign][data-look] .turnctl .die{width:30px;height:30px}
    html[data-campaign][data-look] .turnctl #diceTotal{font-size:23px}
    html[data-campaign][data-look] .scenery .ledge{height:66px;background-size:540px 66px}
    /* The sheet is a compact header plus a two-column facts/action body.
       Keep native buttons and disabled/cost reasons; only exceptional
       longer factual or attack/march lists scroll, independently. */
    html[data-campaign] #card[data-concord-compact]:not([hidden]){
      display:flex;flex-flow:column nowrap;overflow:hidden;
      border-width:8px;padding:7px;max-height:min(56vh,calc(100dvh - var(--top) - 146px));
      gap:6px;bottom:62px
    }
    html[data-campaign] #card[data-concord-compact] .ch{
      flex:none;min-height:56px;margin:-7px -7px 0;padding:5px 9px 7px;
      gap:9px;align-items:center
    }
    html[data-campaign] #card[data-concord-compact] .ch::after{height:4px;background-size:auto 4px}
    html[data-campaign] #card[data-concord-compact] .ch .plate{min-width:38px;height:38px;font-size:16px}
    html[data-campaign] #card[data-concord-compact] .ch h2{font-size:22px;line-height:1.08}
    html[data-campaign] #card[data-concord-compact] .ch .mut{font-size:12px;line-height:1.25}
    html[data-campaign] #card[data-concord-compact] .ch .x{min-width:44px;min-height:44px}
    html[data-campaign] #card[data-concord-compact] .chpaint img{object-position:center 47%}
    #card[data-concord-compact] .concordCardBody{
      display:grid;grid-template-columns:minmax(0,47fr) minmax(0,53fr);
      gap:8px;min-height:0;overflow:hidden;align-items:start
    }
    #card[data-concord-compact] .concordCardFacts{
      min-width:0;min-height:0;max-height:100%;overflow:auto;scrollbar-width:thin
    }
    #card[data-concord-compact] .facts{margin:1px 0 4px;gap:3px 9px;align-items:center}
    #card[data-concord-compact] .facts dt{font-size:11px;line-height:1.2;padding:0}
    #card[data-concord-compact] .facts dd{font-size:14px;line-height:1.25;min-width:0}
    #card[data-concord-compact] .facts .tok{min-width:24px;height:24px}
    #card[data-concord-compact] .tags{margin:4px 0;gap:3px}
    #card[data-concord-compact] .tags span{font-size:12px;padding:3px 6px}
    #card[data-concord-compact] .concordCardFacts .warn{margin:4px 0}
    #card[data-concord-compact] .concordCardFacts .concord-tide-fact{margin:2px 0 4px}
    #card[data-concord-compact] .acts{
      display:flex;flex-direction:column;gap:4px;margin:0;min-height:0;max-height:100%;overflow:hidden
    }
    #card[data-concord-compact] .concordPrimary{
      display:grid;gap:4px;flex:none;min-width:0;align-content:start
    }
    #card[data-concord-compact] .concordPrimary:empty,
    #card[data-concord-compact] .concordSecondary:empty{display:none}
    #card[data-concord-compact] .concordPrimary .btns{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(136px,100%),1fr));gap:4px}
    #card[data-concord-compact] .concordPrimary button{
      min-height:44px;min-width:0;font-size:14px;padding:3px 7px;line-height:1.15;
      white-space:normal;flex-wrap:wrap;justify-content:center;gap:3px
    }
    #card[data-concord-compact] .concordPrimary p{margin:0;font-size:12px;line-height:1.3}
    #card[data-concord-compact] .concordSecondary{min-height:0;overflow:auto;scrollbar-width:thin}
    #card[data-concord-compact] .concordSecondary h3{font-size:14px;margin:4px 0}
    #card[data-concord-compact] .concordSecondary .row{padding:3px 0;font-size:13px}
    #card[data-concord-compact] .concordSecondary .row button{min-height:44px}
    #card[data-concord-compact] .concordSecondary .row .btns{display:flex;flex-wrap:wrap;gap:3px}
    #card[data-concord-compact] .concordSecondary .row .btns > button{flex:0 0 auto;min-width:44px}
  }
  @media(min-width:620px) and (max-width:860px){
    html[data-campaign][data-look]{--top:44px}
    html[data-campaign][data-look] .topbar{flex-wrap:nowrap;gap:0 6px}
    html[data-campaign][data-look] .topbar .status{order:3}
    html[data-campaign][data-look] .topbar #hud{order:4;flex:1 1 0;justify-content:flex-start}
  }
  @media(max-width:519px){
    html[data-campaign][data-look] .topbar .status{margin-left:auto}
    html[data-campaign][data-look] #hud .res{padding-inline:3px}
    html[data-campaign][data-look] :is(.endturn,.endturn:disabled){width:clamp(124px,39vw,184px);font-size:13px;padding-inline:9px}
    #card[data-concord-compact] .concordCardBody{
      display:flex;flex-direction:column;align-items:stretch;gap:5px;overflow:auto;scrollbar-width:thin
    }
    #card[data-concord-compact] .acts{display:contents}
    #card[data-concord-compact] .concordPrimary{order:-2;position:sticky;top:0;z-index:1;background:var(--c0,#171513);padding-bottom:3px}
    #card[data-concord-compact] .concordCardFacts{order:-1;overflow:visible;max-height:none}
    #card[data-concord-compact] .concordSecondary{overflow:visible;max-height:none}
  }
  /* Real crest and points, not a label squeezed into the carved frame. */
  html[data-look][data-campaign] #concordLandHud button{
    border:1px solid #a38659!important;border-image:none!important;border-radius:3px!important;
    background:linear-gradient(180deg,#3b3428e8,#181916ef)!important;box-shadow:inset 0 0 0 1px #10100d,0 1px 2px #0008!important;
    color:#f2ddba!important;text-shadow:0 1px 1px #000!important;
  }
  html[data-look][data-campaign] #concordLandHud button[aria-current="true"]{border-color:#d2ae72!important;background:linear-gradient(180deg,#46402c,#26241e)!important}
  html[data-look][data-campaign] #concordLandHud button:focus-visible{outline:2px solid #f5cc88;outline-offset:2px}

  #concordLandHud .land-ranks button,#concordLandHud .land-effects button{height:44px;min-height:44px;flex:none;padding:1px 4px;box-sizing:border-box;white-space:nowrap;overflow:visible}
  #concordLandHud .land-ranks button{min-width:54px;display:grid;grid-template-columns:32px auto;gap:1px;align-items:center;justify-content:center}
  #concordLandHud .land-ranks :is(svg,img){display:block;width:32px;height:35px;object-fit:contain;justify-self:center;filter:none!important}
  html[data-look][data-campaign] #concordLandHud .land-emblem{
    width:32px!important;height:35px!important;min-width:0!important;min-height:0!important;display:grid!important;place-items:center;
    margin:0!important;padding:0!important;overflow:visible!important
  }
  html[data-look][data-campaign] #concordLandHud .land-emblem > *{
    display:grid!important;place-items:center;width:32px!important;height:35px!important;min-width:0!important;min-height:0!important;margin:0!important;padding:0!important
  }
  html[data-look][data-campaign] #concordLandHud .land-emblem :is(img,svg){width:32px!important;height:35px!important;max-width:32px!important;max-height:35px!important;object-fit:contain!important;filter:none!important;margin:0!important;padding:0!important}
  #concordLandHud .land-ranks .land-score{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;line-height:1}
  #concordLandHud .land-ranks .land-score br{display:none}
  #concordLandHud .land-ranks small{position:static;display:block!important;font:600 10px/1 var(--body);color:#e2c697;white-space:nowrap;padding:0}
  #concordLandHud .land-ranks b{font:700 13px/1 var(--title);color:#f7e6bf;padding:0}
  #concordLandHud .land-effects button{min-width:52px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;line-height:1}
  #concordLandHud .land-effects button span{font:500 11px/1.1 var(--body);white-space:nowrap;text-overflow:clip;overflow:visible}
  #concordLandHud .land-effects svg{width:19px;height:19px;flex:none}
  #concordLandHud[data-compact="1"] .land-effects button:not(.land-all){display:none}
  #concordLandHud[data-compact="1"] .land-ranks button:not([aria-current=true]){display:none}
  #concordLandHud:not([data-compact="1"]) .land-effects .land-all{display:none}
  @media(max-width:519px){
    #concordLandHud .land-ranks button{min-width:52px;grid-template-columns:30px auto;padding:1px 3px}
    #concordLandHud .land-ranks :is(svg,img){width:30px;height:34px}
    #concordLandHud .land-effects button{min-width:44px}
  }
  @media(min-width:620px) and (max-width:1100px) and (pointer:coarse){
    html[data-campaign][data-look][data-concord-hud-wrap]{--top:88px}
    html[data-campaign][data-look][data-concord-hud-wrap] .topbar{flex-wrap:wrap;align-content:center;gap:0 6px;height:var(--top);min-height:var(--top)}
    html[data-campaign][data-look][data-concord-hud-wrap] .topbar .status{order:3;margin-left:auto}
    html[data-campaign][data-look][data-concord-hud-wrap] .topbar #musicBtn{order:4}
    html[data-campaign][data-look][data-concord-hud-wrap] .topbar #setBtn{order:5}
    html[data-campaign][data-look][data-concord-hud-wrap] .topbar #hud{order:6;flex:1 1 100%;justify-content:flex-start;overflow:hidden;min-width:0}
  }
  @media(max-width:860px), (max-width:1100px) and (pointer:coarse){
    html[data-campaign] body.inspecting #card[data-concord-compact]:not([hidden]){
      position:fixed;top:auto;bottom:62px;left:8px;right:8px;width:auto;height:auto;min-height:0;
      max-height:min(50vh,calc(100dvh - 200px));display:flex;flex-flow:column;overflow:auto;gap:4px;border-width:7px;padding:5px
    }
    html[data-campaign] #card[data-concord-compact] .ch{
      min-height:44px;margin:-5px -5px 0;padding:2px 7px;align-items:center;gap:6px
    }
    html[data-campaign] #card[data-concord-compact] .ch h2{font-size:20px;line-height:1.05}
    html[data-campaign] #card[data-concord-compact] .ch .x{min-height:44px;min-width:44px}
    #card[data-concord-compact] .concordCardBody{display:flex;flex-direction:column;overflow:visible;gap:4px;min-height:auto}
    #card[data-concord-compact] .concordCardFacts{overflow:visible;max-height:none;width:100%}
    #card[data-concord-compact] .facts{display:grid;grid-template-columns:repeat(2,minmax(0,max-content) minmax(0,1fr));gap:1px 5px;margin:0;align-items:center}
    #card[data-concord-compact] .facts dt{font-size:10px;line-height:1.1;padding:0}
    #card[data-concord-compact] .facts dd{font-size:13px;line-height:1.2;min-width:0}
    #card[data-concord-compact] .facts dd .mut{font-size:11px}
    #card[data-concord-compact] .facts .tok{min-width:22px;height:22px}
    #card[data-concord-compact] .tags{margin:2px 0;gap:2px}
    #card[data-concord-compact] .tags span{font-size:11px;padding:2px 4px}
    #card[data-concord-compact] .acts{display:flex;flex-direction:column;width:100%;gap:3px;overflow:visible;max-height:none}
    #card[data-concord-compact] .concordPrimary{display:grid;position:static;gap:3px;background:none;padding:0;order:0}
    #card[data-concord-compact] .concordPrimary .btns{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(128px,100%),1fr));gap:4px}
    #card[data-concord-compact] .concordPrimary button,#card[data-concord-compact] .concordSecondary button{min-height:44px;min-width:44px;padding:3px 5px;font-size:13px}
    #card[data-concord-compact] .concordSecondary{overflow:visible;max-height:none}
    #card[data-concord-compact] .concordExtraActions summary{display:flex;align-items:center;min-height:44px;cursor:pointer;font-size:13px;color:var(--gold,#d9b67a);text-decoration:underline}
  }
  @media(min-width:620px) and (max-width:1100px) and (pointer:coarse){
    #card[data-concord-compact] .facts{grid-template-columns:repeat(4,minmax(0,max-content) minmax(0,1fr))}
  }
  @media(min-width:861px) and (max-width:1100px) and (pointer:coarse){
    html[data-look][data-campaign] body.inspecting #card[data-concord-compact]:not([hidden]){
      top:auto!important;bottom:104px!important;left:68px!important;right:8px!important;
      height:fit-content!important;min-height:0!important;max-height:48vh!important
    }
  }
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
    const markup='<div class="land-ranks">'+rk.map((x,i)=>'<button type="button" aria-current="'+(x.i===S.hi)+'" data-detail="'+esc(allRanks)+'" aria-label="'+esc(S.f[x.i].name+', rank '+(i+1)+', '+x.s.total+' points')+'"><span class="land-emblem">'+crest(S.f[x.i],36,S.map)+'</span><span class="land-score"><small>#'+(i+1)+'</small><br><b>'+x.s.total+'</b></span></button>').join('')+'</div><div class="land-effects">'+items.map(x=>'<button type="button" data-receipt-target="'+x.id+'" data-detail="'+esc(x.desc)+'" aria-label="'+esc(x.desc)+'">'+svg(x.art)+'<span>'+esc(x.label)+'</span></button>').join('')+'<button class="land-all" type="button" data-receipt-target="all" data-detail="'+esc(allEffects)+'" aria-label="Agora effects">'+svg('seal')+'<span>Aid</span></button></div>';
    if(sig!==markup){hud.innerHTML=markup;sig=markup}
    // The resource bar is the actual header's free horizontal rail. Never cover native controls;
    // reserve the space used by existing resource and score blocks; collapse before scrolling.
    hud.dataset.compact='0';
    const root=document.documentElement;delete root.dataset.concordHudWrap;
    if(h.scrollWidth>h.clientWidth+1&&matchMedia('(min-width:620px) and (max-width:1100px) and (pointer:coarse)').matches){
      root.dataset.concordHudWrap='true';
    }
    if(h.scrollWidth>h.clientWidth+1)hud.dataset.compact='1';
  }
  const native=renderHud;renderHud=function(...a){const r=native.apply(this,a);update();return r};
  addEventListener('resize',update);addEventListener('concord-receipt-recorded',update);
  setTimeout(update,0);
  // Compact only the actual native card DOM; do not clone controls or
  // recompute any eligibility, costs or action handlers. Tide annotations
  // still find the same .facts element and counsel still sees the same buttons.
  const narrow=matchMedia('(max-width:860px), (max-width:1100px) and (pointer:coarse)');
  function compactCard(){
    const card=document.getElementById('card');if(!card)return;
    const body=card.querySelector(':scope > .concordCardBody');
    if(!narrow.matches||card.hidden){
      if(body){
        const facts=body.querySelector('.concordCardFacts'),acts=body.querySelector('.acts');
        for(const ex of acts?.querySelectorAll(':scope > .concordExtraActions')||[]) ex.replaceWith(...ex.querySelector('.concordSecondary').childNodes);
        for(const group of acts?.querySelectorAll(':scope > :is(.concordPrimary,.concordSecondary)')||[])
          group.replaceWith(...group.childNodes);
        body.replaceWith(...(facts?.childNodes||[]),...(acts?[acts]:[]));
      }
      delete card.dataset.concordCompact;return;
    }
    if(body)return;
    const header=card.querySelector(':scope > .ch'),acts=card.querySelector(':scope > .acts');
    if(!header||!acts)return;
    const frame=document.createElement('div'),facts=document.createElement('div');
    frame.className='concordCardBody';facts.className='concordCardFacts';
    for(const node of [...card.childNodes])if(node!==header&&node!==acts)facts.append(node);
    const primary=document.createElement('div'),secondary=document.createElement('div');
    primary.className='concordPrimary';secondary.className='concordSecondary';
    let later=false;
    for(const node of [...acts.childNodes]){
      if(node.nodeType===1&&node.matches('h3'))later=true;
      (later?secondary:primary).append(node);
    }
    acts.append(primary);
    if(primary.querySelector('button')&&secondary.childNodes.length){
      const more=document.createElement('details'),summary=document.createElement('summary');more.className='concordExtraActions';summary.textContent='Attack / move armies';more.append(summary,secondary);acts.append(more);
    }else acts.append(secondary);
    frame.append(facts,acts);card.append(frame);
    card.dataset.concordCompact='true';
  }
  const nativeCard=renderCard;
  renderCard=function(...a){const r=nativeCard.apply(this,a);compactCard();return r};
  narrow.addEventListener('change',compactCard);
  setTimeout(compactCard,0);

})();
