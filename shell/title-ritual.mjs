// Original Concord title composition: synthetic ritual textures, not samples or voices.
// Every layer shares one 16-beat circular score. The stage changes gain, not tempo or phase.
export const RITUAL = Object.freeze({ bpm: 76, beats: 16, rate: 24000 });
export const RITUAL_LAYERS = Object.freeze({
  opening:  [.66,.15,0,.23],
  selection:[.76,.53,.35,.32],
  brief:    [.88,.92,.72,.48],
});
export const RITUAL_NAMES=['drone','pulse','drums','overtone'];
const TAU=2*Math.PI, hz=36.708, clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const cycle=(f,d)=>Math.round(f*d);
export function ritualSamples(rate=RITUAL.rate){
  const n=Math.round(rate*60/RITUAL.bpm*RITUAL.beats), d=n/rate, beat=n/RITUAL.beats;
  const parts=Object.fromEntries(RITUAL_NAMES.map(k=>[k,[new Float32Array(n),new Float32Array(n)]]));
  const [dl,dr]=parts.drone,[ol,or]=parts.overtone;
  const f=[hz,hz*2,hz*3,hz*4,hz*6,55,110,146.8].map(x=>cycle(x,d));
  // Slow stone-room pedal. The overtones sit on one low center instead of a melody.
  const phase=[.2,1.8,2.7,.7,3.1,.9,1.3,2.2];
  const partials=[[3,.020],[5,.017],[7,.018],[8,.028],[10,.022],[11,.016],[15,.010],[18,.005]].map(([k,g])=>[k,g,cycle(73.416*k,d),.16*Math.sin(k)]);
  for(let i=0;i<n;i++){
    const t=i/n, a=TAU*t, env=.77+.10*Math.sin(a*2+.7)+.05*Math.sin(a*3+1.8);
    const x=(j,p=0)=>Math.sin(TAU*f[j]*t+phase[j]+p);
    const core=(.180*x(0)+.105*x(1)+.072*x(2)+.039*x(3)+.012*x(4)+.044*x(5));
    const side=.022*x(6)+.016*x(7);
    dl[i]=env*(core+side);dr[i]=env*(core+.022*x(6,.8)+.016*x(7,-.7));
    // Synthetic spectral breath: two slowly opening bands of harmonic partials.
    // Deliberately without vowel words or a performance of religious chant.
    const swell=(.45+.55*(.5-.5*Math.cos(a*4-.8)))**1.5;
    const dark=(.5+.5*Math.sin(a*2+1.4));
    let l=0,r=0;
    for(const [k,g,c,offset] of partials){
      const ph=.18*Math.sin(a*3+k*.47);
      const b=g*(.65+.35*Math.sin(a*2+k*1.3));
      l+=b*Math.sin(TAU*c*t+ph+k*.83);
      r+=b*Math.sin(TAU*c*t+ph+k*.83+offset);
    }
    ol[i]=l*swell*(.65+.35*dark);or[i]=r*swell*(.65+.35*dark);
  }
  // Original synthesized impact: deep pitch sweep, long damped body, muted strike.
  const add=(name,at,len,fn,pan=0)=>{const [l,r]=parts[name],start=Math.round(at*beat),m=Math.round(len*rate);
    const gl=Math.sqrt(1-pan*.42),gr=Math.sqrt(1+pan*.42);
    for(let j=0;j<m;j++){const t=j/rate,k=(start+j)%n,y=fn(t,j,m);
      l[k]+=y*gl;r[k]+=y*gr;}
  };
  const fade=(t,dur)=>Math.min(1,t/.008)*Math.min(1,(dur-t)/.030);
  for(const [at,vel] of [[0,1],[2.5,.70],[4,1],[6.75,.76],[8,1],[10.5,.71],[12,1],[14.25,.64]]){
    const dur=.60;add('pulse',at,dur,t=>{
      const p=TAU*(40*t+30*.044*(1-Math.exp(-t/.044)));
      const env=Math.exp(-t/.179)*fade(t,dur);
      return vel*env*(.42*Math.sin(p)+.081*Math.sin(p*2+.1)+.024*Math.sin(p*3+.4));
    });
  }
  // Hand-drum-inspired resonant membrane strikes. Different bass and treble
  // modes, asymmetric velocities and a dry tactile edge; no borrowed rhythm or recording.
  const hits=[[1,.58,'low'],[1.75,.34,'high'],[3,.70,'high'],[3.5,.42,'high'],[5,.55,'low'],[5.75,.42,'high'],[7,.72,'high'],[7.5,.45,'low'],[9,.62,'low'],[9.75,.47,'high'],[11,.70,'high'],[11.25,.28,'high'],[11.5,.41,'high'],[13,.54,'low'],[13.75,.47,'high'],[15,.71,'high'],[15.5,.40,'low']];
  for(const [at,vel,type] of hits){
    const low=type==='low',dur=low?.36:.21,base=low?112:287;let state=(Math.round(at*100)+16609)>>>0;
    add('drums',at,dur,t=>{
      state=(Math.imul(state,1664525)+1013904223)>>>0;const white=state/0x80000000-1;
      const p=TAU*(base*t+(low?24:12)*.05*(1-Math.exp(-t/.05)));
      const e=fade(t,dur),body=(low?.144:.088)*Math.sin(p)*Math.exp(-t/(low?.112:.059));
      const modes=.042*Math.sin(p*1.77+.2)*Math.exp(-t/.040)+.031*Math.sin(p*2.5+1)*Math.exp(-t/.018)+.015*Math.sin(p*3.29)*Math.exp(-t/.013);
      return vel*e*(body+modes+.027*white*Math.exp(-t/.008));
    },low?-.15:.35);
  }
  return {rate,n,seconds:d,parts};
}
export function makeTitleRitual(ctx,master,score=ritualSamples()){
  const {rate,n,parts}=score,nodes=[];
  for(const name of RITUAL_NAMES){
    const buffer=ctx.createBuffer(2,n,rate);
    parts[name].forEach((a,i)=>buffer.copyToChannel(a,i));
    const source=ctx.createBufferSource(),g=ctx.createGain();
    source.buffer=buffer;source.loop=true;g.gain.value=0;source.connect(g);g.connect(master);
    nodes.push({name,source,g});
  }
  const start=ctx.currentTime+.04;for(const x of nodes)x.source.start(start);
  let stage='';
  const setStage=(s,instant=false)=>{if(!RITUAL_LAYERS[s]||s===stage&&!instant)return;stage=s;const now=ctx.currentTime;
    for(const [i,x] of nodes.entries()){if(instant){x.g.gain.cancelScheduledValues(0);x.g.gain.setValueAtTime(RITUAL_LAYERS[s][i],now);x.g.gain.value=RITUAL_LAYERS[s][i]}else{x.g.gain.cancelScheduledValues(now);x.g.gain.setTargetAtTime(RITUAL_LAYERS[s][i],now,.66)}}
  };
  return {setStage,state:()=>({stage,stems:nodes.map(x=>({name:x.name,gain:x.g.gain.value}))})};
}
