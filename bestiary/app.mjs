import {catalogue,counts,origins,classes} from './catalog.mjs';
const $=id=>document.getElementById(id),archive=document.querySelector('.archive'),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let lore={};try{const r=await fetch('./lore.json');if(r.ok)lore=await r.json()}catch{}
let chosen=null,star=1,mode='painting',viewer=null,gen=0,allow3D=window===parent;
function modelGuard(){const b=$('record').querySelector('[data-mode=model]');if(b){b.disabled=!allow3D;b.title=allow3D?'Load actual 3D game model':'Available after the current combat';b.textContent=allow3D?'3D view':'3D after fight'}}
addEventListener('message',e=>{if(e.origin!==location.origin||e.source!==parent||e.data?.type!=='concord-bestiary-state')return;allow3D=e.data.allowed===true;if(!allow3D&&mode==='model'){gen++;viewer?.stop();viewer=null;mode='painting';render()}modelGuard()});
if(window!==parent){parent.postMessage({type:'concord-bestiary-ready'},location.origin);addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();parent.postMessage({type:'concord-bestiary-close'},location.origin)}})}
$('rosterCount').textContent=counts.champions+' champions · '+counts.origins+' origins'+(counts.legendary?' · '+counts.legendary+' legendary':'');
$('origin').innerHTML+=[...new Set(catalogue.map(c=>c.culture))].sort((a,b)=>(origins[a]?.name||a).localeCompare(origins[b]?.name||b)).map(k=>'<option value="'+esc(k)+'">'+esc(origins[k]?.name||k)+'</option>').join('');
$('trait').innerHTML+=Object.entries(classes).map(([k,c])=>'<option value="'+k+'">'+esc(c.tag)+'</option>').join('')+'<option value="dragonkin">Dragonkin</option>';
function list(){
 const q=$('search').value.toLocaleLowerCase().trim(),o=$('origin').value,t=$('trait').value,legend=$('legendary').checked;
 const rows=catalogue.filter(c=>(legend||!c.legendary)&&(!o||c.culture===o)&&(!t||c.traits.includes(t))&&(!q||[c.name,c.originName,c.ability,...c.traitNames].join(' ').toLocaleLowerCase().includes(q)));
 $('count').textContent=rows.length+' '+(rows.length===1?'entry':'entries');
 $('entries').innerHTML=rows.map(c=>'<button class="entry'+(c.legendary?' legend':'')+'" type="button" data-id="'+esc(c.id)+'" aria-current="'+(chosen?.id===c.id)+'" aria-label="'+esc(c.name+', '+c.originName+', '+(c.legendary?'legendary':c.cost+' gold'))+'"><img class="thumb" loading="lazy" decoding="async" src="'+esc(c.ranks[0].art)+'" alt=""><span class="cost">'+(c.legendary?'Legend':c.cost+' ◉')+'</span><span class="label"><b>'+esc(c.name)+'</b><small>'+esc(c.originName+' · '+c.traitNames[0])+'</small></span></button>').join('')||'<p>No champions match.</p>';
}
for(const id of ['search','origin','trait','legendary'])$(id).addEventListener('input',list);
$('entries').addEventListener('click',e=>{const id=e.target.closest('[data-id]')?.dataset.id;if(!id)return;choose(id,true)});
function choose(id,open=true){
 const c=catalogue.find(x=>x.id===id);if(!c)return;
 gen++;viewer?.stop();viewer=null;chosen=c;star=1;mode='painting';render();$('entries').querySelectorAll('[data-id]').forEach(b=>b.setAttribute('aria-current',String(b.dataset.id===id)));if(open)archive.dataset.detail='true';
 $('record').scrollTop=0;
}
function render(){
 const c=chosen,r=c.ranks[star-1],s=r.stats,l=lore[c.id]||{},basis=l.basis||'Source review pending';
 const sources=Array.isArray(l.source)?l.source.filter(x=>x&&typeof x.label==='string'&&/^https?:\/\//i.test(x.url||'')):[];
 $('record').innerHTML='<button class="backlist" data-back>‹ All champions</button><div class="record-head"><div><h2>'+esc(c.name)+'</h2><p class="origin-line">Concord origin · '+esc(c.originName)+' · '+(c.legendary?'Legendary unlock':c.cost+' gold')+'</p></div></div><div class="tags"><span class="tag" style="border-color:'+esc(c.originColor)+'">'+esc(c.originName)+'</span>'+c.traitNames.map(t=>'<span class="tag">'+esc(t)+'</span>').join('')+'</div><div class="rank-tabs" aria-label="Champion rank">'+[1,2,3].map(n=>'<button type="button" data-rank="'+n+'" aria-label="'+n+' star" aria-pressed="'+(star===n)+'">'+'★'.repeat(n)+'</button>').join('')+'<button class="story-jump" type="button" data-story>Story ›</button></div><p class="ranktitle"'+(r.title===c.name?' hidden':'')+'>'+esc(r.title)+'</p><div class="visual"><div class="artbox"><img class="portrait" src="'+esc(r.art)+'" alt="'+esc(r.title+' approved champion illustration')+'" data-fallback="'+esc(r.fallbackArt)+'"><div id="preview" hidden><div class="preview-status" role="status">Loading actual game model…</div></div><div class="viewtools" hidden><button data-view="left" aria-label="Rotate left">↶</button><button data-view="reset">Reset</button><button data-view="right" aria-label="Rotate right">↷</button><button data-view="motion" aria-pressed="true">Idle</button></div><div class="mode-tabs"><button data-mode="painting" aria-pressed="true">Painting</button><button data-mode="model" aria-pressed="false">3D view</button></div></div><div><dl class="stats">'+[['Health',s.hp],['Attack',s.atk],['Armour',s.arm],['Atk / sec',s.as],['Range',s.range],['Mana',s.mana]].map(([k,v])=>'<div><dt>'+k+'</dt><dd>'+esc(v)+'</dd></div>').join('')+'</dl><article class="ability"><h3>'+esc(c.ability)+'</h3><p>'+esc(r.abilityText)+'</p><p class="fine">Base rank values · before items and synergies.</p></article></div></div><section class="lore"><span class="basis">'+esc(basis)+'</span><h3>Where the story comes from</h3><p>'+esc(l.context||'Historical context is still under review. The champion model, rank names and combat ability are Concord’s game design.')+'</p><p class="fine">Concord’s artwork, rank names and mechanics are fictional game interpretations, not historical claims.</p>'+(sources.length?'<details><summary>Sources ('+sources.length+')</summary><ul>'+sources.map(s=>'<li><a href="'+esc(s.url)+'" target="_blank" rel="noopener noreferrer">'+esc(s.label)+'</a></li>').join('')+'</ul></details>':'')+'</section>';
 const img=$('record').querySelector('.portrait');img.addEventListener('error',()=>{if(img.src!==img.dataset.fallback){img.src=img.dataset.fallback}else{img.alt='Painting unavailable for this rank'}});
 modelGuard();if(mode==='model'&&allow3D)openModel();
}
async function openModel(){
 if(!allow3D)return;const ticket=++gen,r=chosen.ranks[star-1],box=$('preview'),portrait=$('record').querySelector('.portrait'),tools=$('record').querySelector('.viewtools');
 portrait.hidden=true;box.hidden=false;tools.hidden=false;$('record').querySelectorAll('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mode==='model')));
 try {const {createPreview}=await import('./preview.mjs');if(ticket!==gen||mode!=='model')return;viewer?.stop();viewer=createPreview(box);await viewer.load(r.model);if(ticket!==gen)return;const button=tools.querySelector('[data-view=motion]'),playing=viewer.state().playing;button.setAttribute('aria-pressed',String(playing));button.textContent=playing?'Idle':'Paused';}catch(e){if(ticket===gen){const status=box.querySelector('.preview-status');status.hidden=false;status.textContent='Model unavailable on this device. Use Painting.';tools.hidden=true;console.warn('Bestiary preview',e.message)}}
}
$('record').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.hasAttribute('data-story')){$('record').querySelector('.lore')?.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'});return}
 if(b.hasAttribute('data-back')){archive.dataset.detail='false';gen++;viewer?.stop();viewer=null;mode='painting';return}
 if(b.dataset.rank){const n=+b.dataset.rank;if(n===star)return;gen++;viewer?.stop();viewer=null;star=n;render();return}
 if(b.dataset.mode){const m=b.dataset.mode;if(m===mode||m==='model'&&!allow3D)return;mode=m;if(m==='model')openModel();else{gen++;viewer?.stop();viewer=null;render()}return}
 if(b.dataset.view&&viewer){if(b.dataset.view==='motion'){const playing=viewer.toggle();b.setAttribute('aria-pressed',String(playing));b.textContent=playing?'Idle':'Paused';}else viewer.control(b.dataset.view)}
});
addEventListener('pagehide',()=>{gen++;viewer?.stop();viewer=null});
list();if(catalogue.length)choose(catalogue.find(c=>!c.legendary)?.id||catalogue[0].id,false);
window.CONCORD_BESTIARY=()=>({counts,ids:catalogue.map(c=>c.id),chosen:chosen?.id,star,mode,filterCount:+$('count').textContent.split(' ')[0],allow3D,loreCount:Object.keys(lore).length,preview:viewer?.state()||null});
