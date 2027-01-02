// Agora's team traits, always in sight. In a tall window (a seat beside another game) Agora hides the list behind a button, and in every
// window it goes away for the fight. This is Agora's own list, taken out of the panel it was in, so one list serves planning and
// fighting at every size: each row says how many you have and where the steps are, and pointing at one says the rest.
// It also gathers the buttons you seldom need under one (list.css hides them where they stood; nothing they did is lost).
const at = f => import(new URL(f, document.baseURI)); // by address, so the door's own copies are the ones we get (play/door.js)
const $ = id => document.getElementById(id), box = $('traits'), page = document.documentElement;
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
const link = Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL('list.css', import.meta.url).href });
link.dataset.uiStyle = ''; document.head.append(link); page.dataset.traits = ''; document.body.append(box);
import * as MF from '../look/formation.mjs';
const formationCss=Object.assign(document.createElement('link'),{rel:'stylesheet',href:new URL('../look/formation.css',import.meta.url).href});document.head.append(formationCss);
import * as T10 from '../origins/ten/lands.js';
import { pairCards } from '../origins/ten/pair-ui.js';
let D, S, W, F, R, L; // Agora's creatures and bonuses, its counting, its words, its small portraits
const ready = Promise.all(['../js/data.js', '../js/sim.js', 'js/agora/traits.js', 'js/agora/champion.js', 'js/agora/rules.js', 'js/agora/layers.js'].map(at)).then(m => { [D, S, W, F, R, L] = m; dress(); });
const match = () => window.CONCORD?.match?.(), me = () => match()?.players[0], fighting = () => !!document.querySelector('#arena3d.on');

