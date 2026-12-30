import assert from 'node:assert/strict';
import {registerHooks} from 'node:module';
const root = new URL('../../../', import.meta.url);
const own = new URL('Agora/bestiary/js/',root).href;
const replacement=new URL('concord/origins/ten/',root).href;
registerHooks({resolve(spec,ctx,next){const r=next(spec,ctx);if(r.url===own+'data.js')return {url:replacement+'data.js',shortCircuit:true};if(r.url===own+'sim.js')return {url:replacement+'battle.js',shortCircuit:true};return r;}});
const old=process.argv.includes('--old-resume');
globalThis.CONCORD={session:'iraq-test',iraqOrigins:!old};
globalThis.location={search:old?'?mode=resume':'?mode=saga&seed=99'};
class Storage { constructor(o={}){this.o=o} get length(){return Object.keys(this.o).length} key(i){return Object.keys(this.o)[i]} getItem(k){return this.o[k]??null} }
globalThis.Storage=Storage;
const pool = {kusarikku:10,humbaba:10,girtablilu:10,mushussu:10,gugalanna:10,kulullu:10};
globalThis.localStorage=new Storage(old?{'concord.iraq-test.save.agora-court-v1':JSON.stringify({game:{pool}})}:{});
const D=await import('../../origins/ten/data.js');
const {RIGGED}=await import(new URL('Agora/bestiary/js/roster.js',root).href);
const original=new Set(RIGGED);
const {added,draw}=await import('../../origins/newcomers.js');
const {broadRealm,pairStatus}=await import('../../origins/ten/iraq.js');
const B=await import('../../origins/ten/battle.js');
const by=D.byId;
if(old){assert.equal(by.kusarikku.realm,'mesopotamia');assert.equal(by.gugalanna.realm,'mesopotamia');assert.equal(by.kulullu.realm,'mesopotamia');assert.equal(D.TRAITS.sumer,undefined);assert.deepEqual([...RIGGED].filter(x=>D.REALMS[by[x]?.realm]?.region==='mideast'&&!by[x].dragon).sort(),Object.keys(pool).sort());console.log('PASS old resume keeps broad origin + exact saved pool');process.exit()}
assert.equal(by.kusarikku.realm,'sumer');assert.equal(by.humbaba.realm,'sumer');assert.equal(by.gugalanna.realm,'sumer');assert.equal(by.mushussu.realm,'babylon');assert.equal(by.kulullu.realm,'babylon');assert.equal(by.tiamat.realm,'babylon');assert.deepEqual(by.tiamat.quest.need,{babylon:4});assert.equal(broadRealm(by.gugalanna),'mesopotamia');
assert.deepEqual(D.TRAITS.sumer.th,[2,4,6]);assert.deepEqual(D.TRAITS.babylon.th,[2,4,6]);
const spec=(...ids)=>ids.map((cid,i)=>({cid,star:1,c:i+1,r:4,items:[]}));
const s=spec('gugalanna','gallu'),b=spec('kulullu','ugallu'),both=spec('gugalanna','gallu','kulullu','ugallu');
const dupe=B.traitCounts(spec('gugalanna','gugalanna'));assert.equal(dupe.sumer,1);assert.equal(B.tierOf('sumer',dupe.sumer),0);
const sn=B.traitCounts(s),bn=B.traitCounts(b),n=B.traitCounts(both);assert.equal(B.tierOf('sumer',sn.sumer),1);assert.equal(B.tierOf('babylon',bn.babylon),1);assert.equal(pairStatus(n).active,true);assert.equal(pairStatus(sn).active,false);assert.equal(B.pairsLit(n).some(p=>p.id==='epic'),true);assert.equal(n.mesopotamia,undefined);
console.log('PASS distinct Sumer, Babylon counts; duplicate does not light trait; 2+2 Epic');
const rival=[{cid:'humbaba',star:3,c:3,r:3,items:[]},{cid:'kusarikku',star:3,c:2,r:3,items:[]}];
const epic=B.createBattle(both,rival,44), off=B.createBattle(both,rival,44,{only:{key:'epic',side:'B'}});
for(const u of epic.units.filter(x=>x.side==='A')){const v=off.units.find(x=>x.side==='A'&&x.cid===u.cid);assert.ok(Math.abs(u.dmgMul/v.dmgMul-1.12)<1e-8)}
console.log('PASS actual combat Epic multiplies both peoples’ damage by 1.12');
const sb=B.createBattle(s,rival,123);const caster=sb.units.find(x=>x.cid==='gugalanna');const ally=sb.units.find(x=>x.cid==='gallu');const before=ally.abMul;caster.mana=caster.maxMana;for(let i=0;i<100&&!sb.over&&ally.abMul<=before;i++)sb.step(.05);assert.ok(ally.abMul>=before*1.2-1e-8);console.log('PASS real Sumerian cast increases ally ability multiplier',before,ally.abMul);
const bb=B.createBattle(b,rival,55);const ret=bb.units.filter(x=>x.side==='A');for(let i=0;i<220&&!bb.over;i++)bb.step(.05);assert.ok(ret.some(x=>x.otherDamage>0));assert.ok(bb.events.some(x=>x.t==='dmg'&&x.how==='light'));console.log('PASS Babylonian retaliation generates credited light damage events');
const list=D.CREATURES.filter(c=>D.REALMS[c.realm]?.region==='mideast'&&!c.dragon&&(original.has(c.id)||added.some(x=>x.id===c.id)));let sizes=[],counts=[],strong={};for(let i=1;i<=100;i++){const dd=draw(list,new Set(),B.rng(i));const n=dd.reduce((o,d)=>(o[d.realm]=(o[d.realm]||0)+1,o),{});assert.ok(Math.max(n.sumer,n.babylon)>=6&&Math.min(n.sumer,n.babylon)>=4&&n.persia>=4&&n.arabia>=4,JSON.stringify(n));strong[n.sumer>n.babylon?'sumer':'babylon']=(strong[n.sumer>n.babylon?'sumer':'babylon']||0)+1;const cost=dd.reduce((o,d)=>(o[d.cost]++,o),[0,0,0,0,0,0]);assert.deepEqual(cost,[0,4,5,4,4,3]);assert.equal(new Set(dd.map(c=>c.id)).size,dd.length);sizes.push(dd.length);counts.push(n)}console.log('PASS 100 seeded shop drafts: six of one people and four of the other in every one, costs as Agora has them; size range',Math.min(...sizes),Math.max(...sizes),JSON.stringify(strong));
console.log('PASS current private Ur actual engine proof');
const R=await import(new URL('Agora/bestiary/modes/js/agora/rules.js',root).href);
let wins=0,finished=0,rounds=[];
for(let seed=1;seed<=12;seed++){
 const G=R.newGame({region:'mideast',seed,quick:true,saga:true,sagaMap:1,layers:['scholarly','water'],name:'Test'});
 const snapshot=R.snapshot(G);assert.ok(snapshot);const restored=R.restore(snapshot);assert.deepEqual(restored.pool,G.pool);assert.equal(restored.R.state(),G.R.state());
 let guard=0;while(!G.over&&guard++<100){R.autoTurn(G);if(G.pending.length)continue;const F=R.startFight(G);if(F)R.finishFight(G);}
 assert.ok(G.over,'match failed to conclude');finished++;rounds.push(G.round);if(G.over===true&&R.you(G).hp>0)wins++;
}
console.log('PASS 12 full normal-rule Ur simulations with snapshot/restore; rounds',Math.min(...rounds),Math.max(...rounds),'ended',finished);
