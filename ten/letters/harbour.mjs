// The harbour: a plaque beside Agora's board, and the sea chart it opens. Everything it knows is in G.sea (rules.js).
import { LETTERS, WORDS, PORTS } from './letters.js';
import { LAND, PLACES, HEIGHT } from './coast.js';
const C = window.CONCORD, R = await import(new URL('js/agora/rules.js', document.baseURI)); // through the page's import map, so the same copy the game holds
const sheet = Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL('harbour.css', import.meta.url).href }); sheet.dataset.uiStyle = ''; document.head.append(sheet); // the mark keeps Agora's painter from repainting it
const $ = (q, e = document) => e.querySelector(q), G = () => C.match?.(), sea = () => G()?.sea, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const name = p => p.short || p.name;

// ---------- letters, drawn ----------
const GAP = 13;
// a word runs right to left: the first letter is the furthest right
function word(w, held = null, cls = '') {
  const ls = WORDS[w].spell.map(l => LETTERS[l]), wide = ls.reduce((n, l) => n + l.w + GAP, -GAP); let x = wide;
  return `<svg class="ph ${cls}" viewBox="-3 0 ${(wide + 6).toFixed(1)} 100" role="img" aria-label="${WORDS[w].say}">${ls.map((l, i) => { x -= l.w; const g = `<path transform="translate(${x.toFixed(1)})" d="${l.d}" style="--i:${i}" class="${!held || held.includes(WORDS[w].spell[i]) ? '' : 'no'}"/>`; x -= GAP; return g; }).join('')}</svg>`;
}
const letter = (l, at = '') => `<svg class="ph" viewBox="${-(100 - LETTERS[l].w) / 2} 0 100 100" ${at || 'aria-hidden="true"'}><path d="${LETTERS[l].d}"/></svg>`;

// ---------- the lanes ----------
const at = k => PLACES[k].join(' ');
const LANES = {
  kition: `M${at('tyre')}C930 346 918 330 ${at('kition')}`,
  carthage: `M${at('tyre')}C880 352 760 345 660 330S520 292 462 250C446 240 430 252 ${at('carthage')}`,
  gadir: `M${at('tyre')}C880 356 760 352 660 338S520 298 462 248C420 214 300 232 210 262S112 290 86 287Q74 285 ${at('gadir')}`,
};
const rounds = p => `${Math.ceil(PORTS[p].steps / 2)} to ${PORTS[p].steps} rounds`;
const SHIP = '<g class="hull"><path class="sail" d="M-15-31Q-1-26 15-31Q19-20 14-11Q0-7-14-11Q-19-20-15-31Z"/><path class="stripe" d="M-7-29.500Q-9-19-7-9.500M1-28.500V-8.500M9-29.500Q11-19 8-9.500"/><path class="mast" d="M0-35V3M-17-32H17"/><path class="wood" d="M-27 1Q-23 5-16 5H16Q24 4 26-6Q27-13 23-15L30-17Q32-14 30-9Q29 5 19 11H-17Q-28 9-31-3L-35-8Q-29-8-27 1Z"/><path class="oar" d="M-13 8l-5 8M-5 8l-5 8M3 8l-5 8M11 8l-5 8"/></g>';

