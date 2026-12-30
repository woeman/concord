const {chromium}=require('/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),assert=require('assert/strict'),crypto=require('crypto'),path=require('path');
(async()=>{
const {default:c}=await import('/workspace/scratch/428c8b4728a3/concord-ui-test/node_modules/@sparticuz/chromium/build/index.js');
const browser=await chromium.launch({executablePath:await c.executablePath(),args:[...c.args,'--enable-unsafe-swiftshader'],headless:true,proxy:process.env.HTTPS_PROXY?{server:process.env.HTTPS_PROXY}:undefined});
let summary=fs.existsSync('summary.json')?JSON.parse(fs.readFileSync('summary.json','utf8')):{};
try{for(const cid of (process.argv[2]?[process.argv[2]]:['ziz','fountaincat','ibex'])){
 if(summary[cid]?.pass)continue;
 const rank=cid==='fountaincat'?3:2,reports={};
 if(process.env.REUSE_BEFORE==='1'&&fs.existsSync('evidence/'+cid+'-before.json'))reports.before=JSON.parse(fs.readFileSync('evidence/'+cid+'-before.json','utf8'));
 for(const variant of reports.before?['after']:['before','after']){
  const after=variant==='after',tag=cid+'-'+variant;
  const ctx=await browser.newContext({viewport:{width:390,height:844},ignoreHTTPSErrors:true}),p=await ctx.newPage(),errors=[],failed=[],responses=[],routes=[];
  p.on('pageerror',e=>{errors.push(e.message);console.log('PAGEERR',tag,e.message)});p.on('requestfailed',r=>failed.push({url:r.url(),why:r.failure()?.errorText}));p.on('response',r=>{if(r.status()>=400)responses.push({url:r.url(),status:r.status()})});
  const fulfill=(r,file)=>{const body=fs.readFileSync(file);routes.push({file,sha:crypto.createHash('sha256').update(body).digest('hex')});return r.fulfill({status:200,contentType:'text/javascript',body})};
  await p.route('**/concord/play/door.js*',r=>fulfill(r,after?'door-candidate.js':'door-original.js'));
  if(after)await p.route('**/concord/duels/*.mjs*',r=>fulfill(r,'duels/'+path.basename(new URL(r.request().url()).pathname)));
  try{
   await p.goto('https://woeman.github.io/concord/play/?game=agora&mode=saga&s=ground-special-entry-final-'+cid+'&seed=99&tut=0'+(after?'&duels=1':''),{waitUntil:'domcontentloaded',timeout:120000});console.log('NAV',tag,p.url());
   await p.getByRole('button',{name:'Begin',exact:true}).click({timeout:120000});await p.getByRole('button',{name:/Invite Ibn Sina/i}).click({timeout:90000});await p.waitForTimeout(800);const got=p.getByRole('button',{name:'Got it',exact:true});if(await got.isVisible())await got.click();
   const initial=await p.evaluate(async({cid,rank,after})=>{
    const G=CONCORD.match(),D=await import('/concord/origins/ten/data.js'),Mapped=(await import('/Agora/bestiary/js/board.js')).Board;
    const live=await (await import('/Agora/bestiary/modes/js/agora/fight3d.js')).board3d();
    if(!live)throw Error('Real native board unavailable; not flat proof');
    const old=live.frame,loaded=Mapped.prototype.frame.toString().includes('prepare(this,grounded)');
    const proof=window.__ground={samples:[],rounds:{},pairs:0,matched:0,contact:0,outgoing:0,gap:0,frameTimes:[],last:0};
    // Actual mode binds Board.frame into an instance closure during creation.
    // Observe that exact instance AFTER its normal callback.
    live.frame=function(...a){
      const result=old.apply(this,a),now=performance.now();
      if(!this.battle||!this.figs){proof.last=0;return result}
      const r=CONCORD.match().round,S=proof.rounds[r]??={frames:0,pairs:0,matched:0,contact:0,outgoing:0,gap:0,minY:null,maxY:null,modelStates:{}};S.frames++;
      if(proof.last&&proof.frameTimes.length<1200)proof.frameTimes.push(now-proof.last);proof.last=now;
      const pair=[...this.figs.values()].filter(f=>f.unit?.alive&&!f.dead&&f.g.visible!==false&&!f.unit.hidden&&!f.unit.big),f=pair.find(x=>x.cid===cid),m=pair.find(x=>x!==f);
      if(pair.length===2&&f&&m&&f.side!==m.side){
        S.pairs++;proof.pairs++;S.modelStates[f.cid]=this.models[f.modelKey||f.cid]?.state||this.hasModel(f.cid);S.modelStates[m.cid]=this.models[m.modelKey||m.cid]?.state||this.hasModel(m.cid);
        const s=f.concordDuel,matched=!!(s&&s.roamer===f&&!s.closing&&s.profile);if(matched){S.matched++;proof.matched++;if(s.strike){S.contact++;proof.contact++;}if(s.specialStrike){S.outgoing++;proof.outgoing++;}if(s.contactGap!=null){S.gap++;proof.gap++;}}
        const y=f.body.position.y;S.minY=Math.min(S.minY??y,y);S.maxY=Math.max(S.maxY??y,y);
        if(proof.samples.length<1500)proof.samples.push({r,t:this.battle.t,cid,rank:f.star,opponent:m.cid,matched,contact:!!s?.strike,outgoing:s?.specialStrike?.hit??null,gap:s?.contactGap??null,y,local:[f.body.position.x,y,f.body.position.z],home:[f.g.position.x,f.g.position.y,f.g.position.z],profile:matched?s.profile:null});
      }
      return result;
    };
    const record=JSON.parse(JSON.stringify(D.byId[cid])),beforeBoard=JSON.parse(JSON.stringify(G.players[0].board));
    const player=G.players[0];let u=player.board[0];if(!u){const idx=player.bench?.findIndex(x=>x&&x.cid);if(idx<0)throw Error('Synthetic starter missing');u=player.bench.splice(idx,1)[0];player.board.push(u)}u.cid=cid;u.star=rank;u.c=3;u.r=4;
    window.__qa=[];let current=G.fight;
    Object.defineProperty(G,'fight',{configurable:true,enumerable:true,get:()=>current,set:F=>{
      current=F;if(!F?.B)return;const B=F.B,trace={round:G.round,kind:F.kind,frames:[],initial:B.units.map(u=>({uid:u.uid,cid:u.cid,star:u.star,mana:u.mana,maxMana:u.maxMana,c:u.c,r:u.r}))};window.__qa.push(trace);
      const unit=B.units.find(x=>x.cid===cid&&x.side==='A');if(unit){trace.fixture={reason:'test-only starter max mana once each round',before:unit.mana,after:unit.maxMana};unit.mana=unit.maxMana;}
      const step=B.step.bind(B);B.step=dt=>{const prior=B.events.length;step(dt);trace.frames.push({t:B.t,events:B.events.slice(prior).map(x=>JSON.parse(JSON.stringify(x))),units:B.units.map(u=>[u.uid,u.cid,u.hp,u.mana,u.alive,u.c,u.r,u.stun])});if(B.over){trace.winner=B.winner;trace.end=B.t}};
    }});
    return {round:G.round,seed:G.seed,record,loaded,instanceMapped:live instanceof Mapped,expectedCandidate:after,beforeBoard,fixtureBoard:JSON.parse(JSON.stringify(G.players[0].board)),layout:[innerWidth,document.documentElement.scrollWidth],canvas:[...document.querySelectorAll('canvas')].map(x=>[x.width,x.height])};
   },{cid,rank,after});
   console.log('START',tag,JSON.stringify(initial));assert.equal(initial.loaded,after);assert.equal(initial.instanceMapped,true);
   for(let i=0;i<2;i++){
    const old=await p.evaluate(()=>CONCORD.match().round);await p.locator('[data-a=fight]').click({timeout:65000});await p.waitForFunction(r=>window.__qa?.some(x=>x.round===r&&x.frames.length>0),old,{timeout:90000});
    await p.waitForFunction(({r,after})=>CONCORD.match().round>r||(after?(window.__ground.rounds[r]?.matched||0)>8:(window.__ground.rounds[r]?.pairs||0)>8),{r:old,after},{timeout:75000}).catch(e=>console.log('PAIR_WAIT',tag,old,e.message));
    const snap=await p.evaluate(r=>({round:CONCORD.match().round,stats:window.__ground.rounds[r],arena:document.querySelector('#arena3d')?.className}),old);console.log('VISUAL',tag,old,JSON.stringify(snap));
    if(snap.stats?.pairs)await p.screenshot({path:'evidence/'+tag+'-r'+old+'.png',timeout:20000}).catch(e=>console.log('SCREENSHOT',tag,e.message));
    const skip=await p.evaluate(()=>{const el=document.querySelector('#b3skip');if(el&&CONCORD.match().fight){el.click();return true}return false});console.log('SKIP',tag,skip);
    await p.waitForFunction(r=>CONCORD.match().round>r,old,{timeout:90000});console.log('ROUND',tag,old,'->',await p.evaluate(()=>CONCORD.match().round));
    if(i===0){const got=p.getByRole('button',{name:'Got it',exact:true});if(await got.isVisible())await got.click();}
   }
   const trace=await p.evaluate(()=>({round:CONCORD.match().round,qa:window.__qa,visual:window.__ground,layout:[innerWidth,document.documentElement.scrollWidth],board:CONCORD.match().players[0].board.map(u=>u.cid)}));
   const out={tag,cid,rank,initial,trace,routes,errors,failed,responses};fs.writeFileSync('evidence/'+tag+'.json',JSON.stringify(out,null,2));reports[variant]=out;
   assert.equal(errors.length,0);assert.equal(trace.qa.length,2);assert.equal(trace.round,3);
   console.log('RESULT',tag,JSON.stringify({qa:trace.qa.map(x=>({round:x.round,winner:x.winner,end:x.end,frames:x.frames.length})),pairs:trace.visual.pairs,matched:trace.visual.matched,contact:trace.visual.contact,outgoing:trace.visual.outgoing,gap:trace.visual.gap,rounds:trace.visual.rounds,failed:failed.length,responses:responses.length}));
   if(after)assert.ok(trace.visual.matched>0,'candidate did not activate');
  }catch(e){console.log('FAIL',tag,String(e));summary[tag]={error:String(e),routes,errors,failed,responses};fs.writeFileSync('evidence/'+tag+'-failure.json',JSON.stringify(summary[tag],null,2));await p.screenshot({path:'evidence/'+tag+'-fail.png',timeout:15000}).catch(()=>{});}finally{await ctx.close()}
 }
 try{assert.ok(reports.before&&reports.after);assert.deepEqual(reports.before.initial.record,reports.after.initial.record);assert.deepEqual(reports.before.trace.qa,reports.after.trace.qa);assert.ok(reports.after.trace.visual.matched>0);assert.ok(reports.after.trace.visual.rounds[1]?.matched>0&&reports.after.trace.visual.rounds[2]?.matched>0,'profile must activate both rounds');summary[cid]={pass:true,rounds:reports.after.trace.qa.map(x=>({round:x.round,winner:x.winner,steps:x.frames.length})),visual:reports.after.trace.visual.rounds,matched:reports.after.trace.visual.matched,contact:reports.after.trace.visual.contact,outgoing:reports.after.trace.visual.outgoing,gap:reports.after.trace.visual.gap};console.log('EXACT_TRACE_MATCH',cid,JSON.stringify(summary[cid]));}catch(e){summary[cid]={pass:false,error:String(e)};console.log('MATCH_FAIL',cid,String(e))}
 fs.writeFileSync('summary.json',JSON.stringify(summary,null,2));
}}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});

