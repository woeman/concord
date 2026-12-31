// Concord's archive is isolated from the active game frames. Open one
// disposable viewer only when requested, then return to the same game state.
const $=id=>document.getElementById(id),title=$('title'),controls=$('concordControls');
if(title&&controls){
 const style=document.createElement('style');style.textContent=`
 #concordBestiaryTitle{position:absolute;right:calc(clamp(16px,2.6vw,48px) + 196px);top:12px;min-height:44px;padding:0 6px;font:400 16px/44px var(--show,Georgia);letter-spacing:.07em;color:#e4d1ac;text-shadow:0 1px 6px #000}
 #title:not([data-scene=""])[data-scene] #concordBestiaryTitle{display:none}
 #concordBestiaryTitle:hover,#concordBestiaryTitle:focus-visible{color:#fff}
 #concordBestiaryGame{width:100%;min-height:44px;text-align:left;margin-top:6px;border-color:var(--l-metal,#a78a5e)!important}
 #concordBestiaryDialog{box-sizing:border-box;width:min(1240px,calc(100vw - 16px));height:min(900px,calc(100dvh - 16px));max-width:none;max-height:none;background:#111923;color:#ead9b5;border:1px solid #aa875a;padding:0;overflow:hidden;box-shadow:0 18px 65px #000d}
 #concordBestiaryDialog[open]{display:grid;grid-template-rows:44px minmax(0,1fr)}
 #concordBestiaryDialog::backdrop{background:#05070ad9}
 #concordBestiaryDialog header{display:flex;align-items:center;justify-content:space-between;padding:0 10px;background:#1b242c;border-bottom:1px solid #a78a5e;gap:10px;color:#dfc69f}
 #concordBestiaryDialog button{min-height:44px;min-width:44px;color:#f0e1c3;background:none;border:0;cursor:pointer}
 #concordBestiaryDialog iframe{width:100%;height:100%;border:0;background:#101820}
 @media(max-width:560px){#concordBestiaryTitle{right:auto;left:12px;font-size:14px}#concordBestiaryDialog{width:100vw;height:100dvh;max-width:none;margin:0;top:0}}
 `;document.head.append(style);
 const t=Object.assign(document.createElement('button'),{id:'concordBestiaryTitle',type:'button',textContent:'Bestiary'});
 const g=Object.assign(document.createElement('button'),{id:'concordBestiaryGame',type:'button',textContent:'Bestiary · Champions'});
 t.setAttribute('aria-haspopup','dialog');g.setAttribute('aria-haspopup','dialog');title.append(t);controls.append(g);
 const dialog=document.createElement('dialog');dialog.id='concordBestiaryDialog';dialog.setAttribute('aria-label','Concord Bestiary');
 dialog.innerHTML='<header><span>Concord</span><button type="button" data-close aria-label="Close Bestiary and return to game">Close ×</button></header>';
 document.body.append(dialog);let source=null,frame=null,poll=0,last;
 function safe3D(){try{const court=$('frames')?.querySelector('.seat[data-g=agora] iframe')?.contentWindow;return !(court?.CONCORD?.match?.()?.fight||court?.document?.querySelector('#arena3d.on'))}catch{return false}}
 function state(force=false){if(!frame)return;const allowed=safe3D();dialog.dataset.previewAvailable=String(allowed);if(force||last!==allowed){last=allowed;frame.contentWindow?.postMessage({type:'concord-bestiary-state',allowed},location.origin)}}
 function show(e){if(dialog.open)return;source=e.currentTarget;if(!controls.hidden){controls.hidden=true;$('sharedControlBtn')?.setAttribute('aria-expanded','false')}
  frame=document.createElement('iframe');frame.title='Concord champion bestiary';frame.src=new URL('../bestiary/index.html',import.meta.url).href;dialog.append(frame);last=undefined;frame.addEventListener('load',()=>state(true),{once:true});poll=setInterval(()=>state(),350);state(true);dialog.showModal();dialog.querySelector('[data-close]').focus()}
 addEventListener('message',e=>{if(!frame||e.origin!==location.origin||e.source!==frame.contentWindow)return;if(e.data?.type==='concord-bestiary-ready')state(true);else if(e.data?.type==='concord-bestiary-close')close()});
 function close(){dialog.close()}
 t.addEventListener('click',show);g.addEventListener('click',show);dialog.querySelector('[data-close]').addEventListener('click',close);
 dialog.addEventListener('close',()=>{clearInterval(poll);poll=0;frame?.remove();frame=null;const focus=source?.checkVisibility?.()?source:(!title.hidden?t:$('sharedControlBtn'));focus?.focus();source=null});
}
