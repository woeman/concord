// The last check before a champion goes into the live game:  node origins/forge/maker/gate.mjs watcher tomblion   (no browser)
// Its facts are ones Agora knows, its files are all there, each star is inside the weight limits of GUIDE.md, and at every star it
// is worth about what the others of its cost are worth. Anything marked X has to be put right first.
import {registerHooks} from 'node:module';import fs from 'node:fs';
const A=new URL('../../../../Agora/bestiary/js/',import.meta.url).href,O=new URL('../../',import.meta.url);
registerHooks({resolve(s,c,n){return s==='three'?n(A+'vendor/three.module.min.js',c):n(s,c)}});
const {CREATURES,byId,TRAITS,REALMS}=await import(A+'data.js'),{RIGGED}=await import(A+'roster.js'),{createBattle}=await import(A+'sim.js'),{MOVES}=await import(A+'formation.js');
const KINDS=['beast','serpent','winged','guardian','trickster','deathless'],ROLES=['bulwark','juggernaut','brawler','assassin','devourer','hunter','sorcerer','hexer','trapper','mystic'];
const CLIPS=['idle','walk','attack','attack2','attack3','attack4','cast','hit','death'],LIMIT=[[70e3,18,10],[85e3,20,12],[100e3,24,14]];
const LIST='/mnt/project-files/roster/list.json',list=fs.existsSync(LIST)?JSON.parse(fs.readFileSync(LIST)):null;
const runBattle=(a,b,seed)=>{const B=createBattle(a,b,seed,{formation:true});while(!B.over)B.step(.05);return B}; // the way every real match fights
let bad=0;const say=(ok,t)=>{if(!ok)bad++;console.log(ok?'  ok ':'  X  ',t)};
const size=b=>{if(b.readUInt32BE(0)===0x89504e47)return[b.readUInt32BE(16),b.readUInt32BE(20)];const k=b.toString('latin1',12,16);if(b.toString('latin1',8,12)==='WEBP')return k==='VP8X'?[1+b.readUIntLE(24,3),1+b.readUIntLE(27,3)]:k==='VP8L'?[1+(b.readUInt32LE(21)&0x3fff),1+(b.readUInt32LE(21)>>14&0x3fff)]:[b.readUInt16LE(26)&0x3fff,b.readUInt16LE(28)&0x3fff];for(let i=2;i<b.length-9;){const m=b[i+1];if(m>=0xc0&&m<=0xcf&&![0xc4,0xc8,0xcc].includes(m))return[b.readUInt16BE(i+7),b.readUInt16BE(i+5)];i+=2+b.readUInt16BE(i+2)}return[0,0]};
function weigh(f){const b=fs.readFileSync(f),n=b.readUInt32LE(12),j=JSON.parse(b.toString('utf8',20,20+n)),bin=b.subarray(28+n),P=(j.meshes||[]).flatMap(m=>m.primitives);
  const pics=(j.images||[]).map(i=>{const v=j.bufferViews[i.bufferView];return size(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength))});
  return{mb:b.length/1e6,faces:P.reduce((a,p)=>a+j.accessors[p.indices].count/3,0),pieces:P.length,bones:Math.max(0,...(j.skins||[]).map(s=>s.joints.length)),clips:(j.animations||[]).map(a=>a.name),pics:pics.reduce((a,[w,h])=>a+w*h*4*4/3/1048576,0)}}
