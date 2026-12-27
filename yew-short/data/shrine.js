// 2. The Drowned Shrine. Birkleyn, where a branch of the Tigris comes out of a cave. A lamplit causeway, dusk to night.
import { NARROW, base } from './common.js';

export const SHRINE = {
  ...base(NARROW), id: 'shrine', name: 'The Drowned Shrine', title: 'The Drowned Shrine', date: 'Birkleyn, in the cold', place: 'below the cave',
  blurb: 'Follow the flood up and it comes out of a cave. Hold the steps below the shrine.',
  how: '<p>Kings carved their names here, so the river would know who to thank. It has started to answer.</p><p>It is getting dark. <b>Your archers can only shoot at what the lamps show.</b> The river’s men put the lamps out as they pass.</p><p>You can light them again, once in each wave. You can also take a bow yourself and shoot into the dark.</p>',
  goal: '<p>Hold for three waves. Keep something lit.</p>',
  look: 'gorge',
  field: { depth: 140, behind: 60, halfWidthNear: 43, halfWidthFar: 34, wetBase: .10, wetNoise: .08, centreWet: 0, flood: false },
  standard: { x: 0, z: 16, label: 'The shrine', fell: 'The shrine is dark.', guns: true, wounds: 14, household: 14 },
  carts: [{ x: -22, z: 13 }, { x: 22, z: 13 }],
  routes: {
    centre: { width: 12, points: [[0, -150], [0, -120], [2, -90], [-2, -60], [0, -36]] },
    left: { width: 9, points: [[-6, -150], [-22, -128], [-26, -96], [-25, -64], [-29, -38]] },
    right: { width: 9, points: [[6, -150], [22, -128], [26, -94], [25, -62], [29, -38]] },
  },
  hint: 'The middle road is the causeway. The ledges run on both sides.',
  // How far down the gorge each row of lamps stands, how far past it an archer can see, and what is seen by no light at all.
  lamps: { rows: [-38, -62, -88, -116], reach: 19, dark: -40, touch: 2.6, guard: 16, roads: { centre: 0, left: -1, right: 1 } },
  act: { id: 'lamps', label: 'Light the lamps', key: 'All of them, once in each wave.', wait: 'The oil is spent. You have it once in each wave.', none: 'They are all lit.', done: 'Someone is running down the road with a torch.' },
  foe: { light: 'river', heavy: 'river', shield: 'river', carry: 'jar', cloth: 'river' },
  types: {
    coutilier: { name: 'River men', one: 'River man', walk: 2.6, ransom: 4 }, torch: { name: 'Lamp-drowners', one: 'Lamp-drowner', walk: 2.7, ransom: 5, burner: true },
    footMaa: { name: 'Stone men', one: 'Stone man', wounds: 3, walk: 2.1, ransom: 18 }, banner: { name: 'The Answer', one: 'The Answer', wounds: 5, walk: 2.1, ransom: 120 },
  },
  words: { still: 'Still in the dark', at: 'They are at the shrine', lost: 'They reached the shrine. Light the lamps when the nearest row goes out, not before.', fellHead: 'The shrine is dark', wonHead: 'The lamps are lit', back: 'went back to the river', turned: 'Skated off wet stone', tip: 'Broadheads skate off stone. Switch to bodkins, or loose on the gold ring.' },
  waves: [
    { name: 'The first lamp', herald: 'River men on the causeway and the left ledge. They put out each lamp they pass.',
      history: 'The cave at Birkleyn is real. A branch of the Tigris runs right through the mountain and out of it.',
      leaders: [{ type: 'coutilier', route: 'centre', name: 'The first one', why: 'He knows where the lamps are.' }],
      groups: [{ type: 'coutilier', count: 34, route: 'centre', from: 6, delay: 0 }, { type: 'coutilier', count: 26, route: 'left', from: 4, delay: 6 }] },
    { name: 'They bring the dark', herald: 'Lamp-drowners on both ledges. They will go past you to the shrine.',
      history: 'Assyrian kings had themselves carved at the cave mouth, with their names, about 3,000 years ago. The carvings are still there.',
      leaders: [{ type: 'torch', route: 'left', name: 'First drowner', why: 'The rest follow his jar.' }, { type: 'torch', route: 'right', name: 'First drowner', why: 'The rest follow his jar.' }],
      groups: [{ type: 'torch', count: 20, route: 'left', delay: 0 }, { type: 'torch', count: 20, route: 'right', delay: 6 }, { type: 'coutilier', count: 20, route: 'centre', delay: 3 }] },
    { name: 'It answers', herald: 'Stone men on the causeway, slow and hard. Something tall is walking with them. Use bodkins.',
      history: 'The Assyrians thought this cave was where the Tigris began. They were nearly right.',
      leaders: [{ type: 'banner', name: 'The Answer', why: 'While it stands, the rest keep coming.' }],
      groups: [{ type: 'footMaa', count: 22, route: 'centre', from: 16, delay: 0, aim: 'centre' }, { type: 'banner', count: 1, delay: 0, attach: 0, grit: 1.3 }, { type: 'torch', count: 15, route: 'right', delay: 6 }, { type: 'coutilier', count: 18, route: 'left', delay: 3 }] },
  ],
  choices: { 1: { key: 'owe', title: 'The river makes an offer', text: 'It says it could take some of them back. What will you owe it?', henry: 'Said nothing. Wrote his name very small.', options: [
    { label: 'A harvest', effect: 'It takes a third of this wave. It sends a third more next time', do: { owe: 1 }, roll: 'You owed the river a harvest.' },
    { label: 'My name on the wall', effect: 'Your men stand firmer. Your next losses will shake them more', do: { name: 1 }, roll: 'You put your name on the wall.' },
    { label: 'Nothing', effect: 'It respects that. It leaves you 45 crowns', do: { gold: 45 }, roll: 'You owed the river nothing.' },
  ] } },
  won: 'The lamps are lit. The river is still talking. It has just stopped asking.',
  film: { cast: [{ type: 'coutilier', at: [0, -132], n: 24, cols: 5, walk: 1.3 }, { type: 'footMaa', at: [0, -146], n: 15, cols: 5, walk: 1.2, banners: 1 }],
    shots: [
      { sec: 5.4, say: 'Follow the flood up, past the last village, and it comes out of a cave.', path: [[16, 26, 30, 0, 14, -120], [12, 22, 0, 0, 14, -130], [8, 16, -40, 0, 14, -150]] },
      { sec: 4.8, say: 'Kings carved their names here, so the river would know who to thank.', path: [[-10, 5, -112, -24, 9, -150], [-12, 6, -118, -24, 9, -150], [-13, 7, -124, -24, 10, -150]] },
      { sec: 5, say: 'It has started to answer.', path: [[9, 1.7, -112, 0, 2.4, -140], [5, 1.7, -115, 0, 2.4, -140], [2, 1.8, -118, 0, 2.6, -140]] },
    ] },
  close: { from: [10, 4, -20], to: [6, 8, -8], look: [0, 6, -120], name: 'The Drowned Shrine', line: 'The lamps are lit' },
};
