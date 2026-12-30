// Yemen · colour and foam at the edge of the sea. No shipping marks.
// node maps/yemen/build/shelf.cjs [1800 | 2700] [map.js path] [shelf.webp path]
// Requires sharp. The default width is 1800 for a 2048-pixel texture limit.
// Bounds [-21,279] by [-14,206] in board X and Z. Negative distances are inland.
'use strict';
const fs = require('node:fs'), path = require('node:path');
const sharp = require('sharp');
const root = path.resolve(__dirname, '..');
const width = Number(process.argv[2] || 1800);
if (![1800,2700].includes(width)) throw Error('Choose width 1800 or 2700');
const input = process.argv[3] || path.join(root,'map.js');
const target = process.argv[4] || path.join(root,'land','shelf.webp');
const M = new Function('var MAPS={};' + fs.readFileSync(input,'utf8') + ';return MAPS.yem')();
const data = Buffer.from(M.g,'base64'), cells = [];
for (let i=0; i<data.length; i+=2) for(let j=0;j<data[i+1];j++) cells.push(data[i]);
if(cells.length !== M.W*M.H) throw Error('inconsistent map mask');
const N = 18, W=300*N,H=220*N, X0=-21, Z0=-14;
const out=Buffer.alloc(W*H*4);
const clamp = x => x>1 ? 1 : x<0 ? 0 : x;
const lerp = (a,b,x) => a + (b-a)*x;
const ss = t => t*t*(3-2*t);
const step = (a,b,x) => ss(clamp((x-a)/(b-a)));
const bell = x => Math.exp(-x*x);
const byte = x => x>255?255:x<0?0:(x+.5)|0;

// None of the oceans wrap at the picture edges. Follow the neighbouring
// shores through the margin and carry the two inland sides out to sand.
function solid(x,z) {
  if(z>=M.H)return x<37+.68*(z-M.H);
  if(x>=M.W)return z<110-(x-M.W)*.37;
  if(z<0)return x>-.65*(12-z);
  if(x<0)return z<12+1.54*x || z>155+.86*x;
  return !!cells[Math.floor(z)*M.W+Math.floor(x)];
}

// Exact squared Euclidean distances to the wet and dry masks.
// First process columns, then rows using the lower envelope of the parabolas.
const D=4,margin=24,xr=X0-margin,zr=Z0-margin,SW=(300+2*margin)*D,SH=(220+2*margin)*D;
const mask=new Uint8Array(SW*SH);
for(let z=0;z<SH;z++) for(let x=0;x<SW;x++) mask[z*SW+x]=+solid(xr+(x+.5)/D,zr+(z+.5)/D);
function edt(target) {
  const a=new Float32Array(mask.length), s=new Int32Array(SW),t=new Float32Array(SW+1);
  for(let x=0;x<SW;x++) {
    let h=SW+SH;
    for(let z=0;z<SH;z++){let i=z*SW+x;h=mask[i]===target?0:h+1;a[i]=h}
    h=SW+SH;
    for(let z=SH-1;z>=0;z--){let i=z*SW+x;h=mask[i]===target?0:h+1;let m=Math.min(h,a[i]);a[i]=m*m}
  }
  const f=new Float32Array(SW);
  for(let row=0;row<SH;row++) {
    const offset=row*SW;
    let k=0; s[0]=0; t[0]=-Infinity; t[1]=Infinity;
    f.set(a.subarray(offset,offset+SW));
    for(let x=1;x<SW;x++){
      let v=s[k],u=((f[x]+x*x)-(f[v]+v*v))/(2*(x-v));
      while(u<=t[k]){k--;v=s[k];u=((f[x]+x*x)-(f[v]+v*v))/(2*(x-v))}
      k++;s[k]=x;t[k]=u;t[k+1]=Infinity;
    }
    k=0;
    for(let x=0;x<SW;x++){
      while(t[k+1]<x) k++;
      const q=x-s[k];a[offset+x]=Math.sqrt(q*q+f[s[k]]);
    }
  }
  return a;
}
const dry = edt(1), wet = edt(0);
const raw=Float32Array.from(dry,(d,i)=>(d-wet[i]+(mask[i] ? .5 : -.5))/D);
function soften(src,radius) {
  let a=src.slice(),b=new Float32Array(src.length),r=Math.round(radius*D),r0=2*r+1;
  for(let p=0;p<3;p++){
    for(let y=0;y<SH;y++){
      let s=0,j=y*SW;
      for(let x=-r;x<SW;x++){
        if(x+r<SW)s+=a[j+x+r]; if(x>r)s-=a[j+x-r-1];
        if(x>=0)b[j+x]=s/r0;
      }
    }
    for(let x=0;x<SW;x++){
      let s=0;
      for(let y=-r;y<SH;y++){
        if(y+r<SH)s+=b[(y+r)*SW+x];if(y>r)s-=b[(y-r-1)*SW+x];
        if(y>=0)a[y*SW+x]=s/r0;
      }
    }
  }
  return a;
}
const smooth=soften(raw,.65), shelf=soften(raw,1.8), islandMask=soften(raw,.25);
function field(f,x,z){
  let u=(x-xr)*D-.5,v=(z-zr)*D-.5,i=(v|0)*SW+(u|0);
  u-=u|0;v-=v|0;
  return lerp(lerp(f[i],f[i+1],u),lerp(f[i+SW],f[i+SW+1],u),v);
}

