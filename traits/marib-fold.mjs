// True Ma'rib's short portrait court only. Existing native camera layout
// and tray renderer call this shared presentation hook; it changes no
// camera transform, commands, items, champion rules, or storage.
if (typeof document !== 'undefined' && window.CONCORD?.game === 'agora' && window.CONCORD.marib) {
 const C=window.CONCORD,root=document.documentElement;root.dataset.maribSpecific='';
 const sheet=Object.assign(document.createElement('link'),{rel:'stylesheet',href:new URL('./marib-fold.css',import.meta.url).href});document.head.append(sheet);
 const narrow=matchMedia('(min-width:380px) and (max-width:549px) and (orientation:portrait) and (min-height:530px) and (max-height:600px)');
 const arena=document.getElementById('arena3d'),host=document.getElementById('game'),bar=document.getElementById('shopbar');
 const active=()=>narrow.matches&&arena?.classList.contains('planning')&&host&&!host.hidden&&!host.classList.contains('lesson')&&!host.classList.contains('choosing');
 const modified=new WeakMap();
 function set(el,styles){if(!el)return;let previous=modified.get(el);if(!previous)modified.set(el,previous=new Map());for(const [k,v] of Object.entries(styles)){if(!previous.has(k))previous.set(k,[el.style.getPropertyValue(k),el.style.getPropertyPriority(k)]);if(el.style.getPropertyValue(k)!==String(v)||el.style.getPropertyPriority(k)!=='important')el.style.setProperty(k,v,'important');}}
 function restore(el){const previous=modified.get(el);if(!previous)return;for(const [k,[v,p]] of previous){if(v)el.style.setProperty(k,v,p);else el.style.removeProperty(k)}modified.delete(el);}
 function docks(){const top=document.querySelector('#bench .slot')?.getBoundingClientRect().top,lower=bar?.getBoundingClientRect().top;if(!Number.isFinite(top)||!Number.isFinite(lower)||top<=0||lower<=top+90)return null;return {top,lower:lower-47};}
 const panelBase={position:'fixed',transform:'none',margin:'0','min-width':'0','min-height':'0','max-width':'none','max-height':'none','box-sizing':'border-box','z-index':'39'};
 const camera=panel=>{
   if(!panel)return false;
   const buttons=[...panel.querySelectorAll('button[data-plan-camera]')];
   const dock=active()&&!panel.hidden?docks():null;
   if(!dock){restore(panel);buttons.forEach(restore);return false;}
   const folded=panel.hasAttribute('data-folded');
   // Both open and folded use the same viewport-origin dock. A folded
   // launcher otherwise inherits Agora's 2/5 grid area and shifts out of view.
   set(panel,{...panelBase,top:'0px',bottom:'auto',left:'0px',right:'auto',width:'100vw',height:'100dvh',padding:'0',display:'block','grid-template':'none',gap:'0','pointer-events':'none',background:'none',border:'none','box-shadow':'none'});
   const upper=['turnLeft','out','home','in','turnRight'],lower=['undo','left','view','right'];
   for(const btn of buttons){const a=btn.dataset.planCamera;if(folded&&a!=='fold'){restore(btn);continue;}const i=upper.indexOf(a),j=lower.indexOf(a),fold=a==='fold';const x=fold?innerWidth-49:5+49*(i>=0?i:j),y=i>=0||fold?dock.top:dock.lower;
    set(btn,{position:'absolute',top:y+'px',bottom:'auto',left:x+'px',right:'auto',margin:'0',transform:'none','grid-area':'auto',display:'grid',width:'44px',height:'44px','min-width':'44px','min-height':'44px','max-width':'44px','max-height':'44px','box-sizing':'border-box','pointer-events':'auto',background:'#17242cdd',border:'1px solid #a98158a0'});
   }return true;
 };
 const items=strip=>{if(!strip)return false;const dock=active()?docks():null;if(!dock){restore(strip);return false;}set(strip,{position:'fixed',top:dock.lower+'px',bottom:'auto',left:'205px',right:'5px',width:'auto','max-width':'none',height:'46px','min-height':'46px',transform:'none',margin:'0','box-sizing':'border-box','overflow-x':'auto','overflow-y':'hidden','flex-wrap':'nowrap','touch-action':'pan-x'});return true;};
 C.maribDock={camera,items};
 function layout(){root.toggleAttribute('data-concord-marib-fold',narrow.matches);const y=bar?.getBoundingClientRect().top;if(narrow.matches&&y>0)root.style.setProperty('--mb-shop-top',`${y}px`);else root.style.removeProperty('--mb-shop-top');const btn=document.getElementById('concordTraitDrawer');if(btn){const on=btn.getAttribute('aria-expanded')==='true';btn.firstElementChild.textContent=narrow.matches?(on?'Close':'Traits'):(on?'Less traits':'More traits');}camera(document.getElementById('concordPlanCamera'));items(document.querySelector('#tray .quick-items'));}
 if(bar)new ResizeObserver(layout).observe(bar);
 const toggle=document.getElementById('concordTraitDrawer');if(toggle)new MutationObserver(layout).observe(toggle,{attributes:true,attributeFilter:['aria-expanded']});
 if(arena)new MutationObserver(layout).observe(arena,{attributes:true,attributeFilter:['class']});
 addEventListener('resize',layout);narrow.addEventListener('change',layout);layout();
}
