import {handoffState} from './handoff-model.js';
import {forPair,scorePanel} from './score-view.mjs';
const node=(tag,text,cls)=>{const e=document.createElement(tag);if(text)e.textContent=text;if(cls)e.className=cls;return e};
export function makeHandoff({frames,source,focus,resize}){
  const row=node('section');row.id='concordHandoff';row.hidden=true;row.setAttribute('aria-label','Continue the linked campaign');
  const copy=node('div',null,'handoffCopy'),title=node('strong'),summary=node('small'),signal=node('small',null,'handoffSignal'),go=node('button'),more=node('button','Effects','handoffMore');
  copy.setAttribute('role','status');copy.setAttribute('aria-live','polite');copy.append(title,summary,signal);
  go.type=more.type='button';go.className='handoffGo';more.setAttribute('aria-expanded','false');more.setAttribute('aria-controls','handoffDetails');
  const ledger=node('section',null,'handoffDetails');ledger.id='handoffDetails';ledger.hidden=true;ledger.setAttribute('aria-label','Result and linked effects');
  row.append(copy,go,more,ledger);frames.before(row);
  const style=node('link');style.rel='stylesheet';style.href=new URL('./handoff.css',import.meta.url);style.onload=()=>{if(!row.hidden)resize()};document.head.append(style);
  let model=null,tally=null,cache='',opened=false;
  function hide(){
    if(!row.hidden){row.hidden=true;resize()}
    model=null;cache='';opened=false;ledger.hidden=true;more.setAttribute('aria-expanded','false');
  }
  function detail(){
    ledger.replaceChildren();
    ledger.append(node('strong',model.title));
    if(model.possible)ledger.append(node('p','Concord: '+model.joint+'. Possible final result: '+model.possible+'.'));
    if(model.kind==='sealed')ledger.append(node('p','Vassalia has played its turns but the native count remains open for Agora. No land victory or defeat is counted yet.'));
    const e=model.effects;
    if(e){
      if(e.finish)ledger.append(node('p',e.finish,'handoffFinish'));
      ledger.append(node('h3','Last saved effects · '+e.from+' → '+e.to));
      if(!e.received.known)ledger.append(node('p','Waiting for the receiving game’s saved record.'));
      else if(!e.received.entries.length)ledger.append(node('p','No applied effect in the latest saved record.'));
      for(const x of e.received.entries){const p=node('p',null,'handoffReceipt');p.append(node('span',x.say),node('b',x.gain));ledger.append(p)}
      if(e.received.more)ledger.append(node('p',e.received.more+' more effects in that record.'));
      if(e.received.unread>0)ledger.append(node('p',e.received.unread+' unread letter'+(e.received.unread===1?'':'s')+'; effects not yet known.','handoffUnread'));
    }else if(model.kind==='finished')ledger.append(node('p','No verified individual transfer ledger for this pair. The combined result is still based on the games’ actual finishes.'));
    const score=scorePanel(tally,{tiers:false});if(score)ledger.append(score);
    ledger.append(node('p','Use the game tabs to review a finished result at any time.','handoffHint'));
  }
  function setOpen(v){opened=v;ledger.hidden=!v;more.setAttribute('aria-expanded',String(v));if(v&&model)detail()}
  more.onclick=()=>setOpen(!opened);
  go.onclick=()=>{if(!model)return;const target=model.target;setOpen(false);focus(target);update()};
  row.addEventListener('keydown',e=>{if(e.key==='Escape'&&opened){setOpen(false);more.focus()}});
  addEventListener('pointerdown',e=>{if(opened&&!row.contains(e.target))setOpen(false)},true);
  function update(){
    const state=source();
    const blocked=document.querySelector('#goals:not(.out),#cover:not(.out),#firstSteps[data-active=true],#ending:not([hidden])');
    if(!state||blocked)return hide();
    const next=handoffState(state);
    if(!next)return hide();
    tally=forPair(state.games,state.standings.vassalia,state.standings.agora);const key=JSON.stringify([next,tally]);
    if(model?.source!==next.source||model?.kind!==next.kind)setOpen(false);
    model=next;
    if(row.hidden){row.hidden=false;resize()}
    if(cache===key)return;cache=key;
    title.textContent=next.title;
    // The final placement/standing is immediately visible; the detail
    // ledger retains the full exact applied effects and conditional verdict.
    summary.textContent=next.summary;signal.hidden=!next.signal;signal.textContent=next.signal||'';
    go.textContent=next.action;go.dataset.game=next.target;
    more.hidden=next.kind==='tide';row.dataset.kind=next.kind;
    if(opened)detail();
  }
  return {update,hide};
}
