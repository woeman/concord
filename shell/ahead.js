// While a player reads about the place, the files their games will need are fetched, so the wait after Begin is shorter. The
// browser takes them last of all and keeps them itself: nothing is run and nothing is held in memory. The lists are made by
// tools/ahead.mjs, which opens each game and writes down what it asked for. A list that has fallen behind only fetches less.
let lists = null; const asked = new Set();
export async function ahead(place, games) {
  if (navigator.connection?.saveData) return;
  try { lists ||= await fetch(new URL('ahead.json', import.meta.url)).then(r => r.json()); } catch { return; }
  const keys = [...games, ...games.map(g => g + ':' + { vassalia: place.map, agora: place.mode, yew: place.battle || 'ishtar' }[g])];
  for (const f of keys.flatMap(k => lists[k] || [])) if (!asked.has(f)) { asked.add(f); document.head.append(Object.assign(document.createElement('link'), { rel: 'prefetch', href: new URL('../../' + f, import.meta.url).href })); }
}
