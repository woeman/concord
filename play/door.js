// The door into a game: play/?game=vassalia&map=irq&s=<session>
// The game's own page is fetched, a few of Concord's scripts are added at set places, the address is changed to the game's
// real one (same site, so the browser allows it), and the page is written into this window. From then on it is the real game.
(async () => {
  const q = new URLSearchParams(location.search), here = new URL('../', location.href), root = new URL('../', here);
  const game = q.get('game'), session = (q.get('s') || '').replace(/[^\w-]/g, ''), pass = new URLSearchParams();
  const own = f => new URL(f, here).href;
  // Concord owns access to its ten normal campaign encounters. The standalone
  // Agora policy stays on standalone pages and on non-campaign links.
  const campaignModes = ['saga','saga2','saga3','saga4','saga5','saga6','marib','dhiban','palmyra','megiddo'];
  const campaignMaps = ['irq','tig','sau','irn','bab','ahw','yem','jor','syr','isr'];
  const ownCourts = ['marib','dhiban','palmyra','megiddo']; // Concord's own encounters, not Agora's Saga. All four use Agora's short game in the Sapphire court, with 60 health (origins/ten/match.js)
  const ROUND = { dhiban: 'jordan', palmyra: 'palmyra', megiddo: 'israel' }, roundArena = ROUND[q.get('mode')] || Object.values(ROUND).find(n => n === q.get('round')); // these matches stand in whole places of their own (courts/round/NOTES.md)
  let campaignAccess = null;
  if(game==='agora' && session && !q.has('letters') && !q.has('watch')){
    try{
      const current=JSON.parse(localStorage.getItem(`concord.${session}`)), n=current?.n;
      if(current?.id===session && !current.watch && Number.isInteger(n) && current.map===campaignMaps[n-1] && current.mode===campaignModes[n-1] && current.mode===q.get('mode') && Array.isArray(current.games) && current.games.length>=2 && new Set(current.games).size===current.games.length && current.games.includes('agora') && current.games.every(g=>['vassalia','agora','yew'].includes(g)) && (n<7 || current.games.length===2 && current.games.includes('vassalia'))) campaignAccess={n,mode:current.mode};
    }catch{}
  }
  // scripts Concord adds to a Vassalia map of its own, and where they go
  const MAPS = { irn: ['iran'], sau: ['saudi'], tig: ['tigris', 'sights', 'houses'], ahw: ['marshes', 'other-you'], bab: ['babylon'], yem: ['yemen'], jor: ['jordan', 'dress'], syr: ['palmyra'], isr: ['israel', 'dress', 'tales', 'beyond'] }; // the folder, then any scripts it has besides map.js and look.js
  const GAMES = {
    vassalia: () => {
      const council = true; // each campaign's Hint button opens the Hint Council (council/NOTES.md). false puts Vassalia's own hint back
      const map = q.get('map') || 'irq', [dir, ...more] = MAPS[map] || [];
      if (!q.get('watch') && left(map)) resume = true; // link/vassalia.js opens the match itself, whichever it is
      play = { map, watch: !!q.get('watch') };
      return { url: 'Anatolia/play/index.html', show: 'Anatolia/play/', put: [
        ['js/audio.js', ['sounds/field.js']], // its battles, from real recordings (sounds/NOTES.md)
        ['js/music.js', ['link/score-vassalia.js']], // its music, played once for all the windows (link/score.js)
        ...dir ? [['js/roster.js', [`maps/${dir}/map.js`]], ['js/easy-rules.js', ['look', ...more].map(f => `maps/${dir}/${f}.js`)]] : map === 'irq' ? [['js/world3d.js', ['maps/iraq/look.js']], ['js/easy-rules.js', ['maps/marshes/other-you.js']]] : [], // Iraq is Vassalia's own map in Concord's dress, and its first match is remembered for the last one
        ['js/boardfx.js', ['look/carved/board.js']], // number stones, army counts and arms in the look of the place
        ['js/title3d.js', ['link/straight.js']], // no menu, and no country behind it, before the match
        ['js/look3d.js', ['maps/light.js', 'maps/glb.js', 'maps/footing.js', 'maps/alive.js', 'maps/far.js']], // the light on the board, the check that nothing hangs over an edge, what moves, and plainer shapes for things far away; each leaves a map alone unless it has something for it
        ['js/flourish.js', ['link/tiles.js', 'link/asks.js', 'link/tides-look.js?v=tidereveal1', ...council ? ['council/mind.js?v=counciladvice1', 'council/forecast.js', 'council/panel.js?v=councilfocus2&rotate=1'] : [], 'link/vassalia.js?v=counciladvice1&concordScore=1&tide=1', 'link/land-standings.js?v=councilfocus2', 'link/watch.js']],
      ] };
    },
    agora: () => {
      const had = kept(), marib = ownCourts.includes(q.get('mode'));
      const marker = `concord.${session}.iraq-origins.v1`;
      // Fresh first encounter only. Existing broad-origin sessions keep their original rules.
      if (q.get('mode') === 'saga' && session) try {
        iraqOrigins = had ? localStorage.getItem(marker) === '1' : true;
        if (!had) localStorage.setItem(marker, '1');
      } catch { /* fail closed */ }
      // The ten peoples (origins/ten/lands.js says which matches open which). A match begun without them, or picked up again, keeps what it began with.
      // The sea trade trial stays as it was.
      if (session && !q.get('letters')) try { const at = `concord.${session}.origins.v2`, mode = q.get('mode') || 'quick'; lands = had ? localStorage.getItem(at) || '' : '?' + mode; if (!had) localStorage.removeItem(at); } catch { lands = ''; }
      pass.set('mode', had ? 'resume' : marib ? 'shallows' : q.get('mode') || 'quick');
      // This is a Concord extension, not Agora's own Africa Saga stage 7. Keep its saves separate through link/early.js.
      if (marib) { yemen = true; pass.set('yemen', '1'); pass.set('arena', 'sapphire-nocturne'); pass.set('layers', 'scholarly,fields'); pass.set('rivals', '3'); }
      pass.set('saves', '1'); // Agora keeps a match only when asked; early.js gives it Concord's own place to keep it
      for (const k of ['seed', 'auto', 'tut', 'flat', 'story']) if (q.get(k)) pass.set(k, q.get(k));
      const ships = !!q.get('letters'); // the sea trade trial, only ever opened from its own page (ten/letters/)
      const deep = true; // the eleven deep classes in place of Agora's kinds and roles (origins/ten/CLASSES.md). false puts Agora's own back
      // origins/newcomers: Concord's own finished champions, ready before Agora counts who is playable (origins/finished.js lists them)
      // origins/again: Concord's new bodies for five of Agora's own champions
      // traits/list: the team's traits always in sight, and fewer buttons
      return { url: 'Agora/bestiary/modes/agora.html', put: [['../js/ui-style.js', ['origins/newcomers.mjs', ...ships ? [] : ['epic/install.mjs'], 'origins/fair.mjs', 'origins/again.mjs', ...deep ? ['origins/ten/page.mjs'] : [], 'traits/list.mjs?v=mirrorformation4', ...ships ? [] : ['look/arrival-cue.mjs'], ...ships ? ['ten/letters/harbour.mjs'] : ['look/living-battlefields.mjs']]]], early: [...(campaignAccess ? [] : ['link/first.js']), 'link/agora.js?concordScore=1', 'sounds/ambience.js?v=1', 'link/sages.js?v=thinking2', 'link/watch.js', 'origins/again.js'], courts: true, swap: { './js/agora/armoury.js':'look/recipe/armoury.mjs?v=recipe1', './js/agora/champion.js':'look/recipe/champion.mjs?v=recipe1', './js/agora/part-card.js':'look/recipe/part-card.mjs?v=recipe1', ...(campaignAccess ? { './js/saga-progress.js':'link/campaign-saga.mjs' } : {}), ...(!ships ? { '../js/board.js': roundArena ? `courts/round/board.mjs?v=1&place=${roundArena}` : 'look/battle-board.mjs?v=secondarywing2', 'concord/board': 'look/battle-board.mjs?v=secondarywing2', '../js/fight-stats.js': 'look/battle-hud.mjs?v=mirrorformation4', '../js/winged-flight.js': 'duels/winged-flight.mjs?v=secondarywing2', '../js/footwork.js': 'duels/footwork.mjs' } : {}), '../js/music.js': 'link/score-agora.mjs', '../js/creature-voices.js': 'sounds/voices.js?v=ambience1', '../js/rank-forms.js': 'origins/forms.js', ...deep && { '../js/data.js': 'origins/ten/data.js', '../js/sim.js': 'origins/ten/battle.js', './js/agora/traits.js': 'origins/ten/traits.js', '../js/synergies.js': 'origins/ten/synergies.js', './js/agora/layers.js': 'origins/ten/layers.js' }, './js/agora/rules.js': ships ? 'ten/letters/rules.js' : 'link/autofill-rules.mjs' } };
    },
    yew: () => {
      const swap = { [new URL('yew/sound/music.js', root).pathname]: 'link/score-yew.mjs' }; // Vassalia's music in every window
      for (const k of ['seed', 'watch', 'style', 'chapter']) if (q.get(k)) pass.set(k, q.get(k));
      // the Ishtar Gate is Concord's own battle, played with Yew's rules, and has a page of its own
      if (q.get('battle') === 'ishtar') return { url: new URL('yew-mideast/index.html', here).href, put: [], early: ['link/yew.js'], swap };
      // and so are the short battles, which share one
      if (['sundering', 'shrine', 'treasury', 'court', 'confluence'].includes(q.get('battle'))) { pass.set('battle', q.get('battle')); return { url: new URL('yew-short/index.html', here).href, put: [], early: ['link/yew.js'], swap }; }
      return { url: 'yew/play.html', hash: q.get('battle') || 'agincourt', put: [], early: ['link/yew.js'], swap };
    },
  };
  // a Vassalia game this session left half way
  function left(map) { try { const o = JSON.parse(localStorage.getItem(`concord.${session}.save.vassalia.easy.v1`)); return !!o?.concord && o.map === map; } catch { return false; } }
  // an Agora match this session left half way: Agora picks it up itself
  function kept() { try { return Object.keys(localStorage).some(k => k.startsWith(`concord.${session}.save.agora-court`) && !JSON.parse(localStorage.getItem(k)).game.over); } catch { return false; } }
  let resume = false, play = null, iraqOrigins = false, lands = '', yemen = false;
  // A game this session has already finished is not started again: the window says how it went and waits for the others.
  function rest() {
    let o; try { o = JSON.parse(localStorage.getItem(`concord.${session}.st.${game}`))?.over; } catch { /* nothing kept */ } if (!o) return false;
    const [h, t] = game === 'agora' ? ['The court has risen', ['You were the last keeper standing.', 'You finished second.', 'You finished third.'][o.place - 1] || 'You were the first to fall.']
      : ['The field is quiet', o.won ? 'The line held.' : 'The line broke.'];
    document.body.className = 'rest'; document.body.innerHTML = '<main><h1></h1><p></p><p>What happened here has already gone across.</p></main>';
    document.querySelector('h1').textContent = h; document.querySelector('p').textContent = t; return true;
  }
  const tell = how => { window.CONCORD_DOOR = how; }; // heard by the cover over this window (shell/cover.js)
  const say = t => { tell('failed'); document.getElementById('note').textContent = t; };
  if (!GAMES[game]) return say('There is no such game.');
  if (game === 'agora' && ownCourts.includes(q.get('mode')) && !campaignAccess) return say('Open this encounter from Concord.');
  if (game !== 'vassalia' && rest()) return tell('rest'); // Vassalia keeps its last page itself
  const g = GAMES[game](), tag = f => `<script${f.split('?')[0].endsWith('.mjs') ? ' type="module"' : ''} src="${own(f)}"><\/script>`;
  // The native page and static court map are independent requests. Begin
  // both together, saving a network round trip rather than changing any art.
  const courtMap = g.courts ? fetch(own('courts/map.json')).then(r=>{if(!r.ok)throw Error(r.status);return r.json()}).then(data=>({data}),error=>({error})) : null;
  let html;
  try {
    const r = await fetch(new URL(g.url, root)); if (!r.ok) throw Error(r.status);
    html = await r.text();
  } catch { return say('The game could not be reached. Check your connection and open this window again.'); }

  if(campaignAccess){
    // The native standalone access script belongs to its own page, not the
    // public Concord campaign. Replace it only inside a validated linked embed.
    const standalone = /<script\b[^>]*\bsrc=["'](?:\.\.\/){2}js\/saga-lock\.js(?:\?[^"']*)?["'][^>]*>\s*<\/script>/ig;
    if([...html.matchAll(standalone)].length!==1) return say('The Agora campaign entry has changed. Return to the map and try again.');
    html=html.replace(standalone,'');
  }

  // a module of the game's that Concord hands out its own copy of, through the page's import map
  if (g.swap) {
    if (!/<script type="importmap">/.test(html)) html = html.replace(/<head[^>]*>/i, m => m + '<script type="importmap">{"imports": {"concord": "./"}}<\/script>'); // Yew has none of its own
    const map = /<script type="importmap">\s*\{\s*"imports":\s*\{/;
    if (!map.test(html)) return say('This game has changed since Concord was made, and the link no longer fits. The game itself still works on its own page.');
    html = html.replace(map, m => m + Object.entries(g.swap).map(([was, now]) => `${JSON.stringify(was)}: ${JSON.stringify(own(now))}, `).join(''));
  }
  // where each added script goes: straight after one of the game's own. If the game has moved it, say so and add nothing.
  for (const [after, files] of g.put) {
    const re = new RegExp(`<script[^>]*src="(?:\\./)?${after.replace(/[.]/g, '\\.')}(?:\\?[^"]*)?"[^>]*>\\s*</script>`), m = re.exec(html);
    if (!m) return say('This game has changed since Concord was made, and the link no longer fits. The game itself still works on its own page.');
    const at = m.index + m[0].length;
    html = html.slice(0, at) + files.map(tag).join('') + html.slice(at);
  }
  // Agora’s courts at Ur, Birkleyn, Hegra and Susa are Concord's own places (courts/). The page's own import map says so; if either has moved, Agora keeps its rooms.
  if (g.courts) try {
    // Loading a module here locks the original document's import map in older Chromium.
    // Fetch the static court map as JSON before replacing the document instead.
    const {data:COURTS,error} = await courtMap; if(error)throw error;
    const saga = new URL('../js/saga/', new URL(g.url, root)).href;
    html = html.replace(/(<script type="importmap">)([\s\S]*?)(<\/script>)/, (m, a, json, z) => {
      const map = JSON.parse(json);
      // Explicit visual-only first Ur opt-in. The original painted module and
      // static court map stay untouched; encounter gates/saves above are unchanged.
      const ur3d = q.get('ur3d') === '1' && q.get('mode') === 'saga' && !q.get('flat');
      for (const [theirs, ours] of Object.entries(COURTS)) {
        map.imports[new URL(theirs, saga).href] = own('courts/' + (ur3d && ours === 'ur.js' ? 'ur-3d.js' : ours));
      }
      map.imports[new URL('../js/counsellor.js', new URL(g.url, root)).href] = own('philosophers/counsellor.js?v=councilcraft1'); // and the philosophers at its side (philosophers/)
      map.imports[new URL('../js/spells.js', new URL(g.url, root)).href] = own('philosophers/ethereal-spells.mjs?v=councilcraft1');
      return a + JSON.stringify(map) + z;
    });
  } catch (e) { console.warn('Concord: Agora opens in its own rooms.', e); }

  const early = `<script>window.CONCORD=${JSON.stringify({ game, session, resume, play, iraqOrigins, lands, marib: yemen, campaignAccess, performanceOptions: {light:q.get('perf')==='light',diagnostic:q.get('perfdiag')==='1'}, base: here.href })};<\/script>` + ['link/early.js', 'look/places.js', 'look/look.js', 'link/bus.js', 'link/ready.js', 'link/score.js', ...(q.get('perfdiag')==='1'||q.get('perf')==='light'?['link/perf.js']:[]), 'link/calm.js', 'link/links.js', 'link/cast.js', 'link/slip.js', 'link/receipts.js', 'link/words.js', 'link/clear.js?v=counciladvice1', 'link/guests.js', 'link/meet.js', 'link/flood.js', 'link/views.js', 'link/camera.js?v=round1', ...g.early || []].map(tag).join('');
  html = html.replace(/<head[^>]*>/i, m => m + early);

  // Games are built one at a time, in every window of the browser: two at once fight over the machine. link/ready.js passes the
  // turn on when this game is up. The turn is also given up if this page closes, or takes too long, and nobody waits for ever.
  await new Promise(go => {
    if (!navigator.locks) return go();
    navigator.locks.request('concord-loading', () => new Promise(done => { window.CONCORD_NEXT = done; setTimeout(done, 30000); go(); })).catch(go); setTimeout(go, 75000);
  });
  history.replaceState(null, '', new URL(g.show || g.url, root).pathname + (String(pass) && '?' + pass) + (g.hash ? '#' + g.hash : ''));
  document.open(); document.write(html); document.close();
})();
