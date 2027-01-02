// Concord's own page: the flood where you choose, and the table where the games sit side by side.
import { GAMES, PLACES, MADE } from './places.js';
import { installTitleWater } from './title-water.mjs';
import { makeFlood } from './flood/flood.js?v=east2';
import { makeTitleRegionArt } from './title-region-art.mjs?v=east2';
import { makeTitleArt } from './title-art.js?v=motion2';
import { chart, where, SIGNS, LAMP } from './chart.js';
import { ENDINGS } from './endings.js';
import { makeGuide, FALCON } from '../guide/guide.js?v=parity1';
import { makeGoals } from '../guide/goals/goals.js';
import { makeRibbon } from './ribbon.js';
import { makeFirstSteps } from './first-steps.js?v=parity1&councilfocus=2';
import { tideline } from './tideline.js';
import { forPair,scorePanel } from './score-view.mjs';
import { makeHandoff } from './handoff.js?v=councilfocus2&concordScore=1';
import { telling, rivals } from './telling.js';
import { makeCover, warm } from './cover/cover.js';
import { ahead } from './ahead.js?v=pace10';
import { LOOKS } from '../guide/words.js';
import '../link/cast.js';
import { makeUrCabinet } from './ur-cabinet.mjs';
import { campaignSaves, saveCampaign } from './campaign-saves.mjs?archivepanel=1';

const $ = id => document.getElementById(id), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const get = (k, or = null) => { try { return JSON.parse(localStorage.getItem(k)) ?? or; } catch { return or; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* closed */ } };
const performanceQuery = new URLSearchParams(location.search), light = performanceQuery.get('perf') === 'light', diagnostic = performanceQuery.get('perfdiag') === '1';
const ORDER = Object.keys(GAMES), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