for(const id of process.argv.slice(2)){
  console.log('\n'+id);const c=(await import(new URL(`champions/${id}.js`,O))).default,d=c.data;
  say(c.id===id&&/^[a-z]+$/.test(id),'its name is small letters only, and the same everywhere');say(!byId[id],'Agora has nobody of that name');
  say(d.kinds?.length===1&&KINDS.includes(d.kinds[0]),`one kind, which Agora knows: ${d.kinds}`);say(ROLES.includes(d.role),`a role Agora knows: ${d.role}`);say([1,2,3,4,5].includes(d.cost),`cost ${d.cost}`);
  if(list){const l=list.find(x=>x.id===id);say(l&&l.cost===d.cost&&l.kind===d.kinds?.[0]&&l.role===d.role&&l.realm===d.realm,l?`as the list has it: ${l.cost}, ${l.realm}, ${l.kind}, ${l.role}`:'in the list of 64')}
  say(d.name&&d.myth&&d.ab?.name&&(d.ab.txt?.includes('{p}')||d.ab.type==='haste'&&d.ab.txt?.includes(`${d.ab.p*100}%`))&&c.lore?.length===2,'a name, a card, a spell with its number, and a story');say(!/[—–→]/.test(d.name+d.myth+d.ab.txt+c.lore),'no dashes or arrows in its words');
  say(!JSON.stringify(d).match(/urartu|dilmun|elam|akkad/i),'none of the four lands that were taken out');say(c.forms?.length===3,'three stars');
  const f=[`sounds/${id}.mp3`,`art/${id}.webp`,`art/${id}-spell.webp`,...[1,2,3].map(n=>`art/${id}-${n}.jpg`),`models/${id}.glb`,`ranks/${id}-2.glb`,`ranks/${id}-3.glb`].filter(x=>!fs.existsSync(new URL(x,O)));say(!f.length,f.length?'missing: '+f:'every file is there');if(f.length)continue;
  [`models/${id}`,`ranks/${id}-2`,`ranks/${id}-3`].forEach((m,i)=>{const w=weigh(new URL(m+'.glb',O)),[a,b,p]=LIMIT[i],no=CLIPS.filter(k=>!w.clips.some(x=>x===k||k==='hit'&&x.startsWith('hit')));
    say(w.faces<=a*1.01&&w.pics<=b&&w.pieces<=p&&w.bones<=95&&w.mb<=3.5&&!no.length,`${i+1} star: ${Math.round(w.faces)} faces, ${w.pics.toFixed(1)} MB of pictures, ${w.pieces} pieces, ${w.bones} bones, ${w.mb.toFixed(2)} MB to fetch${no.length?', no '+no:''}`)});
  const kept=['models','ranks','art','sounds'].flatMap(k=>fs.readdirSync(new URL(k+'/',O)).filter(n=>new RegExp(`^${id}[.-]`).test(n)).map(n=>fs.statSync(new URL(`${k}/${n}`,O)).size)).reduce((a,b)=>a+b,0)/1e6;
  say(kept<=7.5,`${kept.toFixed(1)} MB to keep on the site, all its files together (aim for 5.5; over 6.5, trim it)`);
  // one place in a team of five: the same four friends on both sides, this champion on one side and another of its cost on the other
  const mates=CREATURES.filter(x=>x.cost===d.cost&&RIGGED.has(x.id)&&!x.dragon),pals=CREATURES.filter(x=>RIGGED.has(x.id)&&!x.dragon&&x.cost<=3&&REALMS[x.realm].region==='mideast'),me={id,...d,realm:REALMS[d.realm]?d.realm:'mesopotamia'};byId[id]=me;if(c.move)MOVES[id]=c.move;
  let z=1;const rnd=n=>(z=z*48271%2147483647)%n,put=l=>{let f=0,k=0;return l.map(u=>({...u,items:[],...byId[u.cid].range>1?{c:1+k++*2,r:7}:{c:1+f++,r:4}}))},over=l=>l.map(u=>({...u,r:7-u.r,c:6-u.c}));
  const rate=(who,star,N=240)=>{let w=0;z=77;for(let i=0;i<N;i++){const o=mates[i%mates.length].id===who?mates[(i+1)%mates.length].id:mates[i%mates.length].id,p=new Set();while(p.size<4){const x=pals[rnd(pals.length)].id;if(x!==who&&x!==o)p.add(x)}const four=[...p].map(cid=>({cid,star:Math.min(2,star)})),a=put([{cid:who,star},...four]),b=put([{cid:o,star},...four]),x=(i%2?runBattle(a,over(b),i):runBattle(b,over(a),i)).winner;w+=x===(i%2?'A':'B')?1:x==='draw'?.5:0}return w/N*100};
  for(const s of [1,2,3]){const all=mates.map(o=>rate(o.id,s,120)).sort((a,b)=>a-b),r=rate(id,s);say(r>=Math.max(30,all[0])&&r<=Math.min(70,all.at(-1)),`${s} star: its side wins ${Math.round(r)}% against others of its cost (Agora's own run from ${Math.round(all[0])}% to ${Math.round(all.at(-1))}%)`)}
}
console.log(bad?`\n${bad} to put right`:'\nready');process.exit(bad?1:0);
