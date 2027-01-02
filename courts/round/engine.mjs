// The round arenas: whole places in three dimensions, seen from any side. Each is made in Blender by courts/round/build/<name>.py, with its
// light already worked out and painted into it, so a large scene costs the machine little: one picture lookup, a touch of fine grain and haze.
// Only the champions, and the plants, people and cloth that move, are lit here. The same numbers light both (world.bin carries them).
//   const packet = await fetchRound('jordan');   const arena = makeRound(packet, board);
import * as T from 'three';
const { PI, min, max, sin, cos } = Math, HERE = new URL('./', import.meta.url), srgb = h => new T.Color(h), clamp = (v, a = 0, b = 1) => max(a, min(b, v));

// ---------------------------------------------------------------- fetching
const picture = (path, more) => new Promise((ok, no) => { const i = new Image(); i.onload = () => { const t = new T.Texture(i); Object.assign(t, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, magFilter: T.LinearFilter, anisotropy: 8, flipY: true, ...more }); t.needsUpdate = true; (i.decode?.() || Promise.resolve()).then(() => ok(t), () => ok(t)); }; i.onerror = () => no(Error('no picture ' + path)); i.src = new URL(path, HERE).href; });
async function grains() { // one tall picture of eight squares, turned into eight layers that each repeat
  const im = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(Error('no grain')); i.src = new URL('shared/grain.webp', HERE).href; }), n = im.width, k = im.height / n, c = Object.assign(document.createElement('canvas'), { width: n, height: im.height }), x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0);
  const t = new T.DataArrayTexture(new Uint8Array(x.getImageData(0, 0, n, n * k).data.buffer), n, n, k); Object.assign(t, { format: T.RGBAFormat, wrapS: T.RepeatWrapping, wrapT: T.RepeatWrapping, minFilter: T.LinearMipmapLinearFilter, magFilter: T.LinearFilter, generateMipmaps: true, anisotropy: 4, needsUpdate: true }); c.width = 0; return t;
}
const MADE = '?v=2'; // raise it with every new bake: the paint and the world it is laid on must come from the same one
export async function fetchRound(name, { lite = false } = {}) {
  const get = async () => { const r = await fetch(new URL(`${name}/world.bin${MADE}`, HERE)); if (!r.ok) throw Error(`${name} world ${r.status}`); return new Response((r.body || new Blob([await r.arrayBuffer()]).stream()).pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); };
  const [data, leaves, grain] = await Promise.all([get(), picture('shared/leaves.webp', { colorSpace: T.SRGBColorSpace, anisotropy: 4 }), grains()]), n = new DataView(data).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(data, 4, n)));
  if (head.format !== 'ROUND-1') throw Error('unknown arena ' + head.format);
  const sheets = {}; await Promise.all([...new Set(head.meshes.map(m => m.sheet))].map(async s => { const own = { colorSpace: T.SRGBColorSpace }; sheets[s] = lite ? await picture(`${name}/${s}-lite.webp${MADE}`, own).catch(() => picture(`${name}/${s}.webp${MADE}`, own)) : await picture(`${name}/${s}.webp${MADE}`, own); }));
  return { name, head, data, start: 4 + n, sheets, leaves, grain, lite };
}

// ---------------------------------------------------------------- what every shader shares
const NOISE = `float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float n1(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}`;
const AIR = `uniform vec3 sunDir,sunCol,skyTop,skyLow,skyGround,hazeCol,hazeHigh; uniform vec4 hazeK;
  vec3 skyAt(vec3 d){ float h=d.y; vec3 c=mix(skyLow,skyTop,pow(clamp(h*1.12,0.,1.),.62)); c=mix(c,hazeCol,exp(-max(h,0.)*9.)*.55); float s=max(dot(d,sunDir),0.); c+=sunCol*(pow(s,7.)*.10+pow(s,60.)*.22)*(1.-.5*smoothstep(0.,.9,h)); return c; }
  vec3 air(vec3 c,vec3 w){ vec3 d=w-cameraPosition; float l=length(d), k=clamp((l-hazeK.x)/(hazeK.y-hazeK.x),0.,1.); k=(1.-exp(-k*2.6))*hazeK.z; k*=mix(1.,.55,smoothstep(2.,60.,w.y)); vec3 t=d/max(l,.001); vec3 a=mix(hazeCol,hazeHigh,smoothstep(.0,.35,t.y+.12)); a+=sunCol*pow(max(dot(t,sunDir),0.),6.)*.14; return mix(c,a,k); }`;
const END = `
  #include <tonemapping_fragment>
  #include <colorspace_fragment>`;
