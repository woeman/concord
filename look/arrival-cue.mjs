// A read-only opening cue for Concord's linked Agora. Legal positions and range
// come from the very same live rules as normal placement. Never dispatch a move.
const load = f => import(new URL(f, document.baseURI));
const C = window.CONCORD;
if (C?.session && C.game === 'agora') {
  const [R,D,S,F] = await Promise.all(['js/agora/rules.js','../js/data.js','../js/sim.js','js/agora/fight3d.js'].map(load));
  let shown = false, engaged = false, start = null, marked=[];
  const style=document.createElement('style');
  style.textContent='.concord-arrival-target{outline:2px solid #f1cc8b!important;outline-offset:-1px!important;box-shadow:inset 0 0 0 1px #b68c48,0 0 8px #c88a3d99!important}';
  document.head.append(style);
  const $ = q=>document.querySelector(q);
  const selection=()=>!!$('#sel:not([hidden])')?.checkVisibility();
  const stamp=()=>{const p=C.match?.()?.players?.[0];return p&&JSON.stringify([p.board.map(u=>[u.uid,u.c,u.r]),p.bench.map(u=>u.uid)])};
  const inFight=()=>!!$('#arena3d.on')||!!C.match?.()?.fight;
  function clearMarks(){for(const e of marked)e.classList.remove('concord-arrival-target');marked=[]}
  function visible(e){
    if(!e||!e.isConnected||e.hidden||e.disabled)return false;
    const r=e.getBoundingClientRect(),cs=getComputedStyle(e);if(r.width<4||r.height<4||r.bottom<=0||r.top>=innerHeight||r.right<=0||r.left>=innerWidth||cs.display==='none'||cs.visibility==='hidden')return false;
    // Trait rows may be below the scrollable ribbon's real clip.
    const panel=e.closest('#traits');if(panel){const b=panel.getBoundingClientRect();if(r.bottom<=b.top||r.top>=b.bottom)return false}
    return e.checkVisibility?.()??true;
  }
  function clear(){
    clearMarks();
    if(shown&&!selection()&&!inFight())F.guideTiles(null);
    shown=false;
  }
  function interaction(){if(shown)clear();engaged=true}
  addEventListener('pointerdown',interaction,true);
  addEventListener('keydown',interaction,true);
  function current(){
    const G=C.match?.(),p=G?.players?.[0];if(!p||G.over||inFight())return null;
    // Prefer a reserve when there is one; otherwise show the actual deployed unit.
    const u=p.bench[0]||p.board[0],unit=u&&D.byId[u.cid];if(!unit)return null;
    const bench=p.bench.includes(u),preferred=unit.range>=3?S.ROWS-1:unit.range===2?S.ROWS-2:R.frontRow(G),rowWord=unit.range>=3?'back':unit.range===2?'middle':'front';
    let legal=null;
    find: for(const r of [preferred,...Array.from({length:S.ROWS-R.frontRow(G)},(_,i)=>R.frontRow(G)+i)].filter((x,i,a)=>a.indexOf(x)===i))
      for(const c of [3,2,4,1,5,0,6].filter(c=>c<S.COLS)){
        const v=R.placementAt(G,u.uid,c,r);
        if(!v.reason&&!v.there&&!(u.c===c&&u.r===r)){legal={c,r};break find}
      }
    const keys=D.traitsOf(unit).filter(k=>D.TRAITS[k]);
    const names=keys.map(k=>D.TRAITS[k].name),actual=keys.filter(k=>$('#traits [data-bond="'+k+'"]')).map(k=>'#traits [data-bond="'+k+'"]');
    const selectors=[bench?'#bench .u[data-uid="'+u.uid+'"]':'#floor .u[data-uid="'+u.uid+'"]', ...(legal?['#floor .cell[data-c="'+legal.c+'"][data-r="'+legal.r+'"]']:[]), ...actual,'#traits .trait-title','#tools [data-bonds]'];
    const native=F.planReady()&&!!document.querySelector('#arena3d.planning'),traitText=names.length?' Match '+names.join(' · ')+'.':' Match traits.';
    const text=bench?(legal?'Outlast the court. Tap '+unit.name+', then '+(native?'a blue':'an open')+' '+(legal.r===preferred?rowWord:'legal')+' tile.'+traitText:'Outlast the court. '+unit.name+' waits on the bench; swap or level up.'+traitText):legal?'Outlast the court. '+unit.name+' is fielded. Tap to move; '+(native?'blue suggests a tile.':'choose a lit tile.')+traitText:'Outlast the court. '+unit.name+' is already fielded.'+traitText;
    return {u,bench,legal,selectors,text,names,native};
  }
  C.arrivalCue={
    begin(){engaged=false;clear();start=stamp()},
    used(){return engaged&&(selection()||stamp()!==start)},
    info(){const x=current();return x?{text:x.text,selectors:x.selectors,unit:x.u.cid,traits:x.names,target:x.legal,native:x.native,tilePainted:shown,marked:marked.filter(visible).length}:null},
    paint(){
      if(engaged||selection()||inFight())return;
      const x=current();if(!x)return;
      // Apply the real trait/bench cue in the child after its own layout
      // rebuild, rather than relying on a potentially stale parent iframe ref.
      const nodes=x.selectors.flatMap(q=>[...document.querySelectorAll(q)]).filter(visible).slice(0,5);
      if(nodes.length!==marked.length||nodes.some((e,i)=>marked[i]!==e)){clearMarks();for(const e of nodes)e.classList.add('concord-arrival-target');marked=nodes}
      if(!x.native||!document.getElementById('arena3d')?.classList.contains('planning'))return;
      F.guideTiles(({zone,c,r})=>zone!=='board'?'':!x.bench&&c===x.u.c&&r===x.u.r?'sel':x.legal&&c===x.legal.c&&r===x.legal.r?'ok':'');
      shown=true;
    },
    clear(){clear();engaged=true}
  };
}
