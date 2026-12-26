// Yew in the Middle East • the Ishtar Gate. Every number and every word of this one battle.
// Same shape as Yew's own battles (yew/data/battles.js). What is on record and what is invented is in docs/YEW-MIDEAST.md.
// Nothing here is imported from Yew, so the tests can read it on its own.

const LINE = [
  { unit: 'archers', x: -54, z: -3, face: -.28 }, { unit: 'archers', x: -38, z: -1, face: -.18 }, { unit: 'archers', x: -21, z: 1, face: -.08 },
  { unit: 'menAtArms', x: -9, z: 0 }, { unit: 'archers', x: 0, z: 2 }, { unit: 'menAtArms', x: 9, z: 0 },
  { unit: 'archers', x: 21, z: 1, face: .08 }, { unit: 'archers', x: 38, z: -1, face: .18 }, { unit: 'archers', x: 54, z: -3, face: .28 },
];

// The sea's army. The rules know them by the names Yew already uses, so this only changes what they are called
// and how they fight. Raw clay is quick and soft. Fired clay is slow and hard, and an arrow skates off it.
export const CLAY = {
  coutilier:  { name: 'Raw clay', one: 'Raw clay man', wounds: 2, walk: 2.6, ransom: 4, raw: true },
  crossbow:   { name: 'Slingers', one: 'Slinger', wounds: 2, walk: 2, ransom: 3, raw: true, shoot: { range: 105, reload: 6, killChance: .026, shots: 7 } },
  torch:      { name: 'Jar-bearers', one: 'Jar-bearer', wounds: 2, walk: 2.3, ransom: 5, raw: true, burner: true },
  footMaa:    { name: 'Fired men', one: 'Fired man', wounds: 3, walk: 2.1, ransom: 20 },
  banner:     { name: 'Qingu', one: 'Qingu', wounds: 5, walk: 2, ransom: 200, rally: true },
  mountedMaa: { name: 'Clay riders', one: 'Clay rider', ransom: 24 },
  thrown:     { name: 'Thrown rider', one: 'Thrown rider', ransom: 20 },
};
export function castInClay(FRENCH) { for (const k in CLAY) Object.assign(FRENCH[k], CLAY[k]); }

// The gate goes up as the waves are held: a course after the first, the second and the fourth, and the doors at the end.
// Each course does here what it does in Agora's match.
export const COURSES = [
  { id: 'lions', after: 0, name: 'The lions are laid', gift: 'Your archers shoot faster.', speed: .12 },
  { id: 'bulls', after: 1, name: 'The bulls are laid', gift: 'Your men are harder to kill.', guard: .12 },
  { id: 'dragons', after: 3, name: 'The dragons are laid', gift: 'Your arrows bite deeper.', pen: 1.15 },
];

// The canal behind the line can be let down one road, once in each wave.
export const SLUICE = { from: -116, to: -36, near: -124, close: -30, seconds: 14, run: 3.2, wide: 3, melt: .17, grow: 3 };