// The drawers are informational: the original council invitations and the
// land reward machinery remain the only ways to gain a boon.
const HEADS=new Set('heraclitus diogenes marcus epictetus plato laozi socrates aristotle hobbes nietzsche descartes smith keynes confucius epicurus avicenna alfarabi alghazali'.split(' '));
function scholarRibbon(title) {
  const G=match(),p=me(),C=window.CONCORD;if(!title||!G||!p||!L)return;
  const sages=G.on?.scholarly ? (p.counsel||[]).map(id=>L.COUNSEL_BY[id]).filter(Boolean) : [];
  const land=C.landEffects?.();
  let el=box.querySelector('.concord-scholar');
  if(!sages.length&&!land){el?.remove();return}
  if(!el){el=document.createElement('section');el.className='concord-scholar';el.setAttribute('aria-label','Council and land');title.after(el);}
  const face=c=>HEADS.has(c.head||c.id)?'<img src="'+esc(new URL('../Agora/art/h/'+(c.head||c.id)+'.webp',C.base).href)+'" alt="" loading="lazy">':'<i aria-hidden="true">'+esc(c.name.slice(0,2))+'</i>';
  const rows=sages.map(c=>{
    const fit=!!c.fit?.(p.board,R.ctxOf(G,p)),gift=(fit?c.greater:c.gift)||c.gift||[];
    return `<div class="scholar-row" data-sage="${esc(c.id)}" title="${esc(fit?c.big:c.base)}">${face(c)}<div><b>${esc(c.name)}</b><span>${esc(gift.join(' '))}</span></div></div>`;
  }).join('');
  const receipts=land?.received||[];
  const aid=land?`<div class="scholar-land" data-receipt-target="all"><b>Vassalia aid</b>${land.crown?'<span>Crown: 1 free look</span>':''}${land.freeLooks>0?`<span>Free looks: ${land.freeLooks}</span>`:''}${receipts.map(x=>`<small data-receipt-target="${esc(x.art||'all')}">${esc(x.from)}: ${esc(x.received)}</small>`).join('')}${!land.crown&&!land.freeLooks&&!receipts.length?'<small>No ongoing aid</small>':''}</div>`:'';
  const html=`<div class="scholar-contents">${rows}${aid}</div>`;
  if(el.dataset.said!==html){el.dataset.said=html;el.innerHTML=html;}
}
function dressCapacity(){
  const p=me(),el=$('stats')?.querySelector(':scope>span:last-child');
  if(!p||!el||!R||!D||!el.textContent.trim().startsWith('Lv'))return;
  const cap=R.places(p)+'/'+p.lvl, xp=D.XPNEED?.[p.lvl], experience=xp!=null&&p.lvl<D.MAXLVL?'XP '+p.xp+'/'+xp:'';
  const key=p.lvl+':'+cap+':'+experience;
  if(el.dataset.capacity===key)return;
  el.dataset.capacity=key;el.classList.add('concord-levelcap');
  el.setAttribute('aria-label','Level '+p.lvl+', '+cap+' places used'+(experience?', '+experience:''));
  el.innerHTML=`<b>Lv ${p.lvl} · ${cap}</b>${experience?`<small>${experience}</small>`:''}`;
}
// The native #game and its actionable formation UI hide during combat.
// Preserve the *same* left ribbon slots and true standing in read-only form.
// Never invoke shop, scout, simulation, or rule actions to draw a battle HUD.
const battleBench=Object.assign(document.createElement('section'),{id:'concordBattleBench'});
battleBench.setAttribute('aria-label','Reserves, read only');document.body.append(battleBench);
const battleStanding=Object.assign(document.createElement('section'),{id:'concordBattleStanding'});
battleStanding.setAttribute('aria-label','Standings, read only');document.body.append(battleStanding);
const battleArm=Object.assign(document.createElement('section'),{id:'concordBattleArm'});
battleArm.setAttribute('aria-label','Armoury, read only');document.body.append(battleArm);
const snapshot=(source,del=[])=>{
  const node=source.cloneNode(true);
  for(const e of node.querySelectorAll('[id]'))e.removeAttribute('id');
  for(const e of node.querySelectorAll('button,[tabindex],[role=button]')){
    e.removeAttribute('tabindex');e.removeAttribute('role');
    if(e.tagName==='BUTTON'){const span=document.createElement('span');span.className=e.className;for(const a of e.attributes)if(/^data-|^aria-|^title$/.test(a.name))span.setAttribute(a.name,a.value);span.innerHTML=e.innerHTML;e.replaceWith(span)}
  }
  for(const e of node.querySelectorAll(del.join(',')||'[data-no-such-element]'))e.remove();
  return node.innerHTML;
};
let benchKey='',standingKey='',armKey='';
function battleReserves(){
  const G=match(),p=me(),source=$('bench'),lobby=$('lobby'),tray=$('tray');
  if(!fighting()||!D||!F||!R||!p||!source||!lobby){battleBench.hidden=battleStanding.hidden=battleArm.hidden=true;return}
  battleBench.hidden=battleStanding.hidden=battleArm.hidden=false;
  const units=p.bench||[],key=units.map(u=>u.cid+':'+u.star+':'+u.uid).join('|')+':'+source.innerHTML;
  // The native bench's sockets and actual rank portraits, not invented
  // empty circles. Preserve existing details, strip actionable semantics.
  if(key!==benchKey||!battleBench.children.length){
    benchKey=key;
    battleBench.innerHTML='<div class="battle-reserve-grid">'+snapshot(source)+'</div>';
  }
  const peers=G.players.slice().sort((a,b)=>b.hp-a.hp||a.id-b.id);
  const k=peers.map(x=>x.id+':'+x.hp+':'+x.power).join('|')+':'+G.fight?.opp+':'+lobby.innerHTML;
  if(k!==standingKey||!battleStanding.children.length){
    standingKey=k;
    const copy=document.createElement('div');copy.innerHTML=snapshot(lobby);
    for(const el of copy.querySelectorAll('[data-pid]')){
      const q=G.players.find(x=>String(x.id)===el.dataset.pid);if(!q)continue;
      const rank=peers.indexOf(q)+1;
      el.classList.toggle('foe',G.fight?.opp===q.id);
      el.classList.toggle('me',q.id===p.id);el.dataset.place=rank;
      el.querySelector('.n').textContent=Math.max(0,q.hp);
      const crest=q.power&&window.CONCORD?.crestOf?.(q.power);
      if(crest){const face=el.querySelector('.sentinel');if(face){face.replaceChildren(Object.assign(document.createElement('img'),{src:crest,alt:''}));face.classList.add('concord-battle-crest')}}
      el.setAttribute('aria-label',(q.id===p.id?'You':q.name)+', rank '+rank+', '+Math.max(0,q.hp)+' health'+(G.fight?.opp===q.id?', current rival':''));
    }
    battleStanding.dataset.place=peers.indexOf(p)+1;
    battleStanding.replaceChildren(...copy.children);
  }
  const held=p.tray||[],keyArm=held.join('|')+':'+tray?.innerHTML;
  if(keyArm!==armKey||!battleArm.children.length){
    armKey=keyArm;
    battleArm.innerHTML='<span>Armoury'+(held.length?' '+held.length:'')+'</span>';
  }
}
new MutationObserver(battleReserves).observe(page,{attributes:true,attributeFilter:['data-battle-hud']});
const fightArena=$('arena3d');if(fightArena)new MutationObserver(battleReserves).observe(fightArena,{attributes:true,attributeFilter:['class']});

