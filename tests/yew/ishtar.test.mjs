// Fights the Ishtar Gate without drawing it. `node tests/yew/ishtar.test.mjs [runs]`
// Yew's gh-pages branch must sit beside this repo as `yew` or `yew-live`, or be named in YEW.
import fs from 'node:fs';
import path from 'node:path';
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { ISHTAR, COURSES, castInClay } from '../../yew-mideast/data/ishtar.js';
import { makeWorks } from '../../yew-mideast/sim/works.js';

const beside = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
const yew = process.env.YEW || ['yew', 'yew-live'].map(n => path.join(beside, n)).find(d => fs.existsSync(path.join(d, 'play.js')));
const live = f => import(pathToFileURL(path.join(yew, f)).href);
const S = await live('sim/battle.js'), H = await live('sim/choices.js'), { FRENCH } = await live('data/agincourt.js'), { smart, shop } = await live('tests/bots.mjs');
castInClay(FRENCH);
const W = makeWorks(S);

let failed = 0;
const check = (ok, msg) => { console.log((ok ? 'ok   ' : 'FAIL ') + msg); if (!ok) failed++; };

function fight(seed, { brain = smart, shopper = shop, pick = 0, sluice = true } = {}) {
  const b = S.createBattle(ISHTAR, { seed, deploy: true });
  S.historicalDeployment(b);
  let next = 0; const lost = [], at = [];
  while (b.phase !== 'over' && b.t < 2000) {
    if (b.phase !== 'battle') { lost.push(b.stats.englishLost); at.push(Math.round(b.t)); const d = H.decisionFor(b); if (d) H.decide(b, d, pick); shopper(b); W.startWave(b); }
    W.step(b, 1 / 20);
    if (b.t >= next) { brain(b); if (sluice && W.sluiceReady(b) && b.agents.some(a => S.isActive(a) && a.z > -85)) W.openSluice(b); next = b.t + 1; }
    b.events.length = 0;
  }
  return { b, lost, at, ...S.summary(b) };
}
const digest = r => ({ won: r.b.result === 'victory', wave: r.b.wave + 1, t: r.b.t, at: r.at, lost: r.lost, melted: r.b.melted || 0, kiln: r.b.standard.wounds, dead: r.englishLost, arrows: r.arrowsLeft, bricks: r.gold, clay: r.frenchLost, start: r.frenchStart });
const still = { brain() {}, shopper() {}, sluice: false };
if (!isMainThread) {      // the battles are shared out between the cores
  for (const [i, seed, how] of workerData) parentPort.postMessage([i, digest(fight(seed, how.idle ? still : how))]);
  process.exit();
}
const jobs = [], all = [], plan = (seed, how) => jobs.push([jobs.length, seed, how]) - 1;
const n = +process.argv[2] || 6, seeds = Array.from({ length: n }, (_, i) => i + 1);
const show = r => `${r.won ? 'won ' : 'LOST'} w${r.wave} ${(r.t / 60).toFixed(1)}m at ${r.at.join('/')} lost ${r.lost.join('/')}/${r.dead} melted ${r.melted} arrows ${r.arrows} bricks ${r.bricks} kiln ${r.kiln} clay ${r.clay}/${r.start}`;
const rate = a => a.filter(r => r.won).length / a.length, mean = (a, f) => a.reduce((s, r) => s + f(r), 0) / a.length;
const sets = { wise: seeds.map(s => plan(s, { pick: s % 3 })), dry: seeds.map(s => plan(s, { pick: s % 3, sluice: false })), idle: seeds.map(s => plan(s, { idle: true })), pick0: seeds.map(s => plan(s, { pick: 0 })), pick1: seeds.map(s => plan(s, { pick: 1 })), pick2: seeds.map(s => plan(s, { pick: 2 })) };
const cores = Math.max(1, availableParallelism());
await Promise.all(Array.from({ length: cores }, (_, k) => new Promise((ok, bad) => { const w = new Worker(new URL(import.meta.url), { workerData: jobs.filter((_, i) => i % cores === k) }); w.on('message', ([i, r]) => { all[i] = r; }); w.on('error', bad); w.on('exit', ok); })));
const { wise, dry, idle, pick0, pick1, pick2 } = Object.fromEntries(Object.entries(sets).map(([k, v]) => [k, v.map(i => all[i])]));

wise.forEach(r => console.log('thinks    ', show(r))); dry.forEach(r => console.log('no sluice ', show(r))); idle.forEach(r => console.log('no orders ', show(r)));
check(rate(wise) >= .75, `a thinking player usually holds the road (${rate(wise).toFixed(2)})`);
check(rate(idle) < rate(wise) && rate(idle) <= .6, `a player who gives no orders wins less often (${rate(idle).toFixed(2)})`);
check(mean(wise, r => r.dead) < mean(dry, r => r.dead), `the sluice saves lives (${mean(wise, r => r.dead).toFixed(0)} lost against ${mean(dry, r => r.dead).toFixed(0)})`);
const long = mean(wise.filter(r => r.won), r => r.t) / 60;
check(long > 5 && long < 11, `a battle won runs ${long.toFixed(1)} minutes at normal speed`);
[pick0, pick1, pick2].forEach((r, k) => check(rate(r) >= .6, `"${ISHTAR.choices[4].options[k].label}" can win (${rate(r).toFixed(2)}, ${mean(r, x => x.dead).toFixed(0)} lost)`));
{
  const b = S.createBattle(ISHTAR, { seed: 3, deploy: true }); S.historicalDeployment(b);
  check(!W.sluiceReady(b), 'the sluice waits for a wave'); W.startWave(b);
  for (let i = 0; i < 1200 && !b.agents.some(a => a.z > -90); i++) W.step(b, 1 / 20);
  const dry = Float32Array.from(b.field.wet), road = W.openSluice(b);
  check(!!road && !W.openSluice(b), `it opens once in a wave, down the ${road} road`);
  for (let i = 0; i < 80; i++) W.step(b, 1 / 20);
  check(b.field.pool.some(v => v), 'water stands on the road');
  for (let i = 0; i < 300; i++) W.step(b, 1 / 20);
  check(!b.field.pool.some(v => v) && b.field.wet.every((v, i) => v < .5 || v <= dry[i] + .2), 'and drains, leaving mud');
}
{
  const b = S.createBattle(ISHTAR, { seed: 3, deploy: true }); S.historicalDeployment(b); b.gifts = ['bulls'];
  W.step(b, 1 / 20); check(b.laid.includes('bulls') && !b.laid.includes('lions'), 'a course finished in another game counts here');
}
for (const w of ISHTAR.waves) for (const l of w.leaders) check(w.groups.some(g => g.type === l.type && (!l.route || g.route === l.route)), `the leader of "${w.name}" is one of that wave`);
const words = JSON.stringify([ISHTAR, COURSES]);
check(!/french|english|france|henry(?!":)|agincourt|—|–/i.test(words.replace(/"henry"/g, '')), 'no word left over from France, and no long dashes');
console.log(failed ? `${failed} failed` : 'all passed'); process.exitCode = failed ? 1 : 0;
