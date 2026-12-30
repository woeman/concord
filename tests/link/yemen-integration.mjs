// Static/data contract test; run with the assembled Yemen map and patched campaign files.
// Real browser interaction and render timings are a separate release gate.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {dirname, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {runInNewContext} from 'node:vm';
const base=resolve(dirname(fileURLToPath(import.meta.url)),'../..'), read=p=>readFileSync(resolve(base,p),'utf8');
const source=read('shell/places.js').replaceAll('export const','const');
const {PLACES,MADE,RIVERS}=runInNewContext(source+';({PLACES,MADE,RIVERS})');
const same=(a,b)=>assert.deepEqual(JSON.parse(JSON.stringify(a)),b);
same(PLACES.slice(0,6).map(p=>p.map),['irq','tig','sau','irn','bab','ahw']);
same(PLACES.map(p=>p.n),[1,2,3,4,5,6,7]);
const marib=PLACES[6];
assert.equal(marib.map,'yem'); assert.equal(marib.mode,'marib'); assert.ok(MADE.has('yem'));
same(marib.games,['vassalia','agora']);
const chart=read('shell/chart.js').replace(/^import[^\n]*\n/m,'').replaceAll('export const','const').replaceAll('export function','function');
const c=runInNewContext(chart+';({chart,where,SIGNS})',{RIVERS,PLACES});
assert.ok(c.chart(1).includes('data-town="6"'));assert.ok(c.chart(7).includes('data-town="7"'));assert.equal(c.SIGNS.length,8);
const words=runInNewContext(read('guide/words.js').replaceAll('export const','const').replaceAll('export function','function')+';LOOKS');
assert.ok(words[7].accent);
const visual={};runInNewContext(read('look/places.js'),visual);const v=visual.CONCORD_WEAR(7,'slate');assert.equal(v.name,'marib');
assert.ok(visual.CONCORD_PLACES[7].accent);
const story=JSON.parse(read('story/yemen.json'));assert.equal(story.n,7);assert.equal(story.vassalia.map,'yem');
assert.equal(JSON.parse(read('story/matches.json')).matches[6].name,'The Black Land');
const Win={CONCORD:{}};runInNewContext(read('link/asks.js'),{window:Win});
same(Win.CONCORD.ASKS[7].a.map(a=>a[0]),story.question.answers.map(a=>a.key));
const map=runInNewContext('const MAPS={};'+read('maps/yemen/map.js')+';MAPS.yem');
const names=new Set(map.p.map(p=>p.n));
for(const n of Object.values(Win.CONCORD.TIDES.yem).flat())assert.ok(names.has(n),'invalid tide land '+n);
assert.equal(map.houses[0].name,'Sheba');
assert.equal(map.houses[0].cap,'Marib');
assert.match(read('play/door.js'),/yem: \['yemen'\]/);
assert.match(read('play/door.js'),/marib \? 'shallows'/);
assert.match(read('origins/newcomers.js'),/\['damrat','incense','phoenix'\]/);
assert.doesNotMatch(read('shell/places.js'),/mode:\s*'saga7'/);

// Exercise the actual title's unlock decision with test-only state fixtures; no storage or access settings are modified.
const shutSource=read('shell/shell.js').split('function shut(p, games = pick.games) {')[1].split('\n}\n')[0];
const gate=(p,games,opened,wins)=>runInNewContext('function gate(p,games){'+shutSource+'\n};gate(p,games)',{p,games,open:()=>opened,won:()=>wins,MADE,FIRST:'Win the place before it first.'});
assert.match(gate(marib,['vassalia','agora'],false,[]),/opens from inside Agora/);
assert.match(gate(marib,['vassalia','agora'],true,[]),/Win the place before/);
assert.equal(gate(marib,['vassalia','agora'],true,[6]),'');
assert.match(gate(marib,['vassalia','agora','yew'],true,[6]),/not built yet/);
assert.equal(gate(PLACES[5],['vassalia','agora','yew'],true,[5]),'');
assert.match(read('shell/shell.js'),/nextGames = next\?\.games \|\| S\.games/);
assert.match(read('shell/shell.js'),/PLACES\[S\.n\]\?\.games \|\| S\.games/);

console.log('Concord seventh encounter data, first six, map, title art, story, tides and distinct court route passed. Browser test still required.');
