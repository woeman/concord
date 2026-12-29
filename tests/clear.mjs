// Does anything ever stand on something you need? Each game is opened at every size it is played at, every notice is fired at
// once in every state worth trying, and the screen is asked what is really on top of each button, card and number.
// THEME=limestone tries another stone (look/places.js). STATE=card picks a state and PART=1/2 every second size, so parts can run side by side.
//   node tools/serve.mjs &  then  node tests/clear.mjs [vassalia|agora|yew] [folder for pictures]     about a minute a game
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const only = process.argv[2], out = process.argv[3], B = process.env.BASE || 'http://127.0.0.1:8100', D = B + '/concord/play/?s=cleartest1&game=';
if (out) fs.mkdirSync(out, { recursive: true });
// the sizes a seat gives each game at 1280 x 800, 1440 x 900 and larger, and half a laptop screen as a window of its own
const SIZES = { vassalia: [[900, 1064], [900, 1018], [900, 1067], [1008, 854], [1280, 754], [1440, 854], [720, 875], [640, 775]], agora: [[720, 854], [700, 792], [700, 824], [889, 754], [1008, 854], [1280, 800], [640, 775]], yew: [[760, 900], [760, 520], [889, 754], [1440, 854], [720, 875]] };

const [part, parts] = (process.env.PART || '1/1').split('/').map(Number); for (const k in SIZES) SIZES[k] = SIZES[k].filter((_, i) => i % parts === part - 1);

// ---------------------------------------------------------------- what is on top of each thing you need
const NEED = {
  vassalia: '.topbar button,.hud .res,.hud .score,#round,#turn,.turnctl button,.dice,.mapctl button,.council-strip .cm,#stabs button,#minimap canvas,#card button,#card .ch,#drawer button',
  agora: '#shop .card,#shopbar button,#bench .slot,#tools .btn,#traits,#traits .bond,#lobby,#tray .it,.top .btn,.top .back,#stats span,#strip .chipx,#inspect,.btn3 .btn,.hud3 span,.logbox summary,#council button,#sel button',
  yew: '#top button,#wave b,#stats span,#deploy button,#tray button,#cmd button,#council button,#gauge,.flank,#fp-bar button,#hand button',
};
const covered = need => {
  const all = document.head.appendChild(Object.assign(document.createElement('style'), { textContent: '*,*::before,*::after{pointer-events:auto!important}' })), found = [];
  const name = e => { for (let x = e; x && x !== document.body; x = x.parentElement) if (x.id) return '#' + x.id + (x === e ? '' : ' .' + String(e.className.baseVal ?? e.className).split(' ')[0]); return '.' + e.className; };
  const seen = e => { let o = 1; for (let x = e; x; x = x.parentElement) o *= +getComputedStyle(x).opacity; return o > .3 && getComputedStyle(e).visibility !== 'hidden'; };
  const solid = e => { const s = getComputedStyle(e), a = /rgba?\(([^)]+)/.exec(s.backgroundColor)[1].split(/[ ,/]+/)[3] ?? 1; return e.matches('img,svg') || a > .3 || s.backgroundImage !== 'none' || s.borderImageSource !== 'none' || [...e.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim()); };
  const inside = (e, x, y) => { for (let q = e.parentElement; q && q !== document.body; q = q.parentElement) if (getComputedStyle(q).overflow !== 'visible') { const r = q.getBoundingClientRect(); if (x < r.left || y < r.top || x > r.right || y > r.bottom) return false; } return true; };
  for (const e of document.querySelectorAll(need)) {
    const r = e.getBoundingClientRect(); if (r.width < 8 || r.height < 8 || !seen(e)) continue;
    for (const [fx, fy] of [[.5, .5], [.1, .15], [.9, .15], [.1, .85], [.9, .85]]) {
      const x = r.left + r.width * fx, y = r.top + r.height * fy; if (x < 0 || y < 0 || x >= innerWidth || y >= innerHeight || !inside(e, x, y)) continue;
      const top = document.elementsFromPoint(x, y).find(h => h === e || e.contains(h) || h.contains(e) || solid(h) && seen(h)); if (!top || top === e || e.contains(top) || top.contains(e) || top.matches('.glint,#flourish,#musicChip,#shop *')) continue; // a sparkle, the music note, a card's own i button
      if (innerWidth <= 860 && e.closest('#drawer,#card') && /toast|Meet/.test(name(top))) continue; // a panel that fills the page: nothing else is left
      found.push(`${name(top)} covers ${name(e)}`); break;
    }
  }
  all.remove(); return [...new Set(found)];
};

