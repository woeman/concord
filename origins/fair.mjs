// How hard Agora's first match is in Concord, and sixteen new champions brought level with the others of their cost.
// It runs before a match begins (play/door.js), after newcomers.mjs has added the champions. How it was measured: origins/ten/FAIR.md.
import {byId} from '../../Agora/bestiary/js/data.js';
import {on} from './ten/lands.js';
import {SAGA_FOES} from '../../Agora/bestiary/modes/js/agora/layers.js';

// In matches 2 to 6 Agora's rivals pick up item parts from the wild rounds and wear them. In the first they had none. Now they start
// with one, and find another in about one wild round in six. Take the line below out to put the first match back.
export const FIRST = {drops: .16, nemeses: 0};
SAGA_FOES[1] ||= FIRST;

// Matches 2 to 6 grow easier or harder with each group of new champions, by who arrives. This is how many parts their rivals find next to
// Agora's own number, set to keep those matches where they were. Set for all 42 new champions; measure again as others arrive (origins/ten/FAIR.md).
export const MORE = 1.02;
for (const n of [2, 3, 4, 5, 6]) if (SAGA_FOES[n]) SAGA_FOES[n] = {...SAGA_FOES[n], drops: SAGA_FOES[n].drops * MORE};

// With the ten peoples open (ten/lands.js) each match has a cast of its own, so each has its own number of parts for its rivals. In the first they only have the one they start with.
export const PEOPLES = {1: 0, 2: 1.4, 3: .5, 4: 1.25, 5: .65, 6: 1.2};
if (on) for (const [n, drops] of Object.entries(PEOPLES)) SAGA_FOES[n] = {...SAGA_FOES[n], drops};

// Over 1 is stronger, under 1 weaker: half of it goes to body and blows, all of it to the power. A new champion wants a line here when
// origins/ten/trial/strong.mjs says it wins less than 40 or more than 60 in a hundred against others of its cost.
export const EVEN = {sherihurri: .72, gugalanna: .87, tombface: 1.25, seahorse: 1.2, og: .82, tyredog: 1.25, litan: .8, fountaincat: 1.35, behemoth: .77, ashmedai: 1.17, reem: .9, gallu: .86, camel: .93, illuyanka: .93, ghassul: 1.1, phoenix: .94};
for (const [id, k] of Object.entries(EVEN)) { const d = byId[id]; if (!d) continue; const r = Math.sqrt(k); d.hpMul = (d.hpMul || 1) * r; d.atkMul = (d.atkMul || 1) * r; if (d.ab?.p) d.ab = {...d.ab, p: d.ab.p < 2 ? Math.round(d.ab.p * k * 100) / 100 : Math.round(d.ab.p * k)}; }
