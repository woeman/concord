// Paired native Board fixed-time capture. Optional BASE_URL, CHROMIUM_PATH, ARTIFACTS and SPECIES.
const {chromium}=require('playwright'),assert=require('assert/strict'),fs=require('fs'),path=require('path');
(async()=>{let opts={headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader']};
 try{const {default:c}=await import('@sparticuz/chromium');opts={headless:true,executablePath:await c.executablePath(),args:[...c.args,'--enable-unsafe-swiftshader']}}catch{}
 if(process.env.CHROMIUM_PATH)opts.executablePath=process.env.CHROMIUM_PATH;
 const b=await chromium.launch(opts),dir=path.resolve(process.env.ARTIFACTS||'evidence'),base=process.env.BASE_URL||'http://127.0.0.1:8167/concord/duels/review.html';fs.mkdirSync(dir,{recursive:true});const results=[];
 try{for(const species of (process.env.SPECIES||'phoenix,eagle,bee').split(',')){
  let before;
  try{for(const after of [0,1]){
   const ctx=await b.newContext({viewport:{width:900,height:640},reducedMotion:'no-preference'}),p=await ctx.newPage(),tag=species+(after?'-after':'-before'),errors=[],bad=[];
   try{
    p.on('pageerror',e=>{console.log('PAGEERR',e.message);errors.push(e.message)});
    p.on('response',r=>{if(r.status()>=400&&/\.(glb|gltf|mjs|js)(\?|$)/.test(r.url()))bad.push([r.status(),r.url()])});
    await p.addInitScript(()=>localStorage.setItem('agora-quality','low'));
    await p.goto(base+'?fixed=1&species='+species+'&after='+after,{timeout:240000,waitUntil:'domcontentloaded'});
    await p.waitForFunction(()=>window.__duel?.ready,null,{timeout:180000});
    console.log('MODELS',tag,await p.evaluate(()=>window.__duel.models));
    await p.evaluate(()=>document.querySelector('#start').click());
    let q;for(let i=0;i<100;i++){q=await p.evaluate(()=>window.__step(1));if(q.strike||q.done)break;}
    if(!q?.strike)throw Error('No incoming melee strike');
    for(let i=0;i<9;i++){q=await p.evaluate(()=>window.__step(3,true));await p.screenshot({path:path.join(dir,tag+'-'+i+'.png'),timeout:90000});console.log('CAPTURE',tag,q.t)}
    for(let i=0;i<100&&!q.done;i++)q=await p.evaluate(()=>window.__step(20));
    const proof=await p.evaluate(()=>window.__duel);fs.writeFileSync(path.join(dir,tag+'.json'),JSON.stringify({proof,errors,bad},null,2));
    assert.equal(errors.length,0);assert.equal(bad.length,0);assert.ok(proof.done);if(after){assert.deepEqual(proof.trace,before.trace);assert.equal(proof.winner,before.winner);results.push({species,winner:proof.winner,steps:proof.trace.length,traceEqual:true})}else before=proof;
   }finally{await ctx.close()}
  }}catch(e){console.error(species,e);results.push({species,traceEqual:false,error:e.message})}
 }}finally{fs.writeFileSync(path.join(dir,'results.json'),JSON.stringify(results,null,2));await b.close()}
 if(results.some(r=>!r.traceEqual))process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});