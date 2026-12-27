// The philosophers' cards in Agora, said more plainly: one word, a sign and one line. Point at a card, or tab to it, and a
// carved creature acts the word out over the painting. Everything the card said before, numbers and all, is one press away.
// The words are in link/words.js, what they do for the land in link/guests.js, the films in guide/goals/ (build/sages.js).
// A philosopher who is not in link/words.js keeps the game's own card.
(() => {
  const C = window.CONCORD, SAGES = window.CONCORD_PLAIN?.sages; if (!C?.session || !SAGES) return;
  const line = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`, still = matchMedia('(prefers-reduced-motion:reduce)'), touch = matchMedia('(hover:none)');
  const SIGN = {
    alfarabi: line('<path d="M12 3a9 9 0 1 1-8.600 6.300"/><path d="M12 12 7.500 7.500M3 4.500l.4 4.900 4.900-.6"/><circle cx="12" cy="12" r="1.200"/>'), // the power comes round
    alghazali: line('<path d="M8.500 20v-5.500a4 4 0 0 1 8 0V20" stroke-dasharray="2.200 2"/><circle cx="12.500" cy="6.200" r="2.700" stroke-dasharray="2.200 2"/><path d="M22 13H2.500M6 10l-3.500 3L6 16"/>'), // the spear goes through
    ibnsina: line('<path d="M3 20a9 14 0 0 1 18 0"/><path d="M9.500 20v-4a2.500 2.500 0 0 1 5 0v4"/><circle cx="12" cy="11" r="1.700"/><path d="M1.500 20h21"/>'), // the dome before the blow
  };
  const LAND = {
    alfarabi: line('<ellipse cx="12" cy="8" rx="7.500" ry="3.500"/><path d="M4.500 8v4c0 2 3.400 3.500 7.500 3.500s7.500-1.500 7.500-3.500V8M4.500 12v4c0 2 3.400 3.500 7.500 3.500s7.500-1.500 7.500-3.500v-4"/>'), // coin
    alghazali: line('<path d="M3 20V9h3V6h3v3h2V6h2v3h2V6h3v3h3v11zM3 14h18M10 20v-6M15 14V9.500"/>'), // wall
    ibnsina: line('<circle cx="14.500" cy="5.500" r="2.500"/><path d="M10.500 20v-5l-1-1 1.500-4h7l1 4-1.500 1v5M8.500 3.500V20M2.500 12h4M4.500 9.500 2 12l2.500 2.500"/>'), // a soldier come back
  };
  const land = id => { const G = C.match?.(), g = C.GUESTS?.[id]; return G && g && !G.setup?.lesson && !G.players[0].counsel.length && C.others().includes('vassalia') && !C.standing('vassalia')?.over ? g.does : ''; };

  function card(el) {
    const id = el.querySelector('[data-i]')?.dataset.i, s = SAGES[id], words = el.querySelector('.sage-words'); el.dataset.plain = s ? id : ''; if (!s || !words) return;
    const full = document.createElement('details'), n = C.kinds?.(s.kind) || 0, does = land(id), name = words.querySelector('h3'); full.className = 'sage-full'; full.innerHTML = '<summary>In full</summary>';
    for (const e of [...words.children]) if (e !== name) full.append(e);
    words.insertAdjacentHTML('beforeend', `<div class="sage-word">${SIGN[id]}<strong></strong></div><p class="sage-line"></p>${el.classList.contains('fits') ? '<p class="sage-suits"></p>' : ''}${does ? `<p class="sage-land">${LAND[id]}<span><b>In Vassalia:</b> <span></span></span></p>` : ''}`);
    words.append(full); words.querySelector('.sage-word strong').textContent = s.word; words.querySelector('.sage-line').textContent = s.line;
    if (does) words.querySelector('.sage-land span span').textContent = does;
    const suits = words.querySelector('.sage-suits'); if (suits) suits.textContent = n > 1 ? `Suits your team: you have ${n} ${s.many}` : 'Suits your team';
    full.addEventListener('click', e => e.stopPropagation()); // a click anywhere else on the card invites him

    const film = new URL(`guide/goals/${s.film}`, C.base).href, v = document.createElement('video'); Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'none', poster: film + '.webp' }); v.setAttribute('aria-hidden', 'true'); el.querySelector('.sage-art').append(v);
    const on = () => { el.classList.add('acting'); if (still.matches) return; if (!v.src) v.src = film + '.webm'; v.play().catch(() => {}); }, off = () => { el.classList.remove('acting'); v.pause(); };
    if (touch.matches) new IntersectionObserver(l => (l.at(-1).intersectionRatio > .8 ? setTimeout(() => el.isConnected && on(), 1600) : off()), { threshold: [0, .8, 1] }).observe(el);
    else { el.addEventListener('pointerenter', on); el.addEventListener('pointerleave', () => { if (!el.contains(document.activeElement) || !document.activeElement.matches(':focus-visible')) off(); }); }
    el.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) on(); }); el.addEventListener('focusout', off);
  }
  // the small panel beside the board, while you are still deciding
  function small(box) {
    const s = SAGES[box.dataset.counsel || box.querySelector('[data-preview][aria-pressed=true]')?.dataset.preview], t = box.querySelector('.teaching'), p = t?.querySelector(':scope>p'), more = t?.querySelector('details'); if (!s || !p || !more || t.dataset.plain) return;
    t.dataset.plain = ''; more.querySelector('summary').textContent = 'In full'; more.querySelector('summary').after(p);
    const q = document.createElement('p'); q.className = 'sage-short'; q.innerHTML = '<strong></strong> <span></span>'; q.firstChild.textContent = s.word + '.'; q.lastChild.textContent = s.line; more.before(q);
    const does = !box.dataset.counsel && land(box.querySelector('[data-preview][aria-pressed=true]')?.dataset.preview); if (does) { const l = document.createElement('p'); l.className = 'sage-land'; l.innerHTML = '<span><b>In Vassalia:</b> <span></span></span>'; l.querySelector('span span').textContent = does; more.before(l); }
  }
  addEventListener('DOMContentLoaded', () => {
    document.head.append(Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL('link/sages.css', C.base).href }));
    const look = () => { for (const el of document.querySelectorAll('.sage:not([data-plain])')) card(el); const b = document.getElementById('council'); if (b && !b.hidden) small(b); };
    // watched, not timed, so a card is never seen in its old words
    for (const id of ['box', 'council']) { const e = document.getElementById(id); if (e) new MutationObserver(look).observe(e, { childList: true, subtree: id === 'box' }); } look();
  });
})();