// (the mark keeps Agora's painter from turning the four metals into one)

// The formation card stays in the existing rail. Native tile/bench controls
// are untouched; planning refresh reads actual unit placement even if the
// activated trait counts have not changed.
const formationMedia=matchMedia('(max-width:600px),(aspect-ratio<1)');
let formationKey='',formationClosed=formationMedia.matches;
formationMedia.addEventListener('change',()=>{formationClosed=formationMedia.matches;ownFormation()});
function ownFormation(){
 const G=match(),p=me(),title=box.querySelector('.trait-title');
 if(!G||!p||!title||!document.querySelector('#arena3d:is(.planning,.on)')||G.setup?.lesson)return;
 const drawer=$('concordTraitDrawer');if(drawer&&!drawer.hasAttribute('data-formation-label')){drawer.dataset.formationLabel='1';drawer.setAttribute('aria-label','Traits and formation');drawer.addEventListener('click',()=>{if(formationMedia.matches){formationClosed=drawer.getAttribute('aria-expanded')!=='true';ownFormation()}})}
 const fightingNow=fighting(), snap=MF.snapshotFor(G),units=fightingNow?(snap?.A??null):p.board;
 const key=(fightingNow?'opening:':'planning:')+JSON.stringify(units?.map(u=>[u.cid,u.star,u.r,u.c,u.uid,u.plat]))+'|'+JSON.stringify((p.board||[]).map(u=>u.items))+'|'+JSON.stringify((p.bench||[]).map(u=>u.items));
 let el=box.querySelector('.mf-own');
 if(!el){el=document.createElement('section');el.className='mf-section mf-own';el.innerHTML='<button type="button" class="mf-title" aria-expanded="false"></button><div class="mf-content"></div>';title.before(el);formationKey='';
  el.querySelector('.mf-title').onclick=()=>{formationClosed=!formationClosed;el.classList.toggle('closed',formationClosed);el.querySelector('.mf-title').setAttribute('aria-expanded',String(!formationClosed))};
 }
 el.classList.toggle('closed',formationClosed);
 const btn=el.querySelector('.mf-title');btn.setAttribute('aria-expanded',String(!formationClosed));
 const label=fightingNow?'Opening formation':'Your formation';if(btn.textContent!==label)btn.textContent=label;
 if(formationKey!==key){formationKey=key;el.querySelector('.mf-content').innerHTML=MF.formation(units,'A',label)+'<div class="mf-equipped"><h3>Equipped items</h3>'+MF.equipment(MF.gearOf([...(p.board||[]),...(p.bench||[])]))+'</div>'}
}
let formationTick=setInterval(ownFormation,180);
window.addEventListener('pagehide',()=>clearInterval(formationTick),{once:true});

