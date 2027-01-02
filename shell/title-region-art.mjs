// Region-specific title landscapes. One decoded image per visited place;
// the sky/reflection plates share its URL and never create a WebGL context.
// Native Qurna is kept as the fallback until a complete image is presented.
const REGIONS={6:'qurna',7:'marib'}; // the others are carved places in the storm (shell/flood)
export function makeTitleRegionArt(title,onPresented=()=>{}){
  const stage=document.createElement('div');
  stage.id='titleRegionArt';stage.hidden=true;stage.setAttribute('aria-hidden','true');
  const point=title.querySelector('#titleArtwork');
  if(point)point.before(stage);else title.querySelector('#relief').after(stage);
  const style=document.createElement('link');style.rel='stylesheet';style.href=new URL('./title-region-art.css?v=east2',import.meta.url);
  const styled=new Promise(ok=>{style.addEventListener('load',()=>ok(true),{once:true});style.addEventListener('error',()=>ok(false),{once:true})});
  document.head.append(style);
  let selected=0,visible=0,settled=0,serial=0;
  const decoded=new Map();
  function forget(){
    stage.hidden=true;stage.classList.remove('presented');stage.removeAttribute('style');stage.replaceChildren();
    delete title.dataset.regionArt;delete title.dataset.regionSettled;delete document.body.dataset.titleRegion;
    visible=0;settled=0;
  }
  // Leaving a photograph for a carved place: it thins away over the storm, which is already sailing beneath it.
  function leave(){
    if(stage.hidden||!visible||matchMedia('(prefers-reduced-motion: reduce)').matches){forget();return;}
    visible=0;settled=0;delete title.dataset.regionArt;delete title.dataset.regionSettled;delete document.body.dataset.titleRegion;
    const own=serial;stage.style.transition='none';stage.style.opacity='1';
    // The storm was asleep: let it paint a picture or two before anything shows through.
    requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(()=>{
      if(own!==serial)return;
      void stage.offsetWidth;stage.style.transition='opacity 1.1s ease-in-out';stage.style.opacity='0';
      setTimeout(()=>{if(own===serial)forget();},1150);
    },60)));
  }
  function load(n){
    if(decoded.has(n))return decoded.get(n);
    const image=new Image();
    image.alt='';image.decoding='async';image.src=new URL('./title-regions/'+REGIONS[n]+'.webp',import.meta.url);
    const ready=image.decode().then(()=>image).catch(e=>{decoded.delete(n);throw e});
    decoded.set(n,ready);return ready;
  }
  function select(n){
    if(n===selected)return;
    selected=n;const own=++serial;
    // Keep the previous region visible while the next file decodes. Do not
    // expose the fallback engraving between two decoded landscapes.
    if(!REGIONS[n]){leave();return;}
    const hadImage=!stage.hidden&&!!stage.firstChild;
    if(!hadImage)forget();
    Promise.all([load(n),styled]).then(([base,hasStyle])=>{
      if(!hasStyle)throw new Error('Regional title style unavailable');
      if(own!==serial||selected!==n)return;
      const frame=document.createElement('div');frame.className='region-frame';
      base.className='region-landscape';frame.append(base);
      for(const kind of n===7?['sky','water','sluice']:['sky','water']){
        const mask=document.createElement('div');mask.className='region-'+kind;
        const img=base.cloneNode();img.className='region-moving';mask.append(img);frame.append(mask);
      }
      stage.replaceChildren(frame);
      title.dataset.regionArt=REGIONS[n];document.body.dataset.titleRegion=REGIONS[n];
      stage.dataset.region=REGIONS[n];stage.hidden=false;visible=n;
      // Two frames establish opacity 0 before the fade. Leave the native
      // scene underneath until the photograph really covers the viewport.
      requestAnimationFrame(()=>requestAnimationFrame(()=>{
        if(own!==serial)return;
        stage.classList.add('presented');
        const finish=()=>{
          if(own!==serial||visible!==n||settled===n)return;
          // Software GPUs may delay CSS transitions while the original
          // storm is rendering beneath. Force the already decoded new
          // image opaque before pausing the old renderer in that case.
          stage.style.transition='none';stage.style.opacity='1';
          settled=n;title.dataset.regionSettled=REGIONS[n];onPresented(n);
        };
        if(hadImage||matchMedia('(prefers-reduced-motion: reduce)').matches){finish();return;}
        stage.addEventListener('transitionend',finish,{once:true});
        setTimeout(finish,650);
      }));
    }).catch(()=>{if(own===serial){forget();selected=0;}});
  }
  return {select,ready:n=>settled===n};
}
