// Concord's tide marks, not tide rules. A shallow painted water sheet follows
// the existing province surface, and a small engraved seal stays legible at
// board zoom. A due tide is shown only after an actual unread letter arrives.
(() => {
  const C = window.CONCORD;
  if (!C?.session || C.game !== 'vassalia') return;
  const $ = id => document.getElementById(id);
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  // Inherited from each map's water/earth palette (maps/light.js).
  // The lighter sediment is warm at Ur, silver in the headwaters, green in Marib.
  const palettes = {
    irq: ['#173d40', '#52766d', '#ae9c71', '#e4dfc8'],
    ahw: ['#234d48', '#668b7e', '#9b9a71', '#e0e8d7'],
    tig: ['#253f56', '#688a96', '#a8af9e', '#e2eae8'],
    tur: ['#253f56', '#688a96', '#a8af9e', '#e2eae8'],
    sau: ['#23474a', '#65867b', '#bc9d74', '#eadcc4'],
    irn: ['#203f56', '#678b90', '#af9d83', '#dddac9'],
    bab: ['#162d4d', '#425e7a', '#a38f78', '#dfd6c5'],
    yem: ['#244f50', '#6b927e', '#b5a078', '#e9ddc3'],
    jor: ['#235058', '#5f938f', '#bd9a74', '#eadcc4'],
    syr: ['#1f4f5e', '#5f979a', '#bf9a80', '#eddccb'],
    isr: ['#1f5566', '#5f9b9c', '#b3a47c', '#ebe6d2'],
  };
  const rgb = h => [1,3,5].map(i => parseInt(h.slice(i,i+2),16));
  const clamp = (x,a=0,b=1) => Math.max(a,Math.min(b,x));
  const lerp = (a,b,t) => a+(b-a)*t;
  const hash = (x,y) => { let n = Math.imul(x|0,374761393)+Math.imul(y|0,668265263); n=Math.imul(n^(n>>>13),1274126177); return ((n^(n>>>16))>>>0)/4294967295; };
  const noise = (x,y) => { const a=Math.floor(x),b=Math.floor(y),u=x-a,v=y-b,fx=u*u*(3-2*u),fy=v*v*(3-2*v);return lerp(lerp(hash(a,b),hash(a+1,b),fx),lerp(hash(a,b+1),hash(a+1,b+1),fx),fy); };
  const board = () => typeof S !== 'undefined' && S?.concord && !S.over && typeof P !== 'undefined' && typeof G !== 'undefined';
  const current = () => {
    if (!board()) return { wet:[], due:[] };
    const wet=[...(S.concord.wet?.ps || [])].filter(p=>P[p]);
    const seen=S.concord.seen, count=seen?.all?.tide || 0;
    // link/links.js applies only the first fresh tide in a batch (cap 1,
    // all 3); a letter already consumed or suppressed does not get a mark.
    const dueLetter=count<3 && C.others?.().includes('agora')
      ? C.letters('agora').find(e=>e.type==='tide' && e.n>(seen?.got?.agora || 0)) : null;
    const due=dueLetter ? (C.TIDES[S.map]?.[dueLetter.stage] || []).map(n=>P.findIndex(x=>x.n===n)).filter(p=>p>=0&&!wet.includes(p)) : [];
    return {wet,due};
  };
  const copy = {
    wet: ['Flooded', 'No production this round; the water leaves silt.'],
    due: ['Tide due', 'The received tide will take effect on your next land turn.'],
  };
  // A filled enamel seal for wet ground; a hollow broken bronze border
  // for a received but not yet applied tide. Geometry/linework conveys the
  // distinction without relying on colour.
  const seal = (kind,label='') => {
    const wet=kind==='wet', border=wet?'#c6b797':'#e6c091', ink=wet?'#e6dfc8':'#b87c41';
    return `<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 1.5 26.4 6 30.5 16 26 26.4 16 30.5 5.6 26 1.5 16 6 5.6Z" fill="${wet?'#233e3e':'#34271c'}" fill-opacity="${wet?'.97':'.93'}" stroke="#3b2c1b" stroke-width="3"/><path d="M16 3 25 7 29 16 25 25 16 29 7 25 3 16 7 7Z" fill="none" stroke="${border}" stroke-width="1.5"${wet?'':' stroke-dasharray="3 2"'}/><path d="M16 6.2 23 9 26 16 23 23 16 26 9 23 6 16 9 9Z" fill="none" stroke="#725941" stroke-width=".7"/><g fill="none" stroke="#161b18" stroke-opacity=".85" stroke-width="2.5" stroke-linecap="round" transform="translate(0 .9)"><path d="M8 12q4-4 8 0t8 0M8 17q4-4 8 0t8 0M10 22q3-3 6 0t6 0"/></g><g fill="none" stroke="${ink}" stroke-width="1.45" stroke-linecap="round"><path d="M8 12q4-4 8 0t8 0M8 17q4-4 8 0t8 0M10 22q3-3 6 0t6 0"/></g>${wet?'<path d="M7.2 7.8 13 5.1M19 27 24.3 24" stroke="#f7ecd5" stroke-opacity=".72" stroke-width=".7" fill="none"/>':''}</svg>`;
  };
  const css = `
    #concordSea{position:absolute;inset:0;overflow:hidden;pointer-events:none!important;z-index:2}
    #concordSea .tide-water{position:absolute;left:0;top:0;pointer-events:none;opacity:.58;image-rendering:auto}
    #concordSea .tide-mark{position:absolute;left:0;top:0;width:29px;height:29px;pointer-events:none;filter:drop-shadow(0 1px 2px #17130ec4)}
    #concordSea .tide-mark svg{display:block;width:100%;height:100%}
    .concord-tide-legend{display:inline-flex;align-items:center;gap:4px;line-height:1.25}
    .concord-tide-legend svg{width:22px;height:22px;flex:none}
    #card .concord-tide-fact{display:flex;align-items:center;gap:7px;padding:5px 7px;margin:5px 8px;border:1px solid var(--l-worn,#948168);background:#172e2996;color:#f0e1c8;font-size:14px;line-height:1.16}
    #card .concord-tide-fact[data-kind=due]{background:#59402391}
    #card .concord-tide-fact svg{width:26px;height:26px;flex:none}
    #card .concord-tide-fact b{display:block;color:#f5e5c9}
    #concordTideStatus{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
    @media(max-width:420px){#concordSea .tide-mark{width:26px;height:26px}#card .concord-tide-fact{margin:3px 5px;font-size:13px}}
    @media(prefers-reduced-motion:reduce){#concordSea *{animation:none!important;transition:none!important}}
  `;
  document.head.append(Object.assign(document.createElement('style'),{textContent:css}));
  // Append to both of the game's existing map-key lists, not a new panel.
  for(const legend of document.querySelectorAll('#help .legend,.legendpop .legend')){
    for(const k of ['wet','due']){
      const n=document.createElement('span'); n.className='concord-tide-legend';
      n.innerHTML=seal(k); n.append(document.createTextNode(k==='wet'?'Flooded: no yield':'Tide due: next turn'));legend.append(n);
    }
  }
  const sr=document.createElement('span');sr.id='concordTideStatus';sr.setAttribute('role','status');sr.setAttribute('aria-live','polite');document.body.append(sr);
  function annotate(st=current()){
    const el=$('card'),p=typeof S!=='undefined'?S?.sel:-1,kind=st.wet.includes(p)?'wet':st.due.includes(p)?'due':null;
    const old=el?.querySelector('.concord-tide-fact');
    if(!el||el.hidden||kind===null){old?.remove();return;}
    if(old?.dataset.kind===kind)return;old?.remove();
    const node=document.createElement('p');node.className='concord-tide-fact';node.dataset.kind=kind;node.innerHTML=seal(kind)+'<span><b></b><span></span></span>';
    node.querySelector('b').textContent=copy[kind][0];node.querySelector('span span').textContent=copy[kind][1];
    const facts=el.querySelector('.facts'); if(facts)facts.before(node);else el.prepend(node);
  }
  if(typeof renderCard==='function'){
    const drawCard=renderCard;renderCard=(...a)=>{const r=drawCard(...a);annotate();return r;};
  }

  // A small one-time paint wash clipped to the true map grid. The shore
  // distance is computed in grid cells, not a fixed screen-centred ellipse.
  // The varying silt and glints are seeded by coordinates; no gameplay RNG.
  function paint(wet){
    if(!wet.length)return null;
    const wetSet=new Set(wet.map(p=>p+1)),dist=new Uint16Array(W*H);
    for(let k=0;k<dist.length;k++)dist[k]=wetSet.has(G[k])?32000:0;
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=y*W+x;if(dist[k])dist[k]=Math.min(dist[k],x?dist[k-1]+1:1,y?dist[k-W]+1:1);}
    for(let y=H-1;y>=0;y--)for(let x=W-1;x>=0;x--){const k=y*W+x;if(dist[k])dist[k]=Math.min(dist[k],x<W-1?dist[k+1]+1:1,y<H-1?dist[k+W]+1:1);}
    const cv=document.createElement('canvas'),scale=4;cv.width=W*scale;cv.height=H*scale;
    const ctx=cv.getContext('2d'),im=ctx.createImageData(cv.width,cv.height),D=im.data;
    const [deep,water,mud,foam]=(palettes[S.map]||palettes.irq).map(rgb);
    for(let y=0;y<cv.height;y++)for(let x=0;x<cv.width;x++){
      const X=(x+.5)/scale,Z=(y+.5)/scale,cx=Math.floor(X),cy=Math.floor(Z),k=cy*W+cx;
      if(!wetSet.has(G[k]))continue;
      const drift=noise(X*.31,Z*.28),little=noise(X*1.28,Z*1.03),speck=hash(x,y);
      const bank=1-clamp((dist[k]-.45)/5.2),silt=clamp(bank*.74+drift*.19);
      // Reflected sky breaks over fine, irregular wind ripples. Sparse bands
      // rather than evenly spaced white cartoon waves.
      const phase=Z*2.35+X*.66+Math.sin(X*.33+Z*.075)*1.6+drift*4.6;
      const glint=Math.pow(clamp((Math.sin(phase)-.75)/.25),3.3)*clamp((little-.19)*1.45);
      const shoreFoam=bank*bank*glint*.52;
      const shine=glint*.19+shoreFoam+Math.max(0,speck-.94)*.9;
      const d=(y*cv.width+x)*4,shade=clamp(.22+drift*.56+little*.1);
      for(let i=0;i<3;i++){let c=lerp(deep[i],water[i],shade);c=lerp(c,mud[i],silt);c=lerp(c,foam[i],shine);D[d+i]=Math.round(clamp(c+(speck-.5)*5,0,255));}
      D[d+3]=Math.round(255*clamp(.59+drift*.16-bank*.19+shoreFoam*.11));
    }
    ctx.putImageData(im,0,0);cv.className='tide-water';cv.setAttribute('aria-hidden','true');return cv;
  }
  // Native: copy just the top-facing triangles from the game's own province
  // slab. Never modify the slab, its material, owner ribbon or pick list.
  // New children do not raycast and never cast shadows.
  const nativeTiles=()=>{try{return V3.on?window.__v3?.()?.tiles:null}catch{return null}};
  // Three r147 allocates UUIDs with the shared Math.random. The game also
  // uses that stream for its dice and rivals. Only during these synchronous
  // render-object constructors, give UUIDs independent visual entropy, then
  // restore the original before any event or rule callback can run.
  let artSeed=0x67b09d31;
  function visualObjects(build){
    const gameRandom=Math.random;
    try{
      Math.random=()=>{artSeed=(Math.imul(artSeed,1664525)+1013904223)>>>0;return artSeed/4294967296;};
      return build();
    }finally{Math.random=gameRandom;}
  }
  function makeOverlay(tile,tex){
    const T=window.THREE,g=tile?.mesh?.geometry;
    if(!T||!g||!g.attributes?.position||!g.attributes?.normal)return null;
    const p=g.attributes.position,n=g.attributes.normal,idx=g.index,pos=[],uv=[];
    const top=(g.groups||[]).filter(x=>x.materialIndex===0);
    for(const group of top.length?top:[{start:0,count:idx?.count||p.count}]){
      for(let i=group.start;i+2<group.start+group.count;i+=3){
        const a=idx?idx.getX(i):i,b=idx?idx.getX(i+1):i+1,c=idx?idx.getX(i+2):i+2;
        if(Math.min(n.getY(a),n.getY(b),n.getY(c))<.92)continue;
        for(const v of [a,b,c]){const x=p.getX(v),y=p.getY(v),z=p.getZ(v);pos.push(x,y+.035,z);uv.push(x/W,1-z/H);}
      }
    }
    if(!pos.length)return null;
    const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));
    const mat=new T.MeshBasicMaterial({map:tex,transparent:true,opacity:.92,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1});
    const m=new T.Mesh(geo,mat);m.name='Concord shallow tide';m.renderOrder=1;m.raycast=()=>{};m.castShadow=false;m.receiveShadow=false;tile.mesh.add(m);return m;
  }
  let root=null,textureCanvas=null,marks=[],overlays=[],texture=null,lastTiles=null,frame=0,signature='',state={wet:[],due:[]},lastAt=0;
  function clearNative(){
    for(const m of overlays){m.parent?.remove(m);m.geometry.dispose();m.material.dispose();}
    overlays=[];texture?.dispose();texture=null;lastTiles=null;
  }
  function native(){
    const tiles=nativeTiles();
    if(!tiles){if(lastTiles)clearNative();if(textureCanvas)textureCanvas.hidden=false;return;}
    if(tiles===lastTiles)return;
    clearNative();lastTiles=tiles;if(!textureCanvas)return;
    const T=window.THREE;if(!T)return;
    visualObjects(()=>{
      texture=new T.CanvasTexture(textureCanvas);texture.encoding=T.sRGBEncoding;texture.generateMipmaps=false;texture.minFilter=T.LinearFilter;texture.magFilter=T.LinearFilter;
      for(const p of state.wet){const mesh=makeOverlay(tiles[p],texture);if(mesh)overlays.push(mesh);}
    });
    // If the game changes its mesh structure, the attached mark survives,
    // and the water sheet is omitted rather than guessing its geometry.
    textureCanvas.hidden=true;
  }
  function position(){
    if(!root||!board()){frame=0;return;}
    native();
    if(textureCanvas&&!textureCanvas.hidden){
      const cv=$('map'),wrap=$('mapwrap');if(cv&&wrap){
        const r=cv.getBoundingClientRect(),b=wrap.getBoundingClientRect();
        textureCanvas.style.left=(r.left-b.left)+'px';textureCanvas.style.top=(r.top-b.top)+'px';
        textureCanvas.style.width=r.width+'px';textureCanvas.style.height=r.height+'px';
      }
    }
    // Keep the seal just off the province's own counter, preferring an
    // unobscured corner. Do not cover a neighbour's visible nameplate.
    const wrap=$('mapwrap')?.getBoundingClientRect();
    const labels=wrap?[...document.querySelectorAll('#labels .lb.on')].map(e=>e.getBoundingClientRect()):[];
    const d=innerWidth<=420?26:29;
    for(const mark of marks){const {p,el}=mark;
      const q=C.spotOf?.(p);el.style.display=q?'':'none';
      if(q){
        const candidates=[[.32,-1.12],[-1.32,-1.12],[-.50,-1.48],[.44,-.35],[-1.44,-.35]];
        const penalty=([dx,dy])=>{
          const x=(wrap?.left||0)+q[0]+dx*d,y=(wrap?.top||0)+q[1]+dy*d;
          return labels.reduce((n,r)=>n+Math.max(0,Math.min(x+d+2,r.right)-Math.max(x-2,r.left))*Math.max(0,Math.min(y+d+2,r.bottom)-Math.max(y-2,r.top)),0)+
            5*(Math.max(0,4-x)+Math.max(0,x+d-innerWidth+4)+Math.max(0,65-y)+Math.max(0,y+d-innerHeight+4));
        };
        let best=mark.anchor||candidates[0],score=penalty(best);
        for(const pos of candidates){const n=penalty(pos);if(n+4<score){best=pos;score=n;}}mark.anchor=best;
        const at=`translate(${(q[0]+best[0]*d).toFixed(1)}px,${(q[1]+best[1]*d).toFixed(1)}px)`;
        if(el.style.transform!==at)el.style.transform=at;
      }
    }
  }
  function loop(t){
    frame=0;
    if(!root)return;
    if(!document.hidden&&t-lastAt>=65){lastAt=t;position();}
    // No animated shader, no opacity pulse, and no camera or simulation timing changes.
    // Only keep the small labels attached as the existing camera pans/zooms.
    frame=requestAnimationFrame(loop);
  }
  function refresh(force=false){
    const st=current(),key=JSON.stringify([board()?S.map:'',st.wet,st.due]);
    if(!force&&key===signature)return;
    signature=key;state=st;cancelAnimationFrame(frame);frame=0;clearNative();root?.remove();root=null;textureCanvas=null;marks=[];
    annotate(st);sr.textContent=[st.wet.length?'Flooded: '+st.wet.map(p=>P[p].n).join(', ')+'.':'',st.due.length?'Tide due next turn: '+st.due.map(p=>P[p].n).join(', ')+'.':''].filter(Boolean).join(' ');
    if(!st.wet.length&&!st.due.length)return;
    root=document.createElement('div');root.id='concordSea';root.setAttribute('aria-hidden','true');
    textureCanvas=paint(st.wet);if(textureCanvas)root.append(textureCanvas);
    for(const [kind,list] of Object.entries(st))for(const p of list){
      const el=document.createElement('div');el.className='tide-mark';el.dataset.kind=kind;el.dataset.province=String(p);el.title=P[p].n+' · '+copy[kind].join(' · ');el.innerHTML=seal(kind);root.append(el);marks.push({p,el});
    }
    $('mapwrap')?.append(root);position();frame=requestAnimationFrame(loop);
  }
  C.on?.(()=>refresh()); // actual received tide letter
  addEventListener('resize',()=>position());
  document.addEventListener('visibilitychange',()=>{if(!document.hidden){refresh();position();}});
  C.tideLook={refresh,ringColour:()=> (palettes[S?.map]||palettes.irq)[3],state:current,calm:()=>calm.matches};
})();
