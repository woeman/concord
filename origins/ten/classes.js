// The eleven classes that sit beside the ten origins: names, words and numbers only. classfight.js makes them happen.
// All eleven are built alike, so one is learned and the rest follow. Two: its own creatures get better. Three: the whole side has a share.
// Four: something new happens. Five: the rule everybody will remember. v is what its own creatures get, side what everybody gets.
export const STEPS = [2, 3, 4, 5];
const pc = x => Math.round(x * 100) + '%';
export const CLASSES = {
  // six kinds: what a creature is. Agora's own names, with more behind them
  beast:     {name: 'Beasts', tag: 'Beast', one: 'kind', col: '#e0895a', about: 'They hunt as a pack', v: [0, .15, .2, .26, .32], side: [0, 0, .03, .04, .06],
    own: v => `heal for ${pc(v)} of the harm their blows do`, all: s => `your side attacks ${pc(s)} faster`,
    four: 'Each time a Beast fells a rival, the whole pack attacks 10% faster', five: 'Beasts devour any rival they bring under 12% health'},
  serpent:   {name: 'Serpents', tag: 'Serpent', one: 'kind', col: '#7fd18a', about: 'Venom that keeps on hurting', v: [0, 9, 11, 13, 17], side: [0, 0, 2, 3, 5],
    own: v => `poison with every blow, ${v} a second for 3 seconds`, all: s => `the rest of your side poisons for ${s} a second`,
    four: 'Poisoned rivals attack 10% slower', five: 'When a poisoned rival falls, its poison spreads to those beside it'},
  winged:    {name: 'Winged', tag: 'Winged', one: 'kind', col: '#9fc8ff', about: 'Hard to hit, quick to answer', v: [0, .14, .19, .22, .25], side: [0, 0, .03, .03, .04],
    own: v => `dodge ${pc(v)} of blows`, all: s => `your side dodges ${pc(s)} more`,
    four: 'After a dodge, their next blow hits twice as hard', five: 'Every dodge sends a storm of feathers back at the attacker'},
  guardian:  {name: 'Guardians', tag: 'Guardian', one: 'kind', col: '#d7c27a', about: 'They stand between', v: [0, 20, 28, 36, 44], side: [0, 0, 4, 7, 9],
    own: v => `gain ${v} armour`, all: s => `your side gains ${s} armour`,
    four: 'Each Guardian once shields an ally who falls under 40% health', five: 'For the first 4 seconds, your whole side takes 30% less harm. Then the gates open, and it hits 30% harder'},
  trickster: {name: 'Tricksters', tag: 'Trickster', one: 'kind', col: '#c49bff', about: 'First to act, and not only once', v: [0, .22, .28, .34, .42], side: [0, 0, .04, .06, .1],
    own: v => `begin with ${pc(v)} of their power`, all: s => `the rest of your side begins with ${pc(s)}`,
    four: 'After its first power, a Trickster gets half of it back', five: 'It gets all of it back, and acts again at once'},
  deathless: {name: 'Deathless', tag: 'Deathless', one: 'kind', col: '#b9c3c9', about: 'They do not stay dead', v: [0, .1, .13, .16, .2], side: [0, 0, .06, .1, .15],
    own: v => `rise once at ${pc(v)} health`, all: s => `the first of the others to fall rises at ${pc(s)}`,
    four: 'Rising, they burn every rival beside them', five: 'They rise a second time, with half as much health'},
  // five callings: how it fights. Each is kept under the name of one of its two roles, so that Agora's own crest and emblem for that role are its mark. Each joins two of Agora's ten roles, because with three origins open a shop has only one to three of each role
  bulwark: {name: 'Bulwarks', tag: 'Bulwark', one: 'calling', of: ['bulwark', 'juggernaut'], col: '#c9b07a', about: 'They take the weight of it', v: [0, .15, .2, .27, .38], side: [0, 0, .02, .04, .07],
    own: v => `gain ${pc(v)} health`, all: s => `your side gains ${pc(s)} health`,
    four: 'Under half health, they take a fifth less harm', five: 'Under half health, each once bars the way: rivals near it must attack it, and it gains a shield'},
  brawler: {name: 'Warriors', tag: 'Warrior', one: 'calling', of: ['brawler', 'devourer'], col: '#d0604d', about: 'They thrive in the thick of it', v: [0, .12, .17, .23, .3], side: [0, 0, .03, .05, .07],
    own: v => `do ${pc(v)} more harm`, all: s => `your side does ${pc(s)} more`,
    four: 'A Warrior who fells a rival heals 15% of its health', five: 'The more hurt they are, the harder they hit, up to 40% more'},
  hunter: {name: 'Hunters', tag: 'Hunter', one: 'calling', of: ['assassin', 'hunter'], col: '#9ccc65', about: 'They choose who falls first', v: [0, .16, .22, .3, .4], side: [0, 0, .03, .05, .07],
    own: v => `have a ${pc(v)} chance to hit twice as hard`, all: s => `your side has a ${pc(s)} chance`,
    four: 'Their first blow always hits twice as hard, and those who fight hand to hand leap to the back row', five: 'Their hardest hits glance on to a second rival for half'},
  hexer: {name: 'Binders', tag: 'Binder', one: 'calling', of: ['trapper', 'hexer'], col: '#8e7cc3', about: 'They take the rival’s turn away', v: [0, .45, .5, .6, .8], side: [0, 0, .06, .1, .14],
    own: v => `hold whoever their power hits for ${v} seconds longer`, all: s => `rivals gain power ${pc(s)} more slowly`,
    four: 'Held rivals lose 25 armour', five: 'The first two rivals ready to use their power lose it'},
  sorcerer: {name: 'Conjurers', tag: 'Conjurer', one: 'calling', of: ['sorcerer', 'mystic'], col: '#6fa8ff', about: 'Their powers carry the rest', v: [0, .2, .26, .33, .42], side: [0, 0, .04, .06, .09],
    own: v => `use powers ${pc(v)} stronger, healing included`, all: s => `your side’s powers are ${pc(s)} stronger`,
    four: 'A Conjurer keeps a fifth of its power after using it', five: 'Every third power a Conjurer uses gives your whole side 15% of theirs'},
};
export const CALLING = Object.fromEntries(Object.entries(CLASSES).flatMap(([k, c]) => (c.of || []).map(r => [r, k])));
// the words of one step, as a card says them
export function words(k, t) {
  const c = CLASSES[k], out = [`${c.name} ${c.own(c.v[t])}`];
  if (t > 1) out.push(c.all(c.side[t])); if (t > 2) out.push(c.four); if (t > 3) out.push(c.five);
  return out.map(s => s[0].toUpperCase() + s.slice(1)).join('. ') + '.';
}