const BAKED_V = `attribute float kind; varying vec2 q; varying vec3 w; flat varying float g; void main(){ q=uv; g=kind; vec4 p=modelMatrix*vec4(position,1.); w=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }`;
const BAKED_F = `precision highp sampler2DArray; uniform sampler2D map; uniform sampler2DArray grain; varying vec2 q; varying vec3 w; flat varying float g; ${AIR}
  const float SIZE[8]=float[8](1.7,2.3,1.9,3.1,1.3,.62,1.5,1.2); const float MUCH[8]=float[8](.72,.7,1.,1.15,.9,.55,1.1,.45);
  void main(){ vec3 c=texture2D(map,q).rgb*2.; float far=distance(cameraPosition,w), near=1.-smoothstep(16.,70.,far);
    #ifndef LITE
    if(far>14.&&g>1.5&&g<6.5||g==6.){ float big=smoothstep(14.,40.,far)*(1.-smoothstep(260.,420.,far)); vec2 a=w.xz+vec2(w.y*.6,-w.y*.35); float k1=texture(grain,vec3(a/23.,g)).r+texture(grain,vec3(a/61.+.4,g)).r-1.004; float k2=texture(grain,vec3(a/8.7+.2,g)).r-.502; c*=1.+big*(k1*.95+k2*.75*(1.-smoothstep(90.,220.,far))); }
    if(near>.01){ int k=int(g+.5); vec3 n=normalize(cross(dFdx(w),dFdy(w))); vec3 a=abs(n); vec2 p; vec2 s; if(a.y>.62){p=w.xz;s=sunDir.xz;}else if(a.x>a.z){p=vec2(w.z,w.y);s=sunDir.zy;}else{p=vec2(w.x,w.y);s=sunDir.xy;}
      float z=SIZE[k]; vec3 t=texture(grain,vec3(p/z,g)).rgb; float lower=texture(grain,vec3((p+s*.016*z)/z,g)).g; vec3 wide=texture(grain,vec3(p/(z*5.3)+.37,g)).rgb;
      float e=(t.r-.502)*2.2+(wide.r-.502)*.9+(t.g-lower)*1.5; c*=1.+e*near*MUCH[k]*.62; c*=1.+(t.b-.502)*near*.25*vec3(1.,0.,-1.); }
    #endif
    gl_FragColor=vec4(air(c,w),1.); ${END} }`;
const LIVE_V = `attribute vec4 tone; attribute vec4 mine; attribute float lit; uniform float hour,still,top; varying vec2 q; varying vec3 w,n,c,own; varying float sunny,leafy;
  void main(){ q=uv; own=position; leafy=step(-.5,uv.x); mat4 m=modelMatrix*instanceMatrix; vec4 p=m*vec4(position,1.); vec3 o=m[3].xyz; float up=clamp(position.y/top,0.,1.5), f=o.x*.7+o.z*.9;
    #ifdef LEAF
    vec2 b=vec2(sin(hour*.9+f)+.5*sin(hour*2.1+f*1.7),cos(hour*.8+f*1.3)*.6)*up*up*.035*top; b+=leafy*vec2(sin(hour*3.1+position.x*5.+position.y*4.+f),cos(hour*2.7+position.z*5.+f))*.014*min(top,3.); p.xz+=b*still;
    #else
    p.xz+=mine.w*still*vec2(sin(hour*.8+f*3.),cos(hour*.63+f*2.))*up*up*.03;
    #endif
    w=p.xyz; n=normalize(mat3(m)*normal); vec3 k=tone.rgb*tone.rgb*2.; c=mix(k,k*mine.rgb,max(leafy,tone.a)); sunny=lit; gl_Position=projectionMatrix*viewMatrix*p; }`;
const LIVE_F = `uniform sampler2D map; varying vec2 q; varying vec3 w,n,c,own; varying float sunny,leafy; ${AIR}
  float ridge(float a){ return pow(.5+.5*cos(2.*a),1.5); }
  void main(){ vec3 a=c; float cover=1.;
    #ifdef LEAF
    if(leafy>.5){ vec4 t=texture2D(map,q); cover=clamp((t.a-.42)/max(fwidth(t.a),.0001)+.5,0.,1.); if(cover<.1)discard; a*=t.rgb; }
    #endif
    vec3 m=normalize(n);
    #ifndef LEAF
    float near=q.y*(1.-smoothstep(9.,26.,distance(w,cameraPosition))); // woven cloth: narrow folds that wander on the way down, and a little thread close up
    if(near>.01){ float y=own.y,t=atan(own.z,own.x)+.16*sin(y*9.+own.x*5.),h=ridge(t*4.5+.6)*.6+ridge(t*7.+2.1+y*1.5)*.3+n1(own.xy*vec2(26.,9.)+own.z*17.)*.3; h*=near;
      vec3 sx=dFdx(w),sy=dFdy(w),r1=cross(sy,m),r2=cross(m,sx); float d=dot(sx,r1); vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2)*.015; m=normalize(abs(d)*m-g); a*=mix(1.,.72+.5*h,near); a*=1.+near*(h1(floor(own.xy*260.)+floor(own.z*260.))-.5)*.10; }
    #endif
    float l=dot(m,sunDir); vec3 sky=mix(skyGround,mix(skyLow,skyTop,.45),m.y*.5+.5);
    #ifdef LEAF
    vec3 see=normalize(w-cameraPosition); float through=pow(max(dot(see,sunDir),0.),3.)*.55+.14; vec3 light=sunCol*sunny*(mix(max(l,0.),max((l+.45)/1.45,0.),leafy)+leafy*through*vec3(1.,.95,.45))+sky;
    if(distance(w,cameraPosition)<1.1&&h1(gl_FragCoord.xy)>smoothstep(.5,1.1,distance(w,cameraPosition)))discard;
    #else
    vec3 light=sunCol*sunny*max(l,0.)+sky;
    #endif
    gl_FragColor=vec4(air(a*light,w),cover); ${END} }`.replace('uniform sampler2D map;', `uniform sampler2D map; ${NOISE}`);