// ---------- the chart ----------
const chart = document.createElement('div'); chart.id = 'sea'; chart.hidden = true; chart.tabIndex = -1; chart.setAttribute('role', 'dialog'); chart.setAttribute('aria-modal', 'true'); chart.setAttribute('aria-label', 'The harbour at Tyre');
const rays = Array.from({ length: 32 }, (_, i) => { const a = i * Math.PI / 16; return `<path d="M588 372L${(588 + 1100 * Math.cos(a)).toFixed(0)} ${(372 + 1100 * Math.sin(a)).toFixed(0)}"/>`; }).join('');
const rose = [[0, 34], [45, 22], [22.5, 14], [67.5, 14]].map(([t, r]) => [0, 90, 180, 270].map(q => `<path transform="rotate(${q + t})" d="M0-${r}L${r * .17} ${-r * .17}L0 0Z"/><path class="dim" transform="rotate(${q + t})" d="M0-${r}L${-r * .17} ${-r * .17}L0 0Z"/>`).join('')).reverse().join('');
chart.innerHTML = `<div class="map"><svg class="base" viewBox="0 0 1000 ${HEIGHT}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs><radialGradient id="sW" cx=".58" cy=".62" r=".75"><stop offset="0" class="w1"/><stop offset="1" class="w2"/></radialGradient>
  <filter id="sR" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="5" seed="4"/><feDiffuseLighting surfaceScale="2.6" lighting-color="#fff"><feDistantLight azimuth="235" elevation="52"/></feDiffuseLighting><feComposite in2="SourceGraphic" operator="in"/></filter>
  <filter id="sE" x="-.05" y="-.05" width="1.1" height="1.1"><feGaussianBlur in="SourceAlpha" stdDeviation="1.6" result="b"/><feSpecularLighting in="b" surfaceScale="3" specularConstant=".8" specularExponent="16" lighting-color="#ffe9c0" result="s"><feDistantLight azimuth="235" elevation="40"/></feSpecularLighting><feComposite in="s" in2="SourceAlpha" operator="in"/></filter></defs>
  <rect class="water" x="-20" y="-20" width="1040" height="${HEIGHT + 40}"/><g class="rays">${rays}</g>
  <g class="rings"><path d="${LAND}" stroke-width="17"/><path d="${LAND}" stroke-width="10.500"/><path d="${LAND}" stroke-width="5"/></g>
  <path class="land" d="${LAND}"/><path class="grain" d="${LAND}" filter="url(#sR)"/><path d="${LAND}" fill="#000" filter="url(#sE)"/><path class="coast" d="${LAND}"/>
  <g class="deep" transform="translate(546 228) scale(.5)">${WORDS.sea.spell.map((l, i) => `<path transform="translate(${i ? 0 : 118})" d="${LETTERS[l].d}"/>`).join('')}</g><g class="rose" transform="translate(588 372)"><circle r="38"/><circle r="26"/>${rose}</g></svg>
  <svg class="live" viewBox="0 0 1000 ${HEIGHT}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g class="lanes">${Object.entries(LANES).map(([k, d]) => `<path data-lane="${k}" d="${d}"/>`).join('')}</g><g class="tyre" transform="translate(${at('tyre')})"><circle r="7"/><circle r="3"/><text x="9" y="24">Tyre</text></g><g class="ship">${SHIP}</g></svg>
  <div class="ports"></div><div class="landing" hidden></div></div>
  <header><h2></h2><button class="shut" aria-label="Back to the board"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button></header>
  <section class="speech"><div class="row"><h3>Say one word in the next fight</h3><p class="rival"></p></div><div class="words"></div><div class="abc" aria-label="Your letters"></div></section>`;
document.body.append(chart);