// ---------- the rows ----------
const watch = new MutationObserver(dress); watch.observe(box, { childList: true });
function dress() {
  if (!D) return;
  for (const row of box.querySelectorAll('.bond:not([data-step])')) {
    const k = row.dataset.bond, T = D.TRAITS[k], n = parseInt(row.querySelector('strong').textContent) || 0, t = S.tierOf(k, n);
    row.dataset.step = t; row.dataset.top = t === T.th.length ? 'yes' : '';
    row.querySelector('span').innerHTML = `<b>${esc(T.name)}</b><small>${t ? T.th.map((s, i) => `<i${i === t - 1 ? ' class="on"' : ''}>${s}</i>`).join('') : `${n} of ${T.th[0]}`}</small>`;
    row.querySelector('strong').textContent = n;
    if (T10.isLand(k) && match()) {
      const x = W.traitData(match(), k), max = T.th.filter(v => v <= x.cap).at(-1);
      if (max && max < T.th.at(-1)) {
        row.querySelector('small').textContent = `Match max ${max}`;
        row.setAttribute('aria-label', `${T.name}, ${x.n} fielded weight, match maximum ${max}`);
      }
    }
  }
  const title = box.querySelector('.trait-title'); if (title && !title.dataset.said) { title.dataset.said = 1; title.innerHTML = 'Traits <span>All ›</span>'; }
  if (title && !box.querySelector('.bond,.none')) title.insertAdjacentHTML('afterend', '<p class="none">Creatures you field light up traits here.</p>');
  if (window.CONCORD?.iraqOrigins && !T10.on && me()) {
    const n=S.traitCounts(me().board), a=n.sumer||0,b=n.babylon||0; let pair=box.querySelector('.iraq-pair');
    if(!pair){pair=document.createElement('p');pair.className='iraq-pair';pair.style.cssText='font-size:12px;line-height:1.2;padding:5px 7px;margin:1px 0;color:#eee4cb;background:#151821;flex:none;border-left:2px solid #9ca7c0';box.append(pair)}
    const label=`Epic of Gilgamesh · Sumer ${a}/2 · Babylon ${b}/2 · +12% damage · ${a>=2&&b>=2?'Active':'Available'}`;if(pair.textContent!==label)pair.textContent=label;
  }
  if (T10.on && me()) { // the pairs of peoples this match can light (origins/ten/lands.js), once somebody from one of them is on the floor
    const said = pairCards(match(), W.traitData, true);
    let pair = box.querySelector('.ten-pairs'); if (!pair && said) box.append(pair = Object.assign(document.createElement('div'), { className: 'ten-pairs' }));
    if (pair && pair.dataset.said !== said) { pair.dataset.said = said; pair.innerHTML = said; }
  }
  scholarRibbon(title); dressCapacity(); battleReserves(); ownFormation(); watch.takeRecords(); if (offer) lean(offer);
  if (shown) { const row = box.querySelector(`[data-bond="${shown}"]`); if (row) fill(row); else hide(); }
}

