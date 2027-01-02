// Campaigns are retained, never silently trimmed when a new map is sampled.
// Only Concord session-index entries are enumerated; no save/progress key is rewritten.
export function listCampaigns(storage, places) {
  try {
    const rows = [];
    for(let i=0;i<storage.length;i++) {
      const key=storage.key(i), id=/^concord\.([a-z0-9]{9,})$/.exec(key||'')?.[1]; if(!id) continue;
      let row;try {row=JSON.parse(storage.getItem(key));}catch{continue;}
      if(!row || row.id!==id || row.watch || !places[row.n-1] || !Array.isArray(row.games) || !row.made)continue;
      rows.push(row);
    }
    return rows.sort((a,b)=>b.made-a.made || b.id.localeCompare(a.id));
  }catch{return [];}
}
export function saveCampaign(resolveStorage, fields, now=Date.now, random=Math.random) {
  try {
    const storage=resolveStorage(), made=now();
    let id;
    for(let n=0;n<12;n++){
      id=made.toString(36)+random().toString(36).slice(2,7).padEnd(5,'0');
      if(storage.getItem('concord.'+id)===null)break;id=null;
    }
    if(!id)return null;
    const session={id,...fields,made};
    storage.setItem('concord.'+id,JSON.stringify(session));
    // A failed preference write does not invalidate or remove the campaign just created.
    try { storage.setItem('concord.last',JSON.stringify(id)); } catch {}
    return session;
  }catch{return null;}
}
export function campaignSaves({places,storage,back,resume}){
  let primary=null,rows=[],restoreFocus=true,lastRows='';
  const make=(tag,props={})=>Object.assign(document.createElement(tag),props);
  // This control may sit in the title's compact action bar. The list itself
  // lives in the native top layer, so neither title scrolling nor the fixed
  // map/menu row can cover a campaign or its action.
  const archive=make('button',{type:'button',className:'quiet saved-campaigns',id:'savedCampaigns',hidden:true,textContent:'Saved campaigns'});
  archive.setAttribute('aria-haspopup','dialog');archive.setAttribute('aria-controls','savedCampaignPanel');
  back.closest('.go').after(archive);
  const panel=make('dialog',{id:'savedCampaignPanel'});
  panel.setAttribute('aria-labelledby','savedCampaignTitle');
  const head=make('header',{className:'archive-head'});
  const title=make('h2',{id:'savedCampaignTitle',textContent:'Saved campaigns'});
  const close=make('button',{type:'button',className:'archive-close',textContent:'Close'});
  close.setAttribute('aria-label','Close saved campaigns');
  const note=make('p',{className:'archive-note',textContent:'Choose a campaign to resume or view its saved result.'});
  const list=make('ul',{id:'savedCampaignList'});
  list.setAttribute('aria-label','All saved campaigns');
  head.append(title,close);panel.append(head,note,list);document.body.append(panel);
  const css=make('style',{textContent:`
    #table[data-archive-only] > :not(#ending){visibility:hidden!important}
    #savedCampaigns{max-width:100%;width:100%;min-height:44px;margin-top:9px;color:#f2e5c9;font:500 17px/1.15 var(--text,sans-serif);padding:8px 12px;white-space:normal}
    #savedCampaignPanel{position:fixed;inset-block-start:max(12px,env(safe-area-inset-top,0px));inset-block-end:max(40px,env(safe-area-inset-bottom,0px));inset-inline:0;margin:auto;width:min(94vw,620px);max-width:calc(100vw - 24px);height:min(650px,calc(var(--archive-vh,100vh) - max(12px,env(safe-area-inset-top,0px)) - max(40px,env(safe-area-inset-bottom,0px))));max-height:none;padding:0;overflow:hidden;border:1px solid #bca578;border-radius:4px;background:linear-gradient(156deg,#252729,#15191c 35%,#101418);color:#f4e8d2;box-shadow:inset 0 0 0 3px #111519,inset 0 0 0 4px #98795075,0 16px 70px #000b;font:400 17px/1.3 var(--text,sans-serif)}
    @supports(height:100dvh){#savedCampaignPanel{height:min(650px,calc(var(--archive-vh,100dvh) - max(12px,env(safe-area-inset-top,0px)) - max(40px,env(safe-area-inset-bottom,0px))))}}
    #savedCampaignPanel[open]{display:flex;flex-direction:column}
    #savedCampaignPanel::backdrop{background:#080a0dcf}
    #savedCampaignPanel .archive-head{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:14px 15px 8px;flex:none}
    #savedCampaignPanel h2{font:500 clamp(21px,5.6vw,30px)/1.1 var(--show,Georgia,serif);margin:0;color:#f2dbb0;overflow-wrap:anywhere;letter-spacing:.015em}
    #savedCampaignPanel .archive-close,#savedCampaignPanel .archive-action{min-width:44px;min-height:44px;border:1px solid #9c825c;border-radius:3px;font:600 17px/1.1 var(--text,sans-serif);padding:7px 13px;background:linear-gradient(155deg,#393732,#202125);color:#ecdfc2;text-align:center}
    #savedCampaignPanel .archive-close{flex:none}
    #savedCampaignPanel .archive-note{margin:0;padding:0 15px 12px;color:#c9bdab;font-size:16px;flex:none}
    #savedCampaignList{list-style:none;padding:0 13px 15px;margin:0 4px 8px;overflow-y:auto;overflow-x:hidden;min-height:0;flex:1 1 auto;overscroll-behavior:contain;touch-action:pan-y;-webkit-overflow-scrolling:touch;scrollbar-width:auto;scrollbar-color:#a78e67 #181b1e}
    #savedCampaignList li{display:grid;grid-template-columns:minmax(0,1fr) minmax(88px,auto);gap:10px;align-items:center;padding:11px 1px;border-top:1px solid #b4a08838}
    #savedCampaignList li:last-child{border-bottom:1px solid #b4a08838}
    #savedCampaignList .archive-name{display:block;font:500 20px/1.15 var(--show,Georgia,serif);color:#f0d9ad;overflow-wrap:anywhere}
    #savedCampaignList .archive-meta{display:block;margin-top:4px;font:400 16px/1.2 var(--text,sans-serif);color:#c4b9a7;overflow-wrap:anywhere}
    #savedCampaignList .archive-status{color:#b5c8d8}
    #savedCampaignList .archive-status[data-done=true]{color:#d6bd8d}
    #savedCampaignPanel .archive-action{min-width:96px;background:linear-gradient(155deg,#c5ae81,#99825b);border-color:#d1b88d;color:#21170f;box-shadow:inset 0 0 0 2px #423727}
    #savedCampaignPanel .archive-action[data-done=true]{background:#25292c;color:#e3cea5;box-shadow:none}
    #savedCampaignPanel button:focus-visible{outline:2px solid #c8dff1;outline-offset:2px}
    @media(max-height:380px){#savedCampaignPanel .archive-head{padding:8px 12px 4px}#savedCampaignPanel .archive-note{padding:0 12px 8px}}
  `});
  document.head.append(css);
  const setHeight=()=>{const h=window.visualViewport?.height||window.innerHeight;if(Number.isFinite(h)&&h>0)panel.style.setProperty('--archive-vh',h+'px')};
  const fmt=new Intl.DateTimeFormat(undefined,{dateStyle:'short',timeStyle:'short'});
  const seats=row=>row.games.map(g=>({vassalia:'Vassalia',agora:'Agora',yew:'Yew'}[g]||g)).join(' + ');
  function render(){
    const key=JSON.stringify(rows.map(({id,n,done,made,games})=>[id,n,!!done,made,games]));
    if(lastRows===key)return;lastRows=key;
    const previous=list.scrollTop,focused=document.activeElement?.dataset?.campaign;
    list.replaceChildren();
    for(const row of rows){
      let date='';try{date=fmt.format(new Date(row.made))}catch{}
      const li=make('li'),copy=make('div'),name=make('strong',{className:'archive-name',textContent:places[row.n-1].place});
      const meta=make('span',{className:'archive-meta'});
      const status=make('span',{className:'archive-status',textContent:row.done?'Finished':'In progress'});status.dataset.done=String(!!row.done);
      meta.append(status,document.createTextNode((date?' · '+date:'')+' · '+seats(row)));
      copy.append(name,meta);
      const action=make('button',{className:'archive-action',type:'button',textContent:row.done?'View result':'Resume'});
      action.dataset.campaign=row.id;action.dataset.done=String(!!row.done);
      action.setAttribute('aria-label',action.textContent+' '+places[row.n-1].place+(date?' · '+date:''));
      li.append(copy,action);list.append(li);
      if(focused===row.id&&panel.open)action.focus({preventScroll:true});
    }
    if(!rows.length)list.append(make('li',{textContent:'No saved campaigns yet.'}));
    list.scrollTop=previous;
  }
  function open(){
    if(!rows.length||panel.open)return;restoreFocus=true;render();setHeight();
    panel.showModal();close.focus({preventScroll:true});
  }
  archive.onclick=open;close.onclick=()=>panel.close();
  panel.addEventListener('close',()=>{if(restoreFocus&&!archive.hidden)archive.focus({preventScroll:true})});
  panel.addEventListener('click',e=>{
    const b=e.target.closest('button[data-campaign]');if(!b)return;
    const row=rows.find(r=>r.id===b.dataset.campaign);if(!row)return;
    restoreFocus=false;panel.close();resume(row.id);
  });
  // The browser's dialog cancel path (Escape / Android Back) returns focus.
  // An orientation/viewport change updates only this panel's height.
  window.visualViewport?.addEventListener('resize',()=>{if(panel.open)setHeight()});
  window.addEventListener('resize',()=>{if(panel.open)setHeight()});
  back.onclick=()=>{if(primary)resume(primary.id)};
  return {draw(n){
    let last=null;try{last=JSON.parse(storage().getItem('concord.last'));rows=listCampaigns(storage(),places)}catch{rows=[]}
    primary=rows.find(r=>r.n===n&&!r.done)||rows.find(r=>r.id===last&&!r.done)||rows.find(r=>!r.done)||null;
    back.hidden=!primary;if(primary)back.textContent='Go back to '+places[primary.n-1].place;
    archive.hidden=!rows.length;archive.textContent='Saved campaigns ('+rows.length+')';
    if(panel.open){if(!rows.length)panel.close();else render()}
  }};
}