const map = $('.map', chart), ship = $('.ship', chart), lane = k => $(`[data-lane="${k}"]`, chart);
const done = S => 1 - S.ship.left / PORTS[S.ship.port].steps; // how much of the voyage is behind her
let where = 0, moving = 0;
// out for the first half, home for the second
function put(port, t) {
  const p = lane(port), n = p.getTotalLength(), out = t < .5, s = n * (out ? t * 2 : 2 - t * 2), a = p.getPointAtLength(s), b = p.getPointAtLength(Math.max(0, Math.min(n, s + (out ? 2 : -2)))); where = t;
  ship.setAttribute('transform', `translate(${a.x.toFixed(1)} ${a.y.toFixed(1)}) scale(${(b.x > a.x + .01 || (Math.abs(b.x - a.x) <= .01 && !out) ? 1 : -1) * .82} .82)`);
}
function sail(port, from, to, ms, then) {
  cancelAnimationFrame(moving); if (still) { put(port, to); return then?.(); }
  const t0 = performance.now(), go = now => { const k = Math.min(1, (now - t0) / ms), e = k < .5 ? 2 * k * k : 1 - (2 - 2 * k) ** 2 / 2; put(port, from + (to - from) * e); if (k < 1) moving = requestAnimationFrame(go); else then?.(); };
  moving = requestAnimationFrame(go);
}
// the ports are buttons laid over the drawing, so they stay readable at any size
function spots() {
  const w = map.clientWidth, h = map.clientHeight, k = Math.max(w / 1000, h / HEIGHT), x0 = (w - 1000 * k) / 2, y0 = (h - HEIGHT * k) / 2;
  for (const b of chart.querySelectorAll('.port')) { const [x, y] = PLACES[b.dataset.port], half = b.offsetWidth / 2, px = x0 + x * k; b.style.left = Math.max(half + 8, Math.min(w - half - 8, px)) + 'px'; b.style.top = y0 + y * k + 'px'; b.style.setProperty('--dx', px - Math.max(half + 8, Math.min(w - half - 8, px)) + 'px'); }
}
function draw() {
  const g = G(), S = sea(); if (!S) return; const out = S.ship, here = !out || out.sent === g.round;
  $('h2', chart).textContent = !out ? 'Where will she sail?' : here ? `She sails for ${PORTS[out.port].name}` : done(S) < .5 ? `Bound for ${PORTS[out.port].name}` : `Coming home from ${PORTS[out.port].name}`;
  chart.classList.toggle('away', !here); chart.classList.toggle('home', !out);
  $('.ports', chart).innerHTML = Object.entries(PORTS).map(([k, p]) => { const mine = out?.port === k, ls = mine ? out.letters : S.ports[k] || [], silver = mine ? out.silver : R.silverOf(S, k);
    return `<button class="port${mine ? ' on' : ''}" data-port="${k}" ${here ? '' : 'disabled'} aria-pressed="${mine}"><span class="cargo">${ls.map(l => `<i title="${l}">${letter(l)}</i>`).join('')}${silver ? `<i class="silver">${silver}<small>gold</small></i>` : ''}</span><b>${p.name}</b><small>${mine && !here ? `home in ${Math.ceil(out.left / 2) === out.left ? out.left : `${Math.ceil(out.left / 2)} to ${out.left}`} round${out.left > 1 ? 's' : ''}` : rounds(k)}</small></button>`; }).join('');
  for (const k in PORTS) lane(k).classList.toggle('on', out?.port === k);
  const foe = S.next && g.players[S.next.opp], said = S.next?.word;
  $('.rival', chart).innerHTML = !foe ? 'Wild creatures next. They have no words.' : said ? `<span></span> will say ${word(said)} <b>${WORDS[said].means}</b>. ${WORDS[said].them}.` : '<span></span> is next, and has no word.';
  const nm = $('.rival span', chart); if (nm) nm.textContent = name(foe);
  $('.words', chart).innerHTML = Object.entries(WORDS).filter(([w, x]) => !x.hidden || R.canSpell(S, w)).map(([w, x]) => { const can = R.canSpell(S, w), tired = can && S.last === w;
    return `<button class="word${S.word === w ? ' on' : ''}${can ? '' : ' cannot'}${x.hidden ? ' god' : ''}" data-word="${w}" ${can && !tired ? '' : 'disabled'} aria-pressed="${S.word === w}">${word(w, S.letters)}<b>${x.means}</b><small>${tired ? 'Said last time' : x.does}</small></button>`; }).join('');
  $('.abc', chart).innerHTML = Object.entries(LETTERS).map(([l, x]) => S.letters.includes(l) ? `<i title="${l}: ${x.means}">${letter(l)}<b>${x.to}</b></i>` : '<i class="no"></i>').join('');
  spots();
}

// ---------- a letter comes ashore: what it was, and what it became ----------
let after = null;
function land(news, then) {
  const box = $('.landing', chart); if (!news.length) return then();
  box.innerHTML = news.map(({ letter: l, from }, i) => `<figure style="--n:${i}"><div class="ashore">${letter(l)}<span>${LETTERS[l].to}</span></div><figcaption><b>${l}</b>${LETTERS[l].means}<small></small></figcaption></figure>`).join('');
  box.querySelectorAll('small').forEach((e, i) => { e.textContent = PORTS[news[i].from] ? `from ${PORTS[news[i].from].name}` : `heard from ${news[i].from}`; });
  box.hidden = false; $('h2', chart).textContent = news.length > 1 ? 'New letters' : 'A new letter';
  const end = () => { if (after !== end) return; after = null; box.hidden = true; then(); }; after = end; setTimeout(end, still ? 3500 : 3600 + 700 * news.length);
}