// ---------- what a trait does, beside the list ----------
const card = Object.assign(document.createElement('aside'), { id: 'traitCard', hidden: true }); card.setAttribute('role', 'tooltip'); document.body.append(card);
let shown = null, soon = 0;
// Four sentences that differ only in their numbers become one: "heal for 15% / 20% / 26% / 32%", with yours lit.
function merge(lines, on) {
  const w = lines.map(l => l.split(' ')); if (w.some(x => x.length !== w[0].length)) return esc(lines[Math.max(0, on)]);
  return w[0].map((x, i) => w.every(l => l[i] === x) ? esc(x) : `<span class="vals">${w.map((l, j) => `<i${j === on ? ' class="on"' : ''}>${esc(l[i])}</i>`).join('/')}</span>`).join(' ');
}
function fill(row) {
  const k = row.dataset.bond, G = match(); if (!G || !D) return;
  const x = W.traitData(G, k), T = x.T, parts = W.parts?.(k);
  const say = T.th.map((_, i) => parts ? merge(parts[i], x.t - 1 - i) : esc(W.effect(k, i)));
  const about = T.about || (D.REALMS[k] ? T.txt[0].split(':')[0] : '');
  const max = T.th.filter(v => v <= x.cap).at(-1) || 0;
  const limited = T10.isLand(k) && max < T.th.at(-1);
  const left = limited ? `Match maximum ${max}; higher steps unavailable in this pool` : x.next == null ? 'Every step is lit' : x.cap < x.next ? 'No more of them in this match' : `${x.next - x.n} more for the next step`;
  const rank = { Fielded: 0, Bench: 1, Shop: 2 }, who = x.members.filter(m => m.location !== 'Egg').sort((a, b) => (rank[a.location] ?? 3) - (rank[b.location] ?? 3) || a.d.cost - b.d.cost);
  card.innerHTML = `<header>${W.crest(k)}<div><h3>${esc(T.name)}</h3>${about ? `<p>${esc(about)}</p>` : ''}</div><strong>${x.n}</strong></header>
    <ol>${say.map((s, i) => `<li data-is="${limited && T.th[i] > x.cap ? 'unavailable' : i < x.t ? parts || i === x.t - 1 ? 'on' : 'past' : i === x.t ? 'next' : 'later'}"><b>${T.th[i]}</b><p>${limited && T.th[i] > x.cap ? "Unavailable in this match · " : ""}${s}</p></li>`).join('')}</ol>
    <p class="left">${left}</p>
    <div class="who">${who.map(m => `<figure data-at="${m.location}" title="${esc(m.d.name)}">${F.championFace(m)}<figcaption>${m.location === 'Bench' ? 'Bench' : m.location === 'Shop' ? 'In shop' : esc(m.d.name)}</figcaption></figure>`).join('')}</div>`;
  shown = k; card.hidden = false;
  const r = row.getBoundingClientRect(), list = box.getBoundingClientRect(), h = card.offsetHeight;
  card.style.left = list.right + 8 + 'px'; card.style.top = Math.max(8, Math.min(innerHeight - h - 8, r.top - 12)) + 'px';
}
function hide() { clearTimeout(soon); shown = null; card.hidden = true; }
const rowOf = e => e.target.closest?.('#traits [data-bond]');
box.addEventListener('pointerover', e => { const row = rowOf(e); if (!row || e.pointerType === 'touch' || e.buttons || row.dataset.bond === shown) return; clearTimeout(soon); soon = setTimeout(fill, shown ? 0 : 90, row); });
box.addEventListener('pointerleave', hide);
box.addEventListener('scroll', hide);
box.addEventListener('focusin', e => { e.stopImmediatePropagation(); const row = rowOf(e); if (row?.matches(':focus-visible')) fill(row); }); // before Agora's own, which would open a second card
box.addEventListener('focusout', hide);
// A press opens Agora's full page of traits. In a fight that page would stand in the way, so there a press shows the card instead.
box.addEventListener('click', e => {
  const row = rowOf(e); clearTimeout(soon);
  if (!fighting()) return hide();
  e.stopImmediatePropagation(); if (row) row.dataset.bond === shown && e.pointerType === 'touch' ? hide() : fill(row);
}, true);
addEventListener('pointerdown', e => { if (shown && !box.contains(e.target)) hide(); }, true);
addEventListener('keydown', e => { if (e.key === 'Escape' && shown) { hide(); e.stopImmediatePropagation(); } }, true);

