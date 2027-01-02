// Private scoring design v0.1. Pure projection of native standing snapshots.
// No score writes, no save schema, no mechanics/placements altered.
export const VERSION='concord-score-v0.1';
export const LAND_PAR=Object.freeze({irq:24,tig:28,sau:29,irn:26,bab:28,ahw:28,yem:29,jor:31,syr:31,isr:28});
export const TIERS=Object.freeze([
  [0,'Wayfarer'],[50,'Hearthkeeper'],[100,'Caravan Hand'],[175,'Scribe'],
  [250,'Artisan'],[325,'Market Warden'],[400,'Standard Bearer'],[475,'Steward'],
  [550,'Councillor'],[625,'Archivist'],[700,'Marshal'],[775,'High Steward'],
  [850,'Keeper of the Two Rivers'],[925,'Crowned Regent'],[975,'Living Concord']
].map(x=>Object.freeze(x)));
const number=x=>typeof x==='number'&&Number.isFinite(x);
const nonneg=x=>number(x)&&x>=0;
const clamp=x=>Math.min(1,Math.max(0,x));
const nSeats=n=>Number.isInteger(n)&&n>=2;
const bool=x=>typeof x==='boolean';
const nativeDone=s=>bool(s?.over?.won)&&!s?.sealed;
const pos=(n,r)=>nSeats(n)&&number(r)&&r>=1&&r<=n?Math.round(400*(n-r)/(n-1)):null;
function liveMidRank(values,i){
  if(!Array.isArray(values)||!nSeats(values.length)||!values.every(number)||!Number.isInteger(i)||i<0||i>=values.length)return null;
  const mine=values[i];
  return 1+values.filter(x=>x>mine).length+(values.filter(x=>x===mine).length-1)/2;
}
function combined(placement,achievement){
  return placement===null||achievement===null?null:placement+achievement;
}
function land(v,a){
  if(!v)return {status:'waiting',score:null,placement:null,achievement:null,rank:null,n:null,won:null};
  const rows=v.all;
  const n=Array.isArray(rows)&&nSeats(rows.length)?rows.length:null;
  // Native final tiebreak (total, then province count) is authoritative.
  // While unfinished, equal totals use midpoint to avoid an arbitrary start rank.
  const i=rows?.findIndex?.(r=>r?.[1]===1)??-1;
  const rank=nativeDone(v)?v.place:(n&&rows.every(r=>Array.isArray(r)&&number(r[0]))?liveMidRank(rows.map(r=>r[0]),i):null);
  const placement=pos(n,rank);
  const par=LAND_PAR[v.map]??null;
  const basis=v.scoring?.basePoints;
  // Base score excludes all bridge renown and conditional held/bet extras;
  // these remain reflected in official placement, not directly added again.
  const achievement=nonneg(basis)&&par?Math.round(100*clamp(basis/par)):null;
  // A previously ended Land count can change when late laurels arrive.
  // Bank only on explicit producer attestation after receipt settlement, or
  // break-the-seal native path. Do not infer settlement from Court's flag.
  const endLetter=a?.scoring?.endLetter, laurels=a?.scoring?.laurelsDue;
  const read=v.bridge?.read;
  const finishedReceipt=nativeDone(a)&&Number.isInteger(endLetter)&&endLetter>0&&
    (laurels===0||Number.isInteger(read)&&read>=endLetter);
  const final=nativeDone(v)&&(v.scoring?.settled===true||finishedReceipt);
  return {status:final?'banked':v.sealed||nativeDone(v)?'awaiting settlement':'provisional',score:combined(placement,achievement),placement,achievement,rank,n,won:nativeDone(v)?v.over.won:null,basePoints:nonneg(basis)?basis:null,par};
}
function court(a){
  if(!a)return {status:'waiting',score:null,placement:null,achievement:null,rank:null,n:null,won:null};
  const n=a.of;
  const final=nativeDone(a);
  const s=a.scoring;
  const rank=final?a.over.place:s?.allHp?.length===n?liveMidRank(s.allHp,s.seat):Number.isInteger(a.rank)?a.rank:null;
  const placement=pos(n,rank);
  const wins=s?.rivalWins, fought=s?.rivalFights;
  const goodHistory=Number.isInteger(wins)&&Number.isInteger(fought)&&wins>=0&&fought>=wins;
  // Known empty history is zero wins/no achievement, not unknown.
  const victory=goodHistory?Math.round(50*(fought?wins/fought:0)):null;
  const health=nonneg(a.hp)&&number(a.full)&&a.full>0?Math.round(50*clamp(a.hp/a.full)):null;
  const achievement=victory===null||health===null?null:victory+health;
  return {status:final?'banked':'provisional',score:combined(placement,achievement),placement,achievement,rank,n,won:final?a.over.won:null,victory,health,wins:goodHistory?wins:null,fought:goodHistory?fought:null};
}
export function concordScore(v,a){
  const L=land(v,a), C=court(a);
  const complete=L.score!==null&&C.score!==null;
  const score=complete?L.score+C.score:null;
  const final=L.status==='banked'&&C.status==='banked'&&complete;
  const banked=[L,C].filter(x=>x.status==='banked'&&x.score!==null);
  return {version:VERSION,label:final?'Final Concord Score':complete?'Provisional Concord Score':'Score pending',score,possible:1000,
    tier:score===null?null:TIERS.filter(x=>score>=x[0]).at(-1)[1],
    tierProvisional:!final,final,banked:banked.reduce((sum,x)=>sum+x.score,0),bankedMax:banked.length*500,
    land:L,court:C};
}
// Source adapter for current native G.history. Non-rival encounters have null opp;
// boss/special mode outside this seven-map scoring v0.1 scope.
export function rivalRecord(history){
  if(!Array.isArray(history)||history.some(r=>!r||!Object.hasOwn(r,'opp')||!bool(r.won)||r.opp!==null&&(!Number.isInteger(r.opp)||r.opp<0)))return null;
  const rows=history.filter(h=>h.opp!==null&&Number.isInteger(h.opp)&&h.opp>=0);
  return {rivalFights:rows.length,rivalWins:rows.filter(h=>h.won).length};
}
