// Trial line-ups for simulated matches only: numbers stand in for champions that do not exist yet.
import {CREATURES,REALMS,TRAITS,byId} from '../../../Agora/bestiary/js/data.js';
import {RIGGED} from '../../../Agora/bestiary/js/roster.js';
const LINE=process.env.LINE||'old',E=JSON.parse(process.env.EFFECT||'{}');
const add=(id,cost,realm,kind,role,range,ab,o={})=>{const d={id,name:id,cost,realm,kinds:[kind],role,range,vellum:'x',myth:'',look:['#888','#aaa'],ab:{name:id,txt:'{p}',...ab},...o};CREATURES.push(d);byId[id]=d;RIGGED.add(id)};
const realm=(k,th,col)=>{REALMS[k]=TRAITS[k]={name:k,region:'mideast',col,th,txt:th.map(()=>k+': 1%')}};
export const effects={
 headwaters:E.headwaters||[0,.18,.28,.38,.5],   // first time below half health: heal this share
 sumer:E.sumer||[0,.10,.18,.26,.35],            // begin with a shield of this share of health
 marshes:E.marshes||[0,.10,.18,.26,.34],        // rivals next to one attack this much slower
};
if(LINE!=='old'){
 RIGGED.add('shahmaran');
 if(LINE==='four'||LINE==='six'){
  realm('headwaters',[2,4,6],'#9cc');byId.shahmaran.realm='headwaters';
  add('karakoncolos',1,'headwaters','trickster','trapper',1,{type:'web',p:100,stun:.9});
  add('twineagle',2,'headwaters','winged','hunter',1,{type:'multi',n:2,p:170});
  add('vishap',3,'headwaters','serpent','sorcerer',2,{type:'storm',p:190,r:1,stun:.4});
  add('tepegoz',4,'headwaters','beast','juggernaut',1,{...byId.karkadann.ab},{hpMul:byId.karkadann.hpMul,atkMul:byId.karkadann.atkMul});
  add('ullikummi',5,'headwaters','guardian','bulwark',1,{type:'taunt',p:560,r:2,dur:3},{hpMul:1.05,atkMul:.9});
 }
 if(LINE==='six'){
  realm('sumer',[2,4,6],'#cc9');realm('marshes',[2,4,6],'#9c9');REALMS.mesopotamia.name='Babylon';
  for(const id of ['anzu','kusarikku','humbaba'])byId[id].realm='sumer';
  add('gallu',1,'sumer','deathless','assassin',1,{...byId.ghoul.ab},{hpMul:1.2,atkMul:1.2});
  add('asag',4,'sumer','deathless','sorcerer',2,{type:'storm',p:260,r:1,stun:.5});
  add('urmahlullu',3,'mesopotamia','beast','brawler',1,{...byId.humbaba.ab},{hpMul:.95});
  add('ugallu',5,'mesopotamia','winged','hexer',1,{type:'storm',p:330,r:1,stun:.8});
  add('kulullu',1,'marshes','serpent','mystic',3,{type:'heal',n:1,p:150});
  add('suhurmashu',2,'marshes','beast','bulwark',1,{...byId.lamassu.ab});
  add('bashmu',3,'marshes','serpent','hunter',2,{type:'multi',n:3,p:170});
  add('apkallu',4,'marshes','guardian','mystic',3,{type:'heal',n:3,p:260});
  add('afa',5,'marshes','serpent','devourer',1,{type:'drain',p:520});
  byId.tiamat.quest={...byId.tiamat.quest,need:{mesopotamia:4}};
 }
}
export {LINE};
