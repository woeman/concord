// Original title score: deterministic circular stems/peaks and stage order.
import assert from 'node:assert/strict';
import {ritualSamples,RITUAL_NAMES,RITUAL_LAYERS} from '../../shell/title-ritual.mjs';
const a=ritualSamples(),b=ritualSamples();
assert.equal(a.n,b.n);assert.equal(a.rate,24000);
let report={rate:a.rate,frames:a.n,seconds:a.seconds,stems:{},stages:{}};
for(const name of RITUAL_NAMES){
  let peak=0,maxSeam=0;
  for(let ch=0;ch<2;ch++){
    const x=a.parts[name][ch],y=b.parts[name][ch];
    assert.equal(x.length,a.n);
    for(let i=0;i<x.length;i++){assert(Number.isFinite(x[i]));assert.equal(x[i],y[i]);peak=Math.max(peak,Math.abs(x[i]))}
    const seam=Math.abs(x[0]-x.at(-1));maxSeam=Math.max(maxSeam,seam);
    assert(seam<.025,'cycle seam '+name+' '+seam);
  }
  report.stems[name]={peak,maxSeam};
}
for(const [stage,g] of Object.entries(RITUAL_LAYERS)){
  let peak=0,rms=0;for(let c=0;c<2;c++)for(let i=0;i<a.n;i++){
    const y=RITUAL_NAMES.reduce((s,k,j)=>s+a.parts[k][c][i]*g[j],0)*.82;
    peak=Math.max(peak,Math.abs(y));rms+=y*y;
  }
  rms=Math.sqrt(rms/(a.n*2));assert(peak<.9);
  report.stages[stage]={peak,rms};
}
assert(report.stages.selection.rms>report.stages.opening.rms);
assert(report.stages.brief.rms>report.stages.selection.rms);
assert.equal(RITUAL_LAYERS.opening[2],0);
console.log(JSON.stringify(report,null,2));
