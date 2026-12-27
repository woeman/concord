// When is a game ready to be seen? Its own loading screens and menus belong to its own page, so at Concord's table they stay
// behind one cover (shell/cover.js) until this says the game is built, dressed in the look of the place, and drawn.
//   CONCORD.dressed   true once all of that has happened
//   CONCORD.far       how far along it is, 0 to 1
//   CONCORD.covered() whether the cover is still over this game
//   CONCORD.lifted(f) runs f as soon as the player can see the game: at once if there is no cover
// Games are built one at a time, because two at once fight over the machine. The door (play/door.js) waits for its turn, and
// this passes the turn on.
(() => {
  const C = window.CONCORD; if (!C?.session) return;
  let up = false; try { up = window.parent !== window && !!window.parent.CONCORD_COVER; } catch { /* another site's page: no cover */ }
  const later = [], t0 = performance.now(), seen = () => innerWidth > 0 && !document.hidden;
  C.far = .2; C.dressed = false; C.covered = () => up;
  C.lifted = f => { if (up) later.push(f); else f(); };
  C.lift = () => { if (!up) return; up = false; for (const f of later.splice(0)) try { f(); } catch (e) { console.error('Concord:', e); } };

  // How far each game has come. 1 means it is built, though its last pictures may still be on their way.
  let since = 0; const long = ms => { since ||= performance.now(); return performance.now() - since > ms; };
  const BUILT = {
    vassalia() {
      if (typeof S === 'undefined' || typeof V3 === 'undefined' || !C.ready) return .3;
      if (!S?.easy) return .5; if (!document.getElementById('title')?.hidden) return .6;
      return !V3.on || V3.built === MAPD.id && (typeof MODELS3D === 'undefined' || MODELS3D.done?.[MAPD.id] || long(9000)) ? 1 : .8;
    },
    agora() {
      if (!C.match?.()) return .35; if (new URLSearchParams(location.search).get('flat') === '1') return 1;
      const b = window.__b3; if (!b) return long(20000) ? 1 : .5; // a browser that cannot draw the 3D floor gets Agora's cards instead
      const el = document.getElementById('arena3d'); if (!b.arena || !/planning|bg|on/.test(el?.className || '')) return .7;
      return [...b.figs?.values() || []].every(f => !f.cid || b.models?.[f.modelKey || f.cid]?.scene) || long(9000) ? 1 : .85;
    },
    yew: () => document.getElementById('load')?.hidden && window.Yew?.b ? 1 : document.readyState === 'loading' ? .3 : .5,
  }[C.game] || (() => 1);

  // Dressed: the stylesheets, the lettering and every picture in view have come, and nothing more is on its way.
  let last = 0; try { new PerformanceObserver(l => { for (const e of l.getEntries()) if (!/\.(mp3|ogg|m4a|wav|mp4|webm)/.test(e.name)) last = Math.max(last, e.responseEnd); }).observe({ type: 'resource', buffered: true }); } catch { /* an older browser: the rest will do */ }
  const inView = i => { const r = i.getBoundingClientRect(); return r.width > 0 && r.bottom > 0 && r.right > 0 && r.top < innerHeight && r.left < innerWidth; };
  const dressed = () => performance.now() - last > 350 && document.fonts?.status !== 'loading' && [...document.querySelectorAll('link[rel=stylesheet]')].every(l => l.disabled || l.media === 'not all' || l.sheet) && [...document.images].every(i => i.complete || !inView(i));
  const drawn = n => new Promise(ok => { if (!seen()) return ok(); const t = setTimeout(ok, 3000), go = () => n-- ? requestAnimationFrame(go) : (clearTimeout(t), ok()); go(); });
  let built = 0;
  (async function look() {
    let at = .3; try { at = BUILT(); } catch { /* not there yet */ } C.far = Math.max(C.far, at * .95);
    if (at === 1) { built ||= performance.now(); if (!seen() || dressed() || performance.now() - built > 6000) { await drawn(3); C.far = 1; C.dressed = true; C.took = Math.round(performance.now() - t0); window.CONCORD_NEXT?.(); return C.ring?.({ dressed: 1 }); } }
    setTimeout(look, 120);
  })();
})();
