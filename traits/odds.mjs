// Read only: use exact imported native shop tables, roster and shared pool.
// Never consume the match RNG or modify a save. The existing treasury button
// opens its own native ledger: the optional stock detail is added there.
export const nearestTier = (tier, totals) => [0,-1,1,-2,2,-3,3,-4,4].map(d=>tier+d).find(i=>i>=1&&i<=5&&totals[i]>0) ?? null;
export function stockView(D,R,Copies,Dragon,G,p=R.you(G)) {
  const lvl=Math.max(1,Math.min(D.MAXLVL,p.lvl)), nominal=D.LVL_ODDS[lvl].slice();
  const own=p.shop||[], base=(d)=>Copies.COPIES[d.cost];
  const free=id=>Math.max(0,G.pool[id]||0);
  const row=d=>({id:d.id,name:d.name,cost:d.cost,limit:base(d),free:free(d.id),afterReturn:Math.min(base(d),free(d.id)+own.filter(id=>id===d.id).length)});
  const roster=R.shopList(G).map(row).sort((a,b)=>a.cost-b.cost||a.name.localeCompare(b.name));
  const totals=[0,0,0,0,0,0]; for(const d of roster)totals[d.cost]+=d.afterReturn;
  const eligible=R.eggList(G).filter(d=>p.bot?p.egg===d.id:!!G.eggs?.[d.id]?.done).map(row);
  const dragonPotential=eligible.some(d=>d.afterReturn>0) ? 100*(Dragon.DRAGON_ODDS[lvl]||0) : 0;
  const fallback=nominal.flatMap((v,i)=>v&&nearestTier(i+1,totals)!==i+1 ? [{from:i+1,to:nearestTier(i+1,totals)}]:[]);
  return {lvl,nominal,roster,totals,eligible,dragonPotential,fallback,offers:own.map(id=>id&&D.byId[id]?row(D.byId[id]):null),seats:G.players.filter(p=>p.hp>0).length,hasCarry:G.players.some(x=>x.carry||x.entered)};
}
const e=(tag,cls,txt)=>Object.assign(document.createElement(tag),{className:cls||'',textContent:txt||''});
export function installOdds(D,R,P,Dragon,shop){
  const game=document.getElementById('game'),bar=document.getElementById('shopbar'),box=document.getElementById('box');if(!game||!bar||!box)return;
  const style=Object.assign(document.createElement('link'),{rel:'stylesheet',href:new URL('odds.css',import.meta.url).href}); style.dataset.uiStyle='';document.head.append(style);
  const strip=e('div','concord-odds');strip.id='concordShopOdds';strip.setAttribute('aria-label','Shop base cost odds');strip.hidden=true;shop.before(strip);
  let key='';
  const view=()=>{const G=window.CONCORD?.match?.();return G&&!G.over&&!G.descent&&!G.setup?.lesson&&G.pool&&G.players?.length?stockView(D,R,P,Dragon,G):null;};
  function update(){const v=view();if(!v){strip.hidden=true;game.removeAttribute('data-concord-odds');return;}strip.hidden=false; game.dataset.concordOdds='';
    const s=JSON.stringify([v.lvl,v.nominal,v.dragonPotential]);if(s!==key){key=s;const head=e('b','odds-head',`Lv ${v.lvl} · base odds %`),row=e('div','odds-row');
      for(const [i,n] of v.nominal.entries()){const k=e('span','odds-cell');k.dataset.tier=i+1;k.append(e('small','',String(i+1)),e('strong','',String(n)));k.setAttribute('aria-label',`Cost ${i+1}: ${n}% base probability`);row.append(k);}strip.replaceChildren(head,row);
      strip.setAttribute('aria-label',`Level ${v.lvl} base regular shop odds: ${v.nominal.map((n,i)=>`cost ${i+1}, ${n}%`).join('; ')}. Treasury has pool stock and dragon details.`);
    }
    const gold=bar.querySelector('[data-a=economy]');if(gold)gold.title='Treasury, base shop odds and shared pool stock';
    for(const card of shop.querySelectorAll('.card[data-i]')){const d=v.offers[+card.dataset.i];if(!d)continue;card.dataset.concordStock=`${d.free}/${d.limit}`;card.dataset.concordScarce=String(d.free<=Math.ceil(d.limit/5));const note=` · Shared stock: ${d.free} of ${d.limit} free (this offer reserved)`;const label=card.getAttribute('aria-label');if(label&&!label.includes('Shared stock:'))card.setAttribute('aria-label',label+note);}
  }
  function ledger(){const v=view();if(!v)return;
    // The native offer viewer identifies the visible ordinal, not the raw slot.
    const look=box.querySelector('.shop-look');
    if(look&&!look.querySelector('.concord-offer-stock')){const ordinal=Number(/Offer (\d+) of/.exec(look.querySelector('.browse strong')?.textContent||'')?.[1]),offer=v.offers.filter(Boolean)[ordinal-1];if(offer){const note=e('p','concord-offer-stock',`${offer.free}/${offer.limit} free in shared stock · this offer is already reserved`);note.dataset.scarce=String(offer.free<=Math.ceil(offer.limit/5));look.querySelector('.browse')?.after(note);}}
    const h=box.querySelector(':scope > h2');if(!h?.textContent.startsWith('Treasury')||box.querySelector('.concord-stock-ledger'))return;
    const panel=e('section','concord-stock-ledger');const detail=e('details','concord-stock-detail');detail.append(e('summary','','Shared champion pool · '+v.seats+' active seats'));
    detail.append(e('p','stock-note','Free copies now exclude all reserved shops and held armies. Your unbought offers return to the pool when you roll. A purchase keeps an already reserved copy. Stars hold 1, 3 or 9 copies.'));
    const odds=e('p','stock-note','Base odds are per regular slot; the game draws champions weighted by free copies. An empty tier redirects to the nearest stocked cost (lower first on a tie).');detail.append(odds);
    if(v.hasCarry)detail.append(e('p','stock-note','Carried Saga guests can arrive outside ordinary stock limits. The free counts shown remain the actual rollable stock.'));
    if(v.dragonPotential)detail.append(e('p','stock-note',`Your eligible hatched dragons can replace a regular slot (${v.dragonPotential}% at this level if copies remain).`));else if(v.eligible.length)detail.append(e('p','stock-note','Hatched dragons enter the shop from level 7, if copies remain.'));
    if(v.fallback.length)detail.append(e('p','stock-warning','After returning your current offers: '+v.fallback.map(x=>`Cost ${x.from} → ${x.to==null?'empty slot':x.to}`).join('; ')+'. Stock changes as each slot is dealt.'));
    for(let cost=1;cost<=5;cost++){const group=e('div','stock-group');group.append(e('b','',`Cost ${cost} · ${P.COPIES[cost]} per champion`));const rows=v.roster.filter(d=>d.cost===cost);if(!rows.length)group.append(e('small','','No champions in this match'));for(const d of rows){const r=e('div','stock-row');r.append(e('span','',d.name),e('strong','',`${d.free}/${d.limit} free`));r.dataset.scarce=String(d.free<=Math.ceil(d.limit/5));group.append(r);}detail.append(group);}
    if(v.eligible.length){const group=e('div','stock-group');group.append(e('b','','Your eligible dragons · 3 each'));for(const d of v.eligible){const r=e('div','stock-row');r.append(e('span','',d.name),e('strong','',`${d.free}/${d.limit} free`));group.append(r);}detail.append(group);}
    panel.append(detail);h.after(panel);
  }
  const change=new MutationObserver(()=>{update();change.takeRecords()});change.observe(shop,{childList:true});change.observe(bar,{childList:true});
  const modal=new MutationObserver(()=>{ledger();modal.takeRecords()});modal.observe(box,{childList:true});update();
}
if(typeof document!=='undefined'&&window.CONCORD&&document.getElementById('shop')){
  const at=f=>import(new URL(f,document.baseURI));
  Promise.all(['../js/data.js','js/agora/rules.js','../js/pool.js','../js/dragons.js'].map(at)).then(([D,R,P,Dragon])=>installOdds(D,R,P,Dragon,document.getElementById('shop'))).catch(err=>console.warn('Concord: shop odds unavailable',err));
}
