// The slip: a small strip of paper that slides in when something crosses over from another game. It never takes a click,
// never stops play, and waits its turn if two arrive together. Every game shows the same one, so it reads as Concord's voice.
(() => {
  const ART = { // drawn in ink, one stroke width
    camel: '<path d="M3 19c1-5 2-7 4-8 1-3 3-3 4 0 1-3 3-3 4 0 2 0 3-1 3-4l1-2 3 1-2 1c0 5-2 8-5 8v4M7 14v5M11 15v4"/>',
    scales: '<path d="M12 4v16M8 20h8M5 7h14M5 7l-3 6h6zM19 7l-3 6h6z"/>',
    spear: '<path d="M4 20L18 6M15 4l5-1-1 5zM5 12c3 0 7 3 7 7"/>',
    bundle: '<path d="M5 11c-2 4 0 9 7 9s9-5 7-9c-3-3-11-3-14 0zM9 9l-2-4 5 2 5-2-2 4M8 14c3 2 5 2 8 0"/>',
    map: '<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/>',
    laurel: '<path d="M12 20C5 18 4 11 6 5M12 20c7-2 8-9 6-15M6 9L3 8M6 13l-3 1M8 16l-3 2M18 9l3-1M18 13l3 1M16 16l3 2"/>',
    // Weathered bronze oil lamp: shallow hammered bowl, loop handle,
    // long wick spout and three faint incised bands. Same reward symbol.
    lamp: '<g stroke-linejoin="round" stroke-linecap="round"><path d="M3.8 11.2C2 10.5 1.7 8.8 3 8c1.6-1 3.1.4 3.7 2.5M4.2 11.5c3.3-2.1 7.6-2.3 11.3-.5l4.6-1.3 1.6 1.2-4.8 5.1c-2 1.4-4.1 2.1-6.8 2.1-3.3 0-5.4-1.8-7.2-4.7z" fill="currentColor" fill-opacity=".10" stroke-width="1.15"/><path d="M4 12.5h12.8l3.8-1.6M5.6 14.6c3.2 1.3 7.2 1.3 10.3 0M7.2 16.3c2.1.6 4.6.6 6.5 0M9 18v1.5l-3 .8h9l-2.4-.8V18" stroke-width=".8" fill="none"/><path d="M19.1 8.6c-1.8-.6-2-2.3-.7-3.7.7-.7 1.2-1.2 1.5-2.6 1.7 1.5 2.7 3.8 1.6 5.3-.5.8-1.4 1-2.4 1Z" fill="currentColor" fill-opacity=".22" stroke-width=".95"/><path d="M19.7 7.7c-.5-.8 0-1.7.5-2.2" stroke-width=".65" fill="none"/></g>',
    wave: '<path d="M2 8c4-4 6-4 10 0s7 3 10-1M2 13c3-2 5-3 9 0s8 4 11 0M3 18c3-3 6-3 9 0s6 3 9 0M5 5l2-1m10 6 2-1M9 21h5"/>',
    boat: '<path d="M3 15h18l-3 5H6zM12 15V3M12 4c5 2 7 5 7 9h-7M12 6c-4 2-6 4-6 7h6"/>',
    chair: '<path d="M5 21V3l3-1 2 2v8h8l1-3h2v12M5 15h16M9 15v6m8-6v6M5 6h5M5 9h5M16 12h3M4 21h6m6 0h6"/>',
    crown: '<path d="M4 18L3 7l5 4 4-7 4 7 5-4-1 11zM4 21h16"/>',
    bow: '<path d="M6 3c8 2 12 8 13 15M6 3l13 15M3 20l11-11M3 20l4-1M3 20l1-4"/>',
    seal: '<circle cx="12" cy="12" r="8"/><path d="M12 7v10M7 12h10"/>',
  };
  const css = `@font-face{font-family:ConcordText;src:url(${window.CONCORD.base || ''}shell/fonts/alegreya-sans-latin-500-normal.woff2) format("woff2")}
  #concordSlip{position:fixed;left:50%;top:max(12px,env(safe-area-inset-top));z-index:2147483000;transform:translate(-50%,-140%);pointer-events:none;display:flex;align-items:center;gap:12px;
    max-width:min(92vw,460px);padding:9px 20px 10px 14px;color:#2b2015;background:linear-gradient(180deg,#eadcb8,#d9c596);border:1px solid #8a6d3a;border-radius:2px;
    box-shadow:0 1px 0 #fff6 inset,0 14px 34px #000a;font:500 18px/1.25 ConcordText,"Gill Sans",sans-serif;opacity:0;transition:transform .55s cubic-bezier(.2,.8,.2,1),opacity .35s}
  #concordSlip.in{transform:translate(-50%,0);opacity:1}
  body:has(#concordAsk) #concordSlip,#concordSlip.away{opacity:0}
  #concordSlip svg{flex:none;width:28px;height:28px;fill:none;stroke:#6d3a22;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
  #concordSlip b{display:block;font-weight:500;color:#7a3218;font-size:16px}
  @media (prefers-reduced-motion:reduce){#concordSlip{transition:opacity .2s;transform:translate(-50%,0)}}`;
  // while the question is up, or a page of the game's own that wants an answer (C.busy), a slip fades out, and is read afterwards
  const asked = () => !!document.getElementById('concordAsk') || !!window.CONCORD.busy?.(), away = () => el.classList.toggle('away', asked());
  let el, busy = false; const queue = [];
  const next = () => {
    const s = queue.shift(); if (!s) { busy = false; return; }
    busy = true;
    // A receipt arrives in the visible planning UI; if combat temporarily hides that UI, wait without obstructing it.
    if(s.receipt && window.CONCORD.receipts && !window.CONCORD.receipts.ready(s) && (s.waitTarget||0)<30000){s.waitTarget=(s.waitTarget||0)+300;queue.unshift(s);return void setTimeout(next,300)}
    if (!el) { document.head.appendChild(Object.assign(document.createElement('style'), { textContent: css })); el = document.body.appendChild(Object.assign(document.createElement('div'), { id: 'concordSlip' })); el.setAttribute('role', 'status'); }
    el.dataset.receipt=s.receipt?'1':'0'; el.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true">${ART[s.art] || ART.seal}</svg><span><span></span><b></b></span>`;
    el.querySelector('span span').textContent = s.say; el.querySelector('b').textContent = s.gain || '';
    away(); void el.offsetWidth; el.classList.add('in');
    // with no open ground to stand on (link/clear.js) it waits, up to half a minute, and is read once there is
    let left = s.receipt ? 1500 : queue.length ? 1900 : 3300, held = s.receipt ? 1500 : 30000; const go = () => { away(); if (asked()) return void setTimeout(go, 300); if (el.dataset.clear === 'wait' && held > 0) { held -= 300; return void setTimeout(go, 300); } if (left > 0) { left -= 300; return void setTimeout(go, 300); } window.CONCORD.receipts?.fly(s,el); el.classList.remove('in'); setTimeout(next, 420); }; go();
  };
  window.CONCORD.slip = (say, gain = '', art = 'seal', receipt = null) => { const s={say,gain,art,receipt}; if(receipt && window.CONCORD.receipts?.record(s)===false)return; window.CONCORD.ring?.({ slip: 1, say, gain, art }); queue.push(s); if (queue.length > 4) queue.splice(0, queue.length - 4); if (!busy) { busy = true; (window.CONCORD.lifted || (f => f()))(next); } }; // behind the cover it waits to be seen (link/ready.js)
  window.CONCORD.ART = ART;
})();
