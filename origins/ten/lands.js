// Which peoples each match's shop opens, and how many champions of each. This is the one table to change to move a people to another match.
// A match that is not in the table keeps Agora's three broad homelands. (iraq.js is the earlier trial of the same thing: matches begun under it keep it.)
import {ORIGINS, PAIRS, STEPS} from './origins.js';
// The match's own people come first, then the other half of their pair, then visitors. Moab, Palmyra and Israel have
// matches of their own since January 2027 (Dhiban, Palmyra and Megiddo), and still visit: Palmyra's merchants kept a harbour at Charax, beside Qurna; Judah's exiles
// lived in Babylon and at Susa; and Nabonidus of Babylon spent ten years at Tayma, near Hegra.
export const SHOP = {
  saga: {sumer: 7, babylon: 7, persians: 6},
  saga2: {hittites: 4, phoenicia: 6, palmyra: 6, moab: 4},
  saga3: {nabataeans: 7, sheba: 6, babylon: 7},
  saga4: {persians: 7, israel: 6, sumer: 7},
  saga5: {babylon: 7, sumer: 7, israel: 6},
  saga6: {sumer: 6, babylon: 6, palmyra: 4, moab: 4},
  marib: {sheba: 6, nabataeans: 7, phoenicia: 6},
  dhiban: {moab: 6, palmyra: 6, nabataeans: 7},
  palmyra: {palmyra: 6, moab: 6, sumer: 7}, // Mari, on this map, kept Sumer’s gods and script. With Babylon here instead a strong player won a third of them, not half
  megiddo: {israel: 6, persians: 7, phoenicia: 6},
};
// Agora's own champions of the Middle East, by the people whose story each comes from. Concord's say so in their own files.
export const PEOPLE = {
  kusarikku: 'sumer', humbaba: 'sumer', anzu: 'sumer', girtablilu: 'babylon', mushussu: 'babylon', lamassu: 'babylon', pazuzu: 'babylon', tiamat: 'babylon',
  peri: 'persians', huma: 'persians', manticore: 'persians', karkadann: 'persians', whitediv: 'persians', simurgh: 'persians', zahhak: 'persians',
  ghoul: 'nabataeans', djinn: 'nabataeans', marid: 'nabataeans', bahamut: 'nabataeans', roc: 'nabataeans', falak: 'nabataeans', nasnas: 'sheba', ifrit: 'sheba',
};
const BROAD = ['mesopotamia', 'persia', 'arabia'];
const DRAGONS = {tiamat: {txt: 'Win a rival fight with Babylon at 4', need: {babylon: 4}}, falak: {txt: 'Win 2 rival fights with the Nabataeans at 4', need: {nabataeans: 4}}};

// play/door.js says which match this is: '?saga3' for a new one, and for one picked up again whatever was noted here when it began
const C = globalThis.CONCORD || {}, told = typeof C.lands === 'string' ? C.lands : '';
const read = s => Object.fromEntries(s.split(',').map(x => x.split(':')).filter(([k, n]) => ORIGINS[k] && +n > 0).map(([k, n]) => [k, +n]));
export const quota = told[0] === '?' ? SHOP[told.slice(1)] || null : told ? read(told) : null;
export const lands = quota ? Object.keys(quota) : [];
export const on = lands.length > 1;
if (on) { C.open = lands; if (told[0] === '?') try { localStorage.setItem(`concord.${C.session}.origins.v2`, lands.map(k => `${k}:${quota[k]}`).join()); } catch { /* nothing is kept, so nothing is picked up again */ } }

export const key = realm => realm === 'persia' ? 'persians' : realm; // Agora already gives something to 'persia'
export const isLand = k => on && !!ORIGINS[k];
export const pairs = PAIRS.filter(p => p.of.every(k => lands.includes(k)));
export const people = {hittites: 'Hittites', persians: 'Persians', nabataeans: 'Nabataeans', sumer: 'Sumerians', babylon: 'Babylonians', phoenicia: 'Phoenicians', sheba: 'Sabaeans', moab: 'Moabites', palmyra: 'Palmyrenes', israel: 'Israelites'};
// What Agora's gods, its Tablet and Hammurabi do for 'Mesopotamian creatures' goes to Sumer and Babylon, whichever are here. Birkleyn has
// neither, and its two gods had other names further west: Ishtar was Astarte in Phoenicia, and Marduk was Bel in Palmyra. So it goes to them.
const near = [['sumer', 'babylon'], ['phoenicia', 'palmyra']].map(l => l.filter(k => lands.includes(k))).find(l => l.length) || [];
export const kin = new Set(near);
export const kinWords = t => near.length ? t.replace(/Mesopotamian creature/g, near.map(k => people[k].slice(0, -1)).join(' and ') + ' creature') : t;
export function originWords(k, i) { // the pair is said once, with the first step
  const p = pairs.find(p => p.of.includes(k)), other = p && people[p.of.find(x => x !== k)];
  return `${ORIGINS[k].txt(ORIGINS[k].v[i + 1], i + 1)}.${p && !i ? ` Two ${people[k]} and two ${other} light ${p.name.replace(/^The/, 'the')}: ${p.txt(p.v).replace(/^\w/, c => c.toLowerCase())}.` : ''}`;
}
// How far a people can climb: with four Hittites in the whole game nobody can reach six, so that step waits until there are more.
const TOP = {hittites: 4};