const SKY_V = `varying vec3 d; void main(){ d=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }`;
const SKY_F = `uniform sampler2D fluff; uniform float hour,cloud; uniform vec3 cloudCol; varying vec3 d; ${AIR}
  void main(){ vec3 v=normalize(d); vec3 c=skyAt(v); if(v.y<0.) c=mix(c,hazeCol,smoothstep(0.,-.06,v.y)*.8); float s=max(dot(v,sunDir),0.); c+=sunCol*smoothstep(.9994,.99975,s)*3.;
    if(v.y>.015&&cloud>0.){ vec2 p=v.xz/(v.y+.14)*.2+hour*vec2(.0009,.0003); vec2 o=sunDir.xz*.012; float a=texture2D(fluff,p).r*.62+texture2D(fluff,p*2.7+.3).r*.25+texture2D(fluff,p*7.1-hour*.0006).r*.13; float b=texture2D(fluff,p+o).r*.62+texture2D(fluff,(p+o)*2.7+.3).r*.25; float k=smoothstep(.56-cloud*.2,.78-cloud*.2,a); float lightK=clamp(.72+(a-b)*5.-k*.22,.3,1.25);
      vec3 w=mix(mix(hazeHigh,skyTop,.35)*.95,cloudCol*(1.+.5*pow(s,8.)),lightK); c=mix(c,w,k*.86*smoothstep(.015,.16,v.y)); }
    gl_FragColor=vec4(c,1.); ${END} }`;
const WATER_V = `varying vec3 w; void main(){ vec4 p=modelMatrix*vec4(position,1.); w=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }`;
const WATER_F = `uniform float hour,wave,size; uniform vec2 flow; uniform vec3 deep,shallow; varying vec3 w; ${NOISE} ${AIR}
  float sw(vec2 p){ vec2 f=flow*hour; return n1((p-f)*1.3/size+hour*vec2(.22,.13))*.5+n1((p-f)*3.1/size-hour*vec2(.31,-.27))*.3+n1((p-f)*8.3/size+hour*vec2(-.5,.45))*.2; }
  void main(){ float far=distance(w,cameraPosition), e=.02+far*.004; vec2 p=w.xz; float s=sw(p); vec3 n=normalize(vec3((s-sw(p+vec2(e,0.)))/e*.22*wave*size,1.,(s-sw(p+vec2(0.,e)))/e*.22*wave*size)); n=normalize(mix(n,vec3(0.,1.,0.),smoothstep(30.,260.,far)*.85));
    vec3 v=normalize(cameraPosition-w), r=reflect(-v,n); r.y=abs(r.y); float f=.03+.97*pow(1.-max(dot(v,n),0.),4.2); vec3 c=mix(shallow,deep,clamp(.35+max(dot(v,n),0.)*.7-s*.3,0.,1.))*(.55+.6*max(sunDir.y,.2)); vec3 seen=skyAt(r); if(size<1.)seen=mix(skyGround*.6+skyLow*.06,seen*.66,smoothstep(.10,.60,r.y)); c=mix(c,seen,clamp(f,0.,.9)); c+=sunCol*pow(max(dot(r,sunDir),0.),260.)*3.*(1.-smoothstep(60.,300.,far)*.7); gl_FragColor=vec4(air(c,w),1.); ${END} }`;
