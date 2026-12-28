// Pictures of a sample on Agora's own board, at exact moments: node court.mjs out.jpg "line;walk:.25;cast:.98@2" [yaw,pitch,far,y,x] [w,h]   (needs tools/serve.mjs on 8100)
// The page's clock is stepped by hand, so a slow machine shows the same frames as a quick one. fight:t plays the fight to t seconds.
import {createRequire} from 'node:module';import fs from 'node:fs';
const {chromium}=createRequire('/root/work/nm/x.js')('playwright'),sharp=createRequire('/root/work/nm/x.js')('sharp'),[,,out,what,eye='',size='760,560']=process.argv,[W,H]=size.split(',').map(Number);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:W,height:H}});p.on('pageerror',e=>console.log('ERROR',e.message));p.on('console',m=>m.type()==='error'&&console.log(m.text().slice(0,300)));
await p.addInitScript(()=>{let now=0,q=[];const real=performance.now.bind(performance);window.HAND=false;performance.now=()=>window.HAND?now:real();const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>window.HAND?(q.push(f),q.length):raf(t=>window.HAND?q.push(f):f(t));window.STEP=(s,draw)=>{const n=Math.max(1,Math.round(s*30));for(let i=0;i<n;i++){now+=1000/30;const l=q;q=[];window.SKIP=i<n-3;for(const f of l)f(now)}};window.TAKE=()=>{now=real();window.HAND=true}});
await p.goto('http://localhost:8100/concord/origins/samples.html?of='+(process.env.OF||'kingsgate'));const t0=Date.now();
await p.waitForFunction(()=>window.SAMPLE&&document.getElementById('say').textContent.startsWith('One star'),null,{timeout:150000});console.log('ready',Date.now()-t0);
await p.waitForTimeout(+(process.env.WARM||13000));await p.addStyleTag({content:'nav,#say,#name{display:none}'});await p.evaluate(()=>{const R=SAMPLE.board.R,r=R.render.bind(R);R.render=(...a)=>{if(!window.SKIP||R.getRenderTarget())r(...a)};TAKE()});await p.waitForTimeout(400);
const [yaw,pitch,far,y,x=0]=eye.split(',').map(Number),pics=[];let fought=0;
for(const w of what.split(';')){const [name,t='0']=w.split(':');
  const url=await p.evaluate(async([name,t,yaw,pitch,far,y,fought,x])=>{const S=SAMPLE;
    if(name==='fight'){if(!S.battle){HAND=false;await S.fight();TAKE();await new Promise(r=>setTimeout(r,60))}}else if(name!=='line')S.play(name);
    if(yaw===yaw){S.eye.yaw=yaw;S.eye.pitch=pitch;S.eye.far=far;if(y===y)S.eye.at.y=y;if(x)S.eye.at.x=x;S.look()}
    STEP(name==='fight'?t-fought:Math.max(.034,+t));return S.board.cv.toDataURL('image/jpeg',.93)},[name,+t,yaw,pitch,far,y,fought,x]);if(name==='fight')fought=+t;
  pics.push(await sharp(Buffer.from(url.split(',')[1],'base64')).resize(W,H).toBuffer());if(name!=='fight'&&name!=='line')await p.evaluate(()=>STEP(3))}
const n=Math.min(+(process.env.COLS||3),pics.length),rows=Math.ceil(pics.length/n);await sharp({create:{width:W*n,height:H*rows,channels:3,background:'#000'}}).composite(pics.map((input,i)=>({input,left:i%n*W,top:(i/n|0)*H}))).jpeg({quality:88}).toFile(out);
console.log(await p.evaluate(()=>JSON.stringify({calls:SAMPLE.board.R.info.render.calls,tris:SAMPLE.board.R.info.render.triangles})),Date.now()-t0);await b.close();
