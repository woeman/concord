// What crosses between the games. One row a link: the letter that starts it, who feels it, what it does, how often, and the
// few words shown when it lands. Each game applies its own rows (link/vassalia.js, link/agora.js, link/yew.js). Sizes come
// from the bot games in DESIGN.md: a strong match in one game should be felt in the other, and never decide it.
//   cap    the most times it can land in one turn (Vassalia), round (Agora) or wave (Yew) of whoever receives it
//   all    the most times in a whole session
//   only   the one place it can happen in, for the guide
//   when   only for letters that answer to this: (letter) => boolean
//   if     only when this is true of the letters that arrived together: ({won, lost, lead}) => boolean
//   give   what lands. low: added when the game that receives it is losing. Being ahead in one game never adds.
(() => {
  const up = s => s.replace(/^./, c => c.toUpperCase()), left = e => e.id ? `${up(e.name)} left the court` : `${e.name} leaves the court`;
  const L = window.CONCORD.LINKS = [
    // the land helps the court
    { id: 'caravan', from: 'vassalia', on: 'settled', to: 'agora', cap: 1, all: 6, give: { gold: 1 }, low: { gold: 1 }, art: 'camel', say: e => `A caravan from ${e.place}` },
    { id: 'market', from: 'vassalia', on: 'market', to: 'agora', cap: 1, all: 5, give: { look: 1 }, art: 'scales', say: e => `Traders from ${e.place}` },
    { id: 'veterans', from: 'vassalia', on: 'stormed', to: 'agora', cap: 1, all: 4, give: { xp: 2 }, low: { xp: 2 }, art: 'spear', say: e => `Veterans of ${e.place}` },
    { id: 'key', from: 'vassalia', on: 'key', to: 'agora', cap: 1, all: 2, give: { part: 1 }, art: 'bundle', say: e => `From the storehouses of ${e.place}` },
    { id: 'boats', from: 'vassalia', on: 'fell', to: 'agora', cap: 1, all: 2, give: { friend: 1 }, art: 'boat', say: e => `Boats from ${e.place}` },
    { id: 'whole', from: 'vassalia', on: 'region', to: 'agora', cap: 1, all: 2, give: { heal: 4 }, low: { heal: 2 }, art: 'map', say: e => `${e.region} stands as one` },
    // the court helps the land
    { id: 'lamp', from: 'agora', on: 'won', to: 'vassalia', cap: 1, if: x => x.won > x.lost && x.lead < 3, give: { goods: 1 }, art: 'lamp', say: e => e.foe ? `You beat ${e.foe}` : 'Won at court' },
    { id: 'theirs', from: 'agora', on: 'lost', to: 'vassalia', cap: 1, if: x => !x.won && x.lost >= 2 && x.lead > -5, give: { theirs: 1 }, art: 'lamp', say: e => e.foe ? `${up(e.foe)} beat you` : 'Lost at court' },
    { id: 'tide', from: 'agora', on: 'tide', to: 'vassalia', cap: 1, all: 3, give: { flood: e => e.stage }, art: 'wave', say: () => 'The river is rising' },
    { id: 'chair', from: 'agora', on: 'fallen', to: 'vassalia', cap: 1, all: 2, when: e => !e.land, give: { chair: 1 }, art: 'chair', say: left },
    // the rivals of match 1 hold land and sit at the table, so what happens to one in one game reaches the same one in the other (link/cast.js)
    { id: 'unseated', from: 'agora', on: 'fallen', to: 'vassalia', only: 1, all: 2, when: e => !!e.land, give: { unseat: e => e.id }, art: 'chair', say: left },
    { id: 'wound', from: 'vassalia', on: 'stormed', to: 'agora', only: 1, all: 2, when: e => !!e.id, give: { wound: 5 }, art: 'spear', say: e => `You took ${e.place} from ${e.foe}` },
    { id: 'laurels', from: 'agora', on: 'over', to: 'vassalia', all: 1, give: { renown: e => [2, 1, 1, 0][e.place - 1] || 0 }, art: 'laurel', say: e => e.place === 1 ? 'You are the last keeper standing' : 'The court has fallen silent' },
    { id: 'guest', from: 'agora', on: 'guest', to: 'vassalia', all: 1, give: { guest: e => e.id }, art: 'chair', say: e => `${e.name} sits at your council` },
    // the crown is not a letter: while you hold it, every shop in Agora opens with a free look (link/agora.js)
    // the wall and the court
    { id: 'pay', from: 'agora', on: 'won', to: 'yew', cap: 4, give: { crowns: 10 }, art: 'laurel', say: () => 'The court pays its archers' },
    { id: 'course', from: 'agora', on: 'course', to: 'yew', all: 3, give: { course: e => e.id }, art: 'bundle', say: e => `${e.name}, laid at court` },
    { id: 'heart', from: 'agora', on: 'fallen', to: 'yew', cap: 1, give: { heart: 1 }, art: 'chair', say: e => `${left(e)}. The line takes heart` },
    { id: 'held', from: 'yew', on: 'held', to: 'agora', cap: 1, give: { gold: 2 }, art: 'bow', say: e => `Wave ${e.wave} is beaten` },
    { id: 'whole-line', from: 'yew', on: 'whole', to: 'agora', cap: 1, all: 2, give: { part: 1 }, art: 'bundle', say: () => 'The line never broke' },
    // the wall and the land
    { id: 'stakes', from: 'vassalia', on: 'market', to: 'yew', cap: 3, give: { crowns: 10 }, art: 'scales', say: e => `Coin from the market at ${e.place}` },
    { id: 'timber', from: 'vassalia', on: 'settled', to: 'yew', cap: 3, give: { stakes: 10 }, art: 'camel', say: e => `Timber from ${e.place}` },
    { id: 'quiet', from: 'yew', on: 'held', to: 'vassalia', cap: 1, give: { chair: 1 }, low: { goods: 1 }, art: 'bow', say: e => `Wave ${e.wave} is beaten` },
    { id: 'breach', from: 'yew', on: 'over', to: 'vassalia', all: 1, give: { renown: e => e.won ? 2 : 0 }, art: 'bow', say: e => e.won ? 'The wall held' : 'The wall is lost' },
  ];
  // The rows that waiting letters start for `me`, worked out. `seen` is kept by the game, inside its own saved match:
  // {got: {<game>: last letter read}, all: {<link>: times}}. `lead` is how far ahead the receiver is, in its own points.
  window.CONCORD.post = (me, seen, { behind = false, lead = 0 } = {}) => {
    const C = window.CONCORD, out = [], here = {}, fresh = [];
    seen.got ||= {}; seen.all ||= {};
    for (const from of C.others()) for (const e of C.letters(from)) if (e.n > (seen.got[from] || 0)) { seen.got[from] = e.n; fresh.push(e); }
    const x = { won: fresh.filter(e => e.type === 'won').length, lost: fresh.filter(e => e.type === 'lost').length, lead };
    for (const e of fresh) for (const k of L) {
      if (k.from !== e.from || k.on !== e.type || k.to !== me || k.when && !k.when(e) || k.if && !k.if(x)) continue;
      if (k.cap && (here[k.id] || 0) >= k.cap || k.all && (seen.all[k.id] || 0) >= k.all) continue;
      here[k.id] = (here[k.id] || 0) + 1; seen.all[k.id] = (seen.all[k.id] || 0) + 1;
      const give = {}; for (const [w, n] of Object.entries(k.give)) give[w] = typeof n === 'function' ? n(e) : n;
      if (behind && k.low) for (const [w, n] of Object.entries(k.low)) give[w] = (give[w] || 0) + n;
      out.push({ link: k, e, give, say: k.say(e) });
    }
    out.fresh = fresh; return out;
  };
})();
