// The meeting points. Vassalia and Agora may drift apart, and meet each time Agora's tide rises: whichever gets there first
// waits for the other, the flood comes, and both go on. Three a session at most.
//   Agora is there when it reaches the stage. It can still shop and arrange its board: only the fight waits.
//   Vassalia is there when the turn below is about to begin. The rivals have moved, and the dice wait.
// Nobody is ever stuck. The wait ends by itself if the other game is over, shut, or not in this session, and it can always
// be waved away. A meeting that has been waved away, or that a game has already gone past, is not asked for again.
(() => {
  const C = window.CONCORD, OTHER = { vassalia: 'agora', agora: 'vassalia' }[C.game]; if (!C.session || !OTHER) return;
  const NAMES = { vassalia: 'Vassalia', agora: 'Agora' };
  // the turn that begins with the tide of stages 2, 3 and 4: turns 3, 5 and 7 of 7, or 4, 7 and 10 of 10
  const turnFor = (stage, of) => { const n = stage >= 2 && stage <= 4 ? 1 + Math.round(of * (stage - 1) * 2 / 7) : 0; return n <= of ? n : 0; };

  // Is the other window open? Each game holds a lock for as long as its page lives, and the browser lets go of it however the
  // page ends. A timer would not do: browsers slow the timers of a covered window until it looks shut.
  const lock = g => `concord.${C.session}.${g}`, locks = navigator.locks;
  let there = false;
  locks?.request(lock(C.game), () => new Promise(() => {})).catch(() => {});
  const look = async () => {
    const st = C.standing(OTHER);
    try { there = locks ? (await locks.query()).held.some(l => l.name === lock(OTHER)) : !!st && Date.now() - st.at < 120000; } catch { there = false; }
    return there;
  };
  const joined = () => { const st = C.standing(OTHER); return there && C.others().includes(OTHER) && !!st && !st.over && !st.sealed; };

  // ---------- the plate: a strip with the wait on it, shown only once you have asked to go on ----------
  let el = null, shown = null;
  const css = `@font-face{font-family:ConcordText;src:url(${C.base || ''}shell/fonts/alegreya-sans-latin-500-normal.woff2) format("woff2")}
    /* This exact waiting state carries a longer label than Fight. Keep the two words within the actual carved plaque, not its guardians. */
    html body.court #game #shopbar button.btn[data-a=fight][data-concord-handoff=waiting],
    html[data-nocturne] body.court:has(#arena3d.planning) #game #shopbar button.btn[data-a=fight][data-concord-handoff=waiting]{
      white-space:normal!important;text-align:center!important;text-wrap:balance;line-height:1.05!important;
      padding-inline:clamp(12px,14%,24px)!important;padding-block:8px 2px!important;min-height:44px!important;
      font-size:clamp(11px,1.42dvh,14px)!important;letter-spacing:.012em!important;
    }
    /* The outer phone's native row can be 35px. Grow only the waiting row,
       taking space from the tall shop cards below; keep reserve buttons above,
       native grid, board, and hit areas separate. */
    @media(aspect-ratio<1){
      html[data-nocturne] body.court:has(#arena3d.planning) #game:has(#shopbar [data-concord-handoff=waiting]){
        --cm-row:max(44px,var(--row));
      }
      html[data-nocturne] body.court:has(#arena3d.planning) #game #shopbar:has([data-concord-handoff=waiting]){
        height:var(--cm-row);bottom:calc(var(--dock) - var(--reserve) - var(--cm-row) - 3px);
      }
      html[data-nocturne] body.court:has(#arena3d.planning) #game:has(#shopbar [data-concord-handoff=waiting]) #shop{
        height:calc(var(--dock) - var(--pad) - var(--reserve) - var(--cm-row) - 4px);
      }
    }
    /* The tide is a small engraved object and a readable choice, not a blue notice. Reuse the current stone and its metal. */
    html body #concordMeet{position:fixed;left:50%;top:84px;z-index:2147482500;transform:translateX(-50%);box-sizing:border-box;width:min(94vw,440px);padding:12px 15px;display:grid;grid-template-columns:52px minmax(0,1fr);gap:3px 12px;align-items:center;color:var(--l-letter,#f2e5ca);
    background:linear-gradient(152deg,rgba(var(--l-shade,19,23,26),.78),rgba(var(--l-shade,19,23,26),.94)),var(--l-slab,linear-gradient(#383731,#171a1b)) 0 0/360px;border:1px solid var(--l-metal,#9c8058);border-radius:3px;box-shadow:inset 0 0 0 3px #11151a, inset 0 0 0 4px #ad94613f,0 12px 32px #000a;font:500 17px/1.25 ConcordText,"Gill Sans",sans-serif;animation:cmIn .4s cubic-bezier(.2,.8,.2,1)}
    #concordMeet > svg{display:block;width:52px;height:70px;grid-row:1/3;align-self:center;overflow:visible;filter:drop-shadow(1px 2px 2px #0009)}
    #concordMeet .sea{animation:cmSea 3.6s ease-in-out infinite alternate}
    html body #concordMeet > b{display:block;min-width:0;font:600 20px/1.15 var(--l-cap,Georgia,serif);color:var(--l-shine,#f0d9a8);text-shadow:0 1px 2px #000b;overflow-wrap:anywhere}
    html body #concordMeet > p{min-width:0;margin:0;font:500 17px/1.25 ConcordText,"Gill Sans",sans-serif;overflow-wrap:anywhere}
    html body #concordMeet > div{grid-column:1/3;display:flex;justify-content:flex-end;flex-wrap:wrap;gap:7px;margin-top:7px;min-width:0}
    html body #concordMeet > div > button{all:unset;box-sizing:border-box;display:flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;max-width:100%;padding:6px 14px!important;cursor:pointer;color:var(--l-shine,#eed6ab);font:600 16px/1.1 ConcordText,"Gill Sans",sans-serif;text-align:center;white-space:normal;overflow-wrap:anywhere;border:1px solid #93794f;border-radius:2px;background:linear-gradient(180deg,#373530,#1b1a18);box-shadow:inset 0 0 0 2px #191a1b,inset 0 0 0 3px #b8996459;text-shadow:0 1px 1px #000d}
    html body #concordMeet > div > button.go,html body #concordMeet > div > button.now{background:linear-gradient(155deg,#c5a16a 0%,#cbb58e 46%,#94754b 100%);color:#20170f;border-color:#bfa276;box-shadow:inset 0 0 0 2px #372c20,inset 0 0 0 3px #ddc59b;text-shadow:0 1px 0 #f5dfa388}
    html body #concordMeet > div > button[hidden]{display:none}
    html body #concordMeet > div > button:hover{filter:brightness(1.1)}
    html body #concordMeet > div > button:focus-visible{outline:3px solid #f0d39e;outline-offset:2px}
    @media(max-width:440px){html body #concordMeet{grid-template-columns:46px minmax(0,1fr);gap:3px 9px;padding:10px 12px}#concordMeet > svg{width:46px;height:62px}html body #concordMeet > b{font-size:18px}html body #concordMeet > p{font-size:16px}}
    @keyframes cmIn{from{opacity:0;transform:translate(-50%,-16px)}}@keyframes cmSea{from{transform:translateY(.8px)}}
    @media (prefers-reduced-motion:reduce){html body #concordMeet,html body #concordMeet[data-clear],#concordMeet .sea{animation:none}}`;
  // The original notched tide staff, redrawn as a cast-bronze seal on lapis.
  // The dark cuts and burnished edges echo the shared brass boats/wave engraving.
  const STAFF = `<svg viewBox="0 0 58 78" aria-hidden="true" focusable="false">
    <defs>
      <linearGradient id="cmBronze" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#7c603d"/><stop offset=".27" stop-color="#d4b180"/><stop offset=".53" stop-color="#80613c"/><stop offset=".82" stop-color="#c4a275"/><stop offset="1" stop-color="#50412d"/></linearGradient>
      <linearGradient id="cmLapis" x1="0" y1="0" x2="0.9" y2="1"><stop stop-color="#3e5253"/><stop offset=".46" stop-color="#263a40"/><stop offset="1" stop-color="#141b1e"/></linearGradient>
      <linearGradient id="cmStaff" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#483723"/><stop offset=".36" stop-color="#b08e60"/><stop offset=".6" stop-color="#dfc396"/><stop offset="1" stop-color="#6c5032"/></linearGradient>
      <clipPath id="cmInset"><ellipse cx="29" cy="39" rx="22" ry="31"/></clipPath>
    </defs>
    <ellipse cx="29" cy="39" rx="27" ry="37" fill="#171718" stroke="#221811" stroke-width="1.2"/>
    <ellipse cx="29" cy="39" rx="25.5" ry="35.5" fill="url(#cmBronze)" stroke="#d3b58b" stroke-width=".55"/>
    <ellipse cx="29" cy="39" rx="23.1" ry="32.8" fill="#2b2421" stroke="#554531" stroke-width=".8"/>
    <ellipse cx="29" cy="39" rx="22" ry="31" fill="url(#cmLapis)" stroke="#ac9064" stroke-width=".7"/>
    <g clip-path="url(#cmInset)">
      <path d="M9 21l9-12M6 31L23 8M5 45L32 8M7 56L41 8M10 68L50 13M19 74L52 30M28 75L54 44M40 74l15-21" stroke="#b7a17b" stroke-width=".3" opacity=".14"/>
      <path d="M9 50q8-5 15 0t14 0 13-1V75H7z" fill="#1d2c30" opacity=".76"/>
      <path d="M25 15l4-3 4 3v47l-4 4-4-4z" fill="#1d1815" opacity=".9" transform="translate(1 1)"/>
      <path d="M25 15l4-3 4 3v47l-4 4-4-4z" fill="url(#cmStaff)" stroke="#39291d" stroke-width=".7"/>
      <path d="M27 17v43m4-43v43" fill="none" stroke="#e2cba6" stroke-width=".4" opacity=".62"/>
      <path d="M28 23h5m-5 5h8m-8 6h5m-5 6h8m-8 6h5m-5 6h8m-8 6h5" stroke="#493722" stroke-width=".9" stroke-linecap="round"/>
      <path d="m18 39 7-3-3 3 3 3z" fill="#c2a575" stroke="#2a2119" stroke-width=".6"/>
      <g class="sea" fill="none" stroke-linejoin="round" stroke-linecap="round">
        <path d="M5 49c6-3 10-4 15-1s9 3 15 0 10-4 18-1M5 56c5-3 11-3 16 0s10 3 15 0 11-3 17-1M8 63c4-3 8-4 14-1s9 4 15 1 10-3 14-1" stroke="#10191c" stroke-width="2" transform="translate(0 .65)"/>
        <path d="M5 49c6-3 10-4 15-1s9 3 15 0 10-4 18-1M5 56c5-3 11-3 16 0s10 3 15 0 11-3 17-1M8 63c4-3 8-4 14-1s9 4 15 1 10-3 14-1" stroke="#ba9d6e" stroke-width="1.15"/>
        <path d="M10 52l5-.9m26 .4 4-.9m-24 9 5 1m14 5 5-1" stroke="#e5c894" stroke-width=".55" opacity=".66"/>
      </g>
    </g>
    <path d="M13 14l2 2M19 7l1 3M40 7l-1 3M46 14l-2 2M7 28l3 1M48 29l3-1M7 49l3-1M48 48l3 1M13 64l2-2M19 71l1-3M40 71l-1-3M46 64l-2-2" stroke="#473321" stroke-width=".85" stroke-linecap="round" opacity=".8"/>
  </svg>`;
  // Styles must already be installed when the planning cue appears, not
  // only once the player opens the plate. Mark this bespoke art as a native
  // shared UI sheet so Agora's own recolour pass cannot strip its padding.
  const dress = () => {
    if (document.getElementById('concordMeetCss') || !document.head) return;
    const style = Object.assign(document.createElement('style'), { id: 'concordMeetCss', textContent: css });
    style.dataset.uiStyle = ''; document.head.appendChild(style);
  };
  dress(); if (!document.head) addEventListener('DOMContentLoaded', dress, { once: true });
  const face = () => { if (!joined()) return; const i = (C.session_()?.games || []).indexOf(OTHER); if (i >= 0) C.ring({ key: 'Digit' + (i + 1) }); };
  function show(title, line, skip, leave, here = false) { // here: the other game has nothing left to go to
    if (!el) {
      dress();
      el = document.body.appendChild(Object.assign(document.createElement('section'), { id: 'concordMeet' })); el.setAttribute('role', 'status');
      const framed = window.parent !== window && !window.parent.CONCORD_ALONE; // in windows of their own a page may not bring another forward, so it does not offer to
      el.innerHTML = `${STAFF}<b></b><p></p><div><button class="skip"></button>${framed ? `<button class="go">Go to ${NAMES[OTHER]}</button>` : ''}</div>`;
      el.querySelector('.go')?.addEventListener('click', face);
      el.querySelector('.skip').addEventListener('click', () => { const f = shown?.leave; hide(); f?.(); });
      for (const k of ['pointerdown', 'mousedown', 'touchstart', 'click', 'wheel']) el.addEventListener(k, e => e.stopPropagation(), { passive: true });
      el.addEventListener('keydown', e => { if (e.key !== 'Tab') e.stopPropagation(); });
      if (!here) C.ring({ slip: 1, say: `${NAMES[C.game]} waits for the tide`, gain: `Your move in ${NAMES[OTHER]}`, art: 'wave' });
      else C.ring({ slip: 1, say: title, gain: `Your turn in ${NAMES[C.game]}`, art: 'laurel' });
    }
    const put = (q, t) => { const e = el.querySelector(q); if (e.textContent !== t) e.textContent = t; };
    const go = el.querySelector('.go'); if (go) go.hidden = here || !joined(); el.querySelector('.skip').classList.toggle('now', here);
    shown = { leave }; put('b', title); put('p', line); put('.skip', skip);
  }
  function hide() { el?.remove(); el = null; shown = null; }

  C.meet = { turnFor, look, joined, show, hide, shown: () => !!shown };
  look(); setInterval(look, 1500);
})();
