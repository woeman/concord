// 3. The Buried Treasury. Hegra, red sandstone and late gold light. They are not here for you.
import { WIDE, base } from './common.js';

export const TREASURY = {
  ...base(WIDE), id: 'treasury', name: 'The Buried Treasury', title: 'The Buried Treasury', date: 'Hegra, late in the day', place: 'between the tombs',
  blurb: 'The tombs at Hegra carry a warning to thieves. Someone has read it and gone in anyway.',
  how: '<p>The sand wants the treasure back. It did not bring an argument. It brought hands.</p><p><b>Thieves run past you, take a chest and run home with it.</b> Your archers will shoot at anyone carrying one. Drop the thief and the chest comes back.</p><p>Once in each wave you can read the curse out loud. It is very well written.</p>',
  goal: '<p>Three waves. Keep at least four of the nine chests.</p>',
  look: 'hegra',
  field: { depth: 142, behind: 64, halfWidthNear: 60, halfWidthFar: 66, wetBase: .03, wetNoise: .04, centreWet: 0, flood: false },
  standard: { x: 0, z: 17, label: 'The treasure', fell: 'The treasure is gone.', guns: true, wounds: 16, household: 12 },
  routes: {
    centre: { width: 14, points: [[0, -152], [6, -122], [-6, -92], [5, -62], [0, -36]] },
    left: { width: 12, points: [[-14, -152], [-42, -126], [-34, -96], [-49, -66], [-42, -38]] },
    right: { width: 12, points: [[14, -152], [40, -124], [36, -94], [48, -64], [42, -38]] },
  },
  hint: 'They come out from between the tombs. The chests are behind you.',
  loot: { chests: 9, keep: 4, reach: 6.5, run: 3.1, fear: .5 },
  act: { id: 'curse', label: 'Read the curse', key: 'Out loud. Once in each wave.', wait: 'You have read it once in this wave. Twice would be rude.', none: 'Nobody is close enough to hear it.', done: '“May Dushara curse anyone who carries anything out of here.”' },
  foe: { light: 'sand', heavy: 'tomb', shield: 'tomb', carry: 'sack', cloth: 'sand' },
  types: {
    coutilier: { name: 'Sand men', one: 'Sand man', walk: 2.6, ransom: 4 }, torch: { name: 'Thieves', one: 'Thief', wounds: 3, walk: 4.2, guard: .4, ransom: 6, burner: true },
    footMaa: { name: 'Tomb guards', one: 'Tomb guard', wounds: 3, walk: 2.1, ransom: 18 }, crossbow: { name: 'Slingers', one: 'Slinger', walk: 2, shoot: { range: 105, reload: 6, killChance: .024, shots: 6 } },
    banner: { name: 'The Owner', one: 'The Owner', wounds: 5, walk: 2.1, ransom: 160 },
  },
  words: { still: 'Sand still coming', at: 'They are at the chests', lost: 'Too many chests are gone. Shoot the ones who are leaving, and read the curse when several are carrying.', fellHead: 'The treasure is gone', wonHead: 'The treasure stays', back: 'went back to sand', turned: 'Skated off sandstone', tip: 'Broadheads skate off stone. Switch to bodkins, or loose on the gold ring.' },
  waves: [
    { name: 'Light fingers', herald: 'Thieves, on both sides. They do not want to fight. Shoot them on the way out as well.',
      history: 'The tombs at Hegra were cut by the Nabataeans, about 2,000 years ago. Many carry the owner’s name and the date.',
      leaders: [{ type: 'torch', route: 'left', name: 'First thief', why: 'He told the others it would be easy.' }],
      groups: [{ type: 'torch', count: 34, route: 'left', from: 6, delay: 0 }, { type: 'torch', count: 34, route: 'right', from: 6, delay: 7 }, { type: 'crossbow', count: 12, route: 'centre', delay: 2 }] },
    { name: 'While you are busy', herald: 'Sand men in the middle, to keep you looking there. Thieves behind them, and on the left.',
      history: 'The curses are real. One asks the god Dushara to curse anyone who sells the tomb, takes a body out of it, or buries a stranger in it.',
      leaders: [{ type: 'coutilier', name: 'The loud one', why: 'He is only here to be looked at.' }],
      groups: [{ type: 'coutilier', count: 40, route: 'centre', delay: 0 }, { type: 'torch', count: 34, route: 'left', delay: 6 }, { type: 'torch', count: 26, route: 'centre', delay: 12 }] },
    { name: 'The Owner', herald: 'Tomb guards, slow and hard, with the Owner behind them. Thieves on both sides. Use bodkins in the middle.',
      history: 'The largest tomb here was never finished. It is called Qasr al-Farid. You can see how they worked: from the top down.',
      leaders: [{ type: 'banner', name: 'The Owner', why: 'Drop him and the rest lose interest.' }],
      groups: [{ type: 'footMaa', count: 42, route: 'centre', from: 18, delay: 0, aim: 'centre' }, { type: 'banner', count: 1, delay: 0, attach: 0, grit: 1.3 }, { type: 'torch', count: 34, route: 'left', delay: 4 }, { type: 'torch', count: 34, route: 'right', delay: 9 }] },
  ],
  choices: { 2: { key: 'keep', title: 'One thing from the tomb', text: 'A chest has come open. Nobody is looking. You may keep one thing.', henry: 'Left it. Then went back to check that he had left it.', options: [
    { label: 'Take it', effect: '80 crowns. The tomb sends more of them', do: { gold: 80, more: 1.18 }, roll: 'You took it.' },
    { label: 'Leave it', effect: 'Fewer thieves come. Word gets round', do: { fewer: .78 }, roll: 'You left it.' },
    { label: 'Read the warning again', effect: 'You can read the curse twice in the last wave', do: { curse: 1 }, roll: 'You read the warning again.' },
  ] } },
  won: 'The chests are still here. So is the warning. Nobody has asked what is in the chests.',
  film: { cast: [{ type: 'torch', at: [0, -136], n: 22, cols: 6, walk: 1.7 }, { type: 'footMaa', at: [0, -150], n: 18, cols: 6, walk: 1.2, banners: 1 }],
    shots: [
      { sec: 5.4, say: 'Hegra. The dead have the good houses here.', path: [[40, 9, -40, -40, 12, -90], [30, 9, -60, -46, 12, -96], [16, 8, -76, -50, 11, -100]] },
      { sec: 5, say: 'Every tomb has a warning to thieves over the door. It is very well written.', path: [[-20, 4, -88, -58, 11, -92], [-24, 5, -90, -58, 11, -92], [-30, 6, -91, -58, 11, -92]] },
      { sec: 5.2, say: 'Someone has read it and gone in anyway. Now the sand wants everything back.', path: [[10, 1.8, -112, 0, 2, -140], [5, 1.8, -115, 0, 2.2, -140], [-14, 5, 36, 0, 1.5, 15]] },
    ] },
  close: { from: [-12, 3, 34], to: [-8, 5, 40], look: [0, 2, 12], name: 'The Buried Treasury', line: 'The treasure stays' },
};
