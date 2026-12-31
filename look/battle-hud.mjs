// Concord's live battle comparison. Read-only: use the native battle counters,
// never the event queue (native presentation can drain it), RNG, or save state.
import {compareSides, startMeter as nativeMeter} from '../../Agora/bestiary/js/fight-stats.js?own';
import {byId, TRAITS} from '../../Agora/bestiary/js/data.js';
import {COLS, ROWS, tierOf} from '../../Agora/bestiary/js/sim.js';
import {portrait} from '../../Agora/bestiary/modes/js/portraits.js';
import {crest} from '../../Agora/bestiary/modes/js/agora/traits.js';
export * from '../../Agora/bestiary/js/fight-stats.js?own';

const page=document.documentElement,C=window.CONCORD;
const css=new URL('./battle-hud.css',import.meta.url);
const esc=s=>String(s??'').replace(/[&<>"]/g,x=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[x]));
const format=new Intl.NumberFormat('en-AU');
const n=x=>format.format(Math.round(Number(x)||0));
const labels={dealt:'Damage dealt',taken:'Damage taken',blocked:'Damage blocked',arm:'Armour now'};
const title={dealt:'Actual damage recorded by the simulator, including power damage.',taken:'Actual damage received by the champion.',blocked:'Damage prevented by armour, shields and other protection combined.',arm:'Current armour rating; not damage prevented.'};
const original=B=>B.units.filter(x=>!x.clone);
const art=u=>portrait(byId[u.cid]||{id:u.cid},undefined,u.star||1);
let lastStop;

function armour(B){
  const rows=side=>original(B).filter(u=>u.side===side).map(u=>({uid:u.uid,cid:u.cid,star:u.star,alive:u.alive,arm:Math.round(u.arm||0)})).sort((a,b)=>b.arm-a.arm||a.uid-b.uid);
  const mine=rows('A'),theirs=rows('B');return {mine,theirs,max:Math.max(1,mine[0]?.arm||0,theirs[0]?.arm||0)};
}
function traitRows(B){
  // Counts are the snapshot actually used for synergy application, not
  // inferred from surviving units. Bosses intentionally have no counts.
  const counts=B.side.B.counts || {};
  return Object.entries(counts).filter(([k,v])=>v>0&&TRAITS[k]).map(([k,count])=>{
    const t=TRAITS[k],tier=tierOf(k,count),need=t.th.find(x=>x>count)??t.th.at(-1);
    return {k,count,tier,need,name:t.name};
  }).sort((a,b)=>b.tier-a.tier||b.count-a.count||a.name.localeCompare(b.name));
}
function traitHtml(t){
  const desc=esc(t.tier?t.name+' · active ('+t.count+')':t.name+' · '+t.count+'/'+t.need);
  return '<li class="'+(t.tier?'lit':'')+'" title="'+desc+'" aria-label="'+desc+'">'+crest(t.k)+'<span>'+esc(t.name)+'</span><b>'+t.count+(t.tier?'':'/'+t.need)+'</b></li>';
}
function formation(B){
  // The entry-point meter is opened before any simulation step. Keep the
  // opposing starting positions even as creatures walk, fall and summon.
  const units=original(B).filter(u=>u.side==='B'), coords=units.flatMap(u=>Number.isInteger(u.r)&&Number.isInteger(u.c)?[u.r]:[]);
  const first=coords.length?Math.min(...coords):0,last=coords.length?Math.max(...coords):Math.floor(ROWS/2)-1;
  const count=Math.max(Math.floor(ROWS/2),last-first+1),from=Math.max(0,Math.min(first,ROWS-count));
  const cells=[];
  for(let r=from;r<from+count;r++)for(let c=0;c<COLS;c++){
    const u=units.find(x=>x.r===r&&x.c===c);
    cells.push(u?'<span class="has-unit" title="'+esc(byId[u.cid]?.name||u.cid)+' '+('★'.repeat(u.star||1))+'">'+art(u)+'</span>':'<span></span>');
  }
  return '<div class="bh-board" role="img" aria-label="Opposing opening formation, '+units.length+' champions" style="--cols:'+COLS+'">'+cells.join('')+'</div>';
}
export function startMeter(B,options={}){
  // Preserve native flat-view and lesson behaviour verbatim. The new rail
  // only participates in the linked live 3D arena.
  const G=C?.match?.();
  if(!C?.session||!G?.fight||G.fight.B!==B||G.setup?.lesson||options.compact||!document.querySelector('#arena3d.on'))return nativeMeter(B,options);
  lastStop?.();
  if(!document.querySelector('link[data-concord-battle-hud]')){
    const link=document.createElement('link');link.rel='stylesheet';link.href=css.href;link.dataset.concordBattleHud='';document.head.append(link);
  }
  const opponent=G.fight.opp!=null?G.players[G.fight.opp]:null;
  const foe=opponent?.short||options.foe||'Wild';
  const panel=document.createElement('aside');panel.id='concordBattleHud';panel.setAttribute('aria-label','Battle comparison');
  const traits=traitRows(B),crestSrc=opponent?.power&&C.crestOf?.(opponent.power);
  panel.innerHTML='<button type="button" class="bh-open" aria-expanded="false" aria-controls="bh-content">Battle stats</button>'+
    '<div id="bh-content"><header><strong>Battle</strong><select aria-label="Battle statistic">'+Object.entries(labels).map(([k,v])=>'<option value="'+k+'">'+v+'</option>').join('')+'</select></header>'+
    '<div class="bh-teams"><span>You <b></b></span><span>'+ (crestSrc?'<img src="'+esc(crestSrc)+'" alt="">':'') +esc(foe)+' <b></b></span></div>'+
    '<div class="bh-numbers" aria-label="Top four champions per side"><ol aria-label="Your top four"></ol><ol aria-label="Opposing top four"></ol></div>'+
    '<section class="bh-traits" aria-label="Opposing traits"><h3>'+ (opponent?'Rival traits':'Wild traits')+'</h3>'+
    (traits.length?'<ul>'+traits.slice(0,6).map(traitHtml).join('')+'</ul>':'<p>None active</p>')+
    (traits.length>6?'<details><summary>+'+(traits.length-6)+' traits</summary><ul>'+traits.slice(6).map(traitHtml).join('')+'</ul></details>':'')+
    '</section><section class="bh-formation"><h3>Opening formation</h3>'+formation(B)+'</section></div>';
  const lists=panel.querySelectorAll('ol'), totals=panel.querySelectorAll('.bh-teams b'), select=panel.querySelector('select'), open=panel.querySelector('.bh-open');
  const nodes=new Map();let current='dealt';
  function entry(u){
    const li=document.createElement('li');li.dataset.uid=u.uid;
    li.innerHTML='<div class="bh-portrait">'+art(u)+'<small>'+('★'.repeat(u.star||1))+'</small></div><b></b><i><em></em></i>';
    const node={li,value:li.querySelector('b'),bar:li.querySelector('em')};nodes.set(u.uid,node);return node;
  }
  function fill(list,rows,max){
    const chosen=rows.slice(0,4),ids=new Set(chosen.map(u=>String(u.uid)));
    for(const child of [...list.children])if(!ids.has(child.dataset.uid))child.remove();
    chosen.forEach((u,i)=>{
      const o=nodes.get(u.uid)||entry(u),value=u[current],name=byId[u.cid]?.name||u.cid;
      o.li.classList.toggle('fallen',!u.alive);const txt=n(value);
      if(o.value.textContent!==txt)o.value.textContent=txt;
      const w=Math.max(0,Math.min(1,value/max)).toFixed(3);
      if(o.bar.dataset.w!==w){o.bar.dataset.w=w;o.bar.style.width=(+w*100)+'%'}
      const desc=name+' '+labels[current]+': '+txt;
      if(o.li.title!==desc){o.li.title=desc;o.li.setAttribute('aria-label',desc)}
      if(list.children[i]!==o.li)list.insertBefore(o.li,list.children[i]||null);
    });
  }
  function update(){
    if(document.hidden||document.body.classList.contains('bare-court'))return;
    const x=current==='arm'?armour(B):compareSides(B,current);
    const sums=current==='arm'?['','']:[n(x.a),n(x.b)];
    totals.forEach((el,i)=>{if(el.textContent!==sums[i])el.textContent=sums[i]});
    fill(lists[0],x.mine,x.max);fill(lists[1],x.theirs,x.max);
    select.title=title[current];
  }
  select.onchange=()=>{current=select.value;update()};
  open.onclick=()=>{const on=panel.classList.toggle('open');open.setAttribute('aria-expanded',String(on));if(on)update()};
  panel.addEventListener('keydown',e=>{if(e.key==='Escape'&&panel.classList.contains('open')){panel.classList.remove('open');open.setAttribute('aria-expanded','false');open.focus()}e.stopPropagation()});
  // A Fold player wants to see the HUD on entry. Nocturne normally hides
  // it once automatically; invoke its existing restore control once only.
  // Intentional later board taps still toggle the native bare court.
  let restored=false;
  const observer=new MutationObserver(()=>{
    if(!restored&&document.body.classList.contains('bare-court')){
      const restore=document.getElementById('restoreHud');
      if(restore&&!restore.hidden){restored=true;restore.click()}
    }
  });
  observer.observe(document.body,{attributes:true,attributeFilter:['class']});
  page.dataset.battleHud='';document.body.append(panel);
  update();const timer=setInterval(update,180);
  function stop(){clearInterval(timer);observer.disconnect();panel.remove();delete page.dataset.battleHud;if(lastStop===stop)lastStop=null}
  lastStop=stop;return stop;
}
