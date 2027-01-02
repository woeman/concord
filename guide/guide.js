// What Concord is about, told three ways: the opening (a question, answered on the water), the brief (one place, before you
// play it) and the guide (open at any time). The words are in guide/words.js and story/matches.json. What crosses between the
// games is read from link/links.js, so the guide cannot fall behind the game.
import { VOICES, TRY, ALSO, LOOKS, FIRST, HOUSES, UNLESS, limit, gives, when } from './words.js';
import { stones } from '../look/pick.js';

export const FALCON = '<svg viewBox="-60 -44 120 88" aria-hidden="true"><defs><linearGradient id="fw" x1="0" y1="0" x2="1" y2=".5"><stop stop-color="#fffdf8"/><stop offset=".6" stop-color="#efe9df"/><stop offset="1" stop-color="#b9b0a6"/></linearGradient><linearGradient id="fb" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#d9d1c6"/><stop offset=".45" stop-color="#fffdf8"/><stop offset="1" stop-color="#cfc6ba"/></linearGradient></defs><path d="M-3 10C-5 20-6 27-6.500 35-2 37 2 37 6.500 35 6 27 5 20 3 10Z" fill="url(#fw)" stroke="#54493f" stroke-width=".7"/><path d="M-5.500 23Q0 25 5.500 23M-6 28Q0 30 6 28M-6.300 32.500Q0 34.500 6.300 32.500" fill="none" stroke="#8b8178" stroke-width="1.100"/><g class="wing r"><path d="M3-13C9-19 17-23 26-22 38-20 49-10 58 8 50 3 45 0 40-1 42 2 43 4 43 7 38 2 33 0 29 0 30 3 31 5 30 8 25 3 18 3 4 6Z" fill="url(#fw)" stroke="#54493f" stroke-width=".7" stroke-linejoin="round"/><path d="M8-15C15-18 24-18 31-14M7-10C15-13 25-12 33-7M6-5C14-8 22-7 29-3M44-6C48-3 51 1 54 5M38-9C42-6 46-2 48 1M33-3C36-2 38 0 40 3" fill="none" stroke="#8b8178" stroke-width=".8" stroke-linecap="round"/><path d="M49-3C53 1 56 5 58 8 54 6 50 3 47 2Z" fill="#6f665e"/></g><g transform="scale(-1 1)"><g class="wing r"><path d="M3-13C9-19 17-23 26-22 38-20 49-10 58 8 50 3 45 0 40-1 42 2 43 4 43 7 38 2 33 0 29 0 30 3 31 5 30 8 25 3 18 3 4 6Z" fill="url(#fw)" stroke="#54493f" stroke-width=".7" stroke-linejoin="round"/><path d="M8-15C15-18 24-18 31-14M7-10C15-13 25-12 33-7M6-5C14-8 22-7 29-3M44-6C48-3 51 1 54 5M38-9C42-6 46-2 48 1M33-3C36-2 38 0 40 3" fill="none" stroke="#8b8178" stroke-width=".8" stroke-linecap="round"/><path d="M49-3C53 1 56 5 58 8 54 6 50 3 47 2Z" fill="#6f665e"/></g></g><path d="M0-28C4-28 5.500-24 5.500-20 7.500-12 7-1 3.500 13 1.500 17-1.500 17-3.500 13-7-1-7.500-12-5.500-20-5.500-24-4-28 0-28Z" fill="url(#fb)" stroke="#54493f" stroke-width=".7"/><path d="M-1.500-27.500Q0-32.500 1.500-27.500Z" fill="#3a3029"/><path d="M-3-6v3M3-6v3M0-1v3M-2.500 4v2.500M2.500 4v2.500M0-11v2.500" stroke="#8b8178" stroke-width="1" stroke-linecap="round"/><path d="M-3.600-24.500l1.200 2M3.600-24.500l-1.200 2" stroke="#3a3029" stroke-width="1" stroke-linecap="round"/></svg>';

