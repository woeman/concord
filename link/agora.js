// Concord inside Agora. Runs before the game's own modules. The match lives inside a module, where no other script can reach
// it, but the match object gets a property called `foes` the moment it is made, in the same step every time. A setter waiting
// for that one property is handed the match, then takes itself away. No file of the game is changed.
(() => {
  const C = window.CONCORD; if (!C?.session) return;
  // Keep the native Armoury's explicit forge action in view in a linked match.
  const armourySheet = Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL('look/armoury-fold.css', C.base).href });
  armourySheet.dataset.uiStyle = ''; document.head.append(armourySheet);
  let G = null, R = null, D = null, L = null, was = null, landReceived = [];
  const up = s => s.replace(/^./, c => c.toUpperCase()), me = () => G.players[0], mark = () => (G.concord ||= { seen: {} });
  const own = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, enumerable: true, configurable: true });

  function wait() {
    Object.defineProperty(Object.prototype, 'foes', { configurable: true, enumerable: false, get() { return undefined; }, set(v) { own(this, 'foes', v); if (Array.isArray(this.players) && this.setup) { try { dress(this); } catch (e) { console.error('Concord:', e); } take(this); } } });
  }
  // The shared rivals (link/cast.js). This is a new match, before any creature is dealt, so what a rival buys follows from who
  // they are. Only a table of four, and only while Vassalia is being played beside it. A saved match comes back dressed as it was.
  function dress(g) {
    // where Sumer and Babylon count apart, a rival who would have built Mesopotamia builds one of the two
    if (C.iraqOrigins) g.players.forEach((p, i) => { if (i && p.realm === 'mesopotamia') p.realm = i % 2 ? 'babylon' : 'sumer'; });
    // where the ten peoples are open, the rivals take one each, starting from a different one each match
    if (C.open) g.players.forEach((p, i) => { if (i && !p.boss) p.realm = C.open[(g.seed + i) % C.open.length]; });
    const c = C.cast?.(); if (!c || g.players.length !== 4 || !(g.setup.saga || g.setup.sundering)) return;
    [...c.land, c.table].forEach((id, i) => { const x = C.CAST[id], p = g.players[i + 1]; Object.assign(p, { power: id, land: i < c.land.length, name: x.ruler, short: x.name, title: `of ${x.the}`, realm: C.open && (x.people || x.origin) || C.iraqOrigins && x.people || x.realm, kind: x.kind, lines: [] }); });
  }
  const foeOf = p => p.power ? { foe: C.CAST[p.power].the, id: p.power, land: p.land ? 1 : 0 } : { foe: p.name };
  // their arms and colours on the seats, and a small tower on whoever holds land too. Style only: nothing runs while you play.
  let arms = null;
  function crests() {
    const on = G.players.filter(p => p.power); if (!on.length) return void (arms && (arms.textContent = ''));
    arms ||= document.head.appendChild(Object.assign(document.createElement('style'), { id: 'concordArms' }));
    const TOWER = `url("data:image/svg+xml,${encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><path d="M3 15V6H1V1h3v2h2V1h4v2h2V1h3v5h-2v9H9v-4H7v4z" fill="#ffe3a6" stroke="#180e0b" stroke-width="1"/></svg>')}")`;
    arms.textContent = on.map(p => { const x = C.CAST[p.power], pl = `.pl.pl[data-pid="${p.id}"]:not(#_)`, seat = `#game #lobby ${pl}`, row = `#box .overview ${pl}`, crest = `url("${C.crestOf(p.power)}") 50%/contain no-repeat`; return `
      ${seat}{position:relative} ${seat} .sentinel{background:${crest};border:0;border-radius:0;overflow:visible;filter:drop-shadow(0 1px 2px #000)} ${seat} .sentinel>*{display:none}
      :is(${seat},${row}){box-shadow:inset 0 -3px ${x.col}}
      ${row} b::before{content:"";display:inline-block;width:24px;height:30px;margin:-4px 8px -4px 4px;vertical-align:middle;background:${crest}}${p.land ? `
      ${seat}::after,${row} b::after{content:"";width:14px;height:14px;background:${TOWER} 50%/contain no-repeat;filter:drop-shadow(0 1px 1px #000)}
      ${seat}::after{position:absolute;right:1px;top:1px} ${row} b::after{display:inline-block;margin-left:7px;vertical-align:-1px}` : ''}`; }).join('');
  }
  // Watch the two moments that matter: `round` moves on just before the shop is dealt, and `over` is set when it ends.
  function take(g) {
    if (G && G !== g && mark().ended && !g.concord) g.concord = { seen: C.caughtUp(), postFrom: C.letters(C.game).at(-1)?.n || 0 };
    G = g; was = null; landReceived = []; crests();
    let round = g.round, over = g.over;
    Object.defineProperty(g, 'round', { configurable: true, enumerable: true, get: () => round, set: v => { round = v; try { turned(); } catch (e) { console.error('Concord:', e); } } });
    Object.defineProperty(g, 'over', { configurable: true, enumerable: true, get: () => over, set: v => { over = v; if (v) setTimeout(ended, 0); } });
    if (!R) Promise.all(['js/agora/rules.js', '../js/data.js', '../js/items.js', 'js/agora/layers.js'].map(f => import(new URL(f, document.baseURI)))).then(([m, d, items, layers]) => { L = layers; D = d; PARTS = items.COMP_IDS; R = m; was ||= seen(); stand(); });
    else { was = seen(); stand(); }
  }
  // Undo, and a match left half way, bring back a saved copy made by JSON.parse. Follow it to the copy.
  const parse = JSON.parse;
  JSON.parse = function (...a) { const o = parse.apply(this, a); if (o?.game?.players && o.game.setup && o.cursor !== undefined) take(o.game); return o; };

  const seen = () => ({ wins: me().pvpWins, hp: me().hp, built: R && G.wonders ? R.wondersOf(G, me()) : [], out: G.players.filter(p => p.out).map(p => p.id), stage: stage(), hist: G.history?.length || 0 });
  const stage = () => R ? R.stageOf(G) : G.stageSeen || 1;
  const playing = () => G && !G.setup.lesson && !G.setup.trial;

  function turned() {
    if (!playing()) return;
    const rows = news(); landReceived = [];
    // letters land here: after the fight is settled, before the next shop is dealt
    const p = me(), behind = p.hp <= G.startHp * .5;
    const v = C.standing('vassalia'), said = C.letters('vassalia').findLast(e => e.type === 'answered') || {};
    let looks = v?.crown ? 1 : 0; // held at the end counts as held: the land has nothing left to take it
    if (looks && !mark().crown) C.slip('The crown is yours', 'A free look at every shop', 'crown'); mark().crown = !!looks;
    const slips = []; let told = null; // one event on the land is one slip, whatever it brings
    for (const x of C.post('agora', mark().seen, { behind, lead: me().hp - Math.max(0, ...G.players.slice(1).map(q => q.hp)) })) {
      const g = x.give, got = [];
      if (g.gold) { p.gold += g.gold; got.push(`${g.gold} gold`); }
      if (g.xp) { grow(p, g.xp); got.push(`${g.xp} experience`); }
      if (g.look) { looks += g.look; got.push('a free look at the shop'); }
      if (g.heal) { const h = Math.min(g.heal, G.startHp - p.hp); if (h > 0) { p.hp += h; got.push(`${h} health`); } else { p.gold += 2; got.push('2 gold'); } }
      if (g.friend) { const n = friend(p, C.open?.[0] || HOME[v?.map] || 'mesopotamia'); if (n) got.push(`${n} joins your bench`); else { p.gold++; got.push('No room on your bench. 1 gold'); } if (said.lost) g.part = (g.part || 0) + 1; }
      if (g.wound) { // their land fell to you, so they come to the table weaker. Never out: that is still yours to do here
        const q = G.players.find(q => q.power === x.e.id), n = q ? Math.min(g.wound, q.hp - 1) : 0; if (!(n > 0)) continue;
        q.hp -= n; const say = `${up(C.CAST[q.power].the)} down ${n} health`; if (told?.e === x.e) told.got.push(say); else slips.push(told = { e: x.e, say: x.say, got: [say], art: x.link.art, link: x.link }); continue;
      }
      if (g.part) { for (let n = 0; n < g.part; n++) p.tray.push(PARTS[Math.floor(G.R() * PARTS.length)]); got.push('an item part'); }
      slips.push(told = { e: x.e, say: x.say, got, art: x.link.art, link: x.link });
    }
    for (const s of slips) { C.slip(s.say, s.got.join(', '), s.art, s.got.length ? C.receipts?.meta({...s,round:G.round},s.art):null);
      // Presentation-only snapshot of rewards actually applied this turn.
      if(s.e?.from==='vassalia'&&s.got.length) landReceived.push({from:s.say, received:s.got.join(', '), art:s.art});
    }
    if (said.part && !mark().gift) { mark().gift = 1; p.tray.push(PARTS[Math.floor(G.R() * PARTS.length)]); C.slip('What you kept from the tomb', 'an item part', 'bundle'); landReceived.push({from:'What you kept from the tomb',received:'an item part',art:'bundle'}); }
    // Save only the already-applied, presentational receipt so reload and
    // Undo keep the same explanation for this round. No rule reads it.
    if (landReceived.length) mark().aidReceipt = { round:G.round, entries:landReceived.map(x=>({...x})) };
    // dealing the round sets the free looks, a moment from now: add ours to whatever it sets
    if (looks) { const base = p.freeRolls; Object.defineProperty(p, 'freeRolls', { configurable: true, enumerable: true, get: () => base + looks, set: v => own(p, 'freeRolls', v + looks) }); }
    was = seen(); const label = R?.label(G), st = stage(); rows.push(['round', { label, stage: st }]); postCourt('round:' + G.round, rows, e => e.type === 'round' && e.label != null && e.label === label && e.stage === st); setTimeout(stand, 0);
  }
  // somebody arrives: one of the province's own if there is one, a one-cost creature you have fewer than two of, so nothing has to be joined up outside the game's own rules
  const HOME = { irn: 'persia', sau: 'arabia', yem: 'arabia', jor: 'moab', syr: 'palmyra', isr: 'israel' }; // everywhere else on these maps, the two rivers
  function friend(p, home) {
    if (!R || R.seated(p) >= R.BENCH) return '';
    const mine = [...p.board, ...p.bench], all = R.shopList(G).filter(c => c.cost === 1 && G.pool[c.id] > 0 && mine.filter(u => u.cid === c.id).length < 2); if (!all.length) return '';
    const near = all.filter(c => c.realm === home), ones = near.length ? near : all;
    const c = ones[Math.floor(G.R() * ones.length)]; G.pool[c.id]--; p.bench.push({ uid: G.uid++, cid: c.id, star: 1, items: [] }); return c.name;
  }
  let PARTS = [];
  function grow(p, n) { p.xp += n; while (p.lvl < D.MAXLVL && p.xp >= D.XPNEED[p.lvl]) { p.xp -= D.XPNEED[p.lvl]; p.lvl++; } if (p.lvl >= D.MAXLVL) p.xp = 0; }

  // What the last fight changed, told to the others.
  function news() {
    const rows = [], send = (type, data) => rows.push([type, data]);
    if (!was) return rows;
    const now = seen(), last = G.history?.at(-1), fought = now.hist > was.hist && last;
    if (fought) { const p = last.opp != null ? G.players[last.opp] : null, foe = p ? foeOf(p) : { foe: '' }; if (last.won) send('won', foe); else if (last.lost) send('lost', { ...foe, dmg: last.dmg }); }
    for (const id of now.out) if (id && !was.out.includes(id)) { const p = G.players[id], { foe, ...who } = foeOf(p); send('fallen', { name: p.power ? foe : p.short || p.name, ...who }); }
    for (const id of now.built) if (!was.built.includes(id)) { const w = L?.GATE?.find(w => w.id === id); if (w) send('course', { id: ['lions', 'bulls', 'dragons'][L.GATE.indexOf(w)] || id, name: w.name }); }
    // whoever you invited first sits at your council in Vassalia too. Told once the round is over, so undo cannot send two.
    const guest = me().counsel[0]; if (C.GUESTS[guest] && !mark().guest) { mark().guest = guest; send('guest', { id: guest, name: C.GUESTS[guest].name }); }
    if (now.stage > was.stage) send('tide', { stage: now.stage }); // with the land at the table the water comes in when it lands there
    was = now; return rows;
  }
  function postCourt(source, rows, legacy) {
    const sent = C.sendBatch((mark().postFrom || 0) + ':' + source, rows, { after: mark().postFrom || 0, legacy });
    const tide = sent && rows.find(([type]) => type === 'tide');
    const v = C.standing('vassalia');
    if (tide && (!C.others().includes('vassalia') || !v || v.over || v.sealed)) C.flood?.(tide[1].stage);
  }
  function ended() {
    if (!playing() || mark().ended) return;
    const rows = news(); mark().ended = true;
    rows.push(['over', { won: !!G.over.won, place: G.over.place }]);
    postCourt('over:' + G.round, rows, e => e.type === 'over');
    stand();
  }
  function stand() {
    if (!playing()) return;
    const foe = G.players.filter(p => p !== me() && p.hp > 0).sort((a, b) => b.hp - a.hp)[0];
    // Read only the resolved native history, never pending or PvE fights.
    const history = Array.isArray(G.history) ? G.history : G.fightNo === 0 || G.fightNo === 1 && G.fight ? [] : null;
    const records = history && history.every(h => h && Object.hasOwn(h, 'opp') && typeof h.won === 'boolean' && (h.opp === null || Number.isInteger(h.opp) && h.opp >= 0)) ? history.filter(h => h.opp !== null) : null;
    const endLetter = G.over ? C.letters('agora').findLast(e => e.n > (mark().postFrom || 0) && e.type === 'over' && e.place === G.over.place && e.won === !!G.over.won) : null;
    const laurels = C.LINKS?.find(k => k.id === 'laurels')?.give?.renown;
    const scoring = { allHp: G.players.map(p=>Math.max(0,p.hp)), seat: G.players.indexOf(me()), rivalFights: records?.length ?? null, rivalWins: records?.filter(h=>h.won).length ?? null, endLetter: endLetter?.n ?? null, laurelsDue: endLetter && typeof laurels === 'function' ? laurels(endLetter) : null };
    C.stand({ scoring, round: R ? R.label(G) : '', stage: stage(), hp: Math.max(0, me().hp), full: G.startHp, left: G.players.filter(p => p.hp > 0).length, of: G.players.length, rank: 1 + G.players.filter(p => p !== me() && p.hp > 0 && p.hp >= me().hp).length, counsel: me().counsel.slice(), low: mark().low = Math.min(mark().low ?? G.startHp, Math.max(0, me().hp)), foe: foe && { name: foe.power ? C.CAST[foe.power].the : foe.short || foe.name, hp: foe.hp }, rivals: G.players.filter(p => p.power).map(p => ({ id: p.power, land: !!p.land, hp: Math.max(0, p.hp), out: p.out || 0 })), over: G.over ? { won: !!G.over.won, place: G.over.place } : null, bridge: { read: G.concord?.seen?.got?.vassalia || 0, last: G.concord?.aidReceipt || null } });
  }
  // Whoever you open from the seats is told in two lines: whether they hold land too, and that nobody at this table met in life.
  addEventListener('DOMContentLoaded', () => {
    const box = document.getElementById('box'); if (!box || !C.cast?.()) return;
    new MutationObserver(() => {
      const h = box.querySelector(':scope > h2'), p = h && !h.dataset.told && G?.players.find(p => p.power && p.name === h.textContent); if (!p) return; h.dataset.told = 1;
      const x = C.CAST[p.power], at = h.nextElementSibling?.querySelector('i') ? h.nextElementSibling : h;
      at.insertAdjacentHTML('afterend', `<p class="fine">${p.land ? `They hold ${x.capital} in Vassalia too. Weaken them in one game and they are weaker in the other.` : 'They have no land in Vassalia this time.'} The powers at this table lived thousands of years apart.</p>`);
    }).observe(box, { childList: true });
  });
  // a page of Agora's own is up and waits for an answer: slips keep off it
  C.busy = () => [...document.querySelectorAll('#modal.show,#tale.on')].some(e => e.getClientRects().length);
  // ---------- meeting the land when the tide rises (link/meet.js) ----------
  // Held at the first fight of a stage until Vassalia's turn for it has begun. Everything but the fight stays open.
  function held() {
    if (!playing() || G.over || !R || !C.meet?.joined()) return null;
    const st = stage(), v = C.standing('vassalia'), turn = C.meet.turnFor(st, v.of); if (!turn || v.round >= turn || (mark().met || 0) >= st) return null;
    return { stage: st, turn, now: v.round };
  }
  // Surface the existing checkpoint during planning, without adding a gate, forcing focus, or changing a saved match.
  // Keep the native Fight button and its click route: the player may still plan, open the existing plate, or waive it.
  const labels = new WeakMap();
  function handoffCue() {
    const b = document.querySelector('#shopbar [data-a="fight"]'); if (!b) return;
    const h = !b.disabled && playing() && !G.pending.length && !G.fight ? held() : null;
    const old = labels.get(b);
    if (!h || (!old && !/^(Fight|Next)/.test(b.textContent.trim()))) {
      if (old) {
        b.textContent = old.text; if (old.title == null) b.removeAttribute('title'); else b.setAttribute('title', old.title);
        if (old.aria == null) b.removeAttribute('aria-label'); else b.setAttribute('aria-label', old.aria);
        delete b.dataset.concordHandoff; labels.delete(b);
      }
      return;
    }
    if (!old) labels.set(b, { text: b.textContent, title: b.getAttribute('title'), aria: b.getAttribute('aria-label') });
    const text = 'Vassalia first', why = `${text}. Vassalia is on turn ${h.now}; reach turn ${h.turn} together. Open the tide choice to go there or fight now.`;
    if (b.textContent !== text) b.textContent = text;
    if (b.title !== why) b.title = why;
    if (b.getAttribute('aria-label') !== why) b.setAttribute('aria-label', why);
    b.dataset.concordHandoff = 'waiting';
  }
  // The shop bar is rebuilt by native purchases, rolls and Undo. Refresh after its render, and when the land catches up.
  addEventListener('DOMContentLoaded', () => {
    const bar = document.getElementById('shopbar');
    if (bar) new MutationObserver(handoffCue).observe(bar, { childList: true });
    handoffCue();
  });
  const past = () => { mark().met = stage(); };
  const plate = h => C.meet.show('Meet at the tide', `Vassalia is on turn ${h.now}. Reach turn ${h.turn} to begin this chapter together, or fight now.`, 'Fight now', () => { past(); document.querySelector('#shopbar [data-a="fight"]')?.click(); });
  addEventListener('click', e => {
    if (!e.target.closest?.('#shopbar [data-a="fight"]') || !playing() || G.pending.length || G.fight) return;
    const h = held(); if (!h) return past();
    e.preventDefault(); e.stopImmediatePropagation(); plate(h);
  }, true);
  setInterval(() => { handoffCue(); if (!C.meet?.shown()) return; const h = held(); if (h) return plate(h); C.meet.hide(); if (playing() && !G.over && !G.fight) { const v = C.standing('vassalia'); C.slip(v?.sealed || v?.over ? 'The land has finished its turns' : 'Vassalia has caught up', 'Fight when you are ready', 'wave'); } }, 500);
  C.held = held;

  C.kinds = k => L && playing() ? L.kindCount(me().board, k) : 0; // how many of a kind stand on your board, for the philosophers' cards (link/sages.js)

  // On the board, the small panel's Invite looks for the nearest thing marked data-look to tell it from Full picture, and the
  // shared look marks the whole page with that word: the button only opened the cards again. The mark is lifted for that one click.
  const page = document.documentElement; let lifted = null; const back = () => { if (lifted !== null) { page.dataset.look = lifted; lifted = null; } };
  addEventListener('click', e => { if (page.dataset.look && e.target.closest?.('#council [data-invite], #council [data-preview]')) { lifted = page.dataset.look; delete page.dataset.look; setTimeout(back, 0); } }, true);
  addEventListener('click', back);

  wait();
  // starting another match from the last page would leave the session: Concord's own way back is the only one
  document.head.appendChild(Object.assign(document.createElement('style'), { textContent: '.chron-actions:has([data-a=again]){display:none!important}' }));
  // Never infer an active perk from a province score. The crown here is
  // the one this court actually used at the last shop deal; free looks is
  // the court's real remaining budget (not all necessarily from the land).
  C.landEffects = () => G && C.others().includes('vassalia') ? {
    crown: !!G.concord?.crown, freeLooks: Math.max(0,me().freeRolls||0),
    received: (G.concord?.aidReceipt?.round===G.round ? G.concord.aidReceipt.entries || [] : landReceived).map(x=>({...x}))
  } : null;
  C.match = () => G;
  C.ready = true; C.ring('here');
  setInterval(() => { if (G && !G.over) stand(); }, 4000);
})();
