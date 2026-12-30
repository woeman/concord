// A deterministic contract test for the Concord-only wrapper.  Native Agora's
// browser integration is still checked via the actual front door separately.
import assert from 'node:assert/strict';
import { makeAutoFill } from '../../link/autofill.mjs';

const d = { sword: {range:1,w:1,score:1}, bow: {range:3,w:1,score:2}, dragon: {range:3,w:2,score:4} };
const u = (uid,cid='sword') => ({uid,cid,star:1,items:[]});
const players = (bench=[u(1)],lvl=3) => ({setup:{}, round:1, players:[{bench,board:[],lvl,gold:50,shop:['bow','sword','dragon']},{bench:[],board:[],lvl:3,gold:20,shop:['bow']}]});
const own = G => G.players[0];
const places = p => p.board.reduce((n,x)=>n+d[x.cid].w,0);
let nextid=100, calls=0, activeState, joined;
const base = {
  you: own, places,
  newGame: setup => ({...players(),setup}),
  restore: JSON.parse,
  buy: (G,i,p=own(G)) => {
    if (!p.shop[i] || !p.gold) return false;
    p.gold--; p.bench.push(u(nextid++,p.shop[i])); p.shop[i]=null; return true;
  },
  buyXP: (G,p=own(G)) => {p.lvl++;p.gold-=4;return true;},
  place: (G,uid,c,r) => {
    const p=own(G), k=p.bench.findIndex(x=>x.uid===uid); if(k<0)return false;
    const from=p.bench[k], there=p.board.find(x=>x.c===c&&x.r===r);
    if(places(p)+d[from.cid].w-(there?d[there.cid].w:0)>p.lvl)return false;
    if(there){p.board.splice(p.board.indexOf(there),1);delete there.c;delete there.r;p.bench.push(there);}
    p.bench.splice(k,1);p.board.push({...from,c,r});return true;
  },
  autoPlace: (G,p) => {
    calls++;
    for(const x of p.bench.slice().sort((a,b)=>d[b.cid].score-d[a.cid].score)){
      if(places(p)+d[x.cid].w>p.lvl)continue;
      if(x.cid==='dragon'&&p.board.some(x=>x.cid==='dragon'))continue;
      const r=d[x.cid].range===3?7:4;
      for(const c of [3,2,4,1,5,0,6])if(!p.board.some(x=>x.c===c&&x.r===r)){base.place(G,x.uid,c,r);break;}
    }
  },
  toBench: (G,uid) => {
    const p=own(G), i=p.board.findIndex(x=>x.uid===uid);if(i<0)return false;
    const [x]=p.board.splice(i,1);delete x.c;delete x.r;p.bench.push(x);return true;
  },
  sell:(G,uid,p=own(G))=>{for(const k of ['board','bench']){const i=p[k].findIndex(x=>x.uid===uid);if(i>=0){p[k].splice(i,1);p.gold++;return true;}}return false;},
  answer:(G,x)=>{if(x==='gift')own(G).bench.push(u(nextid++,'bow'));return true;},
  startFight:G=>{G.round++;return null;},
  finishFight:G=>{G.round++;G.fight=null;return {won:true};}
};
const a=makeAutoFill(base,{state:x=>activeState=x,bought:x=>joined=x});
let G=a.newGame({});
assert.equal(activeState,true); assert.equal(own(G).board.length,1);
const starter={...own(G).board[0]}, first=JSON.stringify(G);
assert.ok(a.buy(G,0));assert.equal(joined,true);assert.equal(own(G).board.length,2);
assert.deepEqual(own(G).board.find(x=>x.uid===1),starter);
assert.equal(own(G).board.find(x=>x.cid==='bow').r,7);
assert.equal(own(G).gold,49);
G=a.restore(first);assert.equal(own(G).board.length,1);assert.equal(own(G).gold,50);
assert.ok(a.toBench(G,1));assert.equal(own(G).board.length,0);assert.deepEqual(G.concordAutoHeld,[1]);
const held=JSON.stringify(G), ref=own(G).bench;
assert.ok(a.buy(G,0));assert.equal(own(G).board.length,1);assert.equal(own(G).board[0].cid,'bow');
assert.equal(own(G).bench,ref);assert.equal(own(G).bench[0].uid,1);
assert.ok(a.buy(G,1));assert.equal(own(G).board.length,2);assert.equal(own(G).bench[0].uid,1);
assert.ok(a.buy(G,2));assert.equal(joined,false);assert.equal(own(G).board.length,2);
assert.ok(a.buyXP(G));assert.equal(places(own(G)),4);assert.equal(own(G).bench[0].uid,1);
const bow=own(G).board.find(x=>x.cid==='bow');
assert.ok(a.place(G,1,bow.c,bow.r));assert.ok(!G.concordAutoHeld.includes(1));assert.ok(G.concordAutoHeld.includes(bow.uid));
const sold=own(G).board.find(x=>x.cid==='sword'&&x.uid!==1);
const priorCalls=calls;assert.ok(a.sell(G,sold.uid));assert.equal(calls,priorCalls);
assert.ok(own(G).bench.some(x=>x.uid===bow.uid));assert.equal(places(own(G)),3);
a.answer(G,'nothing');assert.equal(calls,priorCalls);
a.answer(G,'gift');assert.equal(places(own(G)),4);assert.ok(own(G).bench.some(x=>x.uid===bow.uid));
assert.ok(a.sell(G,1));G.fight={};a.finishFight(G);assert.ok(own(G).bench.some(x=>x.uid===bow.uid));
G=a.restore(held);assert.equal(own(G).board.length,0);assert.deepEqual(G.concordAutoHeld,[1]);
const testBot=G.players[1];assert.ok(a.buy(G,0,testBot));assert.equal(testBot.board.length,0);
assert.equal(own(G).board.length,0);
G=a.newGame({lesson:true});assert.equal(activeState,false);assert.equal(own(G).board.length,0);
assert.ok(a.buy(G,0));assert.equal(own(G).board.length,0);
G=a.newGame({trial:true});assert.equal(activeState,false);assert.equal(own(G).board.length,0);
console.log('Auto-fill: starts, recruits, undo/restore, intentional reserve, capacity, XP, swap, sale, gifts, round and native modes passed');
