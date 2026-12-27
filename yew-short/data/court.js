// 4. The Sun Court. A palace terrace at Susa, high summer noon, turquoise and saffron. Shields, and a mirror.
import { WIDE, base } from './common.js';

export const COURT = {
  ...base(WIDE), id: 'court', name: 'The Sun Court', title: 'The Sun Court', date: 'Susa, at noon', place: 'the king’s terrace',
  blurb: 'Somebody has carried off the law. The court is sitting anyway. Give them time to vote.',
  how: '<p>The law was carved in stone, so nobody could change it. Somebody has carried off the stone. The rest of the stones have come to replace it.</p><p><b>Their shields turn arrows from in front.</b> Turn the bronze mirror on a road and they drop them. It needs time to cool.</p><p>In the last wave, hold until the court has voted.</p>',
  goal: '<p>Three waves. The last one ends when the votes are in.</p>',
  look: 'court',
  field: { depth: 140, behind: 66, halfWidthNear: 60, halfWidthFar: 66, wetBase: .02, wetNoise: .03, centreWet: 0, flood: false },
  standard: { x: 0, z: 17, label: 'The court', fell: 'The court has risen.', guns: true, wounds: 15, household: 14 },
  routes: {
    centre: { width: 16, points: [[0, -150], [0, -120], [0, -90], [0, -60], [0, -36]] },
    left: { width: 12, points: [[-12, -150], [-38, -132], [-41, -100], [-41, -68], [-41, -38]] },
    right: { width: 12, points: [[12, -150], [38, -132], [41, -100], [41, -68], [41, -38]] },
  },
  hint: 'Three straight roads between the columns.',
  mirror: { from: -128, to: -20, seconds: 11, rest: 23 }, vote: { wave: 2, seconds: 124 },
  act: { id: 'mirror', label: 'Turn the mirror', key: 'On the road with most of them. Then it cools.', wait: 'The mirror is still cooling.', none: 'No one is on the roads yet.', done: 'The sun comes down the road. They drop their shields.' },
  foe: { light: 'stone', heavy: 'stone', shield: 'slab', carry: 'jar', cloth: 'law' },
  types: {
    coutilier: { name: 'Loose stones', one: 'Loose stone', walk: 2.6, ransom: 4 }, torch: { name: 'Objectors', one: 'Objector', walk: 2.5, ransom: 5, burner: true },
    footMaa: { name: 'Shield stones', one: 'Shield stone', wounds: 2, walk: 1.9, ransom: 16, guard: .55, armour: 'jack', pavise: .09 }, crossbow: { name: 'Slingers', one: 'Slinger', walk: 2, shoot: { range: 105, reload: 6, killChance: .024, shots: 6 } },
    banner: { name: 'The Law', one: 'The Law', wounds: 6, walk: 1.8, ransom: 160 },
  },
  words: { still: 'Stones still coming', at: 'They are at the court', lost: 'They reached the court. Save the mirror for the road with the most shields on it.', fellHead: 'The court has risen', wonHead: 'The votes are in', back: 'went back to rubble', turned: 'Turned by the shield', tip: 'Shields turn arrows from in front. Turn the mirror, or shoot from the side.' },
  waves: [
    { name: 'Order', herald: 'Shield stones, down the middle, in step. Arrows from in front will not do much. Turn the mirror on them.',
      history: 'The stone with Hammurabi’s laws was dug up here, at Susa. A king of Elam had carried it off from Babylonia about 3,000 years before.',
      leaders: [{ type: 'footMaa', name: 'First shield', why: 'He is counting the steps.' }],
      groups: [{ type: 'footMaa', count: 44, route: 'centre', from: 10, delay: 0 }, { type: 'coutilier', count: 32, route: 'left', delay: 5 }] },
    { name: 'Points of order', herald: 'Shields on both sides. Objectors in the middle, who will walk straight past you to the court.',
      history: 'The palace at Susa had columns twenty metres high, with bulls on top. Its walls had rows of archers in glazed brick.',
      leaders: [{ type: 'torch', name: 'Chief objector', why: 'The rest agree with him.' }],
      groups: [{ type: 'footMaa', count: 24, route: 'left', delay: 0 }, { type: 'footMaa', count: 24, route: 'right', delay: 7 }, { type: 'torch', count: 34, route: 'centre', delay: 10 }] },
    { name: 'The division', herald: 'All of them, on all three roads, with the Law behind. You do not have to beat them. Hold until the votes are in.',
      history: 'Hammurabi’s stone says what a builder owes if a house falls down. It does not say what to do if the stone is stolen.',
      leaders: [{ type: 'banner', name: 'The Law', why: 'It says so.' }],
      groups: [{ type: 'footMaa', count: 44, route: 'centre', from: 6, delay: 0 }, { type: 'banner', count: 1, delay: 0, attach: 0, grit: 1.3 }, { type: 'footMaa', count: 34, route: 'left', delay: 6 }, { type: 'coutilier', count: 30, route: 'right', delay: 10 }, { type: 'torch', count: 34, route: 'right', delay: 34 }, { type: 'coutilier', count: 26, route: 'left', delay: 44 }] },
  ],
  choices: { 2: { key: 'law', title: 'The stone is gone', text: 'The court wants to know what the law is now. They are looking at you.', henry: 'Asked for a show of hands. Lost count.', options: [
    { label: 'What it always said', effect: 'Everyone knows it by heart. Your lines stand firmer', do: { guard: .1 }, roll: 'You said it was what it always said.' },
    { label: 'Whatever we agree on', effect: 'The vote is quicker', do: { vote: -20 }, roll: 'You said it was whatever they agreed on.' },
    { label: 'Whatever I can hold', effect: 'Four more in every company. The vote is slower', do: { mend: 4, vote: 14 }, roll: 'You said it was whatever you could hold.' },
  ] } },
  won: 'The votes are in. The law is what it was yesterday, less one stone.',
  film: { cast: [{ type: 'footMaa', at: [0, -128], n: 30, cols: 6, walk: 1.2 }, { type: 'coutilier', at: [0, -146], n: 18, cols: 6, walk: 1.3 }],
    shots: [
      { sec: 5.4, say: 'Susa. Twenty metres of column, and a bull on top of each one.', path: [[34, 3, -30, 20, 16, -70], [26, 3.4, -44, 18, 17, -80], [14, 4, -60, 8, 16, -110]] },
      { sec: 5, say: 'The law was carved in stone. Somebody has carried off the stone.', path: [[-10, 3, 34, 0, 2.4, 14], [-6, 3.4, 34, 0, 2.6, 14], [0, 4, 33, 0, 2.6, 10]] },
      { sec: 5, say: 'The other stones have heard there is a vacancy.', path: [[10, 1.8, -104, 0, 2, -130], [6, 1.8, -107, 0, 2, -130], [2, 1.9, -110, 0, 2.1, -130]] },
    ] },
  close: { from: [-14, 3, 38], to: [-10, 6, 44], look: [0, 5, 6], name: 'The Sun Court', line: 'The votes are in' },
};
