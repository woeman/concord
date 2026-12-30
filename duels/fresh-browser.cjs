// Fresh linked Agora entry smoke. Use an authorized same-origin local
// checkout/server of the exact Concord candidate and sibling Agora.
const {chromium}=require('playwright'),assert=require('assert/strict'),fs=require('fs');
(async()=>{
 let options={headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader']};
 try{const {default:c}=await import('@sparticuz/chromium');options={headless:true,executablePath:await c.executablePath(),args:[...c.args,'--enable-unsafe-swiftshader']}}catch{}
 if(process.env.CHROMIUM_PATH)options.executablePath=process.env.CHROMIUM_PATH;
 const b=await chromium.launch(options),p=await b.newPage({viewport:{width:390,height:780},deviceScaleFactor:1,reducedMotion:'no-preference'}),errors=[],bad=[];
 const dir=process.env.ARTIFACTS||'fresh-evidence';fs.mkdirSync(dir,{recursive:true});
 try{
  p.on('pageerror',e=>{errors.push(e.message);console.log('PAGEERR',e.message)});
  p.on('response',r=>{if(r.status()>=400&&/\.(mjs|js|glb)(\?|$)/.test(r.url()))bad.push([r.status(),r.url()])});
  await p.route(/\.(mp3|wav|ogg|m4a)(\?|$)/i,r=>r.abort()); // silent visual QA; do not request music/audio
  await p.addInitScript(()=>{localStorage.setItem('agora-quality','low');localStorage.setItem('agora-calm','0')});
  const flat=process.env.FLAT==='1',base=process.env.BASE_URL||'http://127.0.0.1:8177/concord/play/';
  await p.goto(base+'?game=agora&mode=saga&s=freewinged-private-round-smoke&duels=1&seed=99'+(flat?'&flat=1':''),{waitUntil:'domcontentloaded',timeout:240000});
  await p.getByRole('button',{name:'Begin',exact:true}).waitFor({timeout:180000});await p.getByRole('button',{name:'Begin',exact:true}).click();
  await p.getByRole('button',{name:/Invite Ibn Sina/i}).waitFor({timeout:90000});await p.getByRole('button',{name:/Invite Ibn Sina/i}).click();
  const got=p.getByRole('button',{name:'Got it',exact:true});if(await got.isVisible())await got.click();
  await p.waitForFunction(()=>window.CONCORD?.match?.()?.players?.[0],null,{timeout:90000});
  const initial=await p.evaluate(()=>({round:window.CONCORD.match().round,board:window.CONCORD.match().players[0].board,canvas:!!document.querySelector('#gl3')}));
  const fps=await p.evaluate(()=>new Promise(resolve=>{const first=performance.now(),times=[];let last=first;function tick(t){times.push(t-last);last=t;if(t-first>=3000)resolve({frames:times.length,wallMs:t-first,rafFps:1000*times.length/(t-first),maxFrameMs:Math.max(...times)});else requestAnimationFrame(tick)}requestAnimationFrame(tick)}));
  await p.screenshot({path:dir+'/round1.png',timeout:90000});
  await p.locator('[data-a=fight]').click({timeout:90000});const skip=p.getByRole('button',{name:'Skip',exact:true});await skip.waitFor({timeout:90000});await skip.click();
  await p.waitForFunction(()=>window.CONCORD.match().round>1,null,{timeout:120000});
  const final=await p.evaluate(()=>({round:window.CONCORD.match().round,board:window.CONCORD.match().players[0].board,canvas:!!document.querySelector('#gl3')}));
  await p.screenshot({path:dir+'/round2.png',timeout:90000});
  fs.writeFileSync(dir+'/qa.json',JSON.stringify({flat,initial,fps,final,errors,bad},null,2));assert.equal(errors.length,0);assert.ok(final.round>1);console.log('ROUND2',final,'SOFTWARE BROWSER RAF',fps);
 }catch(e){console.error(e);fs.writeFileSync(dir+'/failed.json',JSON.stringify({error:e.message,errors,bad},null,2));process.exitCode=1;}
 finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});