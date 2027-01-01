// The shop's own art and click actions stay intact. On a Concord offer, show
// the actual traits used by its match (rather than the broad origin + first
// kind in Agora's default card). On touch the existing info button opens the
// game's full trait list; on keyboard the label and compact readout are alike.
export function offerTraits(D, cid) {
  const d = cid && D?.byId[cid];
  if (!d) return [];
  return [...new Set(D.traitsOf(d))].filter(k => D.TRAITS[k]).map(k => ({
    key: k, name: D.TRAITS[k].name, colour: D.TRAITS[k].col,
  }));
}

export function readoutPosition(r, w, h, vw, vh) {
  const gap = 8;
  const side = vw >= vh && r.left >= w + 2 * gap;
  let x = side ? r.left - w - gap : r.left + (r.width - w) / 2;
  let y = side ? r.top + (r.height - h) / 2 : r.top - h - gap;
  if (!side && y < gap) y = r.bottom + gap;
  return {
    left: Math.max(gap, Math.min(vw - w - gap, x)),
    top: Math.max(gap, Math.min(vh - h - gap, y)),
  };
}

function install(D, shop) {
  const sheet = Object.assign(document.createElement('link'), {
    rel: 'stylesheet', href: new URL('shop.css', import.meta.url).href,
  });
  sheet.dataset.uiStyle = '';
  document.head.append(sheet);

  const tooltip = Object.assign(document.createElement('aside'), {
    id: 'shopTraitReadout', hidden: true,
  });
  // The card and inspect button already announce every trait in their labels.
  // The visual helper should not announce that same content a second time.
  tooltip.setAttribute('aria-hidden', 'true');
  document.body.append(tooltip);

  const match = () => window.CONCORD?.match?.();
  const slot = target => {
    const host = target?.closest?.('.offer-case,.card[data-i],.offer-info[data-i]');
    const card = host?.matches('.card[data-i]') ? host
      : (host?.closest('.offer-case') || host)?.querySelector('.card[data-i]');
    if (!card || !shop.contains(card)) return null;
    const g = match(), cid = g?.players[0]?.shop?.[Number(card.dataset.i)];
    if (!cid || !D.byId[cid] || g.setup?.lesson) return null;
    const traits = offerTraits(D, cid);
    return traits.length ? { card, cid, d: D.byId[cid], traits } : null;
  };

  let showing = null, dismissed = null;
  const offerKey = s => s.card.dataset.i + ':' + s.cid;
  function hide() { showing = null; tooltip.hidden = true; }
  function place() {
    if (!showing?.card.isConnected || !shop.getClientRects().length) return hide();
    const pos = readoutPosition(showing.card.getBoundingClientRect(),
      tooltip.offsetWidth, tooltip.offsetHeight, innerWidth, innerHeight);
    tooltip.style.left = pos.left + 'px';
    tooltip.style.top = pos.top + 'px';
  }
  function show(target) {
    const s = slot(target);
    if (!s || !s.card.getClientRects().length) return hide();
    if (dismissed === offerKey(s)) return hide();
    dismissed = null;
    if (showing?.card === s.card && showing.cid === s.cid) return;
    const title = Object.assign(document.createElement('strong'), { textContent: s.d.name });
    const row = Object.assign(document.createElement('div'), { className: 'shop-trait-names' });
    for (const trait of s.traits) {
      const tag = Object.assign(document.createElement('span'), { textContent: trait.name });
      if (/^#[0-9a-f]{3,8}$/i.test(trait.colour || '')) tag.style.setProperty('--trait-ink', trait.colour);
      row.append(tag);
    }
    tooltip.replaceChildren(title, row);
    showing = s; tooltip.hidden = false; place();
  }
  function decorate() {
    for (const card of shop.querySelectorAll('.card[data-i]')) {
      const s = slot(card);
      if (!s) continue;
      const list = s.traits.map(t => t.name).join(' · ');
      // The last text node is the current price, even when the old one is struck out.
      const price = card.querySelector('.pr')?.lastChild?.textContent.trim();
      card.setAttribute('aria-label', [s.d.name, price && price + ' gold', 'Traits: ' + list].filter(Boolean).join(' · '));
      // Flat presentation already has an origin row. Replace its incomplete list
      // rather than inserting another row or moving the card's artwork.
      card.removeAttribute('title');
      const origin = card.querySelector('.origin');
      if (origin) { origin.textContent = list; origin.dataset.shopTraits = ''; }
      const info = card.closest('.offer-case')?.querySelector('.offer-info');
      if (info) info.setAttribute('aria-label', 'Inspect ' + s.d.name + ' without recruiting · Traits: ' + list);
    }
  }
  // Agora's native outcome readout is transient, and its recap label is
  // hidden by the compact layout. Keep the real last-fight result readable
  // above the existing Fight action; never infer or change combat results.
  const bar = document.getElementById('shopbar');
  function lastResult() {
    const g = match(), b = bar?.querySelector('[data-a="fight"]');
    if (!b || !g || g.setup?.lesson) return;
    const result = g.report?.result, text = b.querySelector('.concord-fight-action')?.textContent || b.textContent.trim();
    if (g.over || !['Victory','Defeat','Draw'].includes(result) || !/^Fight/i.test(text)) return;
    if (b.querySelector('.concord-last-result')?.textContent === result) return;
    const badge = Object.assign(document.createElement('span'),{className:'concord-last-result',textContent:result});
    badge.dataset.result = result;
    const action = Object.assign(document.createElement('span'),{className:'concord-fight-action',textContent:text});
    b.replaceChildren(badge,action);
    b.setAttribute('aria-label', 'Last fight: ' + result + '. ' + text);
  }
  if (bar) {
    const results = new MutationObserver(() => { lastResult(); results.takeRecords(); });
    results.observe(bar, {childList:true}); lastResult();
  }

  const resultBox = document.getElementById('box');
  function finalResult() {
    const g = match(), page = resultBox?.querySelector('.chronicle,.res');
    if (!g?.over || g.setup?.lesson || !page || page.querySelector('.concord-match-outcome')) return;
    const label = Object.assign(document.createElement('p'), {className:'concord-match-outcome',textContent:g.over.won ? 'Victory' : 'Defeat'});
    label.dataset.won = !!g.over.won; label.setAttribute('role','status');
    page.prepend(label);
  }
  if (resultBox) { const final = new MutationObserver(() => {finalResult(); final.takeRecords();}); final.observe(resultBox,{childList:true}); finalResult(); }

  const change = new MutationObserver(() => { hide(); decorate(); });
  change.observe(shop, { childList: true });
  decorate();

  // Delegate instead of binding individual cards, which Agora redraws whenever
  // its shop changes. A disabled card can still be previewed via its wrapper.
  shop.addEventListener('pointerover', e => {
    if (e.pointerType !== 'touch' && !e.buttons) show(e.target);
  });
  shop.addEventListener('pointermove', e => {
    if (e.pointerType !== 'touch' && !e.buttons) show(e.target);
  });
  shop.addEventListener('pointerleave', hide);
  shop.addEventListener('pointerdown', hide);
  shop.addEventListener('focusin', e => {
    // Touch taps already recruit or open the existing inspect dialog.
    if (e.target.matches(':focus-visible')) show(e.target);
  });
  shop.addEventListener('focusout', e => {
    if (!shop.contains(e.relatedTarget)) hide();
  });
  // Capture before Agora's ordinary Escape handler redraws all shop cards.
  // The stable slot+champion key survives that redraw; re-enter only after
  // the pointer moves away or previews a different offer.
  addEventListener('keydown', e => {
    if (e.key === 'Escape' && showing) { dismissed = offerKey(showing); hide(); }
  }, true);
  addEventListener('pointermove', e => {
    if (e.pointerType === 'touch') return;
    const next = slot(e.target);
    if (!next) { dismissed = null; hide(); }
    else if (dismissed && dismissed !== offerKey(next)) dismissed = null;
  }, true);
  addEventListener('blur', hide);
  addEventListener('resize', hide);
  addEventListener('scroll', hide, true);
  // No extra click, recruit or reroll handler: those still belong to Agora.
}

if (typeof document !== 'undefined' && window.CONCORD && document.getElementById('shop')) {
  // Use the very same import-map-resolved data that list.mjs and Agora use.
  // Sumer/Babylon and the live class replacements are therefore not guessed
  // from card text or encoded in a second table.
  import(new URL('../js/data.js', document.baseURI)).then(D => install(D, document.getElementById('shop')))
    .catch(e => console.warn('Concord: shop trait readout unavailable', e));
}

import "./odds.mjs";
