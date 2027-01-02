// Original presentation layer for linked Agora only. No input, rules, RNG,
// saved preferences or runtime layout code is changed. Keep the user's native
// and light shared-material selections intact.
if(typeof document!=='undefined'&&window.CONCORD?.game==='agora'){
  const sheet=Object.assign(document.createElement('link'),{rel:'stylesheet',href:new URL('./atelier.css?v=councilcraft1',import.meta.url).href});
  sheet.dataset.uiStyle='';document.head.append(sheet);
  document.documentElement.dataset.concordAtelier='';
}
