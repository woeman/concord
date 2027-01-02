// Concord's live battle comparison. Read-only: use the native battle counters,
// never the event queue (native presentation can drain it), RNG, or save state.
import * as MF from './formation.mjs';
import {compareSides, startMeter as nativeMeter} from '../../Agora/bestiary/js/fight-stats.js?own';
import {byId, TRAITS} from '../../Agora/bestiary/js/data.js';
import {COLS, ROWS, tierOf} from '../../Agora/bestiary/js/sim.js';
import {portrait} from '../../Agora/bestiary/modes/js/portraits.js';
import {crest} from '../../Agora/bestiary/modes/js/agora/traits.js';
import {COUNSEL_BY} from '../../Agora/bestiary/modes/js/agora/layers.js';
import {ctxOf} from '../../Agora/bestiary/modes/js/agora/rules.js';
import {itemName} from '../../Agora/bestiary/js/items.js';
import {icon as itemIcon} from '../../Agora/bestiary/modes/js/agora/equipment.js';
export * from '../../Agora/bestiary/js/fight-stats.js?own';

const page=document.documentElement,C=window.CONCORD;
const css=new URL('./battle-hud.css?v=councilcraft1',import.meta.url);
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
    return {k,count,tier,need,name:t.name,steps:t.th};
  }).sort((a,b)=>b.tier-a.tier||b.count-a.count||a.name.localeCompare(b.name));
}
function traitHtml(t){
  const desc=esc(t.tier?t.name+' · active ('+t.count+')':t.name+' · '+t.count+'/'+t.need);
  const steps=t.tier?t.steps.map((x,i)=>'<i'+(i===t.tier-1?' class="on"':'')+'>'+x+'</i>').join(''):t.count+' of '+t.steps[0];
  return '<li class="bond" data-step="'+t.tier+'" data-top="'+(t.tier===t.steps.length?'yes':'')+'" title="'+desc+'" aria-label="'+desc+'">'+crest(t.k)+'<strong>'+t.count+'</strong><span><b>'+esc(t.name)+'</b><small>'+steps+'</small></span></li>';
}
// Everything here is either the *actual* opening army or information
// the native scout already lists for this keeper. In particular, do not
// disclose the bot's unspent inventory/shop: only visible equipped gear.
const HEADS=new Set('heraclitus diogenes marcus epictetus plato laozi socrates aristotle hobbes nietzsche descartes smith keynes confucius epicurus avicenna alfarabi alghazali'.split(' '));
function opponentRibbon(G,B,p,crestSrc,foe){
  const army=original(B).filter(u=>u.side==='B'),src=new Set(army.map(u=>u.src).filter(x=>x!=null));
  const rank=p?G.players.slice().sort((a,b)=>b.hp-a.hp||a.id-b.id).indexOf(p)+1:null;
  const title=p?p.short||p.name:/^wild( creatures)?$/i.test(foe)?'Wild creatures':foe;
  const heading='<div class="bh-identity"'+(p?' data-opponent="'+esc(p.id)+'"':'')+'>'+(crestSrc?'<img src="'+esc(crestSrc)+'" alt="">':'<span class="bh-wild-seal" aria-hidden="true">◇</span>')+'<div><b>'+esc(title)+'</b><small>'+(p?'#'+rank+' · '+Math.max(0,p.hp)+' HP':army.length+' creatures')+'</small></div></div>';
  if(!p)return {heading,council:'',reserves:'<section class="bh-rival-reserves"><h3>Reserves</h3><p class="mf-none">Unavailable for wild creatures</p></section>',gear:'<section class="bh-armoury"><h3>Equipped items</h3><p class="mf-none">Unavailable for wild creatures</p></section>'};
  // In the live simulator each fighter keeps its original roster uid in
  // src. This is the same reserve definition used by native scout.
  const roster=p.bot?p.roster:p.board, mapped=src.size===army.length;
  const reserves=p.bot?(mapped&&Array.isArray(roster)?roster.filter(u=>!src.has(u.uid)):null):(Array.isArray(p.bench)?p.bench:null);
  const counsel=G.on?.scholarly?(p.counsel||[]).map(id=>COUNSEL_BY[id]).filter(Boolean):[];
  const cards=counsel.map(c=>{
    const good=!!c.fit?.(army,ctxOf(G,p)),gift=(good?c.greater:c.gift)||c.gift||[];
    const k=c.head||c.id,face=HEADS.has(k)?'<img src="'+esc(new URL('../Agora/art/h/'+k+'.webp',C.base).href)+'" alt="">':'<i>'+esc(c.name.slice(0,2))+'</i>';
    return '<div class="bh-scholar" data-sage="'+esc(c.id)+'" title="'+esc(good?c.big:c.base)+'">'+face+'<div><b>'+esc(c.name)+'</b><small>'+esc(gift.join(' '))+'</small></div></div>';
  }).join('');
  const reserveGrid=MF.reserves(reserves,9);
  const mappedArmy=army.map(u=>roster?.find(x=>x.uid===u.src));
  // Require complete source mapping. A partially mapped formation cannot
  // reliably report equipped items or absence of equipment.
  const gear=mappedArmy.every(Boolean)&&Array.isArray(reserves)?MF.gearOf([...mappedArmy,...(reserves||[])]):null;
  return {heading,council:cards?'<section class="bh-council" aria-label="Rival council"><button type="button" class="bh-adviser-toggle" aria-expanded="false">Advisers · '+counsel.length+'</button><div class="bh-adviser-cards">'+cards+'</div></section>':'',reserves:'<section class="bh-rival-reserves"><h3>Reserves'+(reserves?' · '+reserves.length:'')+'</h3>'+reserveGrid+'</section>',gear:'<section class="bh-armoury"><h3>Equipped items</h3>'+MF.equipment(gear)+'</section>'};

}
export function startMeter(B,options={}){
  // Preserve native flat-view and lesson behaviour verbatim. The new rail
  // only participates in the linked live 3D arena.
  const G=C?.match?.();
  if(!C?.session||!G?.fight||G.fight.B!==B||G.setup?.lesson||options.compact||!document.querySelector('#arena3d.on'))return nativeMeter(B,options);
  lastStop?.();
  const opening=MF.openingOf(B);
  if(!document.querySelector('link[data-concord-battle-hud]')){
    const link=document.createElement('link');link.rel='stylesheet';link.href=css.href;link.dataset.concordBattleHud='';document.head.append(link);
  }
  const opponent=G.fight.opp!=null?G.players[G.fight.opp]:null;
  const foe=opponent?.short||options.foe||'Wild';
  const panel=document.createElement('aside');panel.id='concordBattleHud';panel.setAttribute('aria-label','Battle comparison');
  const traits=traitRows(B),crestSrc=opponent?.power&&C.crestOf?.(opponent.power);
  const rival=opponentRibbon(G,B,opponent,crestSrc,foe);
  panel.innerHTML='<button type="button" class="bh-open" aria-expanded="false" aria-controls="bh-content">Rival &amp; stats</button>'+
    '<div id="bh-content">'+rival.heading+'<section class="bh-formation mf-section"><h3>Opening formation</h3>'+MF.formation(opening?.Bside,'B','Rival opening formation')+'</section><section class="bh-statistics"><h3>Damage comparison</h3><header><strong>Battle</strong><select aria-label="Battle statistic">'+Object.entries(labels).map(([k,v])=>'<option value="'+k+'">'+v+'</option>').join('')+'</select></header>'+
    '<div class="bh-teams"><span>You <b></b></span><span>'+ (crestSrc?'<img src="'+esc(crestSrc)+'" alt="">':'') +esc(foe)+' <b></b></span></div>'+
    '<div class="bh-numbers" aria-label="Top four champions per side"><ol aria-label="Your top four"></ol><ol aria-label="Opposing top four"></ol></div>'+
    '<button type="button" class="bh-detail-mode" aria-expanded="false" aria-label="Show detailed damage comparison">Damage details ↗</button></section>'+rival.gear+rival.reserves+'<section class="bh-traits mf-traits" aria-label="Opposing traits"><button type="button" class="bh-trait-toggle" aria-expanded="false">'+(opponent?'Traits':'Wild traits')+' · '+traits.length+'</button><h3>'+ (opponent?'Traits':'Wild traits')+'</h3>'+
    (traits.length?'<ul>'+traits.slice(0,4).map(traitHtml).join('')+'</ul>':'<p>None active</p>')+
    (traits.length>4?'<details><summary>+'+(traits.length-4)+' traits</summary><ul>'+traits.slice(4).map(traitHtml).join('')+'</ul></details>':'')+
    '</section>'+rival.council+'</div>';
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
    const heading=panel.querySelector('.bh-statistics h3');if(heading.textContent!==labels[current])heading.textContent=labels[current];
    if(!panel.classList.contains('details-mode')){const narrow=matchMedia('(max-width:600px)').matches,msg=narrow?(labels[current]+(sums[0]?' · '+sums[0]+' / '+sums[1]:'')+' ↗'):'Damage details ↗';if(detailBtn.textContent!==msg)detailBtn.textContent=msg;detailBtn.setAttribute('aria-label',narrow&&sums[0]?'Open detailed '+labels[current].toLowerCase()+', you '+sums[0]+', '+foe+' '+sums[1]:'Show detailed damage comparison')}
    fill(lists[0],x.mine,x.max);fill(lists[1],x.theirs,x.max);
    select.title=title[current];
  }
  select.onchange=()=>{current=select.value;update()};
  const detailBtn=panel.querySelector('.bh-detail-mode'),traitBtn=panel.querySelector('.bh-trait-toggle');
  detailBtn.onclick=()=>{const detailed=panel.classList.toggle('details-mode');detailBtn.setAttribute('aria-expanded',String(detailed));detailBtn.setAttribute('aria-label',detailed?'Return to rival army':'Show detailed damage comparison');detailBtn.textContent=detailed?'← Back to rival army':'Damage details ↗';panel.scrollTop=0;update()};
  traitBtn.onclick=()=>{const expanded=panel.classList.toggle('traits-mode');traitBtn.setAttribute('aria-expanded',String(expanded));traitBtn.textContent=expanded?'← Back to rival army':(opponent?'Traits':'Wild traits')+' · '+traits.length;panel.scrollTop=0};
  const adviserBtn=panel.querySelector('.bh-adviser-toggle');if(adviserBtn){const adviserLabel=adviserBtn.textContent;adviserBtn.onclick=()=>{const expanded=panel.classList.toggle('advisers-mode');adviserBtn.setAttribute('aria-expanded',String(expanded));adviserBtn.textContent=expanded?'← Back to rival army':adviserLabel;panel.scrollTop=0}}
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
  function stop(){MF.releaseOpening(B);clearInterval(timer);observer.disconnect();panel.remove();delete page.dataset.battleHud;if(lastStop===stop)lastStop=null}
  lastStop=stop;return stop;
}
