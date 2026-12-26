// What crosses between the games. One row a link: the letter that starts it, who feels it, what it does, how often, and the
// few words shown when it lands. Each game applies its own rows (link/vassalia.js, link/agora.js, link/yew.js).
//   cap    the most times it can land in one turn (Vassalia) or round (Agora) of whoever receives it. The rest is dropped.
//   all    the most times in a whole session
//   give   what lands: gold, look (a free look at the shop), xp, part (an item part), heal, goods, army, renown, sight, flood
// Help finds whoever is behind: `low` is added when the game that receives it is losing. Being ahead in one game never adds.
(() => {
  const L = window.CONCORD.LINKS = [
    { id: 'caravan', from: 'vassalia', on: 'settled', to: 'agora', cap: 2, give: { gold: 1 }, low: { gold: 1 }, art: 'camel', say: e => `A caravan from ${e.place}` },
    { id: 'market', from: 'vassalia', on: 'market', to: 'agora', cap: 1, give: { look: 1 }, art: 'scales', say: e => `Traders from ${e.place}` },
    { id: 'veterans', from: 'vassalia', on: 'stormed', to: 'agora', cap: 1, give: { xp: 2 }, low: { xp: 2 }, art: 'spear', say: e => `Veterans of ${e.place}` },
    { id: 'saved', from: 'vassalia', on: 'fell', to: 'agora', cap: 1, all: 3, give: { part: 1 }, art: 'bundle', say: e => `Saved from ${e.place}` },
    { id: 'whole', from: 'vassalia', on: 'region', to: 'agora', cap: 1, give: { heal: 5 }, low: { heal: 3 }, art: 'map', say: e => `${e.region} stands as one` },
    { id: 'spoils', from: 'agora', on: 'won', to: 'vassalia', cap: 2, give: { goods: 1 }, low: { goods: 1 }, art: 'laurel', say: () => 'Word of a victory' },
    { id: 'sight', from: 'agora', on: 'won', to: 'vassalia', give: { sight: 1 }, art: 'lamp', quiet: true, say: () => 'The advisers’ lamp burns brighter' },
    { id: 'dimmed', from: 'agora', on: 'lost', to: 'vassalia', give: { sight: -1 }, art: 'lamp', quiet: true, say: () => 'The advisers’ lamp burns low' },
    { id: 'volunteers', from: 'agora', on: 'fallen', to: 'vassalia', cap: 1, give: { army: 1 }, art: 'spear', say: e => `${e.name} is beaten. Their guard joins you` },
    { id: 'tide', from: 'agora', on: 'tide', to: 'vassalia', cap: 1, give: { flood: 1 }, art: 'wave', say: () => 'The Tigris is rising' },
    { id: 'renown', from: 'agora', on: 'over', to: 'vassalia', all: 1, give: { renown: e => [4, 2, 1, 0][e.place - 1] || 0 }, art: 'laurel', say: e => e.place === 1 ? 'The last keeper standing' : 'The court has fallen silent' },
  ];
  // The rows that a letter starts for `me`, worked out: caps, and help for whoever is behind. `seen` is kept by the game, inside
  // its own saved match: {got: {<game>: last letter read}, all: {<link>: times}}.
  window.CONCORD.post = (me, seen, behind) => {
    const C = window.CONCORD, out = [], here = {};
    seen.got ||= {}; seen.all ||= {};
    for (const from of C.others()) for (const e of C.letters(from)) {
      if (e.n <= (seen.got[from] || 0)) continue;
      seen.got[from] = e.n;
      for (const k of L) {
        if (k.from !== from || k.on !== e.type || k.to !== me) continue;
        if (k.cap && (here[k.id] || 0) >= k.cap || k.all && (seen.all[k.id] || 0) >= k.all) continue;
        here[k.id] = (here[k.id] || 0) + 1; seen.all[k.id] = (seen.all[k.id] || 0) + 1;
        const give = {}; for (const [w, n] of Object.entries(k.give)) give[w] = typeof n === 'function' ? n(e) : n;
        if (behind && k.low) for (const [w, n] of Object.entries(k.low)) give[w] = (give[w] || 0) + n;
        out.push({ link: k, e, give, say: k.say(e) });
      }
    }
    return out;
  };
})();
