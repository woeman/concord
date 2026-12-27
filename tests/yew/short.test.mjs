// Fights the five short battles without drawing them. `node tests/yew/short.test.mjs [runs] [battle]`
// Yew's gh-pages branch must sit beside this repo as `yew-live` or `yew`, or be named in YEW.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { BATTLES, cast } from '../../yew-short/data/index.js';
import { makeWorks } from '../../yew-short/sim/works.js';
import { CHANGES } from '../../yew-short/tools/changes.mjs';

const beside = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
const yew = process.env.YEW || ['yew-live', 'yew'].map(n => path.join(beside, n)).find(d => fs.existsSync(path.join(d, 'play.js')));
const live = f => import(pathToFileURL(path.join(yew, f)).href);
// Yew's rules with this folder's few changes to them, as the page runs them.
async function rules() {
  let src = fs.readFileSync(path.join(yew, 'sim/battle.js'), 'utf8');
  for (const [from, to, all] of CHANGES['sim/battle.js']) src = all ? src.replaceAll(from, () => to) : src.replace(from, () => to);
  src = src.replace(/from '(\.\.?\/[^']+)'/g, (_, f) => `from '${new URL(f, pathToFileURL(path.join(yew, 'sim/battle.js'))).href}'`);
  const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'yew-short-')), 'battle.mjs'); fs.writeFileSync(file, src);
  return import(pathToFileURL(file).href);
}
const S = await rules(), H = await live('sim/choices.js'), { FRENCH } = await live('data/agincourt.js');
const W = makeWorks(S);

