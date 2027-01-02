// What you are here to do, shown before it is said. When a match begins, a carved scene stands over each window and plays for
// about five seconds: the map fills, the rivals sink back into the stone, the line holds. Then a falcon carries one real thing
// from one window to another, and the stone fades off the games, which have been loading underneath all along.
// Any click or key goes on to the next, and Skip goes straight to the match. A player who has seen a scene before gets them all
// at once. The films are made by build/ (NOTES.md). The words are in link/words.js.
const PLAIN = window.CONCORD_PLAIN, at = f => new URL(f, import.meta.url).href, film = (g, n) => at({ vassalia: `take-${n}`, agora: 'outlast', yew: 'hold' }[g]);

export function makeGoals({ GAMES, get, put, esc, calm, falcon, row, frames }) {
  let el = null, end = null, ready = null;
  const video = (g, n) => { const v = document.createElement('video'); Object.assign(v, { muted: true, playsInline: true, preload: 'auto' }); if (g === 'vassalia' && n >= 7) v.poster = at(`../../shell/cover/${n === 7 ? '7.svg' : n + '-lit.webp'}`); else Object.assign(v, { src: film(g, n) + '.webm', poster: film(g, n) + '.webp' }); v.tabIndex = -1; return v; };
  // Called while the brief is up, so the films are here before they are wanted.
  function prepare(games, n) { ready = { key: games + n, films: Object.fromEntries(games.map(g => [g, video(g, n)])) }; }

  // box(g) says where that game's window sits, as [left, top, width, height], or nothing if it is not on the page.
  function play({ games, n, box, again = false }) {
    end?.(); const seen = get('concord.goals', []), films = ready?.key === games + n ? ready.films : Object.fromEntries(games.map(g => [g, video(g, n)])); ready = null;
    const together = !again && games.every(g => seen.includes(g)); put('concord.goals', [...new Set([...seen, ...games])]);
    el = document.createElement('section'); el.id = 'goals'; el.setAttribute('aria-label', 'What you are here to do');
    const panel = {}; for (const g of games) {
      const w = PLAIN.goals[g], p = panel[g] = document.createElement('article'); p.dataset.g = g;
      p.innerHTML = `<div class="told"><h2>${esc(w.verb)}</h2><p>${esc(w.line)}</p>${w.live && games.length > 1 ? `<p class="live">${esc(w.live)}</p>` : ''}</div><span class="rests" aria-hidden="true">${esc(PLAIN.waits)}</span>`; p.prepend(films[g]); el.append(p);
    }
    el.insertAdjacentHTML('beforeend', '<button class="skip" data-skip>Skip</button>'); frames.append(el);
    for (const s of frames.querySelectorAll('.seat')) s.inert = true; // a game that is still loading must not take the keys
    const solo = games.some(g => !box(g)); el.classList.toggle('solo', solo);
    const fit = () => { for (const g of games) { const b = box(g) || [0, 0, frames.clientWidth, frames.clientHeight]; Object.assign(panel[g].style, { left: b[0] + 'px', top: b[1] + 'px', width: b[2] + 'px', height: b[3] + 'px' }); } };
    fit(); addEventListener('resize', fit); el.querySelector('.skip').focus({ preventScroll: true });

    return new Promise(done => {
      let next = null, over = false; const own = el;
      const turn = ms => new Promise(ok => { const t = setTimeout(ok, ms); next = () => { clearTimeout(t); ok(); }; });
      const finish = end = () => { if (over) return; over = true; end = null; next?.(); removeEventListener('resize', fit); removeEventListener('keydown', key, true); removeEventListener('blur', keep); if (!frames.querySelector('#cover:not(.out)')) for (const s of frames.querySelectorAll('.seat')) s.inert = false; /* or else the loading picture gives the keys back */ own.classList.add('out'); setTimeout(() => { for (const v of Object.values(films)) { v.pause(); v.removeAttribute('src'); v.load(); } own.remove(); }, calm ? 0 : 900); done(); };
      const key = e => { if (document.querySelector('dialog[open]') || e.key === 'Tab' || e.metaKey || e.ctrlKey || e.altKey) return; e.preventDefault(); e.stopPropagation(); if (e.key === 'Escape' || (/^(Enter| )$/.test(e.key) && document.activeElement?.closest?.('.skip'))) finish(); else next?.(); };
      const keep = () => setTimeout(() => { if (!over && document.activeElement?.tagName === 'IFRAME') own.querySelector('.skip').focus({ preventScroll: true }); }); addEventListener('blur', keep); // a game may ask for the keys as it finishes loading
      addEventListener('keydown', key, true); own.onclick = e => { if (e.target.closest('[data-skip]')) finish(); else next?.(); };
      const run = g => { const v = films[g]; panel[g].classList.add('on', 'lit'); if (v.getAttribute('src')) v.play().catch(() => {}); }; // a film that will not play leaves its last picture up
      (async () => {
        if (calm) { for (const g of games) { panel[g].classList.add('on', 'lit'); films[g].removeAttribute('src'); } own.classList.add('still'); if (!solo) { await turn(12000); return finish(); } }
        if (together && !solo) { games.forEach(run); await turn(5800); return finish(); }
        for (const g of games) {
          for (const x of games) panel[x].classList.remove('on'); own.dataset.now = g; run(g); await turn(5700); if (over) return;
        }
        for (const g of games) panel[g].classList.toggle('on', !solo); delete own.dataset.now;
        const x = !calm && !solo && await row(games, n); if (over) return; if (x) await cross(x, turn, () => over); finish();
      })();
    });

    // One true thing goes over: a row of link/links.js, at the size it has in play.
    async function cross(x, turn, over) {
      const own = el, mid = g => { const s = panel[g].style, f = parseFloat; return [f(s.left) + f(s.width) / 2, f(s.top) + f(s.height) * .42]; }, a = mid(x.from), b = mid(x.to), top = [(a[0] + b[0]) / 2, Math.min(a[1], b[1]) - Math.max(70, Math.abs(b[0] - a[0]) * .28)];
      own.classList.add('crossing');
      own.insertAdjacentHTML('beforeend', `<div class="slip from">${x.art}<span><b>${esc(x.on)}</b></span></div><div class="falcon">${falcon}</div><div class="slip to">${x.art}<span>${esc(x.say)}<b>${esc(x.give)}</b></span></div><p class="cross">${esc(games.length > 2 ? PLAIN.cross : PLAIN.two)}</p>`);
      const put = (q, p) => Object.assign(own.querySelector(q).style, { left: p[0] + 'px', top: p[1] + 'px' }); put('.from', a); put('.to', b);
      const on = k => [0, 1].map(j => (1 - k) ** 2 * a[j] + 2 * k * (1 - k) * top[j] + k * k * b[j]), steps = [];
      for (let s = 0; s <= 24; s++) { const k = s / 24, p = on(k), q = on(Math.min(1, k + .01)), r = on(Math.max(0, k - .01)); steps.push({ transform: `translate(${p[0]}px,${p[1]}px) rotate(${Math.atan2(q[1] - r[1], q[0] - r[0]) * 180 / Math.PI + 90}deg) scale(${.7 + .5 * Math.sin(k * Math.PI)})`, opacity: s === 0 || s === 24 ? 0 : 1 }); }
      own.querySelector('.falcon').animate(steps, { duration: 1700, delay: 900, easing: 'cubic-bezier(.45,.05,.4,1)', fill: 'both' });
      await turn(5400);
    }
  }
  return { prepare, play, stop: () => end?.() };
}