const CLOTH_V = `uniform float hour,still,amp,seed,drop; uniform vec3 face; varying vec2 q; varying vec3 w; void main(){ q=uv; vec4 p=modelMatrix*vec4(position,1.); float k=1.-uv.y; p.xyz+=face*still*amp*k*(sin(hour*1.7+uv.x*3.+k*3.6+seed)*.10+sin(hour*3.3+uv.x*6.-k*5.+seed*2.)*.035)*drop*.5; p.xyz+=face*.03*sin(uv.x*19.)*(.4+k); w=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }`;
const CLOTH_F = `uniform sampler2D map; varying vec2 q; varying vec3 w; ${AIR} void main(){ vec4 t=texture2D(map,q); if(t.a<.5)discard; vec3 n=normalize(cross(dFdx(w),dFdy(w))); float l=dot(n,sunDir); vec3 c=t.rgb*(sunCol*(max(l,0.)+max(-l,0.)*.38)+mix(skyGround,skyLow,.6)*.9); gl_FragColor=vec4(air(c,w),1.); ${END} }`;
const FLAME_V = `attribute vec4 place; varying vec2 q; varying float seed; void main(){ q=position.xy; seed=place.x*3.1+place.z*1.7; vec4 v=viewMatrix*modelMatrix*vec4(place.xyz,1.); v.xy+=vec2(position.x*.62,position.y+.42)*place.w; v.z+=.12; gl_Position=projectionMatrix*v; }`;
const FLAME_F = `uniform float hour; varying vec2 q; varying float seed; ${NOISE} void main(){ float y=q.y+.5,t=hour*1.5+seed; float drift=(n1(vec2(seed+.12,y*2.8-t*1.09))-.5)*.43*y*y+(n1(vec2(seed+8.3,y*5.9-t*1.8))-.5)*.18*y; float x=(q.x+drift)*2.; float width=.60*pow(max(0.,1.-y),.78)*smoothstep(-.082,.16,y); float body=1.-smoothstep(width*.19,width+.045,abs(x)); float lick=n1(vec2(x*2.4+seed,y*3.8-t*1.8))*.72+n1(vec2(x*6.4,y*8.-t*2.4))*.28; float a=body*smoothstep(y*1.02-.12,y*1.02+.34,lick+.22*(1.-y)); float heat=clamp(a*1.35-y*.55,0.,1.); vec3 c=mix(vec3(.46,.092,.018),vec3(.88,.31,.075),smoothstep(.05,.45,heat)); c=mix(c,vec3(1.,.78,.40),smoothstep(.45,.95,heat)); gl_FragColor=vec4(c*a*.95,a*.58);
  #include <colorspace_fragment>
  }`;