export function makeGuide({ relief, refit, GAMES, PLACES, get, put, esc, order, pick, calm }) {
  const $ = id => document.getElementById(id), title = $('title'), low = s => s[0].toLowerCase() + s.slice(1);
  const wait = ms => new Promise(ok => setTimeout(ok, ms)), load = f => new Promise((ok, no) => { const s = document.createElement('script'); s.src = f; s.onload = ok; s.onerror = no; document.head.append(s); });
  let at = null; // the session at the table, if there is one
  // The rows and the drawings belong to the link. On the title page nothing has loaded them yet.
  async function link() { if (!window.CONCORD?.LINKS) { window.CONCORD ||= {}; await load('link/links.js'); } if (!window.CONCORD.GUESTS) await load('link/guests.js'); if (!window.CONCORD.ART) await load('link/slip.js'); return window.CONCORD; }
  const art = k => `<svg class="art" viewBox="0 0 24 24" aria-hidden="true">${window.CONCORD.ART[k] || window.CONCORD.ART.seal}</svg>`;
  const lit = list => relief.light(Object.fromEntries(order.map(g => [g, list.includes(g)])));

  // One scene at a time stands where the title's plate does.
  const scene = document.createElement('section'); scene.id = 'scene'; scene.hidden = true; title.append(scene);
  function stage(name) { title.dataset.scene = name || ''; scene.hidden = !name; if (!name) scene.innerHTML = ''; }
  const show = (html, label) => { scene.setAttribute('aria-label', label); scene.innerHTML = html; title.scrollTop = 0; scene.querySelector('[data-first]')?.focus({ preventScroll: true }); };
  // The picture glides in on the place, or back out.
  const move = look => { relief.close(look); refit(); };

  // ================================================================ the opening
  let done = null;
  function opening(then) {
    done = then; const said = []; stage('opening'); lit([]);
    const answers = () => `<div class="answers">${order.filter(g => !said.includes(g)).map((g, i) => `<button data-say="${g}"${i || !said.length ? '' : ' data-first'}>${VOICES[g].say}</button>`).join('')}</div>`;
    const skip = '<button class="skip" data-skip>Skip</button>';
    show(`<p class="soft">The sea is coming back. It has done this before.</p><h2>What do you carry when the water takes everything else?</h2>${answers()}${skip}`, 'The opening');
    scene.onclick = e => {
      const b = e.target.closest('button'), g = b?.dataset.say; if (!b) return;
      if ('skip' in b.dataset || 'begin' in b.dataset) return end(said[0]);
      if (b.dataset.send) return send(+b.dataset.send);
      if (!g) return;
      said.push(g); lit(said); relief.aim(...relief.spot(g)); const v = VOICES[g];
      const next = ['', 'And when that is not enough?', 'And when even that is not enough?', ''][said.length];
      show(`<h2 class="said">${v.say}</h2><p class="who">${v.who}</p><p>${v.text}</p>${next ? `<p class="soft">${next}</p>${answers()}` : '<button class="big" data-on data-first>Go on</button>'}${next ? skip : ''}`, 'The opening');
      const on = scene.querySelector('[data-on]'); if (on) on.onclick = ev => { ev.stopPropagation(); join(); };
    };
    function join() {
      lit(order);
      show(`<h2>None of them is wrong. None of them is enough.</h2><p>Play two at once, or all three. What happens in one changes the others.</p>
        <div class="tries" role="group" aria-label="Send something across">${TRY.map((t, i) => `<button data-send="${i + 1}"><b>${t.do}</b><span>${GAMES[t.in].name}</span></button>`).join('')}</div>
        <button class="big" data-begin data-first>Begin</button>`, 'The opening');
      link();
    }
    link();
  }
  function end(first) { if (scene.hidden) return; put('concord.first', first ? VOICES[first].key : get('concord.first', 'none')); clear(); stage(''); const f = done; done = null; f?.(); }
  const clear = () => { for (const e of title.querySelectorAll('.falcon,.landed')) e.remove(); };

  // A bird leaves one game and lands on another, carrying what the row says it carries.
  let flight = 0;
  async function send(i) {
    const t = TRY[i - 1], C = await link(), row = C.LINKS.find(r => r.id === t.link); if (!row) return;
    const mine = ++flight; clear(); const [a, b] = [t.in, row.to].map(relief.spot), top = [(a[0] + b[0]) / 2 + (b[1] - a[1]) * .35, (a[1] + b[1]) / 2 - Math.abs(b[0] - a[0]) * .6 - 90];
    relief.aim(...a);
    const bird = document.createElement('div'); bird.className = 'falcon'; bird.innerHTML = FALCON; title.append(bird);
    const on = k => [0, 1].map(j => (1 - k) ** 2 * a[j] + 2 * k * (1 - k) * top[j] + k * k * b[j]), frames = [];
    for (let s = 0; s <= 24; s++) { const k = s / 24, p = on(k), q = on(Math.min(1, k + .01)), r = on(Math.max(0, k - .01)); frames.push({ transform: `translate(${p[0]}px,${p[1]}px) rotate(${Math.atan2(q[1] - r[1], q[0] - r[0]) * 180 / Math.PI + 90}deg) scale(${.62 + .3 * Math.sin(k * Math.PI)})`, opacity: s === 0 || s === 24 ? 0 : 1 }); }
    if (!calm) await bird.animate(frames, { duration: 1700, easing: 'cubic-bezier(.45,.05,.4,1)', fill: 'both' }).finished.catch(() => {});
    bird.remove(); if (mine !== flight || scene.hidden) return;
    relief.aim(...b);
    const slip = document.createElement('div'); slip.className = 'landed'; slip.setAttribute('role', 'status');
    slip.innerHTML = `${art(row.art)}<span>${esc(row.say(t.e))}<b>In ${GAMES[row.to].name}: ${esc(low(gives(row)))}</b></span>`; title.append(slip);
    const w = slip.offsetWidth, h = slip.offsetHeight; slip.style.left = Math.max(12, Math.min(innerWidth - w - 12, b[0] - w / 2)) + 'px'; slip.style.top = Math.max(12, Math.min(innerHeight - h - 12, b[1] - h - 22)) + 'px';
  }

  // One true thing that crosses between these games, for the scenes at the start of a match (guide/goals/goals.js).
  async function crossing(games, n) {
    const C = await link(), near = window.CONCORD_PLAIN.near[n], t = [...TRY, { in: 'vassalia', link: 'timber', e: {} }].map(t => ({ ...t, row: C.LINKS.find(r => r.id === t.link) })).find(t => t.row && games.includes(t.in) && games.includes(t.row.to)); if (!t) return null;
    return { from: t.in, to: t.row.to, art: art(t.row.art), on: when(t.row), say: t.row.say({ wave: 1, ...t.e, place: near }), give: gives(t.row) };
  }

  // ================================================================ the brief for one place
  let story = null;
  // The last match remembers the first. What each of you carried out of Ur, and who kept the south: maps/marshes/other-you.js keeps the note.
  const LEFT = { grain: ['the grain', 'the people'], tablets: ['the tablets', 'the grain'], people: ['the people', 'the tablets'] };
  function first() {
    let o; try { o = JSON.parse(localStorage.getItem('concord.remembers.south')); } catch { /* nothing kept */ } if (!Array.isArray(o?.lost)) return '';
    const and = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a.at(-1), c = LEFT[o.said], you = [], they = [];
    if (c) { you.push(`carried ${c[0]} out of Ur`); they.push(`carried ${c[1]}`); }
    if (o.lost.length) { you.push(`let ${and(o.lost)} go`); they.push('let nothing go'); } else { you.push('kept the south'); they.push('lost it, and came back with more men'); }
    return `<dl class="first"><dt>The first time, you</dt><dd>${esc(and(you))}.</dd><dt>The Other You</dt><dd>${esc(and(they))}.</dd></dl>`;
  }
  async function brief(p, games, begin) {
    story ||= fetch('story/matches.json').then(r => r.json()).then(j => j.matches).catch(() => []);
    const s = (p.n >= 7 ? await fetch(`story/${p.story || 'yemen'}.json`).then(r => r.ok ? r.json() : null).catch(() => null) : (await story).find(m => m.n === p.n)) || { open: [p.line] }, look = LOOKS[p.n];
    stage('brief'); scene.style.setProperty('--accent', look.accent); scene.innerHTML = ''; lit(games);
    move({ at: p.at });
    const who = { vassalia: `You lead the ${p.house || HOUSES[p.map]}`, agora: p.map === 'yem' ? 'Harvest court · neutral arena' : p.name, yew: 'The wall' };
    show(`<p class="land">${esc(p.land)}</p><h2>${esc(p.place)}</h2><p class="lines">${s.open.map(l => `<span>${esc(l)}</span>`).join(' ')}</p>
      ${p.n === 6 ? first() : ''}<ul class="aims">${games.map(g => `<li><b>${GAMES[g].name}</b><span>${esc(who[g])}</span><em>${VOICES[g].wins}</em></li>`).join('')}</ul>
      ${s.idea ? `<p class="idea">${esc(s.idea)}</p>` : ''}
      <div data-stone></div>
      <div class="go"><button class="big" data-begin data-first>Begin</button><button class="quiet" data-guide>What crosses</button><button class="quiet" data-back>Back</button></div>`, `${p.place}, ${p.land}`);
    stones(scene.querySelector('[data-stone]'), p.n);
    const back = () => { stage(''); move(null); };
    scene.onclick = e => { const b = e.target.closest('button'); if (!b) return; if ('guide' in b.dataset) return open('crosses'); if ('back' in b.dataset) return back(); if ('begin' in b.dataset) { stage(''); relief.close(null); begin(); } };
    leave = back;
  }
  let leave = null;
  addEventListener('keydown', e => { if (e.key !== 'Escape' || scene.hidden || box.open) return; if (title.dataset.scene === 'opening') end(); else leave?.(); });

  // ================================================================ the guide
  const box = document.createElement('dialog'); box.id = 'guide'; box.setAttribute('aria-label', 'Guide'); document.body.append(box);
  let tab = 'about', from = null;
  const playing = () => at ? at.games : pick.games.length > 1 ? pick.games : order;
  // Match First steps eligibility without requiring a new cross-module export from a cached script.
  const linkedLessons=s=>!!s&&!s.watch&&PLACES.some(p=>p.n===s.n)&&s.games?.includes('agora')&&s.games.includes('vassalia');
  const PAGES = {
    about: ['What it is about', () => `<h2>What do you carry when the water takes everything else?</h2>
      <div class="voices">${order.map(g => { const v = VOICES[g]; return `<section${playing().includes(g) ? '' : ' class="off"'}><i></i><h3>${GAMES[g].name}</h3><p class="says">${v.say}</p><p>${v.text}</p><dl><dt>You</dt><dd>${v.do}</dd><dt>To win</dt><dd>${v.wins}</dd><dt>It waits</dt><dd>${v.waits.replace(/^Waits /, '').replace(/^./, c => c.toUpperCase())}</dd></dl></section>`; }).join('')}</div>
      ${linkedLessons(at || pick) ? '<button class="quiet" data-firststeps>First steps</button>' : at&&!at.watch&&at.games.some(g=>g==='vassalia'||g==='agora') ? '<button class="quiet" data-firststeps>Welcome again</button>' : ''}<button class="quiet" data-balance>Show or hide standings</button><p class="foot">None of them is wrong. None of them is enough. When every game you play is won, that is Concord.</p><button class="quiet" data-goals${at ? '' : ' hidden'}>See the goals again</button>${at ? '' : '<button class="quiet" data-replay>See the opening again</button>'}`],
    crosses: ['What crosses', () => {
      const games = playing(), g = games.includes(from) ? from : from = games[0], n = at?.n || pick.n;
      const rows = [...window.CONCORD.LINKS.filter(r => r.from === g && games.includes(r.to) && (r.on !== 'course' || n === 5) && (!r.only || r.only === n)).map(r => ({ to: r.to, art: r.art, on: when(r), give: gives(r), who: r.give.guest && Object.values(window.CONCORD.GUESTS), limit: [limit(r), UNLESS[r.id]].filter(Boolean).join(', ') })), ...ALSO.filter(r => r.from === g && games.includes(r.to) && (!r.only || r.only === n) && r.not !== n)];
      const several = new Set(rows.map(r => r.to)).size > 1;
      return `<div class="pickers" role="group" aria-label="When something happens in">${games.map(x => `<button data-from="${x}" aria-pressed="${x === g}">In ${GAMES[x].name}</button>`).join('')}${several || !rows.length ? '' : `<span>and in ${GAMES[rows[0].to].name}</span>`}</div>
        <ul class="rows">${rows.map(r => `<li>${art(r.art)}<b>${r.on}</b><i aria-hidden="true"></i><span>${several ? `<em>${GAMES[r.to].name}</em>` : ''}${esc(r.give)}${r.limit ? `<small>${r.limit}</small>` : ''}</span>${r.who ? `<dl>${r.who.map(w => `<dt>${esc(w.name)}</dt><dd>${esc(w.does)}</dd>`).join('')}</dl>` : ''}</li>`).join('')}</ul>`;
    }],
    sofar: ['So far', () => { const l = log(); return l.length ? `<ul class="rows far">${l.slice().reverse().map(x => `<li>${art(x.art)}<b>${esc(x.say)}</b><i aria-hidden="true"></i><span><em>${GAMES[x.in]?.name || ''}${x.r && x.in === 'vassalia' ? `, round ${x.r}` : ''}</em>${esc(x.gain || '')}</span></li>`).join('')}</ul>` : '<p class="none">Nothing has crossed yet.</p>'; }],
    ways: ['Playing it', () => { const alt = /Mac|iPhone|iPad/.test(navigator.platform) ? 'Option' : 'Alt'; return `<ul class="ways">
      <li><b>Take your time.</b> The games wait for you. Look at the other one whenever you like.</li>
      ${['vassalia', 'agora'].every(g => playing().includes(g)) ? '<li><b>The two games meet when the tide rises.</b> Whichever gets there first waits. You can carry on alone.</li>' : ''}
      <li><b>Leave the links alone if you want to.</b> Each game is still a whole game without them.</li>
      ${(at?.n || pick.n) === 1 ? '<li><b>Hint opens your council.</b> Three officers want different things. You decide.</li>' : '<li><b>The hint never lies.</b> When the court goes badly, it says less.</li>'}
      <li><b>You will be asked one question.</b> No answer is right or wrong. It changes the rest of the game.</li>
      <li><b>Each game has its own ending.</b> Losing one does not lose the other.</li></ul>
      <dl class="keys">${playing().map((g, i) => `<dt><kbd>${alt}</kbd> <kbd>${i + 1}</kbd></dt><dd>${GAMES[g].name}</dd>`).join('')}<dt><kbd>\`</kbd></dt><dd>The next game</dd><dt><kbd>${alt}</kbd> <kbd>0</kbd></dt><dd>This guide</dd>
        <dt><kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd></dt><dd>Move the camera${playing().includes('agora') ? '. In Agora’s shop, hold Shift too' : ''}</dd><dt><kbd>I</kbd> <kbd>J</kbd> <kbd>K</kbd> <kbd>L</kbd></dt><dd>Turn and tilt it</dd><dt><kbd>Z</kbd> <kbd>X</kbd></dt><dd>Zoom in and out</dd><dt><kbd>←</kbd> <kbd>→</kbd></dt><dd>The next good view</dd></dl>`; }],
  };
  function draw(focus) {
    const tabs = Object.keys(PAGES).filter(k => k !== 'sofar' || at); if (!tabs.includes(tab)) tab = 'about';
    box.innerHTML = `<header><nav role="tablist">${tabs.map(k => `<button role="tab" id="tab-${k}" data-tab="${k}" aria-selected="${k === tab}" aria-controls="page" tabindex="${k === tab ? 0 : -1}">${PAGES[k][0]}</button>`).join('')}</nav><button class="shut" data-shut aria-label="Close the guide">Close</button></header><div id="page" role="tabpanel" aria-labelledby="tab-${tab}" tabindex="-1">${PAGES[tab][1]()}</div>`;
    if (focus) box.querySelector(focus)?.focus();
  }
  async function open(want) { if (box.open) return box.close(); if (want) tab = want; await link(); draw(); box.style.setProperty('--accent', LOOKS[at?.n || pick.n]?.accent || '#e6b566'); box.showModal(); box.querySelector('[aria-selected=true]').focus(); }
  box.onclick = e => {
    if (e.target === box) return box.close(); // the dark around it
    const b = e.target.closest('button'); if (!b) return;
    if ('balance' in b.dataset) {box.close();dispatchEvent(new CustomEvent('concord-balance-toggle'));} else if ('firststeps' in b.dataset) {box.close();dispatchEvent(new CustomEvent('concord-firststeps-revisit'));} else if ('shut' in b.dataset) box.close(); else if (b.dataset.tab) { tab = b.dataset.tab; draw(`#tab-${tab}`); } else if (b.dataset.from) { from = b.dataset.from; draw(`[data-from=${from}]`); } else if ('replay' in b.dataset) { box.close(); again(); } else if ('goals' in b.dataset) { box.close(); goals(); }
  };
  box.onkeydown = e => {
    if (e.altKey && e.code === 'Digit0') { e.preventDefault(); e.stopPropagation(); return box.close(); }
    if (e.target.role !== 'tab' && e.target.getAttribute('role') !== 'tab' || !/^Arrow(Left|Right)$/.test(e.key)) return;
    const l = [...box.querySelectorAll('[role=tab]')], i = l.indexOf(e.target); tab = l[(i + (e.key === 'ArrowRight' ? 1 : -1) + l.length) % l.length].dataset.tab; draw(`#tab-${tab}`);
  };
  // A game that finishes loading behind the guide may ask for the keys. They stay with the guide until it is closed, or Escape would go to the game.
  addEventListener('blur', () => setTimeout(() => { if (box.open && document.activeElement?.tagName === 'IFRAME') box.querySelector('[aria-selected=true]')?.focus({ preventScroll: true }); }));
  let again = () => {}, goals = () => {}; const shut = f => box.addEventListener('close', f);

  // ---------------------------------------------------------------- what has crossed in this session, as it is heard
  const log = () => at ? get(`concord.${at.id}.log`, []) : [];
  function note(game, slip) { if (!at) return; const l = log(); l.push({ in: game, say: slip.say, gain: slip.gain, art: slip.art, r: window.CONCORD.standing?.('vassalia')?.round }); put(`concord.${at.id}.log`, l.slice(-60)); if (box.open && tab === 'sofar') draw(box.contains(document.activeElement) && document.activeElement !== box ? '#tab-sofar' : ''); }

  return { opening, brief, crossing, open, note, shut, first: () => FIRST[get('concord.first', '')] || '', fresh: () => !get('concord.first'), sit(s) { at = s; }, replay(f) { again = f; }, regoal(f) { goals = f; } };
}
