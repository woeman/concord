// The first encounter is open to everyone (Will, 27 December). Agora keeps its Saga shut, and still does: this lends the first
// match, and only that one, to a player who has not opened the rest. When Agora's own check runs on the first match's page it is
// answered yes, once, and nothing is stored, so every other encounter and Agora's own pages stay as they were.
// What the match offers at its end and on its way out is put right too, so it never leads to a door that is shut.
(() => {
  const C = window.CONCORD, KEY = 'agora-saga-open', get = Storage.prototype.getItem;
  const opened = () => ['localStorage', 'sessionStorage'].some(s => { try { return get.call(window[s], KEY) === '1'; } catch { return false; } });
  if (!C?.session || opened()) return;
  let lend = new URLSearchParams(location.search).get('mode') === 'saga'; // saga2 and on are never lent
  Storage.prototype.getItem = function (k, ...a) { return lend && k === KEY ? '1' : get.call(this, k, ...a); };
  addEventListener('DOMContentLoaded', () => { lend = false; }); // the check runs while the page is read

  const lent = () => { const G = C.match?.(); return !!G?.setup?.saga && (G.setup.sagaMap || 1) === 1; }, title = '../../index.html';
  // the ways out go to Agora's title, as they do from any other match, not to the Saga's map
  addEventListener('click', e => {
    const b = e.target.closest?.('[data-leave], [data-a=setup], [data-a=change]'); if (!b || !lent()) return;
    const G = C.match(); if (b.matches('[data-leave]') ? b.textContent.trim() !== 'Leave' : !(G.over || G.round < 2)) return;
    e.preventDefault(); e.stopImmediatePropagation(); location.assign(title);
  }, true);
  const tidy = () => {
    if (!lent()) return;
    const back = document.querySelector('.top .back'); if (back && /saga\.html/.test(back.getAttribute('href'))) { back.href = title; back.innerHTML = '<span>‹<span class="back-of"> Agora</span></span>'; }
    if (!C.match().over) return; const on = document.querySelector('#box .travel'); if (on) on.hidden = true; // nobody travels on: the next match isn't theirs yet. Agora has still kept its own choice, for the day it is
    const w = document.createTreeWalker(document.getElementById('box') || document.body, NodeFilter.SHOW_TEXT);
    for (let t; (t = w.nextNode());) if (/^II · .* is open\. /.test(t.data)) t.data = t.data.replace(/^II · .*? is open\. /, ''); // the next one isn't, here
  };
  addEventListener('DOMContentLoaded', () => { new MutationObserver(tidy).observe(document.getElementById('box') || document.body, { childList: true, subtree: true }); setInterval(tidy, 1000); });
})();
