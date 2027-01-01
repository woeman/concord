// Anzu belongs to the living sky, not a still picture over moving water.
// Flight is rendered from Agora's existing articulated Anzu rig. The small
// transparent motion asset adds no WebGL context, shader, model download, or
// simulation to Concord's existing title scene.
const skies=[
  {name:'Duskwake',tone:'dusk'},
  {name:'Stormflight',tone:'storm'},
  {name:'Embers over Ur',tone:'ember'}
];
const title=document.getElementById('title');
if(title){
  const link=document.createElement('link');link.rel='stylesheet';link.href=new URL('./title-art.css',import.meta.url);document.head.append(link);
  const stage=document.createElement('div');stage.id='titleArtwork';stage.hidden=true;stage.setAttribute('aria-hidden','true');(title.querySelector('#titleRegionArt')||title.querySelector('#relief')).after(stage);
  const veil=document.createElement('div');veil.className='anzu-weathered';stage.append(veil);
  const controls=document.createElement('div');controls.id='titleArtControls';controls.hidden=true;controls.setAttribute('role','group');controls.setAttribute('aria-label','Title sky');
  controls.innerHTML='<button type="button" data-art-next aria-label="Choose another sky atmosphere">Sky <span>1/3</span> <i aria-hidden="true">›</i></button><button type="button" data-art-live aria-pressed="true" aria-label="Show or hide Anzu">Anzu on</button>';
  title.append(controls);
  const next=controls.querySelector('[data-art-next]'),toggle=controls.querySelector('[data-art-live]'),count=next.querySelector('span');
  const motion=matchMedia('(prefers-reduced-motion: reduce)'),key='concord.title-art.tab-index';
  let i=-1,arrived=false,enabled=true,photo=null,lastSrc='',request=0;
  function previous(){try{const v=sessionStorage.getItem(key);return v===null?-1:Number(v)}catch{return -1}}
  function remember(n){try{sessionStorage.setItem(key,String(n))}catch{}}
  function openTitle(){return !title.hidden&&!title.dataset.scene}
  function release(){
    request++;if(photo){photo.removeAttribute('src');photo.remove();photo=null}lastSrc='';stage.hidden=true;
  }
  function present(){
    const filename=motion.matches?'anzu-sky-still.webp':'anzu-sky.webp',
      src=new URL('title-art/'+filename,import.meta.url).href;
    if(photo&&lastSrc===src)return;
    release();const own=request;
    photo=new Image();lastSrc=src;photo.alt='';photo.decoding='async';photo.fetchPriority='low';
    photo.width=320;photo.height=240;
    photo.onload=()=>{if(own===request&&openTitle()&&enabled&&!document.hidden){stage.hidden=false;stage.dataset.motion=motion.matches?'still':'rigged'}};
    photo.onerror=()=>{if(own===request){stage.hidden=true;stage.dataset.motion='unavailable'}};
    veil.append(photo);photo.src=src;
  }
  function select(n){
    i=n;remember(i);const sky=skies[i];
    count.textContent=(i+1)+'/'+skies.length;next.title=sky.name+' · next atmosphere';next.setAttribute('aria-label','Current sky: '+sky.name+'. Choose another atmosphere.');
    controls.dataset.variant=String(i+1);controls.dataset.artwork=sky.name;
    stage.dataset.artwork=sky.name;stage.dataset.tone=sky.tone;
  }
  function sync(){
    if(title.hidden){arrived=false;controls.hidden=true;release();return}
    if(!openTitle()){controls.hidden=true;release();return}
    if(!arrived){arrived=true;enabled=true;const prior=previous();select((Number.isInteger(prior)&&prior>=0&&prior<skies.length?prior+1:0)%skies.length)}
    controls.hidden=false;toggle.setAttribute('aria-pressed',String(enabled));toggle.textContent=enabled?'Anzu on':'Anzu off';
    if(enabled&&!document.hidden)present();else release();
  }
  next.onclick=()=>{select((i+1)%skies.length);sync()};
  toggle.onclick=()=>{enabled=!enabled;sync()};
  new MutationObserver(sync).observe(title,{attributes:true,attributeFilter:['hidden','data-scene']});
  document.addEventListener('visibilitychange',sync);
  motion.addEventListener?.('change',()=>{release();sync()});
  // Don't request decorative media for a player opening a saved table.
  let resuming=false;
  try{const id=location.hash.slice(1);resuming=/^[a-z0-9]{9,}$/.test(id)&&!!localStorage.getItem('concord.'+id)}catch{}
  if(!resuming)sync();
}
