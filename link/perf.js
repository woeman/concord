// Opt-in native frame diagnostic. Observe actual draw callbacks, not browser
// display refresh. The existing native resolution governor and simulation
// remain in charge. No samples are saved, sent or read on ordinary URLs.
(() => {
  const C=window.CONCORD,cfg=C?.performanceOptions;
  if(!cfg||!cfg.diagnostic&&!cfg.light)return;
  const born=performance.now(),active=()=>!document.hidden&&!C.covered?.()&&!C.calm&&(()=>{try{return !window.frameElement?.parentElement?.hidden}catch{return true}})();
  let last=0,rows=[],total=0,activeMs=0,renderer=null,phase='waiting',top=null;
  const pause=()=>{last=0;rows=[]};
  const pct=(a,q)=>a.length?Math.round([...a].sort((a,b)=>a-b)[Math.min(a.length-1,Math.ceil(a.length*q)-1)]):null;
  function rendered(r,nextPhase,started,board){
    renderer=r;top=board?.ratioTop?.()??null;
    if(!active()){pause();return;}
    if(nextPhase!==phase){pause();phase=nextPhase;}
    total++;
    if(last){const gap=started-last;activeMs+=gap;rows.push({t:started,gap,cpu:performance.now()-started});}
    last=started;
    // A rolling window of up to eight seconds. Preserve the first visible
    // frame after a long stall so its gap remains observable.
    while(rows.length>1&&(rows.length>240||rows[0].t<started-8000))rows.shift();
  }
  function snapshot(){
    const visible=active(),fresh=visible&&last&&performance.now()-last<4000,spans=fresh?rows.map(x=>x.gap):[],sum=spans.reduce((a,b)=>a+b,0);
    return {game:C.game,mode:'Native quality',loading:cfg.light?'Light loading':'Standard loading',state:visible?'Visible':'Waiting / other game',phase,
      rendered:total,sessionSeconds:Math.floor((performance.now()-born)/1000),activeSeconds:Math.floor(activeMs/1000),
      sampleFrames:spans.length,fps:sum?+(1000*spans.length/sum).toFixed(1):null,frameP95:pct(spans,.95),
      cpuSubmissionP95:fresh?pct(rows.map(x=>x.cpu),.95):null,
      ratio:renderer?.getPixelRatio?.()??null,ratioTop:top,backing:renderer?.domElement?[renderer.domElement.width,renderer.domElement.height]:null,
      contextLost:!!renderer?.getContext?.().isContextLost(),pressure:C.pressed||null,thermal:'Not available in browsers'};
  }
  C.perf={snapshot,rendered,pause};
  document.addEventListener('visibilitychange',pause);
  C.on?.(m=>{if(m.from!==C.game&&(m.what?.here||m.what?.focus))pause()});
})();
