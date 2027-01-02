// The rivers, the places along them, and what each game opens there. Longitudes and latitudes are the real ones.
export const GAMES = {
  vassalia: { name: 'Vassalia', river: 'Euphrates', least: 900, tall: 560 },
  agora: { name: 'Agora', river: 'Tigris', least: 700, tall: 720 },
  yew: { name: 'Yew', river: 'Karun', least: 760, tall: 520 },
};
// Rivers as courses of [longitude, latitude], source to sea. They meet at Qurna and Khorramshahr, and reach the Gulf as one.
export const RIVERS = {
  vassalia: [[41.4, 39.95], [40.4, 39.7], [39.5, 39.72], [38.9, 39.3], [38.75, 38.8], [38.95, 38.35], [38.4, 37.9], [38.45, 37.45], [37.95, 37.05], [38.05, 36.6], [38.35, 36.0], [39.0, 35.93], [39.75, 35.6], [40.2, 35.3], [40.75, 34.65], [41.3, 34.4], [42.0, 34.45], [42.4, 34.1], [42.9, 33.65], [43.35, 33.42], [43.8, 33.3], [44.25, 32.75], [44.45, 32.3], [44.6, 31.95], [45.25, 31.35], [45.85, 31.05], [46.3, 31.02], [46.9, 30.95], [47.43, 31.0]],
  agora: [[39.45, 38.5], [40.0, 38.2], [40.25, 37.9], [40.9, 37.78], [41.42, 37.7], [42.15, 37.35], [42.6, 36.95], [43.1, 36.35], [43.3, 35.9], [43.35, 35.35], [43.6, 34.9], [43.7, 34.55], [43.95, 34.15], [44.35, 33.75], [44.4, 33.3], [44.7, 32.95], [45.3, 32.65], [45.85, 32.5], [46.4, 32.45], [46.9, 32.15], [47.15, 31.8], [47.35, 31.4], [47.43, 31.0]],
  yew: [[50.35, 32.35], [50.75, 31.95], [50.4, 31.7], [49.85, 31.95], [49.35, 32.05], [48.88, 32.03], [48.88, 31.65], [48.68, 31.32], [48.45, 30.9], [48.25, 30.55], [48.17, 30.43]],
  one: [[47.43, 31.0], [47.75, 30.65], [47.95, 30.5], [48.17, 30.43], [48.45, 30.1], [48.6, 29.9], [48.75, 29.6]],
};
// `mode` is the match in Agora. The first is open to everyone (link/first.js); the rest open in Agora itself as they always have. `free` is the plainer Sundering that watch mode shows.
// `cast`: the same rivals hold land in Vassalia and sit at Agora's table (link/cast.js).
export const PLACES = [
  { n: 1, at: [46.0, 30.88], place: 'Ur', land: 'Iraq', map: 'irq', house: 'Sumerians of Ur', head: 0, cast: true, battle: 'sundering', mode: 'saga', free: 'sundering', name: 'The Sundering', line: 'The sea is at Ur again.' },
  { n: 2, at: [40.55, 38.53], place: 'Birkleyn', land: 'Turkey', map: 'tig', house: 'Artuqids', battle: 'shrine', mode: 'saga2', name: 'The Drowned Shrine', line: 'The river has started to answer.' },
  { n: 3, at: [37.95, 26.8], place: 'Hegra', land: 'Saudi Arabia', map: 'sau', house: 'Nabataeans', battle: 'treasury', mode: 'saga3', name: 'The Buried Treasury', line: 'The tombs carry a warning to thieves. It is very well written.' },
  { n: 4, at: [48.26, 32.19], place: 'Susa', land: 'Iran', map: 'irn', house: 'Elamites', battle: 'court', mode: 'saga4', name: 'The Sun Court', line: 'Somebody has carried off the law.' },
  { n: 5, at: [44.42, 32.54], place: 'Babylon', land: 'Iraq', map: 'bab', house: 'Babylonians', head: -1, battle: 'ishtar', mode: 'saga5', name: 'The Ishtar Gate', line: 'The wall has a hole in it the shape of a gate.' },
  { n: 6, at: [47.43, 31.0], place: 'Qurna', land: 'Iraq', map: 'ahw', house: 'Sumerians of Ur', battle: 'confluence', mode: 'saga6', name: 'The Confluence', line: 'Two rivers meet here and neither of them stops.' },
  // A Concord encounter, not Agora's seventh (African) Saga episode. The Marib court uses The Shallows' neutral arena.
  { n: 7, at: [45.32, 15.43], place: 'Marib', land: 'Yemen', map: 'yem', house: 'Sheba', head: 1, mode: 'marib', name: 'The Two Gardens', line: 'Two gardens drink from one dam.', games: ['vassalia', 'agora'] },
  // Three more encounters of Concord's own, opened the same way as Marib: Vassalia and Agora only. `story`: the words are in story/<name>.json.
  { n: 8, at: [35.78, 31.5], place: 'Dhiban', land: 'Jordan', map: 'jor', house: 'Moabites', mode: 'dhiban', name: 'The King’s Highway', line: 'One road, three kingdoms and a gorge.', story: 'jordan', games: ['vassalia', 'agora'] },
  { n: 9, at: [38.27, 34.55], place: 'Palmyra', land: 'Syria', map: 'syr', house: 'Palmyrenes', mode: 'palmyra', name: 'The City Without a River', line: 'There is one spring, and somebody is waiting outside.', story: 'syria', games: ['vassalia', 'agora'] },
  { n: 10, at: [35.18, 32.58], place: 'Megiddo', land: 'Israel', map: 'isr', house: 'Israelites', mode: 'megiddo', name: 'The Voice in the Rock', line: 'More than twenty cities stand on this hill.', story: 'israel', games: ['vassalia', 'agora'] },
];
// Maps that Concord adds are listed here once they are in the repo.
export const MADE = new Set(['irq', 'tur', 'tig', 'irn', 'sau', 'ahw', 'bab', 'yem', 'jor', 'syr', 'isr']);
