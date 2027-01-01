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
  let primary=null,rows=[];
  const archive=document.createElement('details');archive.className='saved-campaigns';archive.id='savedCampaigns';
  const summary=document.createElement('summary');summary.textContent='Saved campaigns';
  const tools=document.createElement('div');tools.className='saved-campaign-tools';
  const select=document.createElement('select');select.setAttribute('aria-label','Choose a saved campaign');select.id='savedCampaignSelect';
  const go=document.createElement('button');go.type='button';go.className='quiet';go.id='savedCampaignResume';go.textContent='Resume';go.disabled=true;
  archive.append(summary,tools);tools.append(select,go);back.closest('.go').after(archive);
  const css=document.createElement('style');css.textContent=`
    .saved-campaigns{max-width:100%;width:100%;margin-top:9px;color:#dfd2b8;font:400 16px/1.4 var(--show,serif)}
    .saved-campaigns summary{cursor:pointer;min-height:44px;display:list-item;padding:10px 0;text-shadow:0 1px 2px #000}
    .saved-campaigns summary:focus-visible{outline:2px solid #d5b986}
    .saved-campaign-tools{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
    .saved-campaign-tools select{min-width:0;max-width:100%;flex:1 1 14em;min-height:44px;background:#151719;color:#eee0bf;border:1px solid #b5a482;padding:8px}
    .saved-campaign-tools button{min-height:44px;white-space:nowrap}
  `;document.head.append(css);
  back.onclick=()=>{if(primary)resume(primary.id)};
  select.onchange=()=>{const row=rows.find(r=>r.id===select.value);go.disabled=!row;go.textContent=row?.done?'View campaign':'Resume'};
  go.onclick=()=>{const row=rows.find(r=>r.id===select.value);if(row)resume(row.id)};
  return {draw(n){
    let last=null;try {last=JSON.parse(storage().getItem('concord.last'));rows=listCampaigns(storage(),places);}catch{rows=[];}
    primary=rows.find(r=>r.n===n&&!r.done)||rows.find(r=>r.id===last&&!r.done)||rows.find(r=>!r.done)||null;
    back.hidden=!primary;if(primary)back.textContent='Go back to '+places[primary.n-1].place;
    archive.hidden=rows.length===0 || rows.length===1&&!!primary;
    summary.textContent='Saved campaigns ('+rows.length+')';
    const before=select.value;select.replaceChildren();
    const blank=document.createElement('option');blank.value='';blank.textContent='Choose a campaign';select.append(blank);
    const fmt=new Intl.DateTimeFormat(undefined,{dateStyle:'short',timeStyle:'short'});
    for(const row of rows){
      const opt=document.createElement('option');opt.value=row.id;
      const seats=row.games.map(g=>({vassalia:'Vassalia',agora:'Agora',yew:'Yew'}[g]||g)).join(' + ');
      let date='';try{date=fmt.format(new Date(row.made));}catch{}
      opt.textContent=places[row.n-1].place+' · '+(row.done?'Finished':'In progress')+(date?' · '+date:'')+' · '+seats;select.append(opt);
    }
    select.value=rows.some(r=>r.id===before)?before:'';select.onchange();
  }};
}
