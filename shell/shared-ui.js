// Shared controls at the Concord table. This page never owns an audio player.
const $ = id => document.getElementById(id);
const strip = $('strip'), button = $('sharedControlBtn'), panel = $('concordControls'), toggle = $('concordMusicToggle'), slider = $('concordMusicVolume'), value = $('concordMusicValue'), settings = $('concordVassaliaSettings');
const KEY = 'concord.music', valid = v => ({ on: v?.on !== false, vol: Number.isFinite(v?.vol) ? Math.min(1, Math.max(0, v.vol)) : .35 });
const read = () => { try { return valid(JSON.parse(localStorage.getItem(KEY))); } catch { return valid(null); } };
const channel = 'BroadcastChannel' in window ? new BroadcastChannel('concord-score') : null;
let want = read();
function paint() {
  toggle.textContent = want.on ? 'Music on' : 'Music off'; toggle.setAttribute('aria-pressed', String(want.on));
  slider.value = String(Math.round(want.vol * 100)); value.textContent = slider.value + '%';
  button.dataset.music = want.on ? 'on' : 'off';
}
function change(v) {
  want = valid({ ...want, ...v }); paint();
  try { localStorage.setItem(KEY, JSON.stringify(want)); } catch { /* private window */ }
  channel?.postMessage({ want });
}
toggle.onclick = () => change({ on: !want.on });
slider.oninput = () => change({ vol: +slider.value / 100 });
if (channel) channel.onmessage = ({ data: m }) => { if (m?.want) { want = valid(m.want); paint(); } };
addEventListener('storage', e => { if (e.key === KEY) { want = read(); paint(); } });
paint();
const seat = () => $('frames').querySelector('.seat[data-g=vassalia]');
const native = () => { try { return seat()?.querySelector('iframe')?.contentDocument?.getElementById('setBtn'); } catch { return null; } };
function syncSettings() {
  const apart = $('views').querySelector('[data-v=apart][aria-pressed=true]');
  settings.hidden = !seat() || !!apart; settings.disabled = !native();
}
function open(yes, restore = false) {
  panel.hidden = !yes; button.setAttribute('aria-expanded', String(yes));
  if (yes) { syncSettings(); $('guideBtn').focus(); } else if (restore) button.focus();
}
button.onclick = () => open(panel.hidden);
settings.onclick = () => {
  const btn = native(), s = seat(); if (!btn || !s) return;
  open(false); s.querySelector('.ribbon')?.click(); s.querySelector('iframe')?.contentWindow?.focus();
  btn.click(); btn.ownerDocument.querySelector('#settings [data-act=setclose]')?.focus();
};
addEventListener('pointerdown', e => { if (!panel.hidden && !panel.contains(e.target) && !button.contains(e.target)) open(false); });
addEventListener('blur', () => open(false)); // a pointer in either game closes this convenience panel
addEventListener('keydown', e => { if (!panel.hidden && e.key === 'Escape') { e.preventDefault(); open(false, true); } });
const compact = matchMedia('(max-width:760px), (hover:none) and (pointer:coarse) and (max-width:1099px)');
function place() {
  const views = $('views'), target = $('compactViews');
  if (views.parentElement !== target) target.append(views);
  const look = $('lookBtn'); if (look) {
    if (look.parentElement !== $('commandMenuActions')) $('commandMenuActions').insertBefore(look,$('home'));
    if (!look.querySelector('.theme-label')) {
      look.insertAdjacentHTML('beforeend','<span class="theme-label">Theme</span>');
      look.title = 'Themes · Change the stone'; look.setAttribute('aria-label','Themes · Change the stone');
      look.addEventListener('click',()=>open(false));
    }
  }
}
compact.addEventListener('change', place);
addEventListener('concord-sit', () => { queueMicrotask(place); open(false); want = read(); paint(); });
$('views').addEventListener('click', () => queueMicrotask(syncSettings));
$('home').addEventListener('click', () => open(false));
$('guideBtn').addEventListener('click',()=>open(false));
place();

// In the unfolded one-row ribbon, retain the full original reward line
// on demand. Existing slips still announce every receipt immediately.
// No automatic map resize: a reader explicitly opens/closes this detail.
const news=$('news'),table=$('table'),newsDetail=document.createElement('aside');
newsDetail.id='compactNewsDetail';newsDetail.hidden=true;newsDetail.setAttribute('aria-label','Latest shared notice');
newsDetail.innerHTML='<span class="compactNewsArt" aria-hidden="true"></span><p></p><button type="button" aria-label="Close latest shared notice">×</button>';
$('frames').before(newsDetail);
const newsMedia=matchMedia('(min-width:760px) and (max-width:1099px) and (hover:none) and (pointer:coarse)');
function mergedNews(){
 const nav=$('gameSwitch'),standing=$('concordBalance');
 return newsMedia.matches&&!table.hidden&&nav&&!nav.hidden&&standing&&!standing.hidden&&
   nav.querySelector('[data-game=vassalia]')&&nav.querySelector('[data-game=agora]')&&
   !nav.querySelector('[data-game=yew]')&&!$('firstSteps')?.matches('[data-active=true]');
}
function newsOpen(yes,focus=false){
 const b=news.querySelector('.compactNewsButton');yes=!!(yes&&mergedNews()&&b);
 const changed=newsDetail.hidden===yes;newsDetail.hidden=!yes;
 b?.setAttribute('aria-expanded',String(yes));
 if(focus)b?.focus();
 if(changed)queueMicrotask(()=>dispatchEvent(new Event('resize')));
}
function decorateNews(){
 const text=news.querySelector(':scope > span'),gain=news.querySelector(':scope > b'),icon=news.querySelector(':scope > svg'),old=news.querySelector('.compactNewsButton');
 if(!text){newsOpen(false);return}
 if(old)return;
 const full=[text.textContent,gain?.textContent].filter(Boolean).join(' · ');
 const b=document.createElement('button');b.type='button';b.className='compactNewsButton';
 b.title=full;b.setAttribute('aria-label','Read latest shared notice: '+full);b.setAttribute('aria-controls',newsDetail.id);b.setAttribute('aria-expanded',String(!newsDetail.hidden));
 if(icon)b.append(icon.cloneNode(true));else b.textContent='Notice';
 b.onclick=()=>newsOpen(newsDetail.hidden);
 newsDetail.querySelector('.compactNewsArt').replaceChildren(...(icon?[icon.cloneNode(true)]:[]));
 newsDetail.querySelector('p').textContent=full;
 news.append(b);
}
new MutationObserver(decorateNews).observe(news,{childList:true});
newsDetail.querySelector('button').onclick=()=>newsOpen(false,true);
addEventListener('resize',()=>{if(!mergedNews())newsOpen(false)});
newsMedia.addEventListener('change',()=>{if(!mergedNews())newsOpen(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!newsDetail.hidden){e.preventDefault();newsOpen(false,true)}});
$('home').addEventListener('click',()=>newsOpen(false));
table.addEventListener('click',e=>{if(e.target.closest('#gameSwitch'))newsOpen(false)});
addEventListener('concord-sit',()=>newsOpen(false));
decorateNews();