// ================================================================ the map
const pick = get('concord.pick', { games: ['vassalia', 'agora'], n: 1 });
const cabinet = makeUrCabinet({pick,start:()=> $('set').click()});
const campaigns = campaignSaves({places: PLACES, storage: () => localStorage, back: $('back'), resume: id => sit(id)});
// All ten built Concord encounters are open. These checks keep only the supported seat/map combinations.
function shut(p, games = pick.games) {
  // The optional third seat needs a real battlefield at Marib and the places after it; it must never silently fall back to the Ishtar Gate.
  if (p.games && (games.length !== p.games.length || p.games.some(g => !games.includes(g)))) return `${p.place} is ready for Vassalia and Agora only. A field there for Yew is not built yet.`;
  if (games.includes('vassalia') && !MADE.has(p.map)) return `The map of ${p.land} is still being drawn.`;
  return '';
}
const root = $('title').style, lampAt = (x, y) => { root.setProperty('--lx', Math.round(x) + 'px'); root.setProperty('--ly', Math.round(y) + 'px'); }; // the carved letters and frames catch the same lamp as the stone
let sceneN = Math.min(pick.n, PLACES.length), stormOn = false, pendingLit = Object.fromEntries(ORDER.map(g => [g, pick.games.includes(g)]));
let storm = null, lastFit = null;
// The still title needs no flood context or native asset downloads.
const getStorm = () => {
  if (!storm) {
    storm = makeFlood($('relief'), { calm, places: PLACES, first: sceneN, onlamp: lampAt, lit: pendingLit }) || flatPicture();
    if(lastFit)storm.fit(lastFit);
  }
  return storm;
};
// Regional artwork keeps its original loading/fallback behaviour.
const regionArt = makeTitleRegionArt($('title'), n => { if (sceneN === n) relief.stop(); });
const photoArt = makeTitleArt($('title'), () => { relief.go(sceneN); fit(); relief.start(); });
const pictured = () => photoArt.active(sceneN) || sceneN === 7 || regionArt.ready(sceneN);
const relief = {
  start() { if (!pictured() && !stormOn) { getStorm().start(); stormOn = true; storm.light(pendingLit); } },
  light(o) { pendingLit = o; if (stormOn) storm.light(o); },
  stop() { if (stormOn) storm.stop(); stormOn = false; },
  go(n) {
    const was = sceneN; sceneN = n;
    document.body.classList.toggle('marib', n === 7);
    regionArt.select(n); photoArt.select(n);
    if (pictured()) { this.stop(); return; }
    const native = getStorm();
    if (was === 6 || was === 7) native.size(); native.go(n); if (!stormOn && (!$('title').hidden || !$('ending').hidden)) this.start();
  },
  close(p) { if (!pictured()) getStorm().close(p); },
  size() { if (!pictured()) getStorm().size(); },
  fit(r) { lastFit=r; if (!pictured()) getStorm().fit(r); },
  aim(x, y) { if (pictured()) lampAt(x, y); else getStorm().aim(x, y); },
  restLamp() { if (!pictured()) getStorm().restLamp?.(); },
  spot(at) { return pictured() ? [innerWidth * (typeof at === 'string' ? .55 + .13 * ORDER.indexOf(at) : .68), innerHeight * .74] : getStorm().spot(at); },
};
// A browser that can't draw the scene is shown a photograph of it, and everything else still works.
function flatPicture() { document.body.classList.add('flat'); const no = () => {}, mid = () => [innerWidth * .68, innerHeight * .6]; return { fit: no, size: no, go: no, light: no, aim: lampAt, close: no, start: no, stop: no, spot: at => typeof at === 'string' ? [innerWidth * (.55 + .13 * ORDER.indexOf(at)), innerHeight * .74] : mid() }; }
$('rivers').innerHTML = ORDER.map(g => `<button data-g="${g}"><i>${LAMP}</i><b>${GAMES[g].name}</b><span>${(w => `${w.verb} ${w.what}${w.short ? `, ${w.short}` : ''}`)(window.CONCORD_PLAIN.goals[g])}</span></button>`).join('');
$('marks').innerHTML = PLACES.map(p => `<button data-n="${p.n}"><svg viewBox="0 0 40 40" aria-hidden="true"><path d="${SIGNS[p.n]}"/></svg><span></span></button>`).join('');
$('chart').innerHTML = chart(pick.n);
function drawTitle() {
  for (const b of $('rivers').children) b.setAttribute('aria-pressed', pick.games.includes(b.dataset.g));
  for (const r of $('chart').querySelectorAll('.river')) r.classList.toggle('on', r.dataset.r === 'one' ? pick.games.length > 1 : pick.games.includes(r.dataset.r));
  relief.light(Object.fromEntries(ORDER.map(g => [g, pick.games.includes(g)]))); relief.go(pick.n);
  const p = PLACES[pick.n - 1], why = shut(p), few = pick.games.length < 2, [cx, cy] = where(p.n); $('chart').innerHTML = chart(p.n); const ring = $('chart').querySelector('.here'); ring.setAttribute('cx', cx); ring.setAttribute('cy', cy);
  for (const b of $('marks').children) {
    const q = PLACES[b.dataset.n - 1], no = shut(q); b.classList.toggle('shut', !!no);
    b.setAttribute('aria-pressed', q.n === pick.n); b.setAttribute('aria-label', `${q.place}, ${q.land}${no ? '. ' + no : ''}`); b.querySelector('span').textContent = q.place;
  }
  $('where').innerHTML = `<b>${esc(p.place)}</b><i>${esc(p.land)}</i><span>${esc(p.line)}</span>`; $('title').style.setProperty('--accent', LOOKS[p.n].accent);
  $('set').disabled = few || !!why; $('why').textContent = few ? 'Choose at least two.' : why || (p.games ? `${p.place} uses Vassalia and Agora.` : '');
  campaigns.draw(pick.n);
  cabinet.show(); put('concord.pick', pick);
}
const tallPage = () => innerWidth <= 760;
function fit() { // the place stands in the part of the page with no words on it
  const w = innerWidth, h = innerHeight, tall = tallPage(), left = tall ? 0 : Math.min(620, w * .4);
  relief.fit(tall ? { x: 0, y: 0, w, h: h * .5 } : { x: left, y: 0, w: w - left, h: h - 130 }); relief.size();
}
const place = fit;
let firstOfferReady=false;
$('rivers').onclick = e => { const g = e.target.closest('button')?.dataset.g; if (!g) return; cabinet.clear(); pick.games = ORDER.filter(x => x === g ? !pick.games.includes(x) : pick.games.includes(x)); drawTitle(); if(firstOfferReady||!$('firstStepsOffer').hidden)firstSteps.offer(); };
$('marks').onclick = e => { const n = +e.target.closest('button')?.dataset.n; if (n) { cabinet.clear(); pick.n = n; const seats = PLACES[n-1].games; if (seats) pick.games = [...seats]; drawTitle(); if(firstOfferReady||!$('firstStepsOffer').hidden)firstSteps.offer(); } };
installTitleWater($('title'));
addEventListener('pointermove', e => {
  if (!$('title').hidden && !calm && e.pointerType !== 'touch') { lampAt(e.clientX, e.clientY); relief.aim(e.clientX, e.clientY); }
}, { passive: true });
// Finger/gesture users keep a still light; no artificial pointer chasing.
addEventListener('pointerdown', e => { if (!$('title').hidden && e.pointerType === 'touch') { relief.restLamp?.(); lampAt(innerWidth * .62, innerHeight * .46); } }, { passive: true });
addEventListener('resize', () => { if (!$('title').hidden) place(); else seat(); if (!$('ending').hidden) fit(); });
const guide = makeGuide({ relief, refit: () => fit(), GAMES, PLACES, get, put, esc, order: ORDER, pick, calm });
$('ask').onclick = $('guideBtn').onclick = () => guide.open();
guide.shut(() => { if (S) face(front); });
guide.replay(() => { relief.close(null); guide.opening(() => { place(); drawTitle(); }); });
$('set').onclick = () => { const p = PLACES[pick.n - 1]; warm(p.n); goals.prepare([...pick.games], p.n); ahead(p, [...pick.games], {ur3d:tryUr3d, bounded:light}); guide.brief(p, [...pick.games], begin); }; // the place first, then the table. While it is read, the games' files are on their way
const firstSteps = makeFirstSteps({pick,story:()=>guide.opening(()=>{place();drawTitle()}),begin:()=>{const p=PLACES[pick.n-1];warm(p.n);ahead(p,[...pick.games],{ur3d:tryUr3d,bounded:light});begin(true)},face,refit:()=>seat(),focused:()=>front});
addEventListener('concord-firststeps-revisit',()=>{if(S)firstSteps.revisit(S);else firstSteps.offer()});
const castFor = p => p.cast ? { cast: window.CONCORD.pickCast() } : {}; // who you meet in both games
let beginning = false;
function begin(quick = false) {
  const p = PLACES[pick.n - 1]; if (beginning || pick.games.length < 2 || shut(p)) return drawTitle();
  beginning = true;
  const saved = saveCampaign(() => localStorage, { n: p.n, games: [...pick.games], ...cabinet.take(), ...castFor(p), map: p.map, house: p.house, head: p.head, battle: p.battle || 'ishtar', mode: p.mode });
  if (!saved) { beginning = false; drawTitle(); $('why').textContent = 'Could not save a new campaign. Your saved campaigns have not been deleted.'; return; }
  const id = saved.id;
  let told; scenes = new Promise(ok => { told = ok; }); sit(id).then(async () => { if (S?.id !== id) return; if (quick) firstSteps.launch(S); else { await aims(); if (S?.id === id) firstSteps.arrival(S); } }).then(told, told).finally(() => { beginning = false; });
}
if (new URLSearchParams(location.search).get('watch')) { // the table plays itself
  const id = 'watch' + Date.now().toString(36), p = PLACES[0]; put('concord.' + id, { id, n: 1, watch: true, flat: new URLSearchParams(location.search).has('flat'), games: ['vassalia', 'agora'], ...castFor(p), map: p.map, house: p.house, head: p.head, mode: p.free, made: Date.now() }); addEventListener('load', () => setTimeout(() => sit(id), 2600));
}
// ================================================================ the table
let S = null, view = get('concord.view', 'beside'), front = null, C = null, off = null, windows = {};
// Narrow touch screens use full-size game seats, not a shrunken desktop table.
// The same linked frames stay alive when another one is visible.
const touchTable = matchMedia('(hover:none) and (pointer:coarse)');
const compactTable = () => innerWidth < 700 || (touchTable.matches && innerWidth < 1100);
const gameSwitch = Object.assign(document.createElement('nav'), {id: 'gameSwitch', hidden: true});
gameSwitch.setAttribute('aria-label', 'Switch game');
const home = $('home'); home.textContent = 'Return to Concord home';
home.setAttribute('aria-label','Home · Return to title'); home.title = 'Home · Return to title';
$('frames').before(gameSwitch);
gameSwitch.addEventListener('click', e => {
  const g = e.target.closest('button[data-game]')?.dataset.game;
  if (g) face(g);
});
function showGameSwitch(compact = compactTable() && view !== 'apart') {
  gameSwitch.hidden = !S || !(compact || (S.games.length===2&&S.games.includes('vassalia')&&S.games.includes('agora')&&view!=='apart')); 
  const buttons = gameSwitch.querySelectorAll('button[data-game]');
  for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.game === front));
}
touchTable.addEventListener('change', () => { touchViewport(); seat(); });
function touchViewport() {
  const vv = window.visualViewport;
  // Use the real visible viewport when its scale is unchanged; leave pinch
  // zoom and desktop uses alone. CSS also reserves a small gesture strip.
  const h = touchTable.matches && vv && Math.abs(vv.scale - 1) < .01 ? Math.floor(vv.height) : null;
  if (h) $('table').style.setProperty('--concord-visible-height', h + 'px');
  else $('table').style.removeProperty('--concord-visible-height');
}
touchViewport();
window.visualViewport?.addEventListener('resize', () => { touchViewport(); seat(); });
window.addEventListener('resize', () => { touchViewport(); seat(); });
// Optional visual experiment for this URL only. Never persist or change a match's rules/access.
const tryUr3d = new URLSearchParams(location.search).get('ur3d') === '1';
const src = g => { const q = new URLSearchParams({ game: g, s: S.id, ui: 'councilfocus2' }); if (light) q.set('perf','light'); if (diagnostic) q.set('perfdiag','1'); if (g === 'vassalia') q.set('map', S.map); if (g === 'agora') { q.set('mode', S.mode); if (tryUr3d && S.n === 1 && S.mode === 'saga' && !S.flat) q.set('ur3d', '1'); if (S.watch) q.set('tut', '0'); if (S.flat) q.set('flat', '1'); } if (g === 'yew') q.set('battle', S.battle || 'ishtar'); return 'play/?' + q; };
const load = f => new Promise((ok, no) => { const s = document.createElement('script'); s.src = f; s.onload = ok; s.onerror = no; document.head.append(s); });
async function sit(id) {
  S = get('concord.' + id); if (!S) return drawTitle(); if (!S.watch && !S.done) put('concord.last', id); guide.sit(S);
  window.CONCORD = C = { game: 'table', session: id };
  await load('link/bus.js'); await load('link/links.js'); await load('link/cast.js'); await load('link/slip.js'); await load('link/asks.js');
  window.dispatchEvent(new CustomEvent('concord-sit', { detail: S }));
  relief.stop(); $('title').hidden = true; $('table').hidden = false; $('ending').hidden = true; delete $('table').dataset.archiveOnly;
  if (S.done && !S.watch) {
    // Completed native matches normally clear their playable slots. Opening a
    // saved result must never mount fresh child games in that session.
    $('table').dataset.archiveOnly = '1'; gameSwitch.hidden = true;
    history.replaceState(null, '', '#' + id);
    if (S.games.every(g => typeof C.standing(g)?.over?.won === 'boolean')) ending(true);
    else {
      $('ending').innerHTML = '<div class="plate"><h2 id="endH">Saved campaign</h2><p>This campaign is marked finished, but its final records are incomplete. Your saved campaign has not been changed.</p><div class="row"><button class="big" data-end="map">Back to the map</button></div></div>';
      $('ending').prepend($('relief')); $('ending').hidden = false; relief.light(Object.fromEntries(ORDER.map(g => [g, false]))); relief.go(S.n); fit(); relief.start(); $('ending').querySelector('button').focus();
    }
    return;
  }
  front = S.games.includes(front) ? front : S.games[0]; gameSwitch.innerHTML = S.games.map(g => `<button type="button" data-game="${g}" aria-pressed="false">${esc(GAMES[g].name)}</button>`).join(''); $('news').innerHTML = ''; $('views').innerHTML = VIEWS.map(([k, t, d]) => `<button data-v="${k}" title="${t}" aria-label="${t}"><svg viewBox="0 0 26 18" aria-hidden="true">${d}</svg></button>`).join('');
  $('frames').innerHTML = S.games.map(g => `<div class="seat" data-g="${g}"><iframe title="${GAMES[g].name}" allow="autoplay; fullscreen; gamepad"></iframe></div>`).join('');
  ribbons = Object.fromEntries(S.games.map(g => { const r = makeRibbon(g, () => face(g)); document.querySelector(`.seat[data-g="${g}"]`).append(r.el); return [g, r]; }));
  off = C.on(heard); history.replaceState(null, '', '#' + id); warm(S.n); setView(view === 'apart' ? 'beside' : view); stands();
}
if(light||diagnostic) import('./performance-dock.mjs').then(({installPerformanceDock})=>installPerformanceDock({light,diagnostic,focused:()=>front,seat:()=>view==='apart'?windows[front]:document.querySelector('.seat[data-g='+front+'] iframe')?.contentWindow,home:()=>!S}));
const sitting = () => [...document.querySelectorAll('.seat')].map(el => ({ g: el.dataset.g, el, frame: el.querySelector('iframe') }));
const reopen = g => { const s = sitting().find(x => x.g === g); if (!s) return; s.el.querySelector('.gone')?.remove(); s.frame.src = src(g); s.frame.contentWindow.CONCORD = s.frame.contentWindow.CONCORD_DOOR = null; cover.veil(s); };
const cover = makeCover($('frames'), { GAMES, calm, again: reopen });
const VIEWS = [['beside', 'Side by side', '<path d="M1 1h24v16H1zM13 1v16"/>'], ['big', 'One large', '<path d="M1 1h24v16H1zM18 1v16"/>'], ['apart', 'Separate windows', '<path d="M1 3h11v13H1zM15 1h10v13H15z"/>']];
const goals = makeGoals({ GAMES, get, put, esc, calm, falcon: FALCON, row: (games, n) => guide.crossing(games, n), frames: $('frames') });
// What each game asks of you, played over the windows while the games load beneath (guide/goals/goals.js).
const aims = again => { if (S && view !== 'apart') return goals.play({ games: S.games, n: S.n, again, box: g => boxes[g] }).then(() => { if (S) face(front); }); };
guide.regoal(() => aims(true));
let boxes = {}, ribbons = {}, scenes = null;
const TOP = 30; // the ribbon over each window
function setView(v) {
  const was = view; view = v; put('concord.view', v); for (const b of $('views').children) b.setAttribute('aria-pressed', b.dataset.v === v);
  const seats = [...document.querySelectorAll('.seat')];
  document.querySelector('.away')?.remove();
  if (v === 'apart') {
    firstSteps.end(); showGameSwitch(false); goals.stop(); cover.stop(); scenes = null;
    for (const s of seats) { s.hidden = true; s.firstChild.removeAttribute('src'); s.firstChild.dataset.at = ''; }
    $('frames').insertAdjacentHTML('beforeend', `<div class="away"><h2>Put them where you like</h2><p>Each game opens in a window of its own. Leave this page open behind them, or close it: the games stay joined.</p><div class="row">${S.games.map(g => `<button class="big" data-open="${g}">Open ${GAMES[g].name}</button>`).join('')}</div></div>`);
    return;
  }
  if (was === 'apart') for (const w of Object.values(windows)) if (w && !w.closed) w.close();
  windows = {}; const fresh = seats.map(s => s.firstChild).filter(f => !f.dataset.at); for (const s of seats) s.hidden = false; for (const f of fresh) f.dataset.at = '1';
  seat(); if (fresh.length) cover.down({ n: S.n, place: PLACES[S.n - 1].place, seats: sitting, until: scenes, open: () => { for (const s of sitting()) if (fresh.includes(s.frame)) s.frame.src = src(s.g); } }).then(yes => { if (yes && S) face(front); }); // one picture over the whole table until every game is ready
  scenes = null;
}
// Where each game sits. A game that needs more room than its seat is drawn at the size it needs and shrunk to fit.
function seat() {
  if (!S || view === 'apart') return;
  const tall = compactTable(); showGameSwitch(tall);
  const w = $('frames').clientWidth, h = $('frames').clientHeight, n = S.games.length, gap = 3, box = {};
  const rest = S.games.filter(g => g !== front);
  if (tall) S.games.forEach(g => { box[g] = g === front ? [0, 0, w, h] : null; });
  else if (view === 'big') { const side = Math.round(Math.max(300, w * .3)); box[front] = [0, 0, w - side - gap, h]; rest.forEach((g, i) => { const k = (h - gap * (rest.length - 1)) / rest.length; box[g] = [w - side, i * (k + gap), side, k]; }); }
  else if (n === 3 && w < 1700) { const a = Math.round(w * .5); box[S.games[0]] = [0, 0, a - gap, h]; [S.games[1], S.games[2]].forEach((g, i) => { const k = (h - gap) / 2; box[g] = [a, i * (k + gap), w - a, k]; }); }
  else S.games.forEach((g, i) => { const k = (w - gap * (n - 1)) / n; box[g] = [i * (k + gap), 0, k, h]; });
  boxes = box;
  for (const s of document.querySelectorAll('.seat')) {
    const b = box[s.dataset.g], f = s.firstChild; s.hidden = !b; s.classList.toggle('on', s.dataset.g === front && n > 1 && !tall); if (!b) continue;
    Object.assign(s.style, { left: b[0] + 'px', top: b[1] + 'px', width: b[2] + 'px', height: b[3] + 'px' });
    const paired=S.games.length===2&&S.games.includes('vassalia')&&S.games.includes('agora'),top=paired?0:TOP; const need = GAMES[s.dataset.g], k = tall ? 1 : Math.max(.3, Math.min(1, b[2] / need.least, (b[3] - top) / need.tall)); f.style.top = top + 'px'; f.style.width = b[2] / k + 'px'; f.style.height = (b[3] - top) / k + 'px'; f.style.setProperty('--command-frame-height',(b[3] - top) / k + 'px'); f.style.transform = `scale(${k})`;
  }
}
function face(g) { if (!S?.games.includes(g)) return; front = g; if (view === 'apart') { handoff.update(); return windows[g]?.focus?.(); } seat(); document.querySelector(`.seat[data-g="${g}"] iframe`)?.contentWindow?.focus(); handoff.update(); }
$('views').onclick = e => { const v = e.target.closest('button')?.dataset.v; if (v) setView(v); };
$('frames').onclick = e => {
  const o = e.target.closest('[data-open]')?.dataset.open, r = e.target.closest('[data-again]')?.dataset.again;
  if (o) { const i = S.games.indexOf(o), n = S.games.length, w = Math.floor(screen.availWidth / n); windows[o] = window.open(src(o).replace('play/?', 'play/window.html?'), 'concord-' + o, `popup,left=${(screen.availLeft || 0) + i * w},top=${screen.availTop || 0},width=${w},height=${screen.availHeight}`); if (!windows[o]) say('seal', 'Your browser held that window back. Allow pop-ups here, then try again.'); }
  if (r) reopen(r);
};
$('home').onclick = () => {
  firstSteps.end(); goals.stop(); cover.stop(); off?.(); gameSwitch.hidden = true; delete $('table').dataset.archiveOnly; $('frames').innerHTML = ''; $('table').hidden = true; $('title').hidden = false; history.replaceState(null, '', location.pathname + (tryUr3d||light||diagnostic?'?'+new URLSearchParams({...tryUr3d&&{ur3d:'1'},...light&&{perf:'light'},...diagnostic&&{perfdiag:'1'}}):'')); S = null; handoff.hide(); guide.sit(null); place(); drawTitle(); relief.start();
};
// Alt and a number brings a game forward; ` moves to the next. The games pass these keys on (link/early.js).
function key(code) { if (!S) return; if (code === 'Digit0') return guide.open(); if (code === 'Backquote') face(S.games[(S.games.indexOf(front) + 1) % S.games.length]); else { const g = S.games[+code.slice(5) - 1]; if (g) face(g); } }
addEventListener('keydown', e => { if (S && (e.code === 'Backquote' || e.altKey && /^Digit[0123]$/.test(e.code))) { e.preventDefault(); key(e.code); } });

