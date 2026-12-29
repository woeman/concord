// The ten origins, their bonuses and the five pairs: names, words and numbers only. battle.js and rules.js make them happen.
// Every number is listed by step: nothing lit, then two, four and six creatures.
export const ORIGINS = {
  sumer:      {name: 'Sumer',      land: 'Iraq',         col: '#d9c27a', bonus: 'Written Down',     v: [0, .2, .28, .36],
    txt: v => `Each time a Sumerian uses its power, your whole side’s powers hit ${pc(v)} harder for the rest of the fight`},
  hittites:   {name: 'Hittites',   land: 'Turkey',       col: '#b98a6a', bonus: 'Chariot Charge',   v: [0, .06, .1, .15],
    txt: v => `A Hittite’s first blow takes a further ${pc(v)} of its target’s health and staggers it`},
  persians:   {name: 'Persia',     land: 'Iran',         col: '#4ab0a8', bonus: 'The Ten Thousand', v: [0, 1, 2, 3], back: [0, .35, .5, .75],
    txt: (v, t) => `The first ${['', 'Persian', 'two Persians', 'three Persians'][v]} to fall ${v > 1 ? 'rise' : 'rises'} again at ${pc(ORIGINS.persians.back[t])} health`},
  nabataeans: {name: 'Nabataeans', land: 'Saudi Arabia', col: '#d98468', bonus: 'Hidden Cisterns',  v: [0, .045, .08, .12],
    txt: v => `Every 3 seconds, Nabataeans drink and heal ${pc(v)} of their health`},
  phoenicia:  {name: 'Phoenicia',  land: 'Lebanon',      col: '#a45fb0', bonus: 'Merchants of Tyre', v: [0, 1, 2, 4],
    txt: v => `After each fight with a rival, won or lost, gain ${v} gold`},
  sheba:      {name: 'Sheba',      land: 'Yemen',        col: '#e0a040', bonus: 'Frankincense',     v: [0, 2.5, 4.5, 7],
    txt: v => `Smoke fills Sabaean creatures with ${v} power a second`},
  moab:       {name: 'Moab',       land: 'Jordan',       col: '#c58a5a', bonus: 'Mesha’s Rising',   v: [0, .3, .5, .75],
    txt: v => `Once below half health, a Moabite hits ${pc(v)} harder and can no longer be stunned`},
  palmyra:    {name: 'Palmyra',    land: 'Syria',        col: '#a9b2bd', bonus: 'Zenobia’s Conquest', v: [0, .12, .2, .3],
    txt: v => `Each time a rival falls, every Palmyrene hits ${pc(v)} harder for the rest of the fight and heals ${pc(v / 2)} of its health`},
  israel:     {name: 'Israel',     land: 'Israel',       col: '#8fb0d8', bonus: 'Hezekiah’s Wall',  v: [0, .14, .24, .36],
    txt: v => `They start each fight behind a shield of ${pc(v)} of their health`},
  babylon:    {name: 'Babylon',    land: 'Iraq',         col: '#5b7fd0', bonus: 'Eye for an Eye',   v: [0, .20, .35, .55],
    txt: v => `Whoever harms a Babylonian takes back ${pc(v)} of the harm`},
};
// Two from each side of a pair, and everyone from those two origins has it. Each origin is in exactly one, so there are five to learn.
export const PAIRS = [
  {id: 'epic',    of: ['sumer', 'babylon'],      name: 'The Epic of Gilgamesh', v: .12, txt: v => `Both peoples deal ${pc(v)} more damage`},
  {id: 'stone',   of: ['hittites', 'phoenicia'], name: 'The Karatepe Stone',    v: 12,  txt: v => `Both peoples gain ${v} armour`},
  {id: 'return',  of: ['persians', 'israel'],    name: 'The Road Home',         v: .1,  txt: v => `Both peoples attack ${pc(v)} faster`},
  {id: 'incense', of: ['nabataeans', 'sheba'],   name: 'The Incense Road',      v: .4,  txt: v => `Both peoples start each fight with ${pc(v)} of their power`},
  {id: 'highway', of: ['moab', 'palmyra'],       name: 'The King’s Highway',    v: 1,   txt: v => `Tolls: ${v} gold after each fight with a rival`},
];
export const NEED = 2; // from each side of a pair
export const STEPS = [2, 4, 6];
const pc = x => Math.round(x * 100) + '%';
// Which origins each match's shop opens: its own first, then the other half of its pair, then a visitor.
export const OPEN = {
  1: ['sumer', 'babylon', 'persians'],      2: ['hittites', 'phoenicia', 'palmyra'],
  3: ['persians', 'israel', 'sumer'],       4: ['nabataeans', 'sheba', 'moab'],
  5: ['phoenicia', 'hittites', 'israel'],   6: ['sheba', 'nabataeans', 'phoenicia'],
  7: ['moab', 'palmyra', 'nabataeans'],     8: ['palmyra', 'moab', 'hittites'],
  9: ['israel', 'persians', 'babylon'],    10: ['babylon', 'sumer', 'sheba', 'israel'], // the finale opens a fourth: with three it was won half as often as today's
};
// The list says 'persia'. Agora's own fight already gives something to that name, so here it is 'persians'.
export const KEY = {persia: 'persians'};