const SMOKE_V = `attribute vec4 place; attribute vec4 more; attribute vec3 tone; uniform float hour; varying vec2 q; varying float k,seed; varying vec3 c; void main(){ float t=fract(hour*.035*(8./more.y)+more.w); q=position.xy*2.; seed=more.w*17.; k=more.z*smoothstep(0.,.12,t)*pow(1.-t,1.4); c=tone; vec3 p=place.xyz+vec3(t*t*more.y*.35+sin(hour*.3+more.w*9.)*.2*t,t*more.y,sin(hour*.21+more.w*20.)*.3*t); vec4 v=viewMatrix*vec4(p,1.); v.xy+=position.xy*place.w*(.35+1.6*t); gl_Position=projectionMatrix*v; }`;
const SMOKE_F = `uniform float hour; uniform vec3 sunCol; varying vec2 q; varying float k,seed; varying vec3 c; ${NOISE} void main(){ float d=length(q), n=n1(q*1.7+seed+hour*.12)*.6+n1(q*4.1-seed-hour*.2)*.4; float a=k*smoothstep(1.,.15,d+(n-.5)*.9); gl_FragColor=vec4(c*(.55+.45*n),a); ${END} }`;
const MOTE_V = `attribute vec4 place; uniform float hour,tall; uniform vec3 low,size; varying float glow; void main(){ vec3 p=low+mod(place.xyz*size+vec3(.05*hour+.062*sin(hour*.13+place.w*40.),-.014*hour*(.25+place.w),.045*cos(hour*.15+place.w*60.)),size); vec4 v=viewMatrix*vec4(p,1.); gl_Position=projectionMatrix*v; gl_PointSize=clamp((.011+.017*place.w)*projectionMatrix[1][1]*tall*.5/-v.z,1.,3.5); vec3 q=(p-low)/size; vec3 e=smoothstep(0.,.18,q)*smoothstep(1.,.82,q); glow=e.x*e.y*e.z*(.62+.38*(.5+.5*sin(hour*.24+place.w*90.))); }`;
const MOTE_F = `uniform vec3 tone; varying float glow; void main(){ float d=length(gl_PointCoord-.5); gl_FragColor=vec4(tone*glow*.5*(1.-smoothstep(.08,.5,d)),1.); }`;
const BIRD_V = `attribute vec4 place; attribute vec4 ring; uniform float hour; varying vec3 w; void main(){ float a=ring.x*6.283+hour*ring.y; float r=ring.z*(.8+.2*sin(hour*.11+ring.x*9.)); vec3 o=place.xyz+vec3(cos(a)*r,sin(hour*.23+ring.x*30.)*1.1,sin(a)*r); vec3 f=vec3(-sin(a),0.,cos(a))*sign(ring.y), s=vec3(cos(a),0.,sin(a)); float beat=sin(hour*(7.+ring.w*3.)+ring.x*40.)*smoothstep(-.3,.5,sin(hour*.4+ring.x*20.)); vec3 p=o+(f*position.z+s*position.x)*place.w+vec3(0.,abs(position.x)*beat*.7*place.w,0.); w=p; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const BIRD_F = `uniform vec3 tone; varying vec3 w; ${AIR} void main(){ gl_FragColor=vec4(air(tone,w),1.); ${END} }`;

function fluff() { // soft cloud, repeating; worked out once
  const n = 256, a = new Float32Array(n * n); let seed = 11; const roll = () => (seed = seed * 16807 % 2147483647) / 2147483647;
  for (let o = 0, f = 4, k = 1; o < 6; o++, f *= 2, k *= .52) { const g = Float32Array.from({ length: f * f }, roll); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const u = x / n * f, v = y / n * f, i = u | 0, j = v | 0, p = u - i, q = v - j, s = p * p * (3 - 2 * p), t = q * q * (3 - 2 * q), G = (a, b) => g[(b % f) * f + a % f]; a[y * n + x] += k * ((G(i, j) * (1 - s) + G(i + 1, j) * s) * (1 - t) + (G(i, j + 1) * (1 - s) + G(i + 1, j + 1) * s) * t); } }
  let lo = 9, hi = -9; for (const v of a) { lo = min(lo, v); hi = max(hi, v); } const d = new Uint8Array(n * n); a.forEach((v, i) => { d[i] = (v - lo) / (hi - lo) * 255; });
  const t = new T.DataTexture(d, n, n, T.RedFormat); Object.assign(t, { wrapS: T.RepeatWrapping, wrapT: T.RepeatWrapping, minFilter: T.LinearMipmapLinearFilter, magFilter: T.LinearFilter, generateMipmaps: true, unpackAlignment: 1, needsUpdate: true }); return t;
}
function weave({ cols, each, mark, fringe, drop, shape }, wide) { // a hanging's picture: stripes, a plain mark, a fringe or swallow tail
  const H = 256, W = clamp(Math.round(H * wide / drop), 48, 512), c = Object.assign(document.createElement('canvas'), { width: W, height: H }), x = c.getContext('2d'), u = H / drop; x.fillStyle = cols[0]; x.fillRect(0, 0, W, H);
  if (cols.length > 1) { const k = each * u; for (let y = 0, i = 0; y < H; y += k, i++) { x.fillStyle = cols[i % cols.length]; x.fillRect(0, y, W, k + 1); } }
  for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(${i % 2 ? '255,240,210' : '20,8,10'},.05)`; x.fillRect(Math.random() * W, Math.random() * H, 1 + Math.random() * 20, 1); }
  const gold = fringe || '#d9b262'; x.fillStyle = gold; x.fillRect(0, 0, W, 5); x.fillRect(0, H * .9, W, 4); x.fillRect(4, 0, 3, H * .9); x.fillRect(W - 7, 0, 3, H * .9);
  if (mark) { const r = min(W, H) * .27, X = W / 2, Y = H * .44; x.translate(X, Y); x.fillStyle = x.strokeStyle = gold; x.lineWidth = r * .12; x.beginPath();
    if (mark === 'disc') { x.arc(0, 0, r * .62, 0, 7); x.fill(); x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke(); }
    else if (mark === 'star') { for (let i = 0; i < 16; i++) { const a = i * PI / 8, q = i % 2 ? r * .42 : r * 1.05; x.lineTo(sin(a) * q, -cos(a) * q); } x.fill(); }
    else if (mark === 'palm') { x.lineWidth = r * .1; x.beginPath(); x.moveTo(-r * .1, r); x.quadraticCurveTo(-r * .02, 0, -r * .05, -r * .35); x.lineTo(r * .05, -r * .35); x.quadraticCurveTo(r * .03, 0, r * .12, r); x.fill(); for (const [a, l] of [[-1.9, .8], [-1.35, 1], [-.75, 1], [-.2, .85], [.3, .85], [.8, 1], [1.4, 1], [1.95, .8]]) { const X = sin(a) * r * l, Y = -r * .35 - cos(a) * r * .62 * l; x.beginPath(); x.moveTo(0, -r * .38); x.quadraticCurveTo(X * .55, Y - r * .3, X, Y + r * .22); x.quadraticCurveTo(X * .5, Y + r * .02, 0, -r * .28); x.fill(); } }
    else if (mark === 'bull') { x.moveTo(0, r * .9); x.quadraticCurveTo(-r * .5, r * .3, -r * .42, -r * .25); x.lineTo(r * .42, -r * .25); x.quadraticCurveTo(r * .5, r * .3, 0, r * .9); x.fill(); x.beginPath(); x.arc(0, -r * .75, r * .72, .25, PI - .25); x.stroke(); }
    else if (mark === 'tower') { x.fillRect(-r * .6, -r * .5, r * 1.2, r * 1.4); for (const i of [-1, 0, 1]) x.fillRect(i * r * .47 - r * .16, -r * .85, r * .32, r * .4); x.fillStyle = cols[0]; x.beginPath(); x.arc(0, r * .3, r * .24, PI, 0); x.lineTo(r * .24, r * .9); x.lineTo(-r * .24, r * .9); x.fill(); }
    x.setTransform(1, 0, 0, 1, 0, 0); }
  x.globalCompositeOperation = 'destination-out'; if (shape === 'tail') { x.beginPath(); x.moveTo(0, H); x.lineTo(W / 2, H * .74); x.lineTo(W, H); x.fill(); } else if (shape === 'point') { x.beginPath(); x.moveTo(0, H); x.lineTo(0, H * .74); x.lineTo(W / 2, H); x.fill(); x.beginPath(); x.moveTo(W, H); x.lineTo(W, H * .74); x.lineTo(W / 2, H); x.fill(); } else for (let i = 0; i < W; i += 8) x.fillRect(i, H * .94, 4, H);
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t;
}

