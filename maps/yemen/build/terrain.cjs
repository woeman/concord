// Rebuild just the painted relief from the map and the registration marks.
// Run node maps/yemen/build/terrain.cjs from Concord with Node, sharp and a C++17 compiler.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),{execFileSync}=require('node:child_process');
const sharp=require('sharp'),folder=path.resolve(__dirname,'..'),marks=require('./seats.json');
const map=Function('var MAPS={};'+fs.readFileSync(folder+'/map.js','utf8')+';return MAPS.yem')();
const {W,H}=map,G=[],buf=Buffer.from(map.g,'base64');
for(let i=0;i<buf.length;i+=2) for(let j=0;j<buf[i+1];j++) G.push(buf[i]);
if(G.length!==W*H||W!==258||H!==192||marks.length!==map.p.length) throw Error('The board has changed');
// The browser can place the models without an extra JSON request. Catch drift in the offline build.
const pads=Object.fromEntries(marks.map(([n,...fig])=>[n,Object.fromEntries(fig.map(([k,...pose])=>[k,pose]))]));
const placement=fs.readFileSync(folder+'/look.js','utf8').match(/const pads = (\{[\s\S]*?\n  \});/);
if(!placement || !require('node:util').isDeepStrictEqual(pads,JSON.parse(placement[1]))) {
  throw Error('Check the landmark positions in build/seats.json against pads in look.js');
}
const scratch=fs.mkdtempSync(path.join(os.tmpdir(),'sheba-relief-'));
(async()=>{
  try {
    const plan=map.p.map(({n,lx,ly},i)=>{
      const [name,...fig]=marks[i];
      if(n!==name)throw Error(n+' has moved');
      return [lx+.5,ly+.5,fig.length,...fig.flatMap(([k,x,z,s])=>{
        if(G[Math.floor(z)*W+Math.floor(x)]!==i+1)throw Error(k+' lies outside '+name);
        return [x,z,s];
      })].join(' ');
    }).join('\n');
    fs.writeFileSync(scratch+'/grid',Buffer.from(G));
    execFileSync(process.env.CXX||'c++',['-std=c++17','-O3',__dirname+'/terrain.cpp','-o',scratch+'/raise']);
    execFileSync(scratch+'/raise',[],{cwd:scratch,input:plan});
    const relief=fs.readFileSync(scratch+'/ridges');
    if(relief.length!==(2*W+1)*(2*H+1))throw Error('Bad relief');
    const dir=folder+'/land';fs.mkdirSync(dir,{recursive:true});
    await sharp(fs.readFileSync(scratch+'/colour'),{raw:{width:W*15,height:H*15,channels:3}}).webp({quality:92,effort:5,smartSubsample:true}).toFile(dir+'/ground.webp');
    fs.writeFileSync(dir+'/relief.bin',relief);
  } finally {fs.rmSync(scratch,{recursive:true,force:true})}
})().catch(e=>{console.error(e);process.exitCode=1});
