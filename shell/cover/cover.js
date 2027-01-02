// The wait before a match: one picture for the whole table, instead of each game loading behind a screen of its own. It shows the
// place you are going to, in the storm from the first page, with the lamps of the games you chose still dark. Each lamp is lit
// when its game is ready (link/ready.js), and when all are lit the picture goes and every game appears at once.
// Nobody is ever kept here: a game that is slow or cannot be reached can be left behind, and is covered in its own seat until it
// comes. What moves is moved by the browser alone, so it stays smooth while the games are being built.
// The pictures come from pictures.mjs. LAMPS is where it says the lamps float, as parts of the picture's width and height.
const ORDER = ['vassalia', 'agora', 'yew'], LAMPS = [null, [[.274, .674], [.483, .694], [.73, .664]], [[.272, .756], [.483, .778], [.732, .746]], [[.276, .751], [.487, .769], [.736, .741]], [[.275, .75], [.486, .768], [.735, .741]], [[.276, .762], [.487, .78], [.736, .753]], [[.278, .605], [.487, .62], [.733, .596]], [[.52,.75],[.65,.75],[.90,.78]], [[.275, .759], [.485, .779], [.734, .748]], [[.276, .729], [.486, .747], [.735, .719]], [[.275, .743], [.486, .761], [.735, .733]]];
const NTH = { queued: 'Waiting its turn', loading: 'Opening', slow: 'Taking longer than usual', ready: 'Ready', failed: 'Could not be opened' };
const LEAST = 1400, OFFER = 9000, SLOW = 25000, MOST = 70000, wait = ms => new Promise(r => setTimeout(r, ms)), pic = (n, k) => new URL(n === 7 ? '7.svg' : `${n}-${k}.webp`, import.meta.url).href;
const LAMP = '<svg viewBox="0 0 40 40" aria-hidden="true"><path class="fl" d="M20 3c5 6 6 9 5.500 12.500C25 19 23 21 20 21s-5-2-5.500-5.500C14 12 16.500 9 20 3Z"/><path class="bw" d="M5 23h30c-1 7-6 11-15 11S6 30 5 23Z"/></svg>';
window.CONCORD_COVER = true; // link/ready.js: somebody here will lift the cover

// So the picture is there before it is wanted.
export function warm(n) { for (const k of ['dark', 'lit']) new Image().src = pic(n, k); }