// and the other way round: a notice that is up must be readable, not half behind something
const NOTES = '#concordSlip.in,#concordMeet,#race:not([hidden]),.hd:not(.out),#toast,.at-tip,.deed,#banner #banT';
const hidden = q => {
  const paints = s => (/rgba?\(([^)]+)/.exec(s.backgroundColor)?.[1].split(/[ ,/]+/)[3] ?? 1) > .3 || s.backgroundImage !== 'none' || s.borderImageSource !== 'none';
  const seen = e => { let o = 1; for (let x = e; x; x = x.parentElement) o *= +getComputedStyle(x).opacity; return o > .3; }; // one that has faded away hides nothing
  const solid = e => e.matches('img,svg,canvas') || paints(getComputedStyle(e)) || ['::before', '::after'].some(k => { const s = getComputedStyle(e, k); return s.content !== 'none' && paints(s); }) || [...e.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
  const st = document.head.appendChild(Object.assign(document.createElement('style'), { textContent: '*,*::before,*::after{pointer-events:auto!important}' })), out = [];
  for (const e of document.querySelectorAll(q)) { let o = 1; for (let x = e; x; x = x.parentElement) o *= +getComputedStyle(x).opacity; const r = e.getBoundingClientRect(); if (o < .6 || r.width < 8 || !e.checkVisibility({ visibilityProperty: true })) continue;
    for (const [fx, fy] of [[.5, .5], [.08, .12], [.92, .12], [.08, .88], [.92, .88], [.5, .1]]) { const x = r.left + r.width * fx, y = r.top + r.height * fy, h = document.elementsFromPoint(x, y).find(h => h === e || e.contains(h) || h.contains(e) || solid(h) && seen(h)); if (h && (h === e || e.contains(h) || h.contains(e) || h.matches('#flourish,.glint'))) continue; out.push(`${e.id ? '#' + e.id : '.' + e.className} is behind ${h ? h.id || h.className : 'the edge of the window'}`); break; } }
  st.remove(); return [...new Set(out)]; };

// ---------------------------------------------------------------- every notice, in every state
const LONG = 'You rolled 8 · Dhi Qar paid Dates, Basra paid Oil, Maysan paid Fish, Muthanna paid Salt. Your capital still pays tribute.';
const GAMES = {
  vassalia: {
    open: 'vassalia&map=irq', ready: () => typeof S !== 'undefined' && !!S?.easy && S.hi >= 0 && typeof myTurn === 'function' && myTurn(),
    states: { bare: () => { S.sel = -1; sideTab = null; renderAll(); }, card: () => { sideTab = null; S.sel = S.f[S.hi].cap; renderAll(); }, drawer: () => { S.sel = -1; sideTab = 'market'; renderAll(); }, 'card and drawer': () => { sideTab = 'realm'; S.sel = S.f[S.hi].cap; renderAll(); } },
    fire: { summary: () => { race.hidden = false; race.className = 'bad go'; race.innerHTML = '<p><b>Rivals settled 4 governorates and built 1 market.</b> <span>Adiabene takes the lead, 3 ahead of you.</span></p><div class="rtrack"><i class="line"></i></div>'; },
      heralds: () => { document.getElementById('race').hidden = true; for (const n of ['Diyala is yours', 'Wasit has fallen', 'You hold the crown']) herald(n, 'The Babylonians took it from you', '#a33', 'war'); }, hint: L => toast(L, 60000), slip: () => CONCORD.slip('From the storehouses of Basra', '2 Food, 1 army', 'camel'), wait: () => CONCORD.meet.show('Waiting for the tide', 'Agora is at 1-3. The tide comes in at 2-1.', 'Don’t wait') },
    tidy: () => { document.getElementById('herald').innerHTML = ''; race.hidden = true; CONCORD.meet.hide(); document.getElementById('toast').classList.remove('show'); },
  },
  agora: {
    open: 'agora&mode=sundering', ready: () => !!CONCORD.match?.() && !!document.querySelector('.sages [data-later]'),
    first: async p => { await p.locator('[data-later]').click(); await p.waitForTimeout(700); },
    states: { counsel: () => {}, planning: async () => { const G = CONCORD.match(), R = await import(new URL('js/agora/rules.js', document.baseURI)); if (G.pending.length) { document.querySelector('#council [data-invite]').click(); await new Promise(r => setTimeout(r, 500)); if (G.pending.length) [...document.querySelectorAll('.sage .btn')].at(-1).click(); } await new Promise(r => setTimeout(r, 700)); R.autoTurn(G); const me = G.players[0]; while (me.bench.length < 5) me.bench.push({ ...me.board[0], uid: G.uid++, items: [] }); me.tray.push('sword', 'rod', 'belt'); dispatchEvent(new Event('resize')); } },
    fire: { plaque: () => { document.getElementById('counsel3')?.remove(); document.body.insertAdjacentHTML('beforeend', '<div id="counsel3" class="over"><div class="deed ours"><img src="/Agora/art/h/avicenna.webp" style="aspect-ratio:2/3" alt=""><ul><li><span>Ibn Sina</span><b>1,204</b><small>damage absorbed</small><em></em></li><li><span>Al-Farabi</span><b>318</b><small>more power</small><em></em></li></ul><p>You’d have lost anyway. Ibn Sina blames the premises.</p></div><div class="deed theirs"><ul><li><span>Al-Ghazali</span><b>12</b><small>blows missed</small></li></ul></div></div>'); },
      lesson: async () => { if (!window.lessonLook) { window.lessonLook = 1; const t = await (await fetch(new URL('js/agora/tutorial.js', document.baseURI))).text(); document.head.appendChild(Object.assign(document.createElement('style'), { textContent: t.split('\n').filter(l => /^\.at-tip/.test(l)).join('\n') })); } // the game only adds this with its tutorial
        document.querySelector('.at-tip')?.remove(); document.body.insertAdjacentHTML('beforeend', '<div class="at-tip up show"><div class="at-ic">♥</div><div><div class="at-n">New</div><b>A loss</b><p>You lose health for each enemy still standing. Losses in a row pay streak gold, so a bad start can pay for a big turn later.</p></div><button class="at-b pri at-ok">Got it</button></div>'); }, title: () => { document.getElementById('banT').textContent = 'The Sundering'; document.getElementById('banP').textContent = 'The sea is at Ur again'; const b = document.getElementById('banner'); b.classList.remove('show'); void b.offsetWidth; b.classList.add('show'); }, notice: () => { const t = document.getElementById('toast'); t.textContent = 'Defeat · −4 health · Recurve Bow · +5 gold'; t.classList.add('show'); }, slip: () => CONCORD.slip('Somebody flees to you from Dhi Qar', 'Nasnas joins your bench', 'boat'), wait: () => CONCORD.meet.show('The tide is in', 'Vassalia is on turn 2. You go on together from turn 3.', 'Fight now') },
    tidy: () => { document.getElementById('counsel3')?.remove(); document.querySelector('.at-tip')?.remove(); document.getElementById('toast').classList.remove('show'); CONCORD.meet.hide(); },
  },
  yew: {
    open: 'yew&battle=sundering', ready: () => !!window.Yew?.b && !!document.querySelector('#card:not([hidden]) #card-go,#deploy:not([hidden]),#council:not([hidden])'),
    first: async p => { for (let i = 0; i < 60 && !await p.evaluate(() => { const see = e => e?.checkVisibility({ visibilityProperty: true, opacityProperty: true }); if (see(document.getElementById('ready')) && !see(document.getElementById('card'))) return true; [...document.querySelectorAll('button')].find(e => see(e) && (e.id === 'card-go' || /^skip$/i.test(e.textContent.trim())))?.click(); }); i++) await p.waitForTimeout(500); await p.waitForTimeout(1500); },
    states: { council: () => {}, fighting: async () => { document.getElementById('historical')?.click(); await new Promise(r => setTimeout(r, 300)); document.getElementById('ready')?.click(); await new Promise(r => setTimeout(r, 2500)); document.getElementById('ready')?.click(); await new Promise(r => setTimeout(r, 1500)); document.getElementById('orders-btn')?.click(); } },
    fire: { notice: () => { const t = document.getElementById('toast'); t.hidden = false; t.textContent = 'The water is over the lower quay. Archers there are slower until it goes down.'; }, slip: () => CONCORD.slip('Basra sends stakes', '6 stakes', 'spear') },
    tidy: () => { document.getElementById('toast').hidden = true; },
  },
};
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); let bad = 0, looked = 0;
await Promise.all(Object.entries(GAMES).filter(([k]) => !only || k === only).map(async ([game, g]) => {
  const p = await (await b.newContext({ viewport: { width: SIZES[game][0][0], height: SIZES[game][0][1] } })).newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); p.setDefaultTimeout(60000);
  await p.goto(B + '/concord/README.md'); await p.evaluate(theme => { if (theme) localStorage.setItem('concord.theme', theme); localStorage.setItem('anatolia81.view', 'flat'); localStorage.setItem('concord.cleartest1', JSON.stringify({ id: 'cleartest1', n: 1, games: ['vassalia', 'agora', 'yew'], map: 'irq', house: 'Sumerians of Ur', battle: 'sundering', mode: 'sundering', made: Date.now() })); }, process.env.THEME);
  await p.goto(D + g.open); await p.waitForFunction(g.ready, null, { timeout: 60000 }); await g.first?.(p); await p.waitForTimeout(800);
  for (const [state, enter] of Object.entries(g.states)) {
    if (process.env.STATE && !process.env.STATE.split(',').includes(state)) { if (game === 'agora' || game === 'yew') await p.evaluate(enter); continue; }
    await p.evaluate(enter); await p.waitForTimeout(500);
    for (const [w, h] of SIZES[game]) {
      await p.evaluate(g.tidy); await p.waitForTimeout(350); await p.setViewportSize({ width: w, height: h }); await p.waitForTimeout(500);
      const before = new Set(await p.evaluate(covered, NEED[game])); for (const x of before) { bad++; console.log(`${game} ${w}x${h} ${state}, no notices: ${x}`); }
      for (const [what, fire] of Object.entries(g.fire)) {
        await p.evaluate(fire, LONG); await p.waitForTimeout(what === 'slip' ? 700 : 350); looked++;
        const now = (await p.evaluate(covered, NEED[game])).filter(x => !before.has(x)); for (const x of now) { bad++; before.add(x); console.log(`${game} ${w}x${h} ${state}, ${what}: ${x}`); }
        for (const x of await p.evaluate(hidden, NOTES)) if (!before.has(x)) { bad++; before.add(x); console.log(`${game} ${w}x${h} ${state}, ${what}: ${x}`); }
      }
      if (out) await p.screenshot({ timeout: 90000, path: `${out}/${game}-${w}x${h}-${state.replaceAll(' ', '-')}.png` });
    }
  }
  if (errs.length) { bad++; console.log(game, 'page errors:', [...new Set(errs)]); }
}));
console.log(`${looked} notices looked at, ${bad} standing on something`); await b.close(); process.exit(bad ? 1 : 0);