// ---------------------------------------------------------------- what is heard at the table
function say(art, text, gain = '') {
  const n = $('news'); n.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true">${C.ART[art] || C.ART.seal}</svg><span>${esc(text)}</span>${gain ? `<b>${esc(gain)}</b>` : ''}`; n.classList.remove('in'); void n.offsetWidth; n.classList.add('in');
}
function heard(m) {
  firstSteps.heard(m);
  if (m.what?.slip) { say(m.what.art, m.what.say, m.what.gain); guide.note(m.from, m.what); }
  if (m.what?.key) key(m.what.key);
  if (m.what?.focus && S.games.includes(m.from) && front !== m.from && (!compactTable() || view === 'apart')) { front = m.from; if (view === 'beside') seat(); else for (const s of document.querySelectorAll('.seat')) s.classList.toggle('on', s.dataset.g === front); }
  if (m.what === 'standing') stands();
}
const river = tideline($('strip'));
// The table reads native gate evidence only. In Agora, the native Fight
// cue already excludes live combat, pending choices and waived meetings.
// In Vassalia, the awaited plate exists only after the last turn is over.
function liveGate(g, st) {
  try {
    const w = view === 'apart' ? windows[g] : document.querySelector(`.seat[data-g="${g}"] iframe`)?.contentWindow;
    const n = w?.CONCORD; if (!n || n.session !== S.id) return null;
    if (g === 'agora' && w.document.querySelector('#shopbar [data-concord-handoff=waiting]')) return n.held?.() || null;
    if (g === 'vassalia' && n.waits && n.meet?.shown() && w.document.querySelector('#concordMeet .go:not([hidden])')) {
      const stage = [2,3,4].find(s => n.meet.turnFor(s, st.vassalia?.of) === st.vassalia?.round);
      return stage && st.agora && st.agora.stage < stage ? {stage} : null;
    }
  } catch { /* unavailable, closed or cross-origin: never infer a gate */ }
  return null;
}
const handoff = makeHandoff({
  frames: $('frames'),
  source: () => {
    if (!S || S.watch || S.done || $('table').hidden) return null;
    const standings = Object.fromEntries(S.games.map(g => [g,C.standing(g)]));
    return {games:S.games,standings,front,apart:view==='apart',
      gates:{[front]:liveGate(front,standings)},
      letters: Object.fromEntries(S.games.filter(g => standings[g]?.over).map(g => [g,C.letters(g)])),
      links:C.LINKS};
  },
  focus: g => {
    if (view === 'apart' && (!windows[g] || windows[g].closed)) document.querySelector(`.away [data-open="${g}"]`)?.click();
    face(g);
  },
  resize: () => seat()
});
// Native gate/choice controls and cover can change without a standing
// event. The read-only view catches that without extra writes or listeners.
setInterval(() => handoff.update(),650);
function stands() {
  if (!S) return; for (const g of S.games) ribbons[g]?.show(C.standing(g));
  river(S.games.includes('vassalia') && C.standing('vassalia'), S.games.includes('agora') && C.standing('agora'));
  if (!S.done && S.games.every(g => C.standing(g)?.over)) { S.done = true; put('concord.' + S.id, S); setTimeout(ending, 5200); }
  handoff.update();
}
// A game's own menus can lead away from the match. The seat notices, and offers the way back.
setInterval(() => {
  if (!S || view === 'apart') return;
  for (const s of document.querySelectorAll('.seat')) {
    const f = s.firstChild; let here = true; try { const w = f.contentWindow; here = w.location.href === 'about:blank' || w.document.readyState !== 'complete' || !!w.CONCORD || /\/play\//.test(w.location.pathname); } catch { here = false; }
    if (!here && !s.querySelector('.gone')) s.insertAdjacentHTML('beforeend', `<div class="gone"><span>${GAMES[s.dataset.g].name} has left the table.</span><button class="big" data-again="${s.dataset.g}">Bring it back</button></div>`);
  }
}, 1200);
// The last page. The words are in shell/endings.js, one set for each place.
function ending(archiveOnly = false) {
  if (!S) return; const st = Object.fromEntries(S.games.map(g => [g, C.standing(g)])), wins = S.games.filter(g => st[g]?.over?.won);
  const words = ENDINGS[S.n] || ENDINGS[1], [name, text] = words[wins.length === S.games.length ? 'both' : wins[0] || 'neither'], nth = n => ['first', 'second', 'third', 'fourth'][n - 1] || 'last', carried = words.said[st.vassalia?.said];
  const row = { vassalia: v => `${v.over.won ? 'Won' : `Finished ${nth(v.place)}`} on ${v.score} points`, agora: a => a.over.won ? 'The last keeper standing' : `Out in ${nth(a.over.place)} place`, yew: y => y.over.won ? 'The line held' : 'The line broke' };
  const told = telling(C, S.games), met = rivals(C), next = PLACES[S.n], nextGames = next?.games || S.games, way = next && shut(next, nextGames); // the place after this one, and what stops you going there
  const outcome = wins.length === S.games.length ? "Victory" : wins.length === 0 ? "Defeat" : "Partial victory";
  // the same water, with only the lamps of the games you won still burning
  $('ending').innerHTML = `<div class="plate"><p class="ending-outcome" role="status">${outcome}</p><h2 id="endH">${name}</h2><p>${text}${carried ? ' ' + carried : ''}</p>${guide.first() ? `<p>${guide.first()}</p>` : ''}${told.length ? `<p class="told">${told.map(esc).join(' ')}</p>` : ''}
    <ul>${S.games.map(g => `<li><b>${GAMES[g].name}</b><span><strong class="ending-result" data-won="${!!st[g].over.won}">${st[g].over.won ? "Victory" : "Defeat"}</strong><br>${esc(row[g](st[g]))}</span></li>`).join('')}</ul>${met.length ? `<ul class="met">${met.map(r => `<li><b style="--c:${r.col}"><img src="${C.crestOf(r.id)}" alt="">${esc(r.name)}</b><span>${esc(r.text)}</span></li>`).join('')}</ul>` : ''}<details><summary>What is true here</summary><p>${words.truth}</p></details>
    ${next?.games && !way ? `<p class="told">${esc(next.place)} continues with Vassalia and Agora. Its Yew battlefield is not built yet.</p>` : ''}
    <div class="row">${next && !way ? `<button class="big" data-end="next">On to ${esc(next.place)}</button><button class="quiet" data-end="map">Back to the map</button>` : '<button class="big" data-end="map">Set out again</button>'}${archiveOnly ? '' : '<button class="quiet" data-end="look">Look at the table</button>'}</div></div>`;
  const score=scorePanel(forPair(S.games,st.vassalia,st.agora),{tiers:true});if(score)$('ending').querySelector('#endH')?.after(score);
  $('ending').prepend($('relief')); $('ending').hidden = false; relief.light(Object.fromEntries(ORDER.map(g => [g, wins.includes(g)]))); relief.go(S.n); fit(); relief.start(); $('ending').querySelector('button').focus();
}
$('ending').onclick = e => { const k = e.target.closest('button')?.dataset.end; if (!k) return; $('ending').hidden = true; relief.stop(); $('title').prepend($('relief')); if (k === 'next') { pick.n = S.n + 1; pick.games = [...(PLACES[S.n]?.games || S.games)]; } if (k !== 'look') $('home').click(); if (k === 'next') $('set').click(); };

place(); drawTitle(); relief.start();
addEventListener('storage', e => { if (/^concord\.(?:last|[a-z0-9]{9,})$/.test(e.key || '') && !$('title').hidden) drawTitle(); });
const asked = location.hash.slice(1); if (/^[a-z0-9]{9,}$/.test(asked) && get('concord.' + asked)) sit(asked);
else if (guide.fresh() && !get('concord.last') && !new URLSearchParams(location.search).get('watch')) {firstOfferReady=true;firstSteps.offer();}