// Continuous, deterministic signed noise. Shift and rotate each layer
// independently to avoid parallel wave bands or a visible tile repeat.
let state=9369771;
const lattice=Float32Array.from({length:1<<20},()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/2147483648)-1);
function n(x,z){
  const i=Math.floor(x),j=Math.floor(z),a=ss(x-i),b=ss(z-j);
  const p=(i+1727*j)&1048575;
  const q=(p+1727)&1048575;
  return lerp(lerp(lattice[p],lattice[(p+1)&1048575],a),lerp(lattice[q],lattice[(q+1)&1048575],a),b);
}
function fbm(x,z){
  return .54*n(x,z)+.265*n(1.99*x+1.1*z,-1.1*x+1.99*z)+.127*n(2.1*x-4.31*z,4.31*x+2.1*z)+.068*n(9.6*x+2.3*z,-2.3*x+9.6*z);
}
function paint() {
  for(let j=0,p=0;j<H;j++){
    const z=(j+.5)/N+Z0;
    for(let i=0;i<W;i++,p+=4){
      const x=(i+.5)/N+X0;
      const dist=field(smooth,x,z);
      if(dist < -1.45 || dist > 18.2) continue;
      const broad=fbm(.075*x+6.21,.076*z+42.2);
      const medium=fbm(.34*x+.17*z,.35*z-.17*x);
      const grit=n(x*14.6-2.4*z,z*13.7+2.4*x);
      let r,g,b;

      // Sun catches islands and the adjacent land beyond the board.
      let d=dist;
      const extra=field(raw,x,z);
      const ragged=fbm(x*1.62+12,z*1.81+53);
      d+=medium*.61+ragged*.31+.043*grit;
      // Keep narrow island cores through the softening pass. Widths are
      // visual and leave the board cells unchanged.
      const islands=step(4.5,2,Math.abs(x-10.7))*step(6.7,4.1,Math.abs(z-84.0))
                  +step(6,3.2,Math.abs(x-16))*step(12.5,8,Math.abs(z-140));
      if(islands>0){
        const edge=field(islandMask,x,z)-.16+.22*medium+.14*ragged+.021*grit;
        d=lerp(d,edge,islands*step(2.5,.22,dist));
      }
      d=Math.min(d,extra+.37);
      const edge=step(-.27,.07,d);
      const inside=Math.min(x-X0,X0+300-x,z-Z0,Z0+220-z);
      const alpha=edge*step(1.1,8.5,inside)*(1-step(3,16.8,d))*(.83-.27*step(1.7,8.0,d));
      if(alpha<.003)continue;
      {
        const off=field(shelf,x,z);
        // Vary shelf width and let translucent pools break it into reefs.
        const bank=.86+.57*broad+.6*medium+.15*ragged;
        const depth=Math.max(.012,.58*d+.42*off)/(1.05+.50*bank);
        const surf=1-step(.15,2.2,d);
        const shelfMix=Math.exp(-depth*.205);
        const lagoon=1-step(.07,4.35,depth);
        const shoal=1-step(0,1.42,depth+.3*medium);
        const turquoise=step(-.25,.38,medium+.59*ragged+broad*.24);
        const reef=(.22+.78*turquoise)*step(.02,.38,d)*(1-step(.5,5.5,depth));
        // Wind roughness, curved short ripples and broken glint. Each
        // octave rotates independently and drifts with the long swell.
        const swell=n(x*.25+z*.09,z*.53-x*.18);
        const u=x+z*.35+.54*swell;
        const v=z-x*.35+.35*medium+.22*swell;
        const chop=n(u*.68,v*2.05);
        const fine=n((u+.2*v)*1.53,(v-.2*u+.04*chop)*4.90);
        const cross=n((u-.54*v)*1.44,(v+.54*u+.09*ragged)*4.21);
        const cap=n((u+.2*v)*3.73,(v-.2*u+.027*chop)*10.42);
        const swellLight=swell*.19+chop*.35+fine*.29+cross*.2+cap*.23;
        const wind=1.04+.34*broad+.31*medium;
        const glow=step(.30,.83,swellLight+.15*swell)*wind;
        const ripple=(swellLight*15+3.5*grit)*wind;
        const glowNear=step(.6,1.1,fine*.74+cap*.62+cross*.22)*(.8+.64*glow);
        const light = (glow*30+glowNear*32)*(1+.46*lagoon)*(.93+.35*step(133,270,x));
        let R=9+7*shelfMix-6*lagoon+11*reef+28*shoal+4*broad+1.5*medium+.59*ripple+light;
        let G=38+27*shelfMix+45*lagoon+31*reef+39*shoal+10*broad+4*medium+ripple+light;
        let B=72+25*shelfMix+25*lagoon+20*reef+23*shoal+10*broad+6*medium+1.12*ripple+.94*light;

        // A band of irregular wash, then a broken curling breaker. Its
        // transparent edges feather into the shallows without a hard rim.
        if(d<4.3){
          const wash=.71*n(x*1.75+17,z*2.13-8)+.38*n(x*4.21,z*4.55)+.28*grit;
          const line=d+.21*ragged+.09*chop+.039*grit;
          const fizz=step(-.29,.48,wash+.25*medium+.12*grit);
          const curl=bell((line-.47-.33*medium-.14*swell)/(.088+.15*fizz));
          const breaker=bell((line-1.17-.47*broad-.28*medium-.22*chop)/.11)*step(-.11,.44,wash-.4*medium);
          const white=clamp(surf*.29*fizz + .41*bell((line-.20)/.29)*(.49+fizz)+curl*(.15+.5*fizz)+.45*breaker);
          R=lerp(R,202,white);G=lerp(G,239,white);B=lerp(B,220,white);
        }
        r=R;g=G;b=B;
      }
      out[p]=byte(r);out[p+1]=byte(g);out[p+2]=byte(b);out[p+3]=byte(alpha*255);
    }
  }
}

(async () => {
  paint();
  const info=await sharp(out,{raw:{width:W,height:H,channels:4}})
    .resize(width, width*11/15, {kernel:'lanczos3'})
    .webp({quality:91,alphaQuality:88,effort:5,smartSubsample:true})
    .toFile(target);
  console.log(info.width,info.height,info.size,target);
})().catch(e=>{console.error(e);process.exit(1)});
