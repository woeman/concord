// 1. The Sundering. The quay at Ur, at first light. Tidal flats, and a tide that keeps time for you.
import { WIDE, base } from './common.js';

export const SUNDERING = {
  ...base(WIDE), id: 'sundering', name: 'The Sundering', title: 'The Sundering', date: 'Ur, a long time ago', place: 'the quay',
  blurb: 'The sea is at Ur again. Hold the quay while the last boat is loaded.',
  how: '<p>Twenty archers have arrived. They were following a bird. They think this is Norfolk.</p><p>The people of Ur are loading a boat. The sea has made men out of silt, and sent them to stop it.</p><p><b>Watch the tide.</b> When it is in, they wade. When it goes out, they run.</p>',
  goal: '<p>Hold the quay for three waves.</p>',
  look: 'flats',
  field: { depth: 138, behind: 66, halfWidthNear: 60, halfWidthFar: 78, wetBase: .30, wetNoise: .10, centreWet: .04, flood: false },
  standard: { x: 0, z: 17, label: 'The last boat', fell: 'The boat is gone.', guns: true, wounds: 14, household: 14 },
  routes: {
    centre: { width: 14, points: [[4, -148], [8, -120], [-7, -92], [6, -62], [0, -36]] },
    left: { width: 12, points: [[-22, -150], [-46, -122], [-32, -94], [-50, -66], [-42, -38]] },
    right: { width: 12, points: [[26, -150], [44, -118], [34, -90], [51, -64], [42, -38]] },
  },
  hint: 'They come up three channels. Guard the boat.',
  // Seconds in, seconds out, and how long it takes to turn. `hold` is what shutting the gate adds.
  tide: { in: 17, out: 13, turn: 4, from: -132, to: -31, hold: 12, slump: .05 },
  act: { id: 'tide', label: 'Shut the tide gate', key: 'Holds the water in. Once in each wave.', wait: 'The gate has been used. You have it once in each wave.', none: 'The water is out. Wait until it is in.', done: 'The gate is down. The water stays.' },
  foe: { light: 'silt', heavy: 'silt', shield: 'reed', carry: 'jar', cloth: 'sea' },
  types: {
    coutilier: { name: 'Silt men', one: 'Silt man', walk: 3.0, ransom: 4, loose: true }, torch: { name: 'Jar-bearers', one: 'Jar-bearer', walk: 2.6, ransom: 5, burner: true, loose: true },
    footMaa: { name: 'Packed silt', one: 'Packed silt man', wounds: 3, walk: 2.4, ransom: 18, guard: .6 }, crossbow: { name: 'Slingers', one: 'Slinger', walk: 2.2, shoot: { range: 105, reload: 6, killChance: .024, shots: 6 } },
    banner: { name: 'The Undertow', one: 'The Undertow', wounds: 5, walk: 2.3, ransom: 120 },
  },
  words: { still: 'Silt still coming', at: 'They are at the boat', lost: 'They reached the boat. Keep a company close to it, and shut the gate while the jar-bearers are wading.', fellHead: 'The boat is gone', wonHead: 'The boat is away', back: 'went back to the sea', turned: 'Glanced off packed silt', tip: 'Broadheads skate off packed silt. Switch to bodkins, or loose on the gold ring.', cue: 'keep the gate for them' },
  waves: [
    { name: 'Low water', herald: 'Silt men, on both sides, while the flats are bare. The tide turns every half minute.',
      history: 'Four thousand years ago Ur was a port. The coast has moved since. Today it is far inland, in the desert.',
      leaders: [{ type: 'coutilier', route: 'left', name: 'First across', why: 'The rest walk in his footprints.' }],
      groups: [{ type: 'coutilier', count: 44, route: 'left', from: 6, delay: 0 }, { type: 'coutilier', count: 44, route: 'right', from: 6, delay: 5 }, { type: 'crossbow', count: 16, route: 'centre', from: 4, delay: 4 }] },
    { name: 'They want the boat', herald: 'Jar-bearers, down the middle and the right. They walk past everyone to sink the boat. Shut the gate when they are in the water.',
      history: 'Leonard Woolley dug down at Ur in 1929 and found a thick layer of clean river mud, with older houses under it.',
      leaders: [{ type: 'torch', route: 'centre', name: 'First jar', why: 'The rest follow his.' }],
      groups: [{ type: 'torch', count: 38, route: 'centre', delay: 0 }, { type: 'torch', count: 32, route: 'right', delay: 7 }, { type: 'coutilier', count: 34, route: 'left', delay: 4 }] },
    { name: 'The Undertow', herald: 'Packed silt in the middle, slow and hard, with the Undertow behind it. Use bodkins. The boat leaves after this.',
      history: 'The Sumerian list of kings stops halfway down and says: “Then the flood swept over.” Then it starts again.',
      leaders: [{ type: 'banner', name: 'The Undertow', why: 'While it walks, the rest will not turn back.' }],
      groups: [{ type: 'footMaa', count: 42, route: 'centre', from: 18, delay: 0, aim: 'centre' }, { type: 'banner', count: 1, delay: 0, attach: 0, grit: 1.3 }, { type: 'coutilier', count: 36, route: 'left', delay: 3 }, { type: 'torch', count: 32, route: 'right', delay: 8 }] },
  ],
  choices: { 2: { key: 'carry', title: 'The water is at the door', text: 'There is room in the boat for one more load. What goes in?', henry: 'Took the lamp. Said it was for reading.', options: [
    { label: 'The grain', effect: 'Everyone eats. The bows are steadier', do: { arrows: 900, stamina: 1 }, roll: 'You carried the grain.' },
    { label: 'The tablets', effect: 'Someone has written down the tides. The water stays longer', do: { tide: 6 }, roll: 'You carried the tablets.' },
    { label: 'The people', effect: 'Three more stand in every company', do: { mend: 3 }, roll: 'You carried the people.' },
  ] } },
  won: 'The boat is away. Nobody has told the archers where Norfolk is.',
  film: { cast: [{ type: 'coutilier', at: [6, -124], n: 26, cols: 6, walk: 1.5 }, { type: 'footMaa', at: [6, -140], n: 18, cols: 6, walk: 1.3, banners: 1 }],
    shots: [
      { sec: 5.2, say: 'Ur, when it was still beside the sea.', path: [[44, 20, 70, -20, 12, 130], [40, 22, 40, -30, 10, 90], [34, 24, 10, 0, 2, -40]] },
      { sec: 4.8, say: 'The water comes in twice a minute now. Nobody can say why.', path: [[-30, 3, -40, 10, 2, -130], [-20, 2.6, -46, 10, 2, -130], [-8, 2.4, -52, 8, 2, -130]] },
      { sec: 5.4, say: 'There is one boat left. Something in the mud would rather there wasn’t.', path: [[14, 3, -106, 2, 1.6, -132], [6, 2, -104, 4, 1.6, -132], [-20, 5, 34, 0, 2, 16]] },
    ] },
  close: { from: [-22, 5, 40], to: [-14, 7, 46], look: [4, 2, 26], name: 'The Sundering', line: 'The boat is away' },
};
