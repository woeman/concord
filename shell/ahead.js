// Speculative requests remain browser-low-priority and never run code.
// For 3D Ur the old dry film is not needed; keep the wet room's normal load.
let lists = null; const asked = new Set();
const dry3d = ['concord/courts/ur-3d.js','concord/courts/ur-world.js','concord/courts/ur-spatial.js','concord/courts/ur-dry-room.js','concord/courts/ur-environment.js','concord/courts/ur-baked-materials.js','concord/courts/saga/film/ur.json'];
export function planAhead(lists,place,games,{ur3d=false,bounded=false}={}){
  const keys=[...games,...games.map(g=>g+':'+{vassalia:place.map,agora:place.mode,yew:place.battle||'ishtar'}[g])];
  let paths=[...new Set(keys.flatMap(k=>lists[k]||[]))];
  if(ur3d&&place.n===1&&place.mode==='saga'&&games.includes('agora')){
    paths=paths.filter(f=>!['concord/courts/ur.js','concord/courts/saga/film/ur.bin'].includes(f));
    paths=[...dry3d,...paths.filter(f=>!dry3d.includes(f))];
  }
  // Optional light-loading mode avoids speculative GLBs/images during the brief.
  // Warm only inexpensive executable/config dependencies (small bounded count).
  // The actual native entry fetches all art, at normal priority, as before.
  if(bounded)paths=paths.filter(f=>/\.(m?js|json|woff2)$/.test(f)).slice(0,16);
  return paths;
}
export async function ahead(place, games, options={}) {
  if (navigator.connection?.saveData || /(^|-)2g$/.test(navigator.connection?.effectiveType||'')) return;
  try { lists ||= await fetch(new URL('ahead.json', import.meta.url)).then(r => r.json()); } catch { return; }
  // If Begin happened while the list was coming down, do not race game loading.
  if(document.getElementById('title')?.hidden)return;
  for(const f of planAhead(lists,place,games,options))if(!asked.has(f)){
    asked.add(f);document.head.append(Object.assign(document.createElement('link'),{rel:'prefetch',href:new URL('../../'+f,import.meta.url).href}));
  }
}
