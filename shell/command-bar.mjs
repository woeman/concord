// Presentation only. Keep each native control/listener and the two native standings.
import {nextTide} from './balance-model.js';
const $=id=>document.getElementById(id), table=$('table'),strip=$('strip'), menu=$('sharedControlBtn'), panel=$('concordControls'), actions=$('commandMenuActions'), centre=$('commandStatus');
let session=null, mounted=false;
const paired=s=>!!s&&s.games?.length===2&&s.games.includes('vassalia')&&s.games.includes('agora');
const shouldPair=()=>paired(session)&&!session.done&&!table.dataset.archiveOnly&&!$('views').querySelector('[data-v=apart][aria-pressed=true]');
function update(){
  const C=window.CONCORD;if(!session||!shouldPair()||table.hidden||C?.game!=='table')return;
  const v=C.standing?.('vassalia'),a=C.standing?.('agora'),balance=$('concordBalance'),seal=balance?.querySelector('[data-side=seal]');
  if(!balance||!seal)return;
  const nativeLand=balance.querySelector('[data-side=land]'), nativeCourt=balance.querySelector('[data-side=court]');
  const tide=nextTide(v,a); const line=tide?.line||'Tide pending';
  const match=/^Tide (\d+) of (\d+)/.exec(line);const short=match?`Tide ${match[1]}/${match[2]}`:line.includes('All three')?'Tides crossed':line.startsWith('The two games have finished')?'Both finished':line.includes('finished')||line.includes('sealed')?'Finish remaining':'Tide pending';
  const score=!balance.hidden?seal.querySelector('.scoreMini')?.textContent?.trim():'';const joint=!balance.hidden?seal.querySelector('strong')?.textContent||'Pending':'';
  centre.querySelector('strong').textContent=short+(tide?.lead?' · '+tide.lead:'');centre.querySelector('small').textContent=score||joint;centre.title=[line,tide?.lead,score,joint].filter(Boolean).join(' · ');
  const add=(b,txt)=>{if(!b)return;let x=b.querySelector('.commandNativeTotal');if(!x){x=document.createElement('small');x.className='commandNativeTotal';b.append(x)}if(x.textContent!==txt)x.textContent=txt;};
  // Native points & HP are different units; never add them together.
  add(nativeLand,v?.over&&!v.sealed?(v.over.won?'Won':'Lost'):Number.isFinite(v?.score)?`${v.score} pts`:'— pts');add(nativeCourt,Number.isFinite(a?.hp)?`${a.hp} HP`:'— HP');
}
function copyNews(){const n=$('news'),line=[n.querySelector(':scope>span')?.textContent,n.querySelector(':scope>b')?.textContent].filter(Boolean).join(' · '),notice=$('commandNotice');notice.hidden=!line;notice.textContent=line;}
new MutationObserver(copyNews).observe($('news'),{childList:true});
function place(){
 const nav=$('gameSwitch'),bal=$('concordBalance'),news=$('news');if(!nav||!bal)return;
 const yes=shouldPair();table.toggleAttribute('data-command-pair',yes);
 // Same elements, not replicas: all existing handlers/headless harness selectors remain valid.
 if(yes){if(nav.parentElement!==strip)strip.prepend(nav);if(bal.parentElement!==strip)strip.prepend(bal);centre.hidden=false;}
 else{if(nav.parentElement===strip)$('frames').before(nav);if(bal.parentElement===strip)$('frames').before(bal);centre.hidden=true;}
 const look=$('lookBtn');if(look&&look.parentElement!==actions)actions.insertBefore(look,$('home'));
 const ledger=$('commandLedger');ledger.hidden=!yes;mounted=yes;
 // A true embedded linked seat only. Never hide the standalone or separate-window native controls.
 embedLand();copyNews();update();dispatchEvent(new Event('resize'));
}
function embedLand(){
 if(!session||!Array.isArray(session.games)||session.games.length<2||!session.games.includes('vassalia'))return;
 const f=$('frames').querySelector('.seat[data-g=vassalia] iframe');if(!f)return;
 const apply=()=>{try{const w=f.contentWindow,d=f.contentDocument,c=w?.CONCORD;if(!d||!c||w.frameElement!==f||c.game!=='vassalia'||c.session!==session?.id||!d.getElementById('menuBtn'))return;
   if(d.getElementById('concordCommandEmbedded'))return;
   const s=d.createElement('style');s.id='concordCommandEmbedded';s.textContent='html #menuBtn,html #setBtn,html #title [data-act=newgame],html #title [data-act=easy],html #title [data-act=watch],html #title [data-act=resume]{display:none!important}';d.head.append(s);
 }catch{/* separate window / not ready */}};
 if(!f.dataset.commandObserved){f.dataset.commandObserved='1';f.addEventListener('load',apply)}apply();
}
$('commandLedger').onclick=()=>{menu.click();const seal=$('concordBalance')?.querySelector('[data-side=seal]');seal?.click();queueMicrotask(()=>{const close=$('concordBalance')?.querySelector('.balanceClose');if(close&&close.offsetWidth)close.focus()});};
// The concealed seal's existing close handler focuses the seal; redirect only that ledger back to the real menu.
const sealedOpen=()=>$('concordBalance')?.querySelector('[data-side=seal][aria-expanded=true]');
addEventListener('click',e=>{if(mounted&&sealedOpen()&&e.target.closest?.('.balanceClose'))queueMicrotask(()=>menu.focus())},true);
addEventListener('keydown',e=>{if(mounted&&sealedOpen()&&e.key==='Escape')queueMicrotask(()=>menu.focus())},true);
$('views').addEventListener('click',()=>queueMicrotask(place));
addEventListener('concord-sit',e=>{session=e.detail;queueMicrotask(place)});
$('home').addEventListener('click',()=>{session=null;mounted=false;table.removeAttribute('data-command-pair');centre.hidden=true;});
// Existing native redraws may replace the iframe document; no writes to a saved game.
setInterval(()=>{if(!table.hidden&&session){if(mounted!==shouldPair())place();embedLand();update()}},650);
addEventListener('resize',()=>{if(!table.hidden&&session)update()});
