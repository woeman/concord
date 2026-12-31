// Three approved paintings of Anzu, a still artwork on arrival, not a slideshow.
// Keep the native relief/water/camera running exactly as before. The only
// remembered value is this tab's presentation index (not a saved game or theme).
const works=[
  {name:'Duskwake',file:'duskwake.webp'},
  {name:'Stormflight',file:'stormflight.webp'},
  {name:'Embers over Ur',file:'embers-over-ur.webp'}
];
const title=document.getElementById('title');
if(title){
  const link=document.createElement('link');link.rel='stylesheet';link.href=new URL('./title-art.css',import.meta.url);document.head.append(link);
  const stage=document.createElement('div');stage.id='titleArtwork';stage.hidden=true;stage.setAttribute('aria-hidden','true');title.querySelector('#relief').after(stage);
  const controls=document.createElement('div');controls.id='titleArtControls';controls.hidden=true;controls.setAttribute('role','group');controls.setAttribute('aria-label','Title artwork');
  controls.innerHTML='<button type="button" data-art-next aria-label="Choose another title artwork">Art <span>1/3</span> <i aria-hidden="true">›</i></button><button type="button" data-art-live aria-pressed="false" aria-label="Show the live title scene">Live scene</button>';
  title.append(controls);
  const next=controls.querySelector('[data-art-next]'),live=controls.querySelector('[data-art-live]'),count=next.querySelector('span');
  const key='concord.title-art.tab-index';
  let i=-1,request=0,arrived=false,showLive=false,ready=false;
  function previous(){try{const v=sessionStorage.getItem(key);return v===null?-1:Number(v)}catch{return -1}}
  function remember(n){try{sessionStorage.setItem(key,String(n))}catch{}}
  function openTitle(){return !title.hidden&&!title.dataset.scene}
  function sync(){
    if(title.hidden){arrived=false;controls.hidden=true;stage.hidden=true;return}
    if(!openTitle()){controls.hidden=true;stage.hidden=true;return}
    if(!arrived){arrived=true;showLive=false;const prior=previous();select((Number.isInteger(prior)&&prior>=0&&prior<works.length?prior+1:0)%works.length)}
    controls.hidden=false;stage.hidden=showLive||!ready;
    live.setAttribute('aria-pressed',String(showLive));
  }
  function select(n){
    const own=++request; i=n;remember(i);showLive=false;
    const w=works[i];count.textContent=(i+1)+'/'+works.length;next.title=w.name+' · next artwork';next.setAttribute('aria-label','Current artwork: '+w.name+'. Choose another title artwork.');
    controls.dataset.variant=String(i+1); controls.dataset.artwork=w.name;
    const image=new Image();image.alt='';image.decoding='async';image.fetchPriority='high';image.width=1254;image.height=1254;image.src=new URL('title-art/'+w.file,import.meta.url);
    image.decode().then(()=>{
      if(own!==request)return;
      stage.replaceChildren(image);stage.dataset.artwork=w.name;ready=true;
      stage.hidden=!openTitle()||showLive;
    }).catch(()=>{
      if(own!==request)return;
      ready=false;stage.hidden=true; // native scene remains usable if the selected image is unavailable
    });
  }
  next.onclick=()=>{select((i+1)%works.length);sync()};
  live.onclick=()=>{showLive=!showLive;sync()};
  new MutationObserver(sync).observe(title,{attributes:true,attributeFilter:['hidden','data-scene']});
  // Opening an existing saved table may briefly expose the title before shell.js
  // settles. Don't spend a network request on a title the player isn't visiting.
  let resuming=false;
  try{const id=location.hash.slice(1);resuming=/^[a-z0-9]{9,}$/.test(id)&&!!localStorage.getItem('concord.'+id)}catch{}
  if(!resuming)sync();
}
