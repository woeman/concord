// The words of the opening, the briefs and the guide. The story behind them is in STORY.md; what each game is for is there too.
export const VOICES = {
  vassalia: { key: 'land', say: 'The land', who: 'So say the houses of Vassalia.', text: 'Hold the ground, dig the ditch, store the grain.', do: 'Settle provinces, build markets, attack.', wins: 'The most points after the last round.', waits: 'Waits on your turn, for as long as you like.' },
  agora: { key: 'argument', say: 'The argument', who: 'So say the keepers of Agora.', text: 'Keep the ideas, and you can build the rest again.', do: 'Gather creatures and philosophers. They fight for you.', wins: 'Be the last keeper standing.', waits: 'Waits between fights.' },
  yew: { key: 'others', say: 'Each other', who: 'So say the archers of Yew.', text: 'No land here, no gods, no word of the language. Nobody gets left.', do: 'Place your companies, then hold the line.', wins: 'Beat the last wave.', waits: 'Waits between waves. Look away in a wave and it pauses.' },
};
// The house a quick game starts as, for a place that does not choose one (the first in maps/<land>/map.js).
export const HOUSES = { irn: 'Achaemenids', sau: 'Nabataeans' };
export const FIRST = { land: 'At the start you said: the land.', argument: 'At the start you said: the argument.', others: 'At the start you said: each other.' };

// What can be tried in the opening. `link` is a row of link/links.js, so the size shown is the size in play.
export const TRY = [
  { in: 'vassalia', link: 'caravan', do: 'Settle a province', e: { place: 'Maysan' }, from: [47.1, 31.9], to: [44.4, 33.3] },
  { in: 'agora', link: 'lamp', do: 'Win a fight at court', e: {}, from: [44.4, 33.3], to: [46.0, 30.88] },
  { in: 'yew', link: 'held', do: 'Beat a wave', e: { wave: 1 }, from: [44.42, 32.54], to: [43.3, 35.9] },
];

// Plain words for the letters the games send (`on`) and for what lands (`give`). A row of link/links.js with a word missing
// here fails tests/guide/words.mjs.
export const ON = {
  vassalia: { settled: 'You settle a province', market: 'You build a market', stormed: 'You take a province by force', key: 'You hold a key land for the first time', fell: 'A rival takes a province from you', region: 'You hold a whole region' },
  agora: { won: 'You win more fights than you lose', lost: 'You lose two fights and win none', tide: 'The tide rises', fallen: 'A rival keeper is knocked out', over: 'The match ends', course: 'You finish a part of the gate', guest: 'You invite your first philosopher' },
  yew: { held: 'You beat a wave', whole: 'You beat a wave and no company is lost', over: 'You win the battle' },
};
// A row that counts single events where another row counts the balance of a turn.
export const ROW = { pay: 'You win a fight' };
export const when = r => ROW[r.id] || ON[r.from]?.[r.on];
const some = (one, many) => n => n === 1 ? one : many.replace('#', n);
export const GIVE = {
  gold: n => `${n} gold`, xp: n => `${n} experience`, heal: n => `${n} health`, look: some('A free look at the shop', '# free looks at the shop'), part: some('An item part', '# item parts'),
  friend: some('A creature joins your bench', '# creatures join your bench'), goods: some('1 of whatever you are shortest of', '# of whatever you are shortest of'), theirs: some('Your strongest rival gets a good', 'Your strongest rival gets # goods'),
  flood: () => 'Low land pays nothing for a round. Then the silt leaves 2 Food', chair: some('One rival attack does not come', '# rival attacks do not come'), renown: some('1 point at the end', 'Up to # points at the end'),
  guest: () => 'The same philosopher takes a chair at your council',
  crowns: n => `${n} crowns, or bricks at Babylon`, stakes: n => `${n} stakes, or bricks at Babylon`, course: () => 'The same part rises on the wall', heart: () => 'Your most tired company recovers',
};
// What crosses without being a row of its own. `art` is a drawing in link/slip.js.
export const ALSO = [
  { from: 'agora', to: 'vassalia', art: 'lamp', on: 'You win a fight', give: 'Your lamp brightens. The Hint button tells you more' },
  { from: 'agora', to: 'vassalia', art: 'lamp', on: 'You lose two fights in a row', give: 'Your lamp dims. Hints are vaguer, never wrong' },
  { from: 'vassalia', to: 'agora', art: 'crown', on: 'You hold the crown', give: 'A free look at the shop, every round. Still yours if you hold it when Vassalia ends' },
];
// Rows that stop for a reason the row itself keeps in code (`if` in link/links.js).
export const UNLESS = { lamp: 'not while you lead by 3 or more', theirs: 'not while you are 5 or more behind' };
const TURN = { vassalia: 'turn', agora: 'round', yew: 'wave' };
export const limit = r => [r.cap && (r.cap === 1 ? `once a ${TURN[r.to]}` : `up to ${r.cap} a ${TURN[r.to]}`), r.all && (r.all === 1 ? 'once' : r.all === 2 ? 'twice in all' : `${r.all} times in all`)].filter(Boolean).join(', ');
// What a row gives, in words: the usual size, and the size when the game that receives it is losing.
export function gives(r) {
  const out = [];
  for (const k of new Set([...Object.keys(r.give), ...Object.keys(r.low || {})])) {
    const n = typeof r.give[k] === 'function' ? (k === 'renown' ? r.give[k]({ place: 1, won: true }) : 1) : r.give[k] || 0, low = r.low?.[k];
    if (!GIVE[k]) throw Error(`No words for "${k}" in guide/words.js`);
    out.push(!n ? `${GIVE[k](low)}, if you are behind` : low ? `${GIVE[k](n)}, or ${n + low} if you are behind` : GIVE[k](n));
  }
  return out.join('. ');
}

// How each place looks close up. stone and water tint the picture; the rest say what the ground is like. accent dresses the page.
export const LOOKS = {
  1: { at: [45.85, 30.4], span: 4.2, size: 2.2, off: [-.1, -.32], stone: [1.04, .99, .9], water: [1, 1, 1], green: .35, accent: '#e6b566', mark: 'ziggurat' },
  2: { span: 4.6, size: 2.6, stone: [.72, .83, .97], water: [.85, 1.12, 1.12], snow: .85, accent: '#cfe0ea', mark: 'cave' },
  3: { span: 4.8, size: 2.9, stone: [1.3, .74, .55], water: [.8, .95, 1], dune: 1, accent: '#f0a25e', mark: 'rocks' },
  4: { span: 4.2, size: 1.9, off: [.02, .28], stone: [1.2, .98, .62], water: [.5, 1.5, 1.1], green: .3, snow: .3, accent: '#f2b632', mark: 'columns' },
  5: { span: 3.1, size: 1.36, off: [.1, -.12], stone: [1.16, .84, .68], water: [.7, .66, 1.5], green: .9, accent: '#8fa9f5', mark: 'city' },
  6: { span: 4, size: 3.2, stone: [.74, .92, .7], water: [1.9, 1.6, 1.2], green: 1.7, mist: 1, accent: '#b9d3a4', mark: 'marsh' },
};
