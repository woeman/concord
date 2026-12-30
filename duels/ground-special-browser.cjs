// Real browser gate, separate from the source-only fixture.
// Run against a same-origin local branch server: node duels/browser.cjs
// Optional: BASE_URL, CHROMIUM_PATH, ARTIFACTS. For headless Chromium with
// SwiftShader, a cloud installation of playwright and @sparticuz/chromium
// can be used; no dependency or external service is contacted here.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const base=process.env.BASE_URL||'http://127.0.0.1:8137/concord/duels/ground-special-review.html';
const artifacts=process.env.ARTIFACTS||'duel-evidence';
fs.mkdirSync(artifacts,{recursive:true});
(async()=>{
  let opts={headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader']};
  if(process.env.CHROMIUM_PATH)opts.executablePath=process.env.CHROMIUM_PATH;
  else try{const {default:c}=await import('@sparticuz/chromium');opts={headless:true,executablePath:await c.executablePath(),args:[...c.args,'--enable-unsafe-swiftshader']};}catch{}
  const b=await chromium.launch(opts);
  try{
    for(const species of ['ziz','fountaincat','ibex']){
      let before,after;
      for(const candidate of [0,1]){
        const ctx=await b.newContext({viewport:{width:+process.env.WIDTH||1200,height:+process.env.HEIGHT||780},deviceScaleFactor:1,reducedMotion:'no-preference'});
        const p=await ctx.newPage(),errors=[],bad=[];
        p.on('pageerror',e=>errors.push(e.message));
        p.on('response',r=>{if(r.status()>=400&&/\.(glb|gltf|mjs|js)(\?|$)/.test(r.url()))bad.push([r.status(),r.url()]);});
        const tag=species+(candidate?'-after':'-before');
        console.log('Open',tag);
        await p.goto(base+'?species='+species+'&after='+candidate,{waitUntil:'domcontentloaded',timeout:90000});
        await p.waitForFunction(()=>window.__duel?.ready,null,{timeout:180000});
        const models=await p.evaluate(()=>window.__duel.models);
        assert.ok(Object.values(models).every(m=>m==='ok'),'Missing actual model');
        await p.locator('#start').click();
        // Actual hit in the deterministic trace, not a fake timer or mock
        // image. Save samples before and just after the first and second hit.
        await p.waitForFunction(()=>window.__duel?.trace.some(s=>s.events.some(e=>e.t==='atk'&&!e.ranged)),null,{timeout:60000});
        const strike=await p.evaluate(()=>window.__duel.trace.find(s=>s.events.some(e=>e.t==='atk'&&!e.ranged)).t);
        let lastShot=0;
        for(const off of [.10,.37,.68,1.0]){
          await p.waitForFunction(t=>window.__duel?.done||window.__duel?.trace.at(-1)?.t>=t,strike+off,{timeout:60000});
          // Time-stamp file metadata since capture itself may wait on a GPU.
          const at=await p.evaluate(()=>window.__duel.trace.at(-1)?.t);
          if(at!==lastShot){await p.screenshot({path:path.join(artifacts,tag+'-'+at.toFixed(2)+'.png')});lastShot=at;}
        }
        await p.waitForFunction(()=>window.__duel?.done,null,{timeout:180000});
        const proof=await p.evaluate(()=>window.__duel);
        fs.writeFileSync(path.join(artifacts,tag+'.json'),JSON.stringify({proof,errors,bad},null,2));
        if(!candidate)before=proof;else after=proof;
        console.log(tag,'winner',proof.winner,'events',proof.trace.length,'models',models,'page errors',errors,'asset errors',bad);
        assert.equal(errors.length,0,'Browser error');
        assert.equal(bad.length,0,'JS/model response failed');
        await ctx.close();
      }
      assert.equal(after.winner,before.winner);
      assert.deepEqual(after.trace,before.trace,'Simulation output changed');
      const maxJump=proof=>{
        let peak=0,last=null;
        for(const s of proof.samples){
          const r=s.figs.find(f=>f.cid===species);
          if(!r||r.dead){last=null;continue;}
          if(last)peak=Math.max(peak,Math.hypot(r.x-last.x,r.y-last.y,r.z-last.z));
          last=r;
        }
        return peak;
      };
      console.log(species,'identical deterministic trace; observed peak inter-sample travel',maxJump(before),maxJump(after));
    }
  }finally{await b.close();}
})().catch(e=>{console.error(e);process.exit(1);});