// ---------- pointing at a creature you could field says what it would add ----------
let offer = null;
function lean(cid) {
  offer = cid; for (const e of box.querySelectorAll('.adds')) e.classList.remove('adds'); for (const e of box.querySelectorAll('.would')) e.remove();
  const p = me(), d = cid && D?.byId[cid]; if (!d || !p || p.board.some(u => u.cid === cid)) return watch.takeRecords();
  const more = S.traitCounts([...p.board, { cid }]), now = S.traitCounts(p.board);
  for (const k of D.traitsOf(d)) {
    if (!D.TRAITS[k] || !(more[k] > (now[k] || 0))) continue;
    const row = box.querySelector(`[data-bond="${k}"]`); if (row) { row.classList.add('adds'); row.dataset.adds = '+' + (more[k] - now[k]); continue; }
    box.insertAdjacentHTML('beforeend', `<div class="bond would adds" data-step="0" data-adds="+${more[k]}">${W.crest(k)}<span><b>${esc(D.TRAITS[k].name)}</b><small>${more[k]} of ${D.TRAITS[k].th[0]}</small></span><strong>0</strong></div>`);
  }
  watch.takeRecords();
}
$('game').addEventListener('pointerover', e => {
  if (e.pointerType === 'touch') return; const p = me(); if (!p) return;
  const c = e.target.closest('#shop .card[data-i]'), i = e.target.closest('#shop .offer-info')?.dataset.i, u = e.target.closest('#bench .u');
  const cid = c ? p.shop[+c.dataset.i] : i != null ? p.shop[+i] : u ? p.bench.find(x => x.uid === +u.dataset.uid)?.cid : null;
  if ((cid || null) !== offer) lean(cid || null);
});
$('game').addEventListener('pointerleave', () => { if (offer) lean(null); });

// ---------- one button for what you seldom need ----------
const DOTS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>', BACK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5 4 10l5 5M4 10h10a6 6 0 0 1 0 12h-3"/></svg>', LOCK = open => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 11h14v10H5zM8 11V7a4 4 0 0 1 ${open ? '7.6-1.7' : '8 0v4'}"/></svg>`;
const more = Object.assign(document.createElement('div'), { id: 'moreBox', hidden: true }); more.setAttribute('role', 'menu'); document.body.append(more);
const press = q => document.querySelector(q)?.click();
const MORE = [
  ['Read a creature', 'Then choose one in the shop or on the board', () => press('#inspect')],
  ['Change the view', 'Or the arrow keys', () => press('#planningView'), () => $('planningView')],
  ['What happened', 'The story of this match so far', () => { document.querySelector('#game .logbox').open = true; }],
  ['Hide the controls', 'H. Press anywhere to bring them back', () => press('#expand'), () => !$('expand').hidden],
];
const button = () => document.querySelector('#tools [data-more]');
// One Menu instead of two. Keep all of More's existing actions, but place
// them in the real Agora Menu beside the ordinary settings. Only intercept
// the buttons we add; closing the original modal uses its own action.
const nativeMenu=$('menuBtn'),nativeBox=$('box');
if(nativeMenu&&nativeBox){
  page.dataset.concordMenu='merged';
  const menuDress=()=>{
    if($('game').classList.contains('lesson')||nativeBox.querySelector(':scope > h2')?.textContent.trim()!=='Menu'||!nativeBox.querySelector('[data-a=close]')||nativeBox.querySelector('.concord-menu-actions'))return;
    const row=document.createElement('div');row.className='row concord-menu-actions';row.setAttribute('aria-label','Board controls');
    row.innerHTML=MORE.map(([name,hint,,can],i)=>can&&!can()?'':`<button class="btn" type="button" data-board-action="${i}" title="${esc(hint)}">${esc(name)}</button>`).join('');
    row.addEventListener('click',e=>{
      const b=e.target.closest('[data-board-action]');if(!b)return;
      e.preventDefault();e.stopImmediatePropagation();
      const action=MORE[+b.dataset.boardAction]?.[2];press('#box [data-a=close]');if(action)setTimeout(action);
    },true);
    const base=nativeBox.querySelector(':scope > .row');if(base)base.after(row);else nativeBox.append(row);
  };
  new MutationObserver(menuDress).observe(nativeBox,{childList:true});menuDress();
}