// ---------------------------------------------------------------- the arena
export function makeRound(packet, board) {
  const { head: H, data, start, sheets, leaves, grain, lite } = packet, root = new T.Group(), hour = { value: 0 }, still = { value: board.still ? 0 : 1 }, made = []; root.name = 'Round arena ' + H.name;
  const keep = o => { made.push(o); return o; }, sunE = H.sunlight[1] / PI, sunCol = srgb(H.sunlight[0]).multiplyScalar(sunE), skyK = H.sky.light ?? 1, air = { sunDir: { value: new T.Vector3(...H.sun) }, sunCol: { value: sunCol }, skyTop: { value: srgb(H.sky.top).multiplyScalar(skyK) }, skyLow: { value: srgb(H.sky.low).multiplyScalar(skyK) }, skyGround: { value: srgb(H.sky.ground).multiplyScalar(skyK) }, hazeCol: { value: srgb(H.haze.colour).multiplyScalar(skyK) }, hazeHigh: { value: srgb(H.haze.high).multiplyScalar(skyK) }, hazeK: { value: new T.Vector4(H.haze.near, H.haze.far, H.haze.most ?? .8, 0) } };
  const mat = (v, f, uniforms, more) => keep(new T.ShaderMaterial({ vertexShader: v, fragmentShader: f, uniforms: { ...air, ...uniforms }, ...more })), add = (m, order) => { m.raycast = () => {}; m.userData.visualOnly = true; if (order != null) m.renderOrder = order; root.add(m); return m; };
  const arr = (Kind, at, n) => new Kind(data, start + at, n), attr = (a, n, norm) => new T.BufferAttribute(a, n, norm);
  let triangles = 0;
  // what stands still
  const skins = {}; for (const s in sheets) skins[s] = mat(BAKED_V, BAKED_F, { map: { value: sheets[s] }, grain: { value: grain } }, { defines: lite ? { LITE: 1 } : {}, name: 'round ' + s });
  for (const m of H.meshes) {
    const g = keep(new T.BufferGeometry()), p = attr(arr(Uint16Array, m.p, m.v * 3), 3, true); g.setAttribute('position', p); g.setAttribute('uv', attr(arr(Uint16Array, m.uv, m.v * 2), 2, true)); g.setAttribute('kind', attr(arr(Uint8Array, m.k, m.v), 1)); g.setIndex(attr(m.wide ? arr(Uint32Array, m.ix, m.i) : arr(Uint16Array, m.ix, m.i), 1)); g.boundingBox = new T.Box3(new T.Vector3(), new T.Vector3(1, 1, 1)); g.boundingSphere = new T.Sphere(new T.Vector3(.5, .5, .5), .8661);
    const o = new T.Mesh(g, skins[m.sheet]); o.position.fromArray(m.lo); o.scale.fromArray(m.range); o.name = 'round ' + m.sheet; o.matrixAutoUpdate = false; o.updateMatrix(); add(o, -4); triangles += m.i / 3;
  }
  // plants, people and other small things
  const live = {}; for (const what of ['leaf', 'live']) live[what] = { map: { value: leaves }, hour, still };
  for (const k of H.kinds) {
    const base = { position: attr(arr(Float32Array, k.p, k.v * 3), 3), normal: attr(arr(Int8Array, k.nn, k.v * 4), 4, true), uv: attr(arr(Float32Array, k.uv, k.v * 2), 2), tone: attr(arr(Uint8Array, k.c, k.v * 4), 4, true) }, M = arr(Float32Array, k.m, k.n * 16), tint = arr(Float32Array, k.t, k.n * 4), lit = arr(Float32Array, k.l, k.n), index = attr(arr(Uint16Array, k.ix, k.i), 1), leaf = k.what === 'leaf';
    const m = mat(LIVE_V, LIVE_F, { ...live[k.what], top: { value: k.top } }, { defines: leaf ? { LEAF: 1 } : {}, side: leaf ? T.DoubleSide : T.FrontSide, alphaToCoverage: leaf && !lite, name: 'round ' + k.what });
    // in eighths round the court, so those behind the camera are left out
    const parts = new Map(); for (let i = 0; i < k.n; i++) { const x = M[i * 16 + 12], z = M[i * 16 + 14], r = Math.hypot(x, z), s = k.n * k.i < 60000 ? 0 : r < 9 ? 8 : (Math.floor((Math.atan2(x, z) / (2 * PI) + .5) * 5) % 5) + (r > 45 ? 9 : 0); parts.set(s, [...parts.get(s) || [], i]); }
    for (const ids of parts.values()) {
      const g = keep(new T.BufferGeometry()); for (const a in base) g.setAttribute(a, base[a]); g.setIndex(index); g.setAttribute('mine', new T.InstancedBufferAttribute(Float32Array.from(ids.flatMap(i => [...tint.subarray(i * 4, i * 4 + 4)])), 4)); g.setAttribute('lit', new T.InstancedBufferAttribute(Float32Array.from(ids, i => lit[i]), 1));
      const o = keep(new T.InstancedMesh(g, m, ids.length)); ids.forEach((i, j) => o.instanceMatrix.array.set(M.subarray(i * 16, i * 16 + 16), j * 16)); o.computeBoundingSphere(); o.boundingSphere.radius += .5; o.name = 'round ' + k.name; add(o, leaf ? -2 : -3); triangles += k.i / 3 * ids.length;
    }
  }
  // the sky
  const puff = keep(fluff()), sky = add(new T.Mesh(keep(new T.SphereGeometry(1, 32, 20)), mat(SKY_V, SKY_F, { fluff: { value: puff }, hour, cloud: { value: H.sky.cloud ?? .5 }, cloudCol: { value: srgb(H.sky.cloudColour || '#fff6ea').multiplyScalar(1.05 * skyK) } }, { side: T.BackSide, depthWrite: false, name: 'round sky' })), -1); sky.frustumCulled = false; // drawn after the solid things, so only where sky is seen
  for (const w of H.water) { const s = new T.Shape(w.pts.map(p => new T.Vector2(p[0], -p[2]))), g = keep(new T.ShapeGeometry(s)).rotateX(-PI / 2).translate(0, w.pts[0][1], 0); add(new T.Mesh(g, mat(WATER_V, WATER_F, { hour, wave: { value: w.wave }, size: { value: { pool: .6, river: 1.3, sea: 5 }[w.kind] || 1 }, flow: { value: new T.Vector2(...w.flow) }, deep: { value: srgb(w.deep) }, shallow: { value: srgb(w.shallow) } }, { side: T.DoubleSide, name: 'round water' })), -3); }
  H.cloths.forEach((c, i) => { const a = new T.Vector3(...c.a), b = new T.Vector3(...c.b), d = b.clone().sub(a), wide = d.length(), g = keep(new T.PlaneGeometry(1, 1, 12, 12)), p = g.attributes.position; for (let j = 0; j < p.count; j++) { const u = p.getX(j) + .5, v = .5 - p.getY(j); p.setXYZ(j, a.x + d.x * u, a.y + d.y * u - v * c.drop, a.z + d.z * u); } g.computeBoundingSphere(); g.boundingSphere.radius += .5; const face = new T.Vector3(-d.z, 0, d.x).normalize(); add(new T.Mesh(g, mat(CLOTH_V, CLOTH_F, { map: { value: keep(weave(c, wide)) }, hour, still, amp: { value: c.sway }, drop: { value: c.drop }, seed: { value: i * 2.3 }, face: { value: face } }, { side: T.DoubleSide, name: 'round cloth' })), -3); });
  const cards = (rows, v, f, uniforms, more, order) => { const g = keep(new T.InstancedBufferGeometry()), c = new T.PlaneGeometry(1, 1); g.index = c.index; g.setAttribute('position', c.attributes.position); for (const [n, size, list] of rows) g.setAttribute(n, new T.InstancedBufferAttribute(Float32Array.from(list.flat()), size)); g.instanceCount = rows[0][2].length; const o = add(new T.Mesh(g, mat(v, f, uniforms, { transparent: true, depthWrite: false, ...more })), order); o.frustumCulled = false; return o; };
  if (H.fires.length) cards([['place', 4, H.fires]], FLAME_V, FLAME_F, { hour }, { toneMapped: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, name: 'round fire' }, 1);
  if (H.smoke.length && !board.still) { const r = H.smoke.flatMap((s, i) => Array.from({ length: lite ? 6 : 11 }, (_, j) => ({ s, t: (j + i * .37) / (lite ? 6 : 11) }))); cards([['place', 4, r.map(({ s }) => [...s.at, s.size])], ['more', 4, r.map(({ s, t }) => [s.size, s.tall, s.k, t % 1])], ['tone', 3, r.map(({ s }) => srgb(s.tone).toArray())]], SMOKE_V, SMOKE_F, { hour }, { name: 'round smoke' }, 2); }
  const tall = { value: 800 }; if (H.motes && !board.still) { const { n, low, size, tone } = H.motes, k = lite ? n >> 1 : n, g = keep(new T.BufferGeometry()); let seed = 7; const roll = () => (seed = seed * 16807 % 2147483647) / 2147483647; g.setAttribute('position', attr(new Float32Array(k * 3), 3)); g.setAttribute('place', attr(Float32Array.from({ length: k * 4 }, roll), 4)); const o = add(new T.Points(g, mat(MOTE_V, MOTE_F, { hour, tall, low: { value: new T.Vector3(...low) }, size: { value: new T.Vector3(...size) }, tone: { value: srgb(tone) } }, { transparent: true, depthWrite: false, toneMapped: false, blending: T.AdditiveBlending })), 2); o.frustumCulled = false; }
  for (const b of H.birds) { const g = keep(new T.InstancedBufferGeometry()); g.setAttribute('position', attr(new Float32Array([0, 0, .5, -1, 0, -.1, 0, 0, -.25, 0, 0, .5, 0, 0, -.25, 1, 0, -.1, 0, 0, -.2, -.16, 0, -.6, .16, 0, -.6]), 3)); g.setAttribute('place', new T.InstancedBufferAttribute(Float32Array.from(Array.from({ length: b.n }, (_, i) => [b.at[0], b.at[1] + (i % 5) * .8, b.at[2], b.size]).flat()), 4)); g.setAttribute('ring', new T.InstancedBufferAttribute(Float32Array.from(Array.from({ length: b.n }, (_, i) => [(i * .137 + (i % 3) * .05) % 1, b.speed * (i % 7 === 6 ? -1 : 1), b.r * (.7 + .5 * ((i * 7 % 10) / 10)), (i * 3 % 10) / 10]).flat()), 4)); g.instanceCount = b.n; const o = add(new T.Mesh(g, mat(BIRD_V, BIRD_F, { hour, tone: { value: srgb(b.tone) } }, { side: T.DoubleSide, name: 'round birds' })), -3); o.frustumCulled = false; }
  // where champions' shadows fall: in full sun the painted floor already holds the rest
  const bounce = srgb(H.sky.low).lerp(srgb(H.sky.top), .5).multiplyScalar(skyK * .86), straight = sunCol.clone().multiplyScalar(H.sun[1]), part = k => Math.pow(bounce[k] / (bounce[k] + straight[k]), 1 / 2.05), shade = keep(new T.ShadowMaterial({ depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, toneMapped: false, blending: T.CustomBlending, blendSrc: T.DstColorFactor, blendDst: T.OneMinusSrcAlphaFactor }));
  shade.onBeforeCompile = o => { o.fragmentShader = o.fragmentShader.replace(/}\s*$/, `gl_FragColor = vec4(vec3(${['r', 'g', 'b'].map(k => part(k).toFixed(4))}) * gl_FragColor.a, gl_FragColor.a); }`); }; shade.customProgramCacheKey = () => 'round shade ' + H.name;
  const fall = add(new T.Mesh(keep(new T.PlaneGeometry(15.6, 15.6).rotateX(-PI / 2)), shade), 0); fall.position.y = .012; fall.receiveShadow = true;

  // the camera's view of it all
  const top = arr(Uint16Array, H.tall.at, H.tall.n ** 2), N = H.tall.n, height = (x, z) => { const i = Math.round(x / H.tall.step) + (N >> 1), j = Math.round(z / H.tall.step) + (N >> 1); return i < 0 || j < 0 || i >= N || j >= N ? 0 : top[j * N + i] / 100 + H.tall.base; };
  // A view is a place to stand and a way to look. The camera turns about a spot on that line: the furthest one it can see and reach, not a point inside a wall.
  const views = H.views.map(v => { const c = cos(v.pitch), d = [sin(v.yaw) * c, sin(v.pitch), cos(v.yaw) * c], eye = v.look.map((x, i) => x + d[i] * v.dist); let far = 0; for (let k = 1; k <= v.dist; k += .5) { const [x, y, z] = eye.map((e, i) => e - d[i] * k); if (y < height(x, z) + .75) break; if (Math.hypot(x, z) < 15) far = k; } return far > 3 && far < v.dist - .6 ? { ...v, look: eye.map((e, i) => e - d[i] * far), dist: far } : v; });
  const s = H.sun, mix = (a, b, k) => srgb(a).lerp(srgb(b), k).getHex(), A = { fog: [srgb(H.haze.colour).getHex(), H.haze.near, H.haze.far * 1.3], hemi: [mix(H.sky.low, H.sky.top, .45), srgb(H.sky.ground).getHex(), PI * skyK * .92], sun: [srgb(H.sunlight[0]).getHex(), H.sunlight[1], s[0] * 18, s[1] * 18, s[2] * 18], exposure: H.exposure ?? 1, dais: 0x3a3028, ground: true };
  return { name: H.name, root, A, height, views, triangles, update(t) { hour.value = t; tall.value = board.R?.domElement.height || 800; }, still(on) { still.value = on ? 0 : 1; }, dispose() { for (const m of made) m.dispose?.(); root.clear(); } };
}
export const forget = p => { for (const t of [...Object.values(p.sheets), p.leaves, p.grain]) t.dispose(); };