export function register(REALMS, TRAITS, CREATURES) {
  if (!on) return;
  for (const k of BROAD) REALMS[k].region = 'closed';
  for (const [k, o] of Object.entries(ORIGINS)) { const th = STEPS.filter(n => n <= (TOP[k] || 9)); // Zahhak hatches for the Deathless, whoever you field, so Persia's door is always open to him
    REALMS[k] = TRAITS[k] = {region: lands.includes(k) || k === 'persians' ? 'mideast' : 'closed', name: o.name, col: o.col, about: o.bonus, th, txt: th.map((_, i) => `${o.bonus}: ${originWords(k, i)}`)}; }
  for (const d of CREATURES) if (PEOPLE[d.id]) { d.realm = PEOPLE[d.id]; if (DRAGONS[d.id]) d.quest = {...d.quest, ...DRAGONS[d.id]}; }
}

// The shop: as many of each people as the table says, drawn by lot where that is not all of them, as near as can be to Agora's own number of each cost.
const SIZE = [0, 4, 5, 4, 4, 3];
export function shop(list, must, random) {
  const mix = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  let best = null, least = Infinity; for (let i = 0; i < 9; i++) random(); // the first numbers after a small seed are all small
  for (let t = 0; t < 300 && least; t++) {
    const out = lands.flatMap(k => { const of = mix(list.filter(d => d.realm === k)), first = of.filter(d => must.has(d.id)); return [...first, ...of.filter(d => !must.has(d.id))].slice(0, Math.max(quota[k], first.length)); });
    const wrong = SIZE.reduce((s, n, c) => s + (c ? Math.abs(out.filter(d => d.cost === c).length - n) * (c > 4 ? 1.5 : 1) : 0), 0); if (wrong < least) { least = wrong; best = out; }
  }
  return [...best, ...list.filter(d => must.has(d.id) && !best.includes(d))]; // whoever travels with you comes too, from wherever they are
}

export const MARKS = {
  sumer: 'M3 21h18M5 21v-5h14v5M7 16v-5h10v5M10 11V6h4v5M10 4h4', babylon: 'M3 21V8h4v4h3V8h4v4h3V8h4v13M8 21v-5a4 4 0 018 0v5', // a stepped temple, a city gate
  hittites: 'M12 3a9 9 0 1 0 .01 0M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9', // a chariot's wheel
  persians: 'M6 21V7M4 7l2-5 2 5zM15 5c5 0 6 4 6 7s-1 7-6 7-6-4-6-7 1-7 6-7zM15 9v6M12 12h6', // a guardsman's spear and shield
  nabataeans: 'M4 21V9h3V6h3V3h4v3h3v3h3v12zM10 21v-6h4v6', // a tomb cut in the rock
  phoenicia: 'M2 14h20l-3 6H5zM12 14V3l7 8h-7M4 14C2 11 3 9 5 8', // a trading ship
  sheba: 'M6 13h12l-2 5H8zM9 18l-1 3h8l-1-3M10 10c-2-3 2-4 0-7M14 10c-2-3 2-4 0-7', // incense burning
  moab: 'M6 21V9a6 6 0 0 1 12 0v12zM9 10h6M9 13h6M9 16h6', // Mesha's stone
  palmyra: 'M12 22V10M12 10C9 5 5 5 3 8c4-1 7 0 9 2zM12 10c3-5 7-5 9-2-4-1-7 0-9 2zM12 10c-4 0-7 3-6 7 1-4 3-6 6-7zM12 10c4 0 7 3 6 7-1-4-3-6-6-7z', // the palm of Tadmor
  israel: 'M3 21V10h3V7h3v3h6V7h3v3h3v11zM10 21v-4a2 2 0 0 1 4 0v4M3 14h5M16 14h5', // Jerusalem's wall
};