export const ISHTAR = {
  id: 'ishtar', name: 'The Ishtar Gate', title: 'The Hole in the Wall', date: 'Babylon, about 575 BC', place: 'inside the unfinished gate',
  blurb: 'The sea is coming back, and Babylon’s gate is not finished. Hold the road while the bricks go up.',
  how: '<p>The sea is coming back. It has made men out of river clay and sent them through the unfinished gate.</p><p>They want the kiln behind you. Twenty of you came here after a lost falcon. The brickmakers have picked up bows and stood next to you.</p>',
  goal: '<p>Hold five waves. After each one, look up.</p>',
  king: 'The Under-Scribe',
  start: 80, stakesPerMan: 0, shop: ['arrows', 'reinforce'],
  look: 'gate', gate: { x: 0, z: -158 },
  field: { depth: 146, behind: 70, halfWidthNear: 64, halfWidthFar: 74, wetBase: .05, wetNoise: .08, centreWet: .02, flood: false },
  weather: ['dry', 'dry', 'dry', 'dry', 'dry'],
  army: LINE, carts: [{ x: -34, z: 22 }, { x: 34, z: 22 }],
  standard: { x: 0, z: 17, label: 'The kiln and the brickmakers', fell: 'The kiln is out.', guns: true, wounds: 14, household: 14 },
  baggage: { x: 0, z: 58 }, stakeGap: 5,
  deploy: { pool: { archers: 7, menAtArms: 2, cart: 2 }, zone: [-30, 28], stakeZone: [-30, 5], gap: 1.5, stakeSpacing: 1.1 },
  routes: {
    centre: { width: 14, points: [[0, -156], [0, -138], [5, -116], [-5, -92], [4, -64], [0, -36]] },
    left:   { width: 11, points: [[0, -156], [-5, -142], [-31, -130], [-54, -108], [-41, -82], [-55, -60], [-49, -38]] },
    right:  { width: 11, points: [[0, -156], [5, -142], [31, -130], [54, -110], [42, -86], [56, -62], [49, -38]] },
  },
  hint: 'They will come through the gate and split down three roads. Guard the kiln.',
  sluice: SLUICE,
  waves: [
    { name: 'Through the gap', herald: 'Raw clay, still wet, running down the left. Slingers in the middle. Broadheads cut clay well.',
      history: 'More than 1,200 clay sling bullets were dug up at Hamoukar, in Syria. They are from a city destroyed about 3500 BC.',
      leaders: [{ type: 'crossbow', name: 'First slinger', why: 'The rest take their aim from him.' }],
      groups: [{ type: 'crossbow', count: 24, route: 'centre', from: 6, delay: 0 }, { type: 'coutilier', count: 32, route: 'left', from: 6, delay: 3 }] },
    { name: 'They want the fire out', herald: 'Jar-bearers, down both sides, carrying the sea. They will run past anyone to drown the kiln. Stop them in the open.',
      history: 'Blue glaze is ground glass, coloured and fired onto brick. Potters here got the blue from copper, or from cobalt.',
      leaders: [{ type: 'torch', route: 'left', name: 'First jar', why: 'The rest follow his.' }, { type: 'torch', route: 'right', name: 'First jar', why: 'The rest follow his.' }],
      groups: [{ type: 'torch', count: 32, route: 'left', delay: 0 }, { type: 'torch', count: 32, route: 'right', delay: 5 }, { type: 'crossbow', count: 12, route: 'centre', from: 8, delay: 8 }] },
    { name: 'Fired hard', herald: 'These ones have been through a kiln. They are slow, and arrows skate off. Use bodkins, and let them come close.',
      history: 'The king had this road lifted twice while he reigned, about nine metres and then about eight and a half. The older gates are still down there, under the street.',
      leaders: [{ type: 'footMaa', name: 'Kiln captain', why: 'He is keeping them in step.' }],
      groups: [{ type: 'footMaa', count: 36, route: 'centre', from: 30, delay: 0, aim: 'centre' }, { type: 'coutilier', count: 30, route: 'right', delay: 6 }] },
    { name: 'Hooves on the brick', herald: 'Riders on both wings, and raw clay up the middle behind them. You have no stakes. Volley early.',
      history: 'The king’s own words, on the gate: “I placed wild bulls and ferocious dragons in the gateways.”',
      leaders: [{ type: 'mountedMaa', route: 'left', name: 'Lead rider', why: 'Drop him and the charge falters.' }, { type: 'mountedMaa', route: 'right', name: 'Lead rider', why: 'Drop him and the charge falters.' }],
      groups: [{ type: 'mountedMaa', count: 13, route: 'left', delay: 0, aim: 'left' }, { type: 'mountedMaa', count: 13, route: 'right', delay: 4, aim: 'right' }, { type: 'coutilier', count: 34, route: 'centre', delay: 2 }] },
    { name: 'The one with the tablet', herald: 'Qingu, who leads the sea’s army, with the last of the fired men. Jars on the right. If this holds, the doors can shut.',
      history: 'In the old Babylonian poem, Qingu leads the sea’s army and wears the Tablet of Destinies on his chest. He loses. People are made from his blood.',
      leaders: [{ type: 'banner', name: 'Qingu', why: 'While he walks, his men will not break.' }, { type: 'torch', name: 'Last jar', why: 'The rest follow his.' }],
      groups: [{ type: 'footMaa', count: 42, route: 'centre', from: 20, delay: 0, aim: 'centre', grit: 1.15 }, { type: 'banner', count: 1, delay: 0, attach: 0, grit: 1.4 },
               { type: 'torch', count: 30, route: 'right', delay: 4 }, { type: 'coutilier', count: 32, route: 'left', delay: 2 }, { type: 'crossbow', count: 16, route: 'left', delay: 7 }] },
  ],
  // Asked before the last wave. None of the three is the right one, and nothing says so.
  choices: {
    4: { key: 'carry', title: 'One more trip', text: 'There is time for one trip across the canal bridge before they come. What do you carry?',
      henry: 'Carried a lion, in forty-six bricks. Would not say who asked for it.',
      options: [
        { label: 'Arrows', effect: '1,500 more in the carts', do: { arrows: 1500 }, roll: 'You carried arrows.' },
        { label: 'The hurt', effect: 'Three men back in every company', do: { mend: 3 }, roll: 'You carried the hurt.' },
        { label: 'The last bricks', effect: 'The gap is smaller. Fewer get through', do: { narrow: .84 }, roll: 'You carried the last bricks.' },
      ] },
  },
  won: 'The doors are cedar and bronze, and they are shut. The sea is still out there. Now it has to knock.',
};
