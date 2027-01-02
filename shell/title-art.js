// Original, still photographic title compositions. No creature overlay, shader,
// animation loop, or additional renderer. Regional scenes are kept separately.
const ART=[
  {name:'After the rain',file:'after-rain.webp'},
  {name:'Violet dawn',file:'dawn.webp'}
];
export function makeTitleArt(title, onMode=()=>{}){
  const stage=document.createElement('div');
  stage.id='titleArtwork';stage.hidden=true;stage.setAttribute('aria-hidden','true');
  (title.querySelector('#titleRegionArt')||title.querySelector('#relief')).after(stage);
  const controls=document.createElement('div');
  controls.id='titleArtControls';controls.hidden=true;controls.setAttribute('role','group');controls.setAttribute('aria-label','Title artwork');
  controls.innerHTML='<button type="button" data-art-next>Art <span>1/2</span> <i aria-hidden="true">›</i></button><button type="button" data-art-live aria-pressed="false">Live scene</button>';
  title.append(controls);
  const next=controls.querySelector('[data-art-next]'),toggle=controls.querySelector('[data-art-live]');
  let selected=1,i=0,live=!matchMedia("(prefers-reduced-motion: reduce)").matches,current=null,serial=0,pending=-1;
  let direct=false;
  try{const id=location.hash.slice(1);direct=/^[a-z0-9]{9,}$/.test(id)&&!!localStorage.getItem('concord.'+id)}catch{}
  const active=n=>n===1&&!live&&!title.hidden;
  function clear(){serial++;pending=-1;current=null;stage.replaceChildren();delete stage.dataset.artwork}
  function sync(){
    const here=selected===1&&!title.hidden;
    if(title.hidden)direct=false;
    const showing=here&&!live&&!direct;
    controls.hidden=!here||!!title.dataset.scene||direct;
    stage.hidden=!showing;
    title.toggleAttribute('data-title-art-still',showing);
    next.querySelector('span').textContent=(i+1)+'/'+ART.length;
    next.title=ART[i].name;next.setAttribute('aria-label','Choose another title artwork: '+ART[i].name);
    toggle.textContent=live?'Still artwork':'Live scene';
    toggle.setAttribute('aria-pressed',String(live));
    if(!showing){clear();return}
    if(current===i||pending===i)return;
    const own=++serial;pending=i;
    const chosen=i;const img=new Image(1672,941);
    img.alt='';img.decoding='async';img.fetchPriority='high';
    img.onload=()=>{
      if(own!==serial||!active(selected))return;
      stage.replaceChildren(img);current=chosen;pending=-1;stage.dataset.artwork=ART[chosen].name;
    };
    img.onerror=()=>{if(own===serial){pending=-1;if(current===null)stage.dataset.artwork='Unavailable'}};
    img.src=new URL('title-scapes/'+ART[chosen].file,import.meta.url).href;
  }
  next.onclick=()=>{i=(i+1)%ART.length;live=false;sync();onMode()};
  toggle.onclick=()=>{live=!live;sync();onMode()};
  new MutationObserver(sync).observe(title,{attributes:true,attributeFilter:['hidden','data-scene']});
  return{active,select(n){selected=n;sync()}};
}