function open(yes) {
  if (yes === !more.hidden) return; more.hidden = !yes; button()?.setAttribute('aria-expanded', yes); if (!yes) return;
  more.innerHTML = MORE.map(([name, hint, , can], i) => can && !can() ? '' : `<button type="button" role="menuitem" data-do="${i}"><b>${name}</b><small>${hint}</small></button>`).join('');
  const r = button().getBoundingClientRect(), w = more.offsetWidth, h = more.offsetHeight, below = innerHeight > innerWidth;
  more.style.left = Math.max(8, Math.min(innerWidth - w - 8, below ? r.left : r.right + 8)) + 'px'; more.style.top = Math.max(8, Math.min(innerHeight - h - 8, below ? r.bottom + 6 : r.top)) + 'px';
  more.querySelector('button').focus({ preventScroll: true });
}
more.onclick = e => { const b = e.target.closest('[data-do]'); if (!b) return; open(false); setTimeout(MORE[+b.dataset.do][2]); };
addEventListener('pointerdown', e => { if (!more.hidden && !more.contains(e.target) && !e.target.closest('[data-more]')) open(false); }, true);
addEventListener('keydown', e => { if (more.hidden) return; if (e.key === 'Escape') { open(false); button()?.focus(); e.stopImmediatePropagation(); } else if (/^Arrow(Up|Down)$/.test(e.key)) { const all = [...more.children], i = all.indexOf(document.activeElement); all[(i + (e.key === 'ArrowDown' ? 1 : -1) + all.length) % all.length].focus(); e.preventDefault(); e.stopImmediatePropagation(); } }, true);
addEventListener('resize', () => { hide(); open(false); });
const tools = $('tools');
tools.addEventListener('click', e => { if (!e.target.closest('[data-more]')) return; e.stopImmediatePropagation(); open(more.hidden); }, true);
// Agora draws these two rows again at every change, so what is ours is put back each time.
const each = (e, f) => { const o = new MutationObserver(() => { f(); o.takeRecords(); }); o.observe(e, { childList: true }); f(); };
each(tools, () => {
  if (!tools.querySelector('[data-fill]') || button()) return; // a lesson has its own
  const u = tools.querySelector('[data-undo]'); u.innerHTML = BACK; u.title = 'Undo (Z)'; u.setAttribute('aria-label', 'Undo');
  tools.insertAdjacentHTML('beforeend', `<button class="btn" type="button" data-more aria-haspopup="menu" aria-expanded="${!more.hidden}" aria-label="More" title="More">${DOTS}</button>`);
});
new MutationObserver(dressCapacity).observe($('stats'),{childList:true});
// Recap is a small, native-linked control next to the round. If a narrow
// layout has no safe space there, retain the original button rather than hide it.
const recapProxy=Object.assign(document.createElement('button'),{id:'concordRecap',type:'button',textContent:'Recap',hidden:true});
recapProxy.title='Last battle recap';recapProxy.setAttribute('aria-label','Last battle recap');document.body.append(recapProxy);
recapProxy.onclick=()=>{const b=tools.querySelector('[data-report]');if(b&&!b.disabled)b.click()};
let recapFrame=0;
function placeRecap(){
  recapFrame=0;
  const real=tools.querySelector('[data-report]'),round=document.querySelector('.top #strip .round'),game=$('game');
  const active=real&&round&&!game.hidden&&!game.classList.contains('lesson')&&!game.classList.contains('choosing')&&!!document.querySelector('#arena3d.planning')&&!document.body.classList.contains('bare-court');
  const rr=round?.getBoundingClientRect(),tr=box.getBoundingClientRect();
  // At wide sizes the engraved round frame begins just after the left
  // ribbon; there is a real 44px target between those two features.
  const w=46,h=44,x=rr?rr.left-w-3:0,y=rr?Math.max(0,rr.top+(rr.height-h)/2):0;
  const fits=active&&innerWidth>=680&&innerWidth>=innerHeight&&x>=tr.right+3&&y+h<innerHeight&&rr.width>0;
  recapProxy.hidden=!fits;page.toggleAttribute('data-concord-recap',!!fits);
  if(fits){recapProxy.style.left=x+'px';recapProxy.style.top=y+'px';}
}
const queueRecap=()=>{if(!recapFrame)recapFrame=requestAnimationFrame(placeRecap)};
new MutationObserver(queueRecap).observe(tools,{childList:true,subtree:true});
new MutationObserver(queueRecap).observe($('strip'),{childList:true,subtree:true});
new MutationObserver(queueRecap).observe($('arena3d'),{attributes:true,attributeFilter:['class']});
new MutationObserver(queueRecap).observe(document.body,{attributes:true,attributeFilter:['class']});
addEventListener('resize',queueRecap);queueRecap();
function layerRain(){
  const w=$('sagaWater'),a=$('arena3d'),cv=$('gl3');
  if(!w||!a||!cv)return;
  const native=a.classList.contains('planning')||a.classList.contains('on');
  if(native&&w.parentElement!==a)cv.after(w);
  else if(!native&&w.parentElement!==document.body)document.body.append(w);
}
new MutationObserver(layerRain).observe(document.body,{childList:true});
new MutationObserver(layerRain).observe($('arena3d'),{attributes:true,attributeFilter:['class']});
layerRain();
const bar = $('shopbar');
each(bar, () => {
  const x = bar.querySelector('[data-a=xp]'), r = bar.querySelector('[data-a=roll]'), l = bar.querySelector('[data-a=lock]'); if (!l || l.dataset.said) return; l.dataset.said = 1;
  const shut = l.getAttribute('aria-pressed') === 'true'; l.innerHTML = LOCK(!shut); l.setAttribute('aria-label', shut ? 'Unlock the shop' : 'Lock the shop'); l.title = shut ? 'Locked: these offers stay for the next round' : 'Keep these offers for the next round';
  const price = b => { const m = /^(.*\S)\s*·\s*(\d+)$/.exec(b.textContent.trim()); if (m) b.innerHTML = `<span>${m[1].replace(/^\+\d+ /, '<i class="buy">Buy </i>')}</span><em>${m[2]}</em>`; };
  price(x); price(r); r.title = 'Deal a new shop (D)'; if (x.querySelector('em')) x.title = 'Buy 4 experience (F)';
});
// ---------- the strip of items ----------
// The strip stays put away until Armoury is pressed, on touch or mouse. A selected item stays visible so it can be used or cancelled.
// The full Armoury is available through All items, A, or directly when the tray has no items.
const tray = $('tray'); let through = false;
const strip = () => !tray.closest('#game.lesson') && tray.querySelector('.quick-items');
const selected = () => !!tray.querySelector('.quick-items .it.on');
function dressTray() {
  const s = strip(), b = tray.querySelector('[data-armoury]'); if (!b) return;
  if (!s) { delete page.dataset.strip; b.removeAttribute('aria-expanded'); b.removeAttribute('aria-controls'); return; }
  s.id = 'concordQuickItems';
  window.CONCORD?.maribDock?.items(s);
  if (!s.querySelector('.all-items')) s.insertAdjacentHTML('beforeend', '<button type="button" class="all-items" title="The full Armoury (A)">All items ›</button>');
  const active = selected(), out = active || page.dataset.strip === 'out';
  b.removeAttribute('aria-haspopup'); b.setAttribute('aria-controls', s.id); b.setAttribute('aria-expanded', String(out));
  b.title = active ? 'Cancel item selection' : out ? 'Put your items away' : 'Show your items';
}
tray.addEventListener('click', e => {
  if (e.target.closest('.all-items')) { e.stopImmediatePropagation(); through = true; try { press('#tray [data-armoury]'); } finally { through = false; } return; }
  // The original button cancels a selected item (and opens the full Armoury when no items are held).
  if (through || !e.target.closest('[data-armoury]') || !strip() || selected()) return;
  e.stopImmediatePropagation(); if (page.dataset.strip === 'out') delete page.dataset.strip; else page.dataset.strip = 'out'; dressTray();
}, true);
each(tray, dressTray);
export { ready };

// A shop offer shows all of the traits its actual match counts.
import './shop.mjs';

// The linked native court shares a restrained material hierarchy.
import "./atelier.mjs?v=councilcraft1";

// Touch-first narrow reserves and compact trait rail; UI only.
import "./fold-ux.mjs";
