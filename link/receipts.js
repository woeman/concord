// Concord's presentation receipts. Only called at actual reward application sites.
// Stored separately from game rules; a reload restores the receipt, never replays its animation.
(() => {
  const C=window.CONCORD, key='concord.'+C.session+'.ui.receipts.'+C.game+'.v1';
  const read=()=>{try{return JSON.parse(localStorage.getItem(key)||'[]')}catch{return []}};
  let rows=read(); if(!Array.isArray(rows))rows=[];
  const meta=(x,target='all')=> x?.e?.from&&Number.isInteger(x.e.n)&&x.e.n>0&&x.link?.id?
    {key:x.e.from+':'+x.e.n+':'+x.link.id,from:x.e.from,n:x.e.n,target,round:x.round??null}:null;
  function record(s){
    const m=s.receipt;if(!m||!s.gain)return false;
    if(rows.some(r=>r.key===m.key))return false;
    rows=[...rows,{...m,say:s.say,gain:s.gain,art:s.art}].slice(-40);
    try{localStorage.setItem(key,JSON.stringify(rows))}catch{}
    dispatchEvent(new CustomEvent('concord-receipt-recorded'));return true;
  }
  const visible=e=>{const r=e?.getBoundingClientRect();return r&&r.width>0&&r.height>0&&r.right>0&&r.left<innerWidth&&r.bottom>0&&r.top<innerHeight&&getComputedStyle(e).visibility!=='hidden'};
  const destination=s=>s.receipt&&([...document.querySelectorAll('[data-receipt-target]')].find(e=>e.dataset.receiptTarget===s.receipt.target&&visible(e))||
    [...document.querySelectorAll('[data-receipt-target="all"]')].find(visible));
  function fly(s,el){
    if(!s.receipt||document.hidden)return;
    const target=destination(s);if(!target)return;
    target.classList.add('concord-receipt-arrived');setTimeout(()=>target.classList.remove('concord-receipt-arrived'),550);
    if(el.dataset.clear==='wait'||+getComputedStyle(el).opacity<.5||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
    const svg=el.querySelector('svg');if(!svg)return;
    const a=svg.getBoundingClientRect(),b=target.getBoundingClientRect(),seal=svg.cloneNode(true);
    seal.setAttribute('aria-hidden','true');seal.classList.add('concord-receipt-flight');
    Object.assign(seal.style,{position:'fixed',left:a.left+'px',top:a.top+'px',width:a.width+'px',height:a.height+'px',zIndex:2147483001,pointerEvents:'none',fill:'none',stroke:'#caa16b',strokeWidth:1.7,filter:'drop-shadow(0 1px 3px #21190d)'});
    document.body.append(seal);
    const x=b.left+b.width/2-a.left-a.width/2,y=b.top+b.height/2-a.top-a.height/2;
    const anim=seal.animate([{transform:'translate(0,0) scale(1)',opacity:1},{transform:'translate('+x+'px,'+y+'px) scale(.55)',opacity:0.25}],{duration:460,easing:'cubic-bezier(.2,.7,.4,1)'});
    anim.finished.catch(()=>{}).finally(()=>seal.remove());setTimeout(()=>seal.remove(),700);
  }
  document.head.appendChild(Object.assign(document.createElement('style'),{textContent:'.concord-receipt-arrived{outline:1px solid #e2bc74!important;outline-offset:1px}#concordSlip[data-receipt="1"]{font-size:14px;padding:6px 10px;gap:7px}#concordSlip[data-receipt="1"] b{font-size:12px}#concordSlip[data-receipt="1"] svg{width:22px;height:22px}'}));
  C.receipts={meta,record,fly,ready:s=>!!destination(s),rows:()=>rows.map(r=>({...r}))};
})();