// ---------- open and shut ----------
let back = null, seen = '', shown = null;
function open(news = []) {
  const S = sea(); if (!S || !chart.hidden) return; back = document.activeElement; chart.hidden = false; draw();
  const p = S.ship?.port, home = S.home?.round === G().round && S.home.port;
  if (p) { const t = done(S), from = shown?.port === p && shown.sent === S.ship.sent ? shown.t : t; put(p, from); if (from !== t) sail(p, from, t, 1800); shown = { port: p, sent: S.ship.sent, t }; }
  else if (home && news.length) sail(home, shown?.t ?? .7, 1, 1500);
  else put('kition', 0);
  S.news = []; land(news, draw); chart.focus({ preventScroll: true });
}
function shut() { if (chart.hidden) return; after = null; $('.landing', chart).hidden = true; cancelAnimationFrame(moving); chart.hidden = true; plaque(); back?.isConnected && back.focus?.({ preventScroll: true }); }
chart.addEventListener('click', e => {
  if (after) return after(); const b = e.target.closest('button'); if (!b) return; if (b.matches('.shut')) return shut();
  const g = G(), S = sea();
  if (b.dataset.word) { R.speak(g, b.dataset.word); draw(); $(`[data-word="${b.dataset.word}"]`, chart)?.focus({ preventScroll: true }); }
  if (b.dataset.port) { const p = b.dataset.port, same = S.ship?.port === p; if (same) { R.recall(g); shown = null; cancelAnimationFrame(moving); put('kition', 0); } else { R.send(g, p); shown = { port: p, sent: g.round, t: 0 }; sail(p, 0, Math.min(.12, 60 / lane(p).getTotalLength() / 2 + .02), 1400); } draw(); $(`[data-port="${p}"]`, chart)?.focus({ preventScroll: true }); }
});
// while the chart is up, Agora's keys rest
addEventListener('keydown', e => { if (chart.hidden) return; if (e.key === 'Escape') { e.preventDefault(); after ? after() : shut(); } if (e.key === 'Tab') { const f = [...chart.querySelectorAll('button:not(:disabled)')], i = f.indexOf(document.activeElement); e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length]?.focus(); } if (!/^(Enter| )$/.test(e.key)) e.stopImmediatePropagation(); }, true);
addEventListener('resize', () => { if (!chart.hidden) spots(); });

// ---------- the plaque beside the board ----------
const stone = Object.assign(document.createElement('button'), { id: 'harbour', type: 'button', className: 'btn' }); let sig = '';
function plaque() {
  const g = G(), S = sea(), game = $('#game'); if (!S || !game) return; stone.hidden = !!g.over;
  const wide = !!$('#lobby')?.getClientRects().length, home = wide ? game : $('#tools'); if (stone.parentElement !== home) home.append(stone); document.documentElement.classList.toggle('harbour-wide', wide);
  const now = JSON.stringify([S.word, S.ship, wide]); if (now === sig) return; sig = now;
  const w = S.word, h = S.ship; stone.classList.toggle('waits', !h);
  stone.innerHTML = `<span class="say">${w ? word(w) : ''}<b>${w ? WORDS[w].means : 'No word'}</b></span><span class="trip"><svg viewBox="-36 -38 72 56" aria-hidden="true">${SHIP}</svg>${h ? `<em style="--t:${Math.round(100 * done(S))}%"></em>` : '<b>In harbour</b>'}</span>`;
  stone.setAttribute('aria-label', `Harbour. ${w ? 'Your word is ' + WORDS[w].means : 'You have no word'}. ${h ? 'Your ship is away at ' + PORTS[h.port].name : 'Your ship is in harbour'}.`); stone.title = 'The harbour';
}
stone.addEventListener('click', e => { e.stopPropagation(); if (!G()?.fight) open(); });

// ---------- the words, said as the fight begins ----------
const voice = document.createElement('div'); voice.id = 'voice'; voice.setAttribute('aria-hidden', 'true'); document.body.append(voice);
function speak(F) { const { mine, theirs } = F.words; voice.innerHTML = (theirs ? `<div class="theirs">${word(theirs)}<b>${WORDS[theirs].means}</b></div>` : '') + (mine ? `<div class="mine">${word(mine)}<b>${WORDS[mine].means}</b></div>` : ''); setTimeout(() => { voice.innerHTML = ''; }, 3600); }

// ---------- watching the match ----------
let fight = null, told = -1;
const quiet = () => { const g = G(); return !g.fight && !g.over && !g.pending.length && !document.querySelector('#modal.show,#council:not([hidden]),#concordAsk,#arena3d.on:not(.planning)') && !banner() && document.querySelector('#shop .card'); };
const banner = () => { const b = $('#banner.show'); return !!b && +getComputedStyle(b).opacity > .1; }; // Agora leaves the class on after the words have faded
let calm = 0;
setInterval(() => {
  const g = G(), S = sea(); if (!S) return;
  if (g.fight && g.fight !== fight) { fight = g.fight; shut(); if (fight.words) speak(fight); } if (!g.fight) fight = null;
  plaque(); calm = quiet() ? calm + 1 : 0;
  // the chart opens itself only when there is something to choose or to see: the ship is home, or a letter has come
  if (told !== g.round && calm > 3) { told = g.round; if (!S.ship || S.news.length) open(S.news); }
}, 200);
C.harbour = { open, shut, speak };