// box: what to cover. seats(): the games under it, as [{ g, frame, el }]. again(g): opens one of them afresh.
export function makeCover(box, { GAMES, again, calm = false }) {
  let el = null, at = 0, now = null; // at counts the covers, so an old one knows it is over
  const state = (f, t) => { let w; try { w = f.contentWindow; if (w.CONCORD?.dressed || w.CONCORD_DOOR === 'rest') return ['ready', 1]; if (w.CONCORD_DOOR === 'failed') return ['failed', 1]; if (w.CONCORD?.session) return [t > SLOW ? 'slow' : 'loading', w.CONCORD.far || .2]; } catch { return ['failed', 1]; } return ['queued', .05]; };
  const show = f => { try { f.contentWindow.CONCORD?.lift?.(); } catch { /* it has gone elsewhere */ } };
  function wear(n) {
    if (!el) return; const p = CONCORD_WEAR(n), url = f => `url("${CONCORD_FRAME(p, f, document.baseURI)}")`;
    for (const k of ['slab', 'medal', 'end']) el.style.setProperty('--c-' + k, url({ slab: 'slab', medal: 'medal', end: 'w-end' }[k]));
    for (const k of ['dark', 'letter', 'muted', 'shine', 'metal', 'worn', 'ink']) el.style.setProperty('--c-' + k, p[k]); el.toggleAttribute('data-day', p.day);
  }

  // Comes down over the table, and only then is open() called to start the games. Settles when they can be seen. until: something else to wait for, such as a scene playing over it.
  async function down({ n, place, seats, open, until = null }) {
    const mine = ++at, t0 = performance.now(); el?.remove(); for (const v of box.querySelectorAll('.veil')) v.remove();
    const every = seats(), list = every.filter(s => !s.el.hidden), spots = LAMPS[n] || LAMPS[1];
    el = document.createElement('section'); el.id = 'cover'; el.setAttribute('aria-label', `Opening ${place}`);
    el.innerHTML = `<div class="pic" aria-hidden="true"><img src="${pic(n, 'dark')}" alt="">${list.map(({ g }) => { const [x, y] = spots[ORDER.indexOf(g)]; return `<img class="lit" data-g="${g}" src="${pic(n, 'lit')}" alt="" style="--x:${x * 100}%;--y:${y * 100}%">`; }).join('')}<i class="sheet"></i><i class="mist"></i></div>
      <footer><i class="far"></i><i class="sign"></i><h2>${place}</h2><ul>${list.map(({ g }) => `<li data-g="${g}">${LAMP}<b>${GAMES[g].name}</b><span></span></li>`).join('')}</ul><button type="button" hidden>Start now</button><p role="status" class="heard"></p></footer>`;
    const own = el; now = n; wear(n); box.append(el); for (const s of list) s.el.inert = true; // a game that is still loading must not take the keys
    for (const s of every) if (s.el.hidden) veil(s); // on a phone only one game is on the page; the others open behind it
    // the picture is on the page before a game is started, because starting one holds everything else up
    await Promise.race([own.querySelector('img').decode().catch(() => {}), wait(1500)]); await Promise.race([new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))), wait(300)]); if (mine !== at) return false; open?.();
    const far = own.querySelector('.far'), go = own.querySelector('button'), heard = own.querySelector('.heard'); let enough = false, played = !until; go.onclick = () => { enough = true; }; until?.then(() => { played = true; }, () => { played = true; });
    let was = '', failedAt = 0, left0 = 1; // left0: how many were still coming when the scene ended
    for (;;) {
      if (mine !== at) return false;
      const t = performance.now() - t0, all = list.map(s => [s, ...state(s.frame, t)]), done = all.filter(a => a[1] === 'ready'), left = all.filter(a => a[1] !== 'ready');
      far.style.transform = `scaleX(${(all.reduce((a, x) => a + x[2], 0) / all.length).toFixed(3)})`;
      for (const [{ g }, how] of all) { const li = own.querySelector(`li[data-g=${g}]`); if (li.dataset.how === how) continue; li.dataset.how = how; li.querySelector('span').textContent = NTH[how]; if (how === 'ready') own.querySelector(`.lit[data-g=${g}]`).classList.add('on'); }
      const say = all.map(([{ g }, how]) => `${GAMES[g].name}: ${NTH[how]}`).join('. '); if (say !== was) heard.textContent = was = say;
      const failed = left.some(a => a[1] === 'failed'); if (failed) failedAt ||= t;
      if (go.hidden && left.length && (failed || done.length && t > OFFER || t > SLOW)) go.hidden = false;
      if (enough || t > MOST || !left.length && t > LEAST && played || failed && left.every(a => a[1] === 'failed') && t - failedAt > 12000) break;
      if (!played) left0 = left.length; await wait(150);
    }
    if (!enough && !(until && !left0)) await wait(calm ? 100 : 650); if (mine !== at) return false; // the last lamp is seen to catch
    // The introductory goals can mark *all* seats inert while this cover is
    // active, including a compact-layout seat whose own veil already lifted.
    // Restore every seat, not just the ones visible when we started. A game
    // still loading retains its own blocking veil until it is ready.
    for (const s of every) {
      if (state(s.frame, 0)[0] === 'ready') {
        show(s.frame); s.el.inert = false; s.frame.inert = false;
      } else if (s.el.querySelector('.veil:not(.out)')) {
        s.el.inert = false; // its running veil still owns the iframe lock
      } else veil(s);
    }
    own.classList.add('out'); el = null; await wait(calm ? 0 : 60); setTimeout(() => own.remove(), calm ? 0 : 1000); return true;
  }

  // A game that is not ready when the others are, or that is opened again by itself, is covered in its own seat.
  async function veil(s) {
    const mine = at, t0 = performance.now(), v = document.createElement('div'); v.className = 'veil'; s.el.querySelector('.veil')?.remove(); s.el.append(v); s.el.inert = false; s.frame.inert = true;
    v.innerHTML = `${LAMP}<b>${GAMES[s.g].name}</b><span role="status"></span><button type="button" class="big" hidden>Try again</button>`; v.querySelector('button').onclick = () => { again(s.g); };
    while (v.isConnected && mine === at) {
      const how = state(s.frame, performance.now() - t0)[0]; if (v.dataset.how !== how) { v.dataset.how = how; v.querySelector('span').textContent = NTH[how]; } v.querySelector('button').hidden = how !== 'failed' && performance.now() - t0 < 45000;
      if (how === 'ready') { show(s.frame); s.frame.inert = false; v.classList.add('out'); return void setTimeout(() => v.remove(), calm ? 0 : 900); } await wait(200);
    }
    s.frame.inert = false;
  }
  addEventListener('concord-theme', () => wear(now)); addEventListener('storage', e => { if (e.key === 'concord.theme' || e.key === 'concord.look') wear(now); });
  return { down, veil, up: () => !!el, stop() { at++; el?.remove(); el = null; } };
}
