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
    #concordMeet{position:fixed;left:50%;top:84px;z-index:2147482500;transform:translateX(-50%);box-sizing:border-box;width:min(92vw,440px);padding:14px 20px 12px;display:grid;grid-template-columns:44px 1fr;gap:2px 16px;align-items:center;color:#f6e6c8;
    background:linear-gradient(#0c2230,#0b4256);border:1px solid #5da9bd;border-radius:3px;box-shadow:0 16px 40px #000b;font:18px/1.3 ConcordText,"Gill Sans",sans-serif;animation:cmIn .5s cubic-bezier(.2,.8,.2,1)}
    #concordMeet svg{width:44px;height:64px;grid-row:1/3}#concordMeet .sea{animation:cmSea 3.2s ease-in-out infinite alternate}
    #concordMeet b{display:block;font-weight:500;font-size:21px;color:#fff3da}#concordMeet p{margin:0;font-size:18px}
    #concordMeet div{grid-column:1/3;display:flex;justify-content:flex-end;gap:6px;margin-top:4px}
    #concordMeet button{all:unset;box-sizing:border-box;cursor:pointer;min-height:40px;padding:8px 14px;border-radius:3px;color:#9fe3f3;font:inherit}#concordMeet button.go{background:#d8b288;color:#24140b}#concordMeet button.now{background:#d8b288;color:#24140b}#concordMeet button[hidden]{display:none}
    #concordMeet button:hover{filter:brightness(1.15);text-decoration:underline}#concordMeet button:focus-visible{outline:3px solid #7fd0e6;outline-offset:2px}
    @keyframes cmIn{from{opacity:0;transform:translate(-50%,-16px)}}@keyframes cmSea{from{transform:translateY(3px)}}
    @media (prefers-reduced-motion:reduce){#concordMeet,#concordMeet .sea{animation:none}}`;
  // a tide staff: a notched pole, the water at its foot, and the mark it is coming up to
  const STAFF = '<svg viewBox="0 0 44 64" aria-hidden="true"><path d="M19 4h6v56h-6z" fill="#d8b288"/><path d="M25 12h7M25 20h4M25 28h7M25 36h4M25 44h7" stroke="#d8b288" stroke-width="2"/><path d="M4 20h15" stroke="#e8a24a" stroke-width="3"/><g class="sea"><path d="M0 44q5.5-5 11 0t11 0 11 0 11 0v20H0z" fill="#2e93b0" fill-opacity=".85"/><path d="M0 44q5.5-5 11 0t11 0 11 0 11 0" fill="none" stroke="#c9f1ff" stroke-width="2"/></g></svg>';
  const face = () => { if (!joined()) return; const i = (C.session_()?.games || []).indexOf(OTHER); if (i >= 0) C.ring({ key: 'Digit' + (i + 1) }); };
  function show(title, line, skip, leave, here = false) { // here: the other game has nothing left to go to
    if (!el) {
      if (!document.getElementById('concordMeetCss')) document.head.appendChild(Object.assign(document.createElement('style'), { id: 'concordMeetCss', textContent: css }));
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
