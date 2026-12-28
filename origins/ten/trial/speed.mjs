// Do the bonuses slow a fight? The same teams through Agora's own fight and through ours: time a step, how long a fight lasts, and how many
// things it asks the screen to show. node --import ./trial/hook.mjs trial/speed.mjs
import {performance} from 'node:perf_hooks';
import * as own from '../../../../Agora/bestiary/js/sim.js?own';
import * as ours from '../battle.js';
import {placeArmy, flip} from '../../../../Agora/bestiary/js/lobby.js';
import {list} from './hook.mjs';
const R = own.rng(5), team = () => { const a = [], b = list.slice(); while (a.length < 9) a.push({cid: b.splice(Math.floor(R() * b.length), 1)[0].id, star: 2}); return a; };
const teams = Array.from({length: 400}, () => [flip(placeArmy(team())), placeArmy(team())]);
function run(sim) {
  const o = {steps: 0, ms: 0, worst: [], events: 0, t: 0};
  teams.forEach(([a, b], i) => { const B = sim.createBattle(a, b, i, {formation: true}); let n = 0; const push = B.events.push; B.events.push = function (...e) { n += e.length; return push.apply(this, e); };
    while (!B.over) { const s = performance.now(); B.step(1 / 60); const d = performance.now() - s; o.ms += d; o.worst.push(d); o.steps++; B.events.splice(0); } o.events += n; o.t += B.t; });
  o.worst.sort((x, y) => y - x);
  return `${(o.ms / o.steps).toFixed(4)} ms a step, 1 in 1,000 over ${o.worst[Math.floor(o.steps / 1000)].toFixed(2)} ms, a fight lasts ${(o.t / 400).toFixed(1)} s, ${(o.events / o.t).toFixed(0)} things to show a second`;
}
run(own); run(ours); // warm up
console.log('Agora  ', run(own)); console.log('with ours', run(ours));
