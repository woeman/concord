// Concord's optional, non-blocking "First steps". The player still makes every move.
// Only this module's presentation state is held in memory; no save, economy or match rules are changed.
const $=id=>document.getElementById(id);
const ART={
  land:'<path d="M2 17l5-10 6 3 5-6 4 13zM2 19h20M9 14h6M12 11v6"/>',
  caravan:'<path d="M3 14h13l3-5 2 1-1 5M4 14l2 6m8-6 2 6M2 7h12m-3-3 3 3-3 3"/>',
  court:'<path d="M2 19h20M4 15h16M7 15V9h10v6M12 3l8 4H4zM10 10v4m4-4v4"/>',
  move:'<path d="M3 5h7v7H3zM14 13h7v7h-7zM11 7l7 6m-5-1 5 1-1-5"/>',
  trait:'<path d="M8 2l5 5-5 5-5-5zM16 12l5 5-5 5-5-5zM8 12l5 5-5 5-5-5z"/>',
  fight:'<path d="M4 3l16 17M20 3L4 20M5 3v6m14-6v6M3 19l4 3m14-3-4 3"/>',
  gain:'<path d="M12 2l9 5v10l-9 5-9-5V7zM7 12l3 3 7-7"/>'
};
const art=k=>'<svg viewBox="0 0 24 24" aria-hidden="true">'+ART[k]+'</svg>';
const seq=['land','caravan','court','move','trait','fight','gain','return','welcome'];
ART.return=ART.caravan;ART.welcome=ART.gain;
export function makeFirstSteps({pick,story,begin,face,refit,focused}){
  const offer=document.createElement('section');offer.id='firstStepsOffer';offer.hidden=true;offer.innerHTML=
    '<div class="stepRelief">'+art('land')+'<span class="stepBridge">⇄</span>'+art('court')+'</div><p>Grow the land and gather champions.</p><div><button type="button" data-start>Learn as you play</button><button type="button" data-story>Read the story</button></div>';
  $('rivers').before(offer);
  const row=document.createElement('aside');row.id='firstSteps';row.hidden=true;row.setAttribute('aria-label','Optional first steps');
  row.innerHTML='<div class="stepsGlyph"></div><p role="status" aria-live="polite"></p><button type="button" class="stepNext"></button><button type="button" class="stepSkip" aria-label="Stop first steps">×</button>';
  $('frames').before(row);
  let step=null,sid=null,base=null,timer=null,last='',ahead=false,seen=null,targets=[],styleDocs=new WeakSet(),arrivalSeen=new Set(),arrivalGame=null,withLessons=false,arrivalRound=0,landOff=null,readyAt=0,readyGame=null;
  const C=()=>window.CONCORD?.game==='table'?window.CONCORD:null;
  const seat=g=>document.querySelector('.seat[data-g="'+g+'"]');
  const child=g=>{try{return seat(g)?.querySelector('iframe')?.contentWindow}catch{return null}};
  const doc=g=>{try{return child(g)?.document}catch{return null}};
  const ag=()=>{try{return child('agora')?.CONCORD?.match?.()}catch{return null}};
  const pieces=()=>{const m=ag()?.players?.[0];return m?{ids:[...m.board,...m.bench].map(x=>x.uid).sort().join(','),board:m.board.map(x=>[x.uid,x.c,x.r]).sort().map(x=>x.join(':')).join(','),round:ag().round}:null};
  const end=()=>{
    clearInterval(timer);timer=null;sid=null;step=null;row.hidden=true;delete row.dataset.active;delete row.dataset.arrival;removeCue();clearReveal();arrivalSeen.clear();arrivalGame=null;readyAt=0;readyGame=null;withLessons=false;last='';refit();
  };
  function clearReveal(){landOff?.();landOff=null;for(const x of document.querySelectorAll('.seat.concord-arrival-reveal'))x.classList.remove('concord-arrival-reveal');try{child('agora')?.CONCORD?.arrivalCue?.clear()}catch{}}
  function reveal(g){clearReveal();seat(g)?.classList.add('concord-arrival-reveal')}
  function blocked(d){return !d || [...d.querySelectorAll('dialog[open],#modal.show,.modal:not([hidden]),#tale.on,#concordAsk,#concordSeal,.at-tip.show,.at-sheet.show,#act.on,[aria-modal=true]:not([hidden])')].some(x=>x.checkVisibility?.()??!!x.getClientRects().length)}
  // The ordinary welcome observes the real game, never opens a card, claims a province or makes a move.
  // It is presentation state for a newly created table only, not a saved campaign flag.
  function arrival(s,lessons=false){
    if(!s||s.watch||!s.games.some(g=>g==='vassalia'||g==='agora'))return;
    end();sid=s.id;base=sources();ahead=false;withLessons=lessons;arrivalRound=s.n;step='arrival';offer.hidden=true;render();timer=setInterval(tick,450);
  }
  function drawArrival(){
    const g=focused?.(),d=doc(g),se=seat(g),ready=!!d&&!!se&&!se.hidden&&!se.inert&&!se.querySelector('.veil:not(.out)')&&!document.querySelector('#cover:not(.out),#goals:not(.out)')&&!!child(g)?.CONCORD?.dressed;
    const pending=g==='agora'&&(!ag()||!!ag()?.pending?.length||!!child(g)?.CONCORD?.busy?.()||!!d?.documentElement.matches('[data-arriving],[data-ascending]'));
    const canShow=ready&&!pending&&!blocked(d)&&!arrivalSeen.has(g)&&['vassalia','agora'].includes(g);
    if(!canShow){readyAt=0;readyGame=null}
    else if(readyGame!==g){readyAt=performance.now();readyGame=g}
    // The original court tips appear just after an adviser is chosen. Wait for
    // them rather than stacking a second introductory panel above them.
    const show=canShow&&(g!=='agora'||performance.now()-readyAt>=800);
    if(row.hidden===show){row.hidden=!show;if(show)row.dataset.active='true';else delete row.dataset.active;refit()}
    if(!show){clearReveal();removeCue();delete row.dataset.arrival;delete row.dataset.active;arrivalGame=null;last='';return}
    const isLand=g==='vassalia',name=isLand?'Vassalia':'Agora';
    if(arrivalGame!==g){
      arrivalGame=g;reveal(g);
      if(!isLand)child(g)?.CONCORD?.arrivalCue?.begin();
      else{const onHint=e=>{if(e.target.closest?.('#hintBtn'))setTimeout(()=>{if(step==='arrival'&&arrivalGame===g)dismissArrival()},0)};d.addEventListener('click',onHint,true);landOff=()=>d.removeEventListener('click',onHint,true)}
    }
    if(!isLand&&child(g)?.CONCORD?.arrivalCue?.used?.())return dismissArrival();
    row.dataset.arrival=g;
    const cue=!isLand?child(g)?.CONCORD?.arrivalCue?.info():null;
    const ur=arrivalRound===1;
    const copy=isLand?(ur?'Grow your realm; finish with the most points. Tap free Hint to ask your council.':'Grow your realm; finish with the most points. Tap free Hint for a move.'):
      cue?.text || 'Be the last keeper standing. Buy a champion; matching traits strengthen your team.';
    const key=g+'|'+copy;
    if(last!==key){
      row.querySelector('.stepsGlyph').innerHTML=art(isLand?'land':'court');
      const p=row.querySelector('p');p.innerHTML='<strong></strong><span></span>';p.firstChild.textContent='Welcome to '+name;p.lastChild.textContent=copy;
      const b=row.querySelector('.stepNext');b.textContent=withLessons?'Next':'Explore';b.dataset.to='arrival-next';last=key;
    }
    // Never auto-select: mark an existing enabled control, if it is already visible.
    if(isLand)mark(g,['#hintBtn']);else if(cue){removeCue();child(g)?.CONCORD?.arrivalCue?.paint()}else mark(g,['button[data-tier][data-i]:not([disabled])','#traits'])
  }
  function dismissArrival(){
    if(arrivalGame)arrivalSeen.add(arrivalGame);clearReveal();removeCue();delete row.dataset.arrival;arrivalGame=null;last='';
    if(withLessons){withLessons=false;row.dataset.active='true';enter('land');return}
    const games=[...document.querySelectorAll('.seat')].map(x=>x.dataset.g).filter(g=>g==='vassalia'||g==='agora');
    if(games.every(g=>arrivalSeen.has(g)))return end();
    row.hidden=true;delete row.dataset.active;refit();render();
  }
  function removeCue(){for(const e of targets)e.classList.remove('concord-first-target');targets=[]}
  function mark(g,selectors){
    const d=doc(g),s=seat(g);if(!d||!s||s.hidden){removeCue();return}
    try{
      if(!styleDocs.has(d)){const style=d.createElement('style');style.textContent='.concord-first-target{outline:2px solid #f1cc8b!important;outline-offset:2px!important;box-shadow:0 0 0 2px #382917,0 0 12px #c88a3d!important;scroll-margin:8px}';d.head?.append(style);styleDocs.add(d)}
      const visible=e=>{const r=e.getBoundingClientRect();return r.width>3&&r.height>3&&r.bottom>0&&r.top<d.defaultView.innerHeight&&r.right>0&&r.left<d.defaultView.innerWidth&&!e.hidden&&!e.disabled&&(e.checkVisibility?.()??true)};
      const found=selectors.flatMap(q=>[...d.querySelectorAll(q)]).filter(visible).slice(0,4);
      if(found.length===targets.length&&found.every((e,i)=>e===targets[i]))return;removeCue();for(const e of found)e.classList.add('concord-first-target');targets=found;
    }catch{}
  }
  const letter=(game,type)=>C()?.letters(game)?.find(e=>e.type===type&&e.n>(base?.[game]||0));
  const sources=()=>({vassalia:C()?.letters('vassalia')?.at(-1)?.n||0,agora:C()?.letters('agora')?.at(-1)?.n||0});
  const active=()=>step&&sid===C()?.session;
  function enter(s){step=s;seen=pieces();last='';render()}
  function launch(s){
    if(!s||s.n!==1||!s.games.includes('agora')||!s.games.includes('vassalia')||s.watch)return;
    face('vassalia');arrival(s,true);
  }
  function tick(){
    if(!active())return end();
    if(step==='arrival')return render();
    if(step==='land'&&letter('vassalia','settled'))return enter('caravan');
    const now=pieces();
    if(step==='court'&&seen&&now&&now.ids!==seen.ids)return enter('move');
    if(step==='move'&&seen&&now&&now.board!==seen.board)return enter('trait');
    if(step==='fight'&&(letter('agora','round')||now&&seen&&now.round>seen.round))return enter('gain');
    render();
  }
  function render(){
    if(!active())return;
    if(step==='arrival')return drawArrival();
    const a=seat('agora'),v=seat('vassalia'),landOpen=!v?.hidden,courtOpen=!a?.hidden;
    const relevant=['land','caravan','return','welcome'].includes(step)?v:a;
    const loading=!!document.querySelector('#cover:not(.out)')||!!relevant?.querySelector('.veil:not(.out)');
    if(row.hidden!==loading){row.hidden=loading;refit()}
    if(loading){removeCue();return}

    let copy='',btn='',to=null,q=[];
    switch(step){
      case 'land': copy='Settle a neighbouring province to send gold to Agora.';btn=landOpen?'Later':'Land';to=landOpen?'next':'vassalia';q=['vassalia',['[data-act=claim]','[data-act=hint]','#hintBtn']];break;
      case 'caravan': copy='Your caravan brings gold after Agora’s next round.';btn='Agora';to='court';q=['vassalia',[]];break;
      case 'court': {
        const d=doc('agora'),cards=[...d?.querySelectorAll('button[data-tier][data-i]')||[]],below=cards.length&&cards.every(c=>c.getBoundingClientRect().top>=d.defaultView.innerHeight);
        copy=ag()?.pending?.some(p=>p.kind==='counsel')?'Choose an adviser to open the court.':below?'Scroll to the shop and buy a champion.':'Buy a champion; an empty board place fills automatically.';
btn=courtOpen?'Later':'Agora';to=courtOpen?'next':'agora';q=['agora',['[data-a=buy]','button[data-tier][data-i]:not([disabled])']];break;}
      case 'move': copy='Select a champion, then an open tile to move it.';btn='Next';to='next';q=['agora',['#floor [data-uid]','#floor [data-c][data-r]']];break;
      case 'trait': copy='Champions with matching traits gain bonuses.';btn='Next';to='next';q=['agora',['button[data-bonds]','#traits','.traits']];break;
      case 'fight': copy='Press Fight; your champions battle by themselves.';btn=courtOpen?'Later':'Agora';to=courtOpen?'next':'agora';q=['agora',['[data-a=fight]']];break;
      case 'gain': copy=ahead?'The caravan has arrived: '+ahead+'.':'Land and court share rewards as each takes its turn.';btn=letter('agora','guest')?'Land':'Done';to=letter('agora','guest')?'return':'done';q=['agora',[]];break;
      case 'return': copy='End your turn to welcome the court adviser.';btn=landOpen?'Done':'Land';to=landOpen?'done':'vassalia';q=['vassalia',['#endBtn']];break;
      case 'welcome': copy='Your court adviser now helps the land.';btn='Done';to='done';q=['vassalia',[]];break;

    }
    const current=[step,copy,btn,to].join('|');if(current!==last){row.querySelector('.stepsGlyph').innerHTML=art(step);row.querySelector('p').textContent=copy;const b=row.querySelector('.stepNext');b.textContent=btn;b.dataset.to=to;last=current}
    // Cue only verified controls, and only if there is no modal asking for an answer.
    const d=doc(q[0]);if(d?.querySelector('dialog[open],#modal.show,#tale.on,#concordAsk'))removeCue();else mark(...q);
  }
  row.addEventListener('click',e=>{
    const b=e.target.closest('button');if(!b)return;
    if(b.matches('.stepSkip')||b.dataset.to==='done')return end();
    const to=b.dataset.to;
    if(to==='arrival-next')return dismissArrival();
    if(to==='vassalia'||to==='agora'){face(to);render();return}
    if(to==='court'){face('agora');enter('court');return}
    if(to==='return'){face('vassalia');enter('return');return}
    const i=seq.indexOf(step);if(i<seq.length-1){const n=seq[i+1];if(n==='caravan'&&!letter('vassalia','settled')){face('agora');enter('court')}else enter(n)}
  });
  offer.onclick=e=>{if(e.target.closest('[data-story]')){offer.hidden=true;story();return}if(e.target.closest('[data-start]')){offer.hidden=true;begin()}};
  function showOffer(){offer.hidden=!(pick.n===1&&pick.games.includes('agora')&&pick.games.includes('vassalia'))}
  return {offer:showOffer,hideOffer:()=>{offer.hidden=true},launch,arrival,end,heard(m){
    if(active()&&m.from==='agora'&&m.what?.slip&&/^A caravan from /i.test(m.what.say||'')&&letter('vassalia','settled')){ahead=String(m.what.gain||'Reward received').replace(/[.!?]+$/,'').slice(0,44);if(step==='fight'||step==='gain')enter('gain')}
    const guest=letter('agora','guest');if(active()&&step==='return'&&m.from==='vassalia'&&m.what?.slip&&guest?.name&&String(m.what.say||'').toLowerCase().includes(String(guest.name).toLowerCase()))enter('welcome');

  },revisit(s){if(s.n===1&&s.games.includes('vassalia')&&s.games.includes('agora'))launch(s);else arrival(s)}};
}
