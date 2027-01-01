// Opt-in only; no sampling or UI on ordinary URLs.
export function installPerformanceDock({light,diagnostic,focused,seat,home}){
  const dock=document.createElement('aside'),button=document.createElement('button'),panel=document.createElement('div');
  dock.id='concordPerfDock';dock.style.cssText='position:relative;z-index:10;display:flex;flex:0 0 auto;font:12px/1.3 system-ui;color:#f4dfb3;text-align:right';
  button.type='button';button.style.cssText='background:#231b12ef;border:1px solid #ac8b5b;border-radius:7px;color:inherit;padding:4px 6px;width:auto;min-width:44px;min-height:44px;font:inherit;cursor:pointer';
  button.textContent='Perf';button.setAttribute('aria-expanded','false');button.setAttribute('aria-label','Performance details');
  panel.id='concordPerfPanel';button.setAttribute('aria-controls',panel.id);
  panel.hidden=true;panel.style.cssText='position:absolute;top:calc(100% + 5px);right:0;background:#16120ff5;border:1px solid #ac8b5b;border-radius:8px;padding:10px;width:min(270px,80vw);text-align:left;white-space:pre-line';
  dock.append(panel,button);document.body.append(dock);
  let open=false,last='';
  function update(){
    dock.hidden=home();dock.style.display=dock.hidden?'none':'flex';if(dock.hidden)return;
    const compact=document.getElementById('gameSwitch'),parent=compact&&!compact.hidden?compact:document.getElementById('views');
    if(parent&&dock.parentElement!==parent)parent.append(dock);
    let s;try{s=seat()?.CONCORD?.perf?.snapshot()}catch{}
    button.textContent=light?'Lite':'Perf';button.title=light?'Light speculative loading; native quality unchanged':'Performance details';
    if(!open)return;
    const fmt=v=>v==null?'—':v;
    const name={agora:'Agora',vassalia:'Vassalia',yew:'Yew'}[focused()]||'Game';
    const body=s?[
      name+' · '+s.loading+' · '+s.phase,
      'Rendered '+fmt(s.fps)+' FPS · '+fmt(s.frameP95)+' ms p95',
      'Resolution '+(s.ratio==null?'—':s.ratio.toFixed(2)+'×')+' · '+(s.backing?.join('×')||'—'),
      'Sampled '+s.activeSeconds+'s · window '+s.sessionSeconds+'s',
      s.contextLost?'Graphics context lost.':'Native graphics quality unchanged.',
      'Browser draw cadence, not display FPS. Heat / throttling cannot be measured here.'
    ].join('\n'):'Waiting for the native game. Flat/unsupported renderers may not report frames.';
    if(body!==last){last=body;panel.textContent=body;}
  }
  button.onclick=()=>{open=!open;panel.hidden=!open;button.setAttribute('aria-expanded',String(open));update()};
  if(diagnostic){open=true;panel.hidden=false;button.setAttribute('aria-expanded','true')}
  update();const timer=setInterval(update,1000);addEventListener('pagehide',()=>clearInterval(timer),{once:true});
}
