// Linked Agora responsive presentation only. No new moves, saves, preferences,
// rules, camera commands or game state. Keep the native trait list in place so
// the welcome/guide cue can still highlight its actual rows.
if(typeof document!=='undefined'&&window.CONCORD?.game==='agora'){
 const page=document.documentElement,traits=document.getElementById('traits');
 if(traits){
  const sheet=Object.assign(document.createElement('link'),{rel:'stylesheet',href:new URL('./fold-ux.css',import.meta.url).href});
  sheet.dataset.uiStyle='';document.head.append(sheet);page.dataset.concordFoldux='';
  const toggle=Object.assign(document.createElement('button'),{id:'concordTraitDrawer',type:'button'});
  toggle.setAttribute('aria-controls','traits');toggle.innerHTML='<span>More traits</span><svg aria-hidden="true" viewBox="0 0 20 20"><path d="m5 7 5 5 5-5"/></svg>';
  document.body.append(toggle);
  let expanded=false;
  function show(on){expanded=!!on;page.toggleAttribute('data-concord-traits-expanded',expanded);toggle.setAttribute('aria-expanded',String(expanded));toggle.firstElementChild.textContent=expanded?'Less traits':'More traits';toggle.title=expanded?'Return to compact traits':'Expand the trait ribbon';if(!expanded)traits.scrollTop=0;}
  show(false);
  toggle.addEventListener('click',e=>{e.stopPropagation();show(!expanded);});
  // Focus remains on the same real toggle. Escape closes only this drawer
  // when its own button is focused; native modal/guide keys are untouched.
  toggle.addEventListener('keydown',e=>{if(e.key==='Escape'&&expanded){e.preventDefault();e.stopPropagation();show(false)}});
  const narrow=matchMedia('(max-width:549px) and (orientation:portrait)');
  narrow.addEventListener('change',()=>show(false));
  // At short linked portrait heights the two read-only UI drawers share the
  // upper gallery. Opening one closes the other through its original toggle,
  // not a new command. Never cancel a selected item or alter a camera setting.
  const short=matchMedia('(min-width:380px) and (max-width:549px) and (orientation:portrait) and (max-height:600px)');
  document.addEventListener('click',e=>{
   if(!e.isTrusted||!short.matches||!document.querySelector('#arena3d.planning'))return;
   const arm=document.querySelector('#tray .arm-toggle'),fold=document.querySelector('#concordPlanCamera [data-plan-camera=fold]');
   if(!arm||!fold)return;
   const target=e.target.closest?.('button');
   if(target===arm&&arm.getAttribute('aria-expanded')==='false'&&fold.getAttribute('aria-expanded')==='true')fold.click();
   else if(target===fold&&fold.getAttribute('aria-expanded')==='false'&&arm.getAttribute('aria-expanded')==='true'&&!document.querySelector('#tray .quick-items .it.on'))arm.click();
  },true);
  // V2: the painted courts do not all share Ur's projection. On a short
  // portrait frame, cap only the *compact planning* rail against the first
  // actual board centre underneath it, leaving six pixels clear. Keep the
  // original height when it already fits. Read the native scene projection;
  // never issue a camera/move command, touch the renderer or do frame work.
  const railView=matchMedia('(min-width:350px) and (max-width:549px) and (orientation:portrait) and (max-height:600px)');
  const arena=document.getElementById('arena3d');let railFrame=0,railTimer=0,observedCanvas=null;
  const canvasSize=new ResizeObserver(()=>queueRail(true));
  function capRail(){
   railFrame=0;
   if(!railView.matches||!arena?.classList.contains('planning')){page.style.removeProperty('--fx-board-cap');page.removeAttribute('data-concord-rail-tight');return;}
   if(expanded||traits.matches('.concord-first-target,:has(.concord-arrival-target,.concord-first-target)')||getComputedStyle(traits).visibility==='hidden')return;
   const B=window.__b3,cv=B?.cv,cam=B?.C;
   if(!cv?.isConnected||!cam||!Array.isArray(B?.tiles))return;
   if(observedCanvas!==cv){if(observedCanvas)canvasSize.unobserve(observedCanvas);canvasSize.observe(cv);observedCanvas=cv;}
   const rail=traits.getBoundingClientRect(),rect=cv.getBoundingClientRect();
   if(!rail.width||!rail.height||!rect.width||!rect.height)return;
   let first=Infinity;
   for(const t of B.tiles){if(t.userData?.zone!=='board')continue;const v=t.position.clone().project(cam);const x=rect.x+(v.x+1)*rect.width/2,y=rect.y+(1-v.y)*rect.height/2;
    if(Number.isFinite(x)&&Number.isFinite(y)&&v.z>=-1&&v.z<=1&&x>=rail.left-3&&x<=rail.right+3&&y>=rail.top&&y<=innerHeight)first=Math.min(first,y);
   }
   // Minimum readable compact view; if there is insufficient room, leave the
   // usable rail rather than silently eliminate information. QA will hold V2.
   if(Number.isFinite(first)){const cap=Math.max(74,Math.floor(first-rail.top-6));const val=cap+'px';if(page.style.getPropertyValue('--fx-board-cap')!==val)page.style.setProperty('--fx-board-cap',val);const usual=Math.max(70,Math.min(198,innerHeight*.48-2-rail.top));page.toggleAttribute('data-concord-rail-tight',cap<usual-1&&traits.scrollHeight>cap+1);}
   else {page.style.removeProperty('--fx-board-cap');page.removeAttribute('data-concord-rail-tight');}
  }
  function queueRail(settle=false){if(!railFrame)railFrame=requestAnimationFrame(capRail);if(settle){clearTimeout(railTimer);railTimer=setTimeout(()=>{if(!railFrame)railFrame=requestAnimationFrame(capRail)},500);}}
  if(arena){new MutationObserver(()=>queueRail(true)).observe(arena,{attributes:true,attributeFilter:['class']});canvasSize.observe(arena);}
  railView.addEventListener('change',()=>queueRail(true));addEventListener('resize',()=>queueRail(true));
  toggle.addEventListener('click',()=>queueRail(true));
  document.addEventListener('click',e=>{if(railView.matches&&e.target.closest?.('#concordPlanCamera button,.at-tip .at-ok'))queueRail(true)},true);
  // Native pan/pinch can be used directly; update once when the gesture or
  // wheel burst settles. No per-pointer-move or per-render callback.
  addEventListener('pointerup',e=>{if(railView.matches&&e.target.closest?.('#floor,#gl3')){clearTimeout(railTimer);railTimer=setTimeout(()=>queueRail(),500)}},true);
  addEventListener('wheel',e=>{if(railView.matches&&e.target.closest?.('#floor,#gl3')){clearTimeout(railTimer);railTimer=setTimeout(()=>queueRail(),500)}},{passive:true,capture:true});
  queueRail(true);
 }
}

import("./marib-fold.mjs");
