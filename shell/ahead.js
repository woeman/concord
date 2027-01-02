// Speculative requests remain browser-low-priority and never run code.
// A brief can be skipped: queue just a short batch at a time, never continue
// behind a newly started game, and always leave the native page in charge of art.
let listsPromise = null, brief = 0, cancel = ()=>{}; const asked = new Set();
const dry3d = ['concord/courts/ur-3d.js','concord/courts/ur-world.js','concord/courts/ur-spatial.js','concord/courts/ur-dry-room.js','concord/courts/ur-environment.js','concord/courts/ur-baked-materials.js','concord/courts/saga/film/ur.json'];
const skins=['ur','hasankeyf','hegra','susa','babylon','qurna','qurna','hegra','babylon','hegra'];
const filmNames={saga2:'birkleyn',saga3:'hegra',saga4:'susa'};
const ownLand={yem:['yemen'],jor:['jordan','dress'],syr:['palmyra'],isr:['israel','dress','tales']};
const compactCourt=['concord/courts/map.json'];
function regionAhead(game,place){
  if(game==='vassalia'&&ownLand[place.map]){const [folder,...extra]=ownLand[place.map];return ['map','look',...extra].map(f=>'concord/maps/'+folder+'/'+f+'.js');}
  if(game!=='agora')return [];
  const film=filmNames[place.mode];
  // Match only known import-map substitutions. Qurna and Concord’s four Sapphire encounters keep their
  // native courts; avoid guessing at a new film or warming somebody else's.
  if(film)return [...compactCourt,'concord/courts/'+film+'.js','concord/courts/place.js','concord/courts/motion-film.js','concord/courts/saga/film/'+film+'.json','concord/courts/saga/film/'+film+'.bin'];
  if(place.mode==='saga5')return [...compactCourt,'concord/courts/ishtar.js'];
  return compactCourt;
}
function regionSkin(f,place) {
  if(!f.startsWith('concord/look/ur/')||place.n===1||!skins[place.n-1])return f;
  const piece=f.split('/').at(-1);
  if(ownLand[place.map] && (piece==='panel.webp'||piece==='w-tile.webp'))return 'concord/maps/'+ownLand[place.map][0]+'/ui/'+piece;
  return 'concord/look/'+skins[place.n-1]+'/'+piece;
}
function weave(groups){
  const ordered=[], seen=new Set(), count=Math.max(0,...groups.map(g=>g.length));
  for(let i=0;i<count;i++)for(const g of groups)if(i<g.length&&!seen.has(g[i])){seen.add(g[i]);ordered.push(g[i]);}
  return ordered;
}
export function planAhead(lists,place,games,{ur3d=false,bounded=false}={}){
  const groups=games.map(game=>{
    const key=game+':'+{vassalia:place.map,agora:place.mode,yew:place.battle||'ishtar'}[game];
    const common=lists[game]||[], region=lists[key]||[];
    const native=common.find(f=>f.startsWith({vassalia:'Anatolia/',agora:'Agora/',yew:'yew/'}[game])&&/\.m?js$/.test(f));
    const specific=[...regionAhead(game,place),...region.filter(f=>/\.(m?js|json)$/.test(f)).slice(0,4)];
    // Put the page and a few startup scripts first; a selected court/land's
    // small dependencies then precede the long, old speculative asset list.
    let paths=[...new Set([...common.slice(0,4),...(native?[native]:[]),...specific,...common.slice(4),...region].map(f=>game==='agora'?regionSkin(f,place):f))];
    if(ur3d&&game==='agora'&&place.n===1&&place.mode==='saga'){
      paths=paths.filter(f=>!['concord/courts/ur.js','concord/courts/saga/film/ur.bin'].includes(f));
      paths=[...dry3d,...paths.filter(f=>!dry3d.includes(f))];
    }
    if(bounded){
      // The established Lite mode still warms only inexpensive dependencies;
      // distribute its 16 total hints between the participating games.
      paths=paths.filter(f=>/\.(m?js|json|woff2)$/.test(f));
    }
    return paths;
  });
  const paths=weave(groups);
  return bounded?paths.slice(0,16):paths;
}
const batchSize=16, gap=160;
const constrained=()=>navigator.connection?.saveData||/(^|-)2g$/.test(navigator.connection?.effectiveType||'');
export async function ahead(place,games,options={}){
  const id=++brief;cancel();
  const title=document.getElementById('title');
  if(constrained()||title?.hidden!==false)return;
  let stopped=false, observer=null;
  const stop=()=>{stopped=true;observer?.disconnect();};
  cancel=stop;
  // A brief skipped and then returned to Home must not resurrect its queue.
  if(typeof MutationObserver==='function'){
    observer=new MutationObserver(records=>{if(title.hidden||records.some(r=>r.oldValue===null))stop();});
    observer.observe(title,{attributes:true,attributeFilter:['hidden'],attributeOldValue:true});
  }
  const active=()=>!stopped&&id===brief&&!constrained()&&!title.hidden;
  try{
    listsPromise||=fetch(new URL('ahead.json',import.meta.url)).then(r=>{if(!r.ok)throw Error(r.status);return r.json();}).catch(error=>{listsPromise=null;throw error;});
    const lists=await listsPromise;
    if(!active()){stop();return;}
    const paths=planAhead(lists,place,games,options).filter(f=>!asked.has(f));
    let start=0;
    const next=()=>{
      if(!active()){stop();return;}
      for(const f of paths.slice(start,start+batchSize))if(!asked.has(f)){
        asked.add(f);document.head.append(Object.assign(document.createElement('link'),{rel:'prefetch',href:new URL('../../'+f,import.meta.url).href}));
      }
      start+=batchSize;
      if(start<paths.length)setTimeout(()=>{if(!active()){stop();return;}if(typeof requestIdleCallback==='function') requestIdleCallback(next);else next();},gap);
      else stop();
    };
    next();
  }catch{stop();/* Prefetch is optional; native loads never depend on it. */}
}