let failed = 0;
const check = (ok, msg) => { console.log((ok ? 'ok   ' : 'FAIL ') + msg); if (!ok) failed++; };
// A player who thinks: the right arrow for what is nearest, and one volley at whatever is most dangerous.
function smart(b) {
  const act = b.agents.filter(a => S.isActive(a) && a.state !== 'rout'); if (!act.length) return;
  const plate = act.filter(a => a.def.armour === 'plate'), hard = plate.length > act.length - plate.length;
  S.setArrowhead(b, 'all', hard ? 'bodkin' : 'broadhead');
  if (b.data.id !== 'confluence' || b.wave < 2) S.setOrder(b, 'all', 'atWill');
  const danger = act.filter(a => a.def.burner && a.z > -120); if (danger.length > 5) { const p = S.volleyTarget(b, a => a.def.burner); if (p) S.volleyAt(b, p.x, p.z); }
  if (S.meleeAvailable(b)) S.meleeCharge(b);
}
function shop(b) {
  for (const c of b.companies) if (S.reinforceCost(b, c)) S.buy(b, 'reinforce', c);
  let guard = 0; while (S.summary(b).arrowsLeft < 3500 && S.buy(b, 'arrows') && guard++ < 6);
}
const useIt = b => { if (W.actGood(b)) W.act(b); };
function fight(id, seed, { idle = false, act = true, pick = 0, lower = false, shoot = true } = {}) {
  cast(FRENCH, BATTLES[id]);
  const b = S.createBattle(BATTLES[id], { seed, deploy: true }); S.historicalDeployment(b);
  let next = 0, busy = 0; const at = [], lost = [];
  while (b.phase !== 'over' && b.t < 1200) {
    if (b.phase !== 'battle') { at.push(Math.round(b.t)); lost.push(b.stats.englishLost); const d = H.decisionFor(b); if (d) H.decide(b, d, pick); if (!idle) shop(b); W.startWave(b); busy = b.t; }
    W.step(b, 1 / 20);
    if (b.t >= next) { if (!idle && shoot) smart(b); if (act && !idle) useIt(b); if (lower && id === 'confluence' && b.wave === 2 && b.phase === 'battle' && !b.lowered && b.t - busy > 14) W.act(b); next = b.t + 1; }
    b.events.length = 0;
  }
  const s = S.summary(b);
  return { won: b.result === 'victory', wave: b.wave + 1, t: b.t, at, lost, dead: s.englishLost, wounds: b.standard.wounds, up: b.standard.alive, sectors: b.stats, arrows: s.arrowsLeft, gold: b.gold, foe: s.frenchLost, start: s.frenchStart, chests: b.chests?.filter(c => !c.gone).length, acts: b.acts || 0, parted: !!b.parted, voted: !!b.vote?.done };
}
if (!isMainThread) { for (const [i, id, seed, how] of workerData) parentPort.postMessage([i, fight(id, seed, how)]); process.exit(); }
const n = +process.argv[2] || 6, only = process.argv[3], jobs = [], all = [];
const plan = (id, how) => Array.from({ length: n }, (_, s) => jobs.push([jobs.length, id, s + 1, typeof how === 'function' ? how(s) : how]) - 1);
const ids = Object.keys(BATTLES).filter(k => !only || k === only), sets = {};
for (const id of ids) sets[id] = { wise: plan(id, s => ({ pick: s % 3, lower: true })), none: plan(id, s => ({ pick: s % 3, act: false })), idle: plan(id, { idle: true }), pick0: plan(id, { pick: 0, lower: true }), pick1: plan(id, { pick: 1, lower: true }), pick2: plan(id, { pick: 2, lower: true }) };
const cores = Math.max(1, os.availableParallelism());
await Promise.all(Array.from({ length: cores }, (_, k) => new Promise((ok, bad) => { const w = new Worker(new URL(import.meta.url), { workerData: jobs.filter((_, i) => i % cores === k) }); w.on('message', ([i, r]) => { all[i] = r; }); w.on('error', bad); w.on('exit', ok); })));
const rate = a => a.filter(r => r.won).length / a.length, mean = (a, f) => a.reduce((s, r) => s + f(r), 0) / Math.max(1, a.length);
const show = r => `${r.won ? 'won ' : 'LOST'} w${r.wave} ${(r.t / 60).toFixed(1)}m at ${r.at.join('/')} lost ${r.lost.join('/')}/${r.dead} wounds ${r.wounds}${r.up ? '' : ' DOWN'} arrows ${r.arrows} gold ${r.gold} foe ${r.foe}/${r.start} acts ${r.acts}${r.chests === undefined ? '' : ` chests ${r.chests}`}${r.voted ? ' voted' : ''}${r.parted ? ' parted' : ''}`;
for (const id of ids) {
  const D = BATTLES[id], got = Object.fromEntries(Object.entries(sets[id]).map(([k, v]) => [k, v.map(i => all[i])]));
  console.log(`\n${D.name}`);
  if (process.env.SHOW) for (const k of ['wise', 'none', 'idle']) got[k]?.forEach(r => console.log('  ' + k.padEnd(6), show(r)));
  const { wise, none, idle } = got, long = mean(wise.filter(r => r.won), r => r.t) / 60;
  check(rate(wise) >= .75, `a thinking player usually wins (${rate(wise).toFixed(2)}, ${mean(wise, r => r.dead).toFixed(0)} lost)`);
  check(rate(idle) <= .75 && rate(idle) < rate(wise), `one who gives no orders does worse (${rate(idle).toFixed(2)}, ${mean(idle, r => r.dead).toFixed(0)} lost)`);
  check(rate(wise) >= rate(none) && (rate(wise) > rate(none) + .1 || mean(wise, r => r.dead) < mean(none, r => r.dead) || mean(wise, r => r.chests || 0) > mean(none, r => r.chests || 0)), `"${D.act.label}" helps (${rate(none).toFixed(2)}, ${mean(none, r => r.dead).toFixed(0)} lost without it)`);
  if (id === 'confluence') check(wise.every(r => !r.won || r.parted) && rate(none) < .6, 'the others are beaten by not shooting');
  check(long > 2.8 && long < 6, `a win runs ${long.toFixed(1)} minutes at normal speed`);
  [0, 1, 2].forEach(k => check(rate(got['pick' + k]) >= .6, `"${Object.values(D.choices)[0].options[k].label}" can win (${rate(got['pick' + k]).toFixed(2)}, ${mean(got['pick' + k], r => r.dead).toFixed(0)} lost)`));
  for (const w of D.waves) for (const l of w.leaders) check(w.groups.some(g => g.type === l.type && (!l.route || g.route === l.route)), `the leader of "${w.name}" is one of that wave`);
  check(!/french|english|france|agincourt|pavise|—|–/i.test(JSON.stringify(D).replaceAll('"pavise"', '')), 'no word left over from France, and no long dashes');
}
console.log(failed ? `\n${failed} failed` : '\nall passed'); process.exitCode = failed ? 1 : 0;
