const {chromium}=require('playwright'),assert=require('assert/strict'),fs=require('fs');fs.mkdirSync('evidence',{recursive:true});
(async()=>{const {default:c}=await import('@sparticuz/chromium');const b=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||await c.executablePath(),args:[...c.args,'--enable-unsafe-swiftshader'],headless:true});try{
for(const species of (process.env.SPECIES||'ziz,fountaincat,ibex').split(',')){let before;
for(const after of [0,1]){
 const ctx=await b.newContext({viewport:{width:720,height:520},reducedMotion:'no-preference'}),p=await ctx.newPage(),tag=species+(after?'-after':'-before'),errors=[],bad=[];
 p.on('pageerror',e=>{console.log('PAGEERR',e.message);errors.push(e.message)});
 p.on('response',r=>{if(r.status()>=400&&/\.(glb|gltf|mjs|js)(\?|$)/.test(r.url()))bad.push([r.status(),r.url()]);});
 await p.addInitScript(()=>localStorage.setItem('agora-quality','low'));
 console.log('OPEN',tag);await p.goto('http://127.0.0.1:8177/concord/duels/ground-special-fixed-review.html?species='+species+'&after='+after,{timeout:180000,waitUntil:'domcontentloaded'});
 await p.waitForFunction(()=>window.__duel?.ready,null,{timeout:180000});
 console.log('MODELS',tag,await p.evaluate(()=>window.__duel.models));await p.evaluate(()=>document.querySelector('#start').click());
 console.log('STARTED',tag);let q;for(let i=0;i<200;i++){q=await p.evaluate(()=>window.__step(1));if(q.strike||q.done)break;}
 console.log('STRIKE',tag,q);if(!q?.strike)throw Error('No attack');
 for(let i=0;i<6;i++){q=await p.evaluate(()=>window.__step(2,true));await p.screenshot({path:'evidence/'+tag+'-'+String(i).padStart(2,'0')+'.png',timeout:90000});}
 console.log('CAPTURED',tag,q.t);
 await p.setViewportSize({width:390,height:844});
 const fps=await p.evaluate(()=>window.__fps());console.log('SOFTWARE draw time ms, no physical device',fps);
 for(let i=0;i<100&&!q.done;i++)q=await p.evaluate(()=>window.__step(20));
 const proof=await p.evaluate(()=>window.__duel);fs.writeFileSync('evidence/'+tag+'.json',JSON.stringify({proof,errors,bad,fps},null,2));
 assert.equal(errors.length,0);assert.ok(proof.done);if(after){assert.deepEqual(proof.trace,before.trace);assert.equal(proof.winner,before.winner);console.log('MATCH',species,proof.winner,proof.trace.length)}else before=proof;
 await ctx.close();
}
}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exit(1)});
