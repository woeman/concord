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
same(PLACES.map(p=>p.n),[1,2,3,4,5,6,7,8,9,10]);
const marib=PLACES[6];
assert.equal(marib.map,'yem'); assert.equal(marib.mode,'marib'); assert.ok(MADE.has('yem'));
same(marib.games,['vassalia','agora']);
const chart=read('shell/chart.js').replace(/^import[^\n]*\n/m,'').replaceAll('export const','const').replaceAll('export function','function');
const c=runInNewContext(chart+';({chart,where,SIGNS})',{RIVERS,PLACES});
assert.ok(c.chart(1).includes('data-town="6"'));assert.ok(c.chart(7).includes('data-town="7"'));assert.equal(c.SIGNS.length,11);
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

// The three after Marib: the same checks, and every name the shared files use must be a land on the map.
const win8={CONCORD:{}};for(const f of ['link/asks.js','link/views.js','link/words.js'])runInNewContext(read(f),{window:win8});
const named=runInNewContext(read('shell/endings.js').replaceAll('export const','const')+';ENDINGS');
for(const [n,id,dir,mode,file] of [[8,'jor','jordan','dhiban','jordan'],[9,'syr','palmyra','palmyra','syria'],[10,'isr','israel','megiddo','israel']]){
  const p=PLACES[n-1],m=runInNewContext('const MAPS={};'+read(`maps/${dir}/map.js`)+`;MAPS.${id}`),lands=new Set(m.p.map(x=>x.n)),s=JSON.parse(read(`story/${file}.json`));
  assert.equal(p.map,id);assert.equal(p.mode,mode);assert.ok(MADE.has(id));same(p.games,['vassalia','agora']);assert.equal(p.story,file);
  assert.equal(m.houses[0].name,p.house);assert.equal(m.houses[0].cap,s.vassalia.capital);assert.equal(s.n,n);assert.ok(words[n].accent);assert.equal(visual.CONCORD_PLACES[n].n,n);
  same(win8.CONCORD.ASKS[n].a.map(a=>a.slice(0,3)),s.question.answers.map(a=>[a.key,a.say,a.then]));same(Object.keys(named[n].said),s.question.answers.map(a=>a.key));
  for(const x of [...Object.values(win8.CONCORD.TIDES[id]).flat(),...win8.CONCORD.VIEWS[id].flatMap(v=>v[1]),win8.CONCORD_PLAIN.near[n]])assert.ok(lands.has(x),`${id}: no land called ${x}`);
  assert.ok(c.chart(n).includes(`data-town="${n}"`));assert.match(read('play/door.js'),new RegExp(`${id}: \\['${dir}'`));assert.match(read('origins/ten/lands.js'),new RegExp(`\n  ${mode}: \\{`));
}

// Exercise the actual title's opening decision; no storage or access settings are modified.
const shutSource=read('shell/shell.js').split('function shut(p, games = pick.games) {')[1].split('\n}\n')[0];
const gate=(p,games,opened,wins)=>runInNewContext('function gate(p,games){'+shutSource+'\n};gate(p,games)',{p,games,open:()=>opened,won:()=>wins,MADE,FIRST:'Win the place before it first.'});
assert.equal(gate(marib,['vassalia','agora'],false,[]),''); // every encounter is open since 2 January 2027
assert.equal(gate(marib,['vassalia','agora'],true,[6]),'');
assert.match(gate(marib,['vassalia','agora','yew'],true,[6]),/not built yet/);
assert.equal(gate(PLACES[5],['vassalia','agora','yew'],true,[5]),'');
assert.match(read('shell/shell.js'),/nextGames = next\?\.games \|\| S\.games/);
assert.match(read('shell/shell.js'),/PLACES\[S\.n\]\?\.games \|\| S\.games/);

console.log('Concord encounters seven to ten: data, first six, map, title art, story, tides and distinct court route passed. Browser test still required.');
