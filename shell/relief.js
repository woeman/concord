// The title's picture: the land between the rivers, cut in stone, its water set in blue glaze and lit by one lamp that
// follows the pointer. The ground is painted once into two small pictures (where the water is, where the land rises), and a
// shader lights them. Without WebGL the same pictures are shown flat.
import { RIVERS } from './places.js';
import { landmark } from '../guide/landmarks.js';
const BOX = { w: 28.6, e: 54.6, s: 24.2, n: 42.2 }, K = 1 / Math.cos(35 * Math.PI / 180);
const RANGES = [
  [[28.8, 37.2], [30.4, 37.3], [32, 36.9], [33.6, 37], [35, 37.6]], [[29.5, 40.5], [31.6, 40.8], [33.6, 41.2], [35.4, 40.9]], // crests of the mountains, roughly, west to east
  [[35, 37.3], [36.2, 37.6], [37.4, 38], [38.6, 38.2], [40, 38.6], [41.6, 38.5], [43, 37.9], [44.2, 37.5]],
  [[35.2, 40.3], [37.5, 40.4], [39.5, 40.3], [41.5, 40.6], [43.5, 40.4]],
  [[44.2, 37.6], [45, 36.6], [45.9, 35.6], [46.8, 34.5], [48, 33.6], [49.3, 32.8], [50.6, 31.6], [51.6, 30.4], [52.8, 29.2]],
  [[45.4, 37.7], [46.6, 36.4], [48, 35.2], [49.6, 34], [51, 32.8], [52.4, 31.4], [53.6, 30.2]],
  [[48, 37.4], [49.6, 36.7], [51.2, 36.1], [53, 35.9]], [[36, 34], [36.3, 35], [36.2, 36]],
];
const GULF = [[47.7, 30.02], [48.1, 29.95], [48.6, 29.95], [49.1, 30.1], [49.6, 30.05], [50.1, 30.1], [50.4, 29.6], [50.8, 29], [51.1, 28.3], [51.4, 27.85], [52.6, 27.4], [53.8, 26.7], [55, 26.5], [55, 24.15], [52.6, 24.2], [51.6, 24.3], [51.55, 25.3], [51.25, 26.1], [50.9, 25.6], [50.75, 24.9], [50.2, 25.7], [50.15, 26.5], [49.65, 27], [48.85, 27.7], [48.4, 28.5], [48.1, 29], [47.95, 29.35], [47.75, 29.6]];
const CASPIAN = [[48.9, 38.4], [49.1, 37.6], [50, 37.35], [51.2, 36.75], [52.6, 36.75], [54, 36.9], [54, 41.5], [49.4, 41.5], [49.5, 40.3], [49, 39.4]];
const LAKES = [[43.0, 38.6, .5, .34], [45.45, 37.7, .22, .55], [43.5, 33.95, .14, .3]];
const MED = [[36.15, 36.85], [35.85, 36.3], [35.75, 35.6], [35.95, 34.7], [35.5, 33.8], [35.0, 32.8], [34.6, 31.8], [34.1, 31.25], [33.2, 31.1], [32.3, 31.25], [31.4, 31.55], [30.3, 31.4], [29, 30.9], [27, 31], [27, 36.6], [29.2, 36.3], [30.6, 36.75], [31.6, 36.7], [32.5, 36.1], [33.6, 36.15], [34.2, 36.55], [35, 36.7], [35.5, 36.6]];
const CYPRUS = [[32.3, 35.05], [32.9, 35.35], [33.6, 35.35], [34.5, 35.65], [33.95, 35.2], [33.9, 34.98], [33.0, 34.6], [32.45, 34.75]];
const RED = [[32.5, 29.95], [32.75, 29.3], [33.2, 28.75], [33.65, 28.2], [34.25, 27.73], [34.45, 28.2], [34.65, 28.9], [34.92, 29.53], [35, 29.35], [34.8, 28.6], [34.6, 28.05], [35.2, 28], [35.7, 27.35], [36.45, 26.23], [37.27, 25.02], [38.1, 24], [38.1, 23], [35.6, 23], [35.5, 23.9], [34.9, 25.07], [34.28, 26.1], [33.8, 27.25], [33.1, 28.35], [32.4, 29.4]];
const BLACK = [[27, 41.2], [29.1, 41.2], [31.2, 41.15], [32.6, 41.8], [34, 42], [35.1, 42.02], [36.4, 41.3], [38.4, 41], [40, 41.05], [41.6, 41.6], [41.6, 43], [27, 43]];

export function makeRelief(canvas, { lit = {}, calm = false } = {}) {
  let W = 0, H = 0, view = null, raf = 0, near = null; const want = { ...lit }, now = { vassalia: .3, agora: .3, yew: .3 };
  // Fit: keep the rivers in the free part of the page. `free` is a CSS-pixel box.
  // After close(), the picture sits on one place instead.
  function fit(free) {
    const w = (BOX.e - BOX.w), h = (BOX.n - BOX.s) * K;
    if (near) {
      const s = Math.min(free.w, free.h * 1.25) / near.span; view = { s, x: free.x + free.w / 2 - (near.at[0] - BOX.w) * s, y: free.y + free.h / 2 - (BOX.n - near.at[1]) * K * s, w: w * s, h: h * s, q: Math.max(1, s / 58) }; return;
    }
    const s = Math.min(free.w / 13.6, free.h / (10.6 * K));
    view = { s, q: 1, x: free.x + free.w / 2 - (44.5 - BOX.w) * s, y: free.y + free.h / 2 - (BOX.n - 35.1) * K * s, w: w * s, h: h * s };
  }
  const spot = ([lo, la]) => [view.x + (lo - BOX.w) * view.s, view.y + (BOX.n - la) * K * view.s];

  // ---- the two pictures, in map space ----
  const PX = 1500, PY = Math.round(PX * (BOX.n - BOX.s) * K / (BOX.e - BOX.w));
  const page = () => Object.assign(document.createElement('canvas'), { width: PX, height: PY }), p = ([lo, la]) => [(lo - BOX.w) / (BOX.e - BOX.w) * PX, (BOX.n - la) / (BOX.n - BOX.s) * PY];
  const path = (c, pts, close) => { // a smooth course through every point, with a little meander on the plain
    const q = pts.map(p); c.beginPath(); c.moveTo(...q[0]);
    for (let i = 0; i < q.length - 1; i++) { const a = q[i - 1] || q[i], b = q[i], d = q[i + 1], e = q[i + 2] || d; c.bezierCurveTo(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, d[0], d[1]); }
    if (close) c.closePath();
  };
  function water() {
    const out = page(), c = out.getContext('2d'); c.fillStyle = '#000'; c.fillRect(0, 0, PX, PY); c.globalCompositeOperation = 'lighter'; c.lineCap = c.lineJoin = 'round';
    const run = (pts, col, w) => { for (const [k, a, b] of [[4.2, .16, 9], [2.2, .3, 4], [1, 1, .8]]) { c.filter = `blur(${b}px)`; c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = w * k; path(c, pts); c.stroke(); } c.globalAlpha = 1; };
    const grow = (pts, col, a, b) => { for (let i = 0; i < pts.length - 1; i++) { const t = i / (pts.length - 1); run(pts.slice(Math.max(0, i - 1), i + 2), col, a + (b - a) * t); } };
    void grow; run(RIVERS.vassalia, '#f00', 5.2); run(RIVERS.agora, '#0f0', 5.2); run(RIVERS.yew, '#00f', 4.6); run(RIVERS.one, '#fff', 8);
    return out;
  }
  function land() { // red: open water. green: high ground. blue: small streams off the crests
    const out = page(), c = out.getContext('2d'); c.fillStyle = '#000'; c.fillRect(0, 0, PX, PY); c.globalCompositeOperation = 'lighter'; c.lineCap = c.lineJoin = 'round';
    for (const [w, a, b] of [[120, .34, 34], [60, .34, 16], [22, .3, 7]]) { c.filter = `blur(${b}px)`; c.strokeStyle = `rgba(0,255,0,${a})`; c.lineWidth = w; for (const r of RANGES) { path(c, r); c.stroke(); } }
    c.filter = 'blur(1.6px)'; c.fillStyle = '#f00';
    for (const s of [GULF, CASPIAN, MED, BLACK, RED]) { path(c, s, true); c.fill(); }
    c.globalCompositeOperation = 'source-over'; c.fillStyle = 'rgb(0,60,0)'; path(c, CYPRUS, true); c.fill(); c.globalCompositeOperation = 'lighter'; c.fillStyle = '#f00';
    for (const [lo, la, a, b] of LAKES) { const [x, y] = p([lo, la]); c.beginPath(); c.ellipse(x, y, a * PX / (BOX.e - BOX.w), b * PY / (BOX.n - BOX.s), .3, 0, 7); c.fill(); }
    let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    c.filter = 'blur(.7px)'; c.strokeStyle = 'rgba(0,0,255,.75)'; c.lineWidth = 1.5;
    for (const [key, side] of [['agora', 1], ['agora', -1], ['vassalia', -1], ['yew', 1]]) for (const pt of RIVERS[key].slice(1, -3)) { if (rnd() < .3) continue; const l = .5 + rnd() * 1.1, up = side * (.35 + rnd() * .5); path(c, [pt, [pt[0] + l * .4, pt[1] + up * .5], [pt[0] + l * .75 * Math.abs(side), pt[1] + up * .75], [pt[0] + l, pt[1] + up * 1.1]]); c.stroke(); }
    return out;
  }

  const gl = canvas.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'low-power' });
  if (!gl) return { fit, spot, light() {}, size() {}, stop() {}, close(o) { near = o; }, plain: true };
  const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  const FS = `precision highp float;
uniform sampler2D W,L,M;uniform vec2 R;uniform vec4 V,G,B;uniform vec3 St,Wt;uniform float q;uniform vec3 on;uniform vec2 lamp;uniform float T,dpr;
#define Z (V.z*.7308/q)
float h(vec2 p){p=fract(p*vec2(127.1,311.7));p+=dot(p,p+34.5);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return s;}
vec2 uv(vec2 c){return (c-V.xy)/V.zw;}
float edge(vec2 u){vec2 d=min(u,1.-u);return smoothstep(-.02,.05,min(d.x,d.y));}
vec4 wat(vec2 u){return texture2D(W,clamp(u,0.,1.))*edge(u);}
vec4 lan(vec2 u){vec4 l=texture2D(L,clamp(u,.003,.997));return l;}
float riv(vec3 w){return max(w.r,max(w.g,w.b));}
// one place close up: its landmark, cut into the same stone
// red: height. green: water. blue: up to a third, bare rock; above that, a hole the lamp does not reach
vec3 mk(vec2 c){vec2 m=(c-B.xy)/B.z+.5;if(B.w<.5||min(m.x,m.y)<0.||max(m.x,m.y)>1.)return vec3(0.);
  if(G.x>.5){vec2 g=c/Z;m+=(vec2(fb(g*34.),fb(g*34.+7.))-.5)*.045;} // rock has no clean edges
  return texture2D(M,m).rgb;}
float bank(vec4 w,vec3 m){return max(q>1.?riv(w.rgb)*.72:riv(w.rgb),m.y);}
float H(vec2 c){vec2 u=uv(c);vec4 w=wat(u),l=lan(u);vec2 g=c/Z;
  float ridge=1.-abs(2.*fb(g*22.+3.)-1.);
  float up=l.g*(.35+1.15*ridge*ridge);
  float plain=.10*fb(g*9.)+.045*fb(g*70.);
  float chisel=.0032*sin((g.x*.6+g.y)*620.+16.*fb(g*11.))*smoothstep(.35,.65,fb(g*17.+5.));
  vec3 mm=mk(c);float cut=smoothstep(.10,.62,bank(w,mm));
  float sea=smoothstep(.25,.62,l.r);
  float dn=G.z*.13*pow(.5+.5*sin((g.x*.45+g.y)*105.+9.*fb(g*5.)),2.)*(1.-sea);
  float m=mm.x*(1.-cut);return up*(1.-(G.x>.5?.35:.8)*smoothstep(0.,.1,m))+plain+dn+chisel*(1.-sea)-.42*cut-.38*sea-.05*l.b+(q>1.?.5:0.)*m;}
void main(){
  vec2 c=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y)/dpr;vec2 u=uv(c);
  float e=1.1;float hh=H(c);
  vec3 N=normalize(vec3(-(H(c+vec2(e,0))-H(c-vec2(e,0))),-(H(c+vec2(0,e))-H(c-vec2(0,e))),.17));
  vec4 w=wat(u),l=lan(u);vec3 mm=mk(c);float bk=bank(w,mm),r=smoothstep(.34,.66,bk),sea=smoothstep(.45,.6,l.r);
  // stone
  vec2 g=c/Z;float grain=fb(g*46.),vein=smoothstep(.47,.5,fb(g*6.+fb(g*13.)))*smoothstep(.53,.5,fb(g*6.+fb(g*13.)));
  vec3 st=mix(vec3(.60,.45,.33),vec3(.76,.62,.47),grain);st=mix(st,vec3(.50,.33,.24),l.g*.55);st*=1.-.16*vein;st*=.93+.14*n(c*.57);st*=St;
  if(q>1.){float wet=smoothstep(.004,.16,max(riv(w.rgb),mm.y))*(1.-r);st=mix(st,vec3(.30,.42,.16)*(.6+.8*grain),clamp(wet*G.y*(.35+.9*fb(g*30.)),0.,.85)*(1.-smoothstep(.02,.2,mm.x)));
    st=mix(st,vec3(.66,.79,.97),G.x*smoothstep(.17,.36,l.g*(.3+1.2*fb(g*22.+3.)))*.9*(1.-smoothstep(.02,.24,mm.b)));}
  st=mix(st,st*1.22+.05,smoothstep(.05,.3,mm.x)*(1.-G.x));st*=1.-.30*smoothstep(.02,.24,mm.b);
  // the lamp, low over the stone, and a cool evening from the north
  vec3 P=vec3(lamp-c,62.+Z*.05);float d=length(P)/Z;vec3 Ld=normalize(P);
  float fl=.96+.025*sin(T*7.3)+.02*sin(T*11.1+1.);
  float lam=max(dot(N,Ld),0.)*fl/(1.+7.5*d*d);
  vec3 sky=normalize(vec3(-.55,-.62,.56));float amb=max(dot(N,sky),0.);
  vec3 col=st*(vec3(1.55,1.12,.70)*lam*1.55+vec3(.20,.24,.30)*(.32+.95*amb));
  // glaze: blue where the water is, brighter where a river is chosen, moving slowly to the sea
  float who=dot(w.rgb,vec3(1.))>.01?dot(w.rgb/(w.r+w.g+w.b),on):mm.y;if(q>1.)who=max(who,mm.y)*.5;
  float f1=fb(vec2(c.x*.045-T*.16,c.y*.045-T*.24)),f2=fb(vec2(c.x*.13-T*.3,c.y*.12-T*.42));
  vec3 deep=vec3(.018,.105,.20),bright=vec3(.05,.42,.62);
  vec3 gz=mix(deep,bright,.25+.5*f1)*Wt;
  vec3 Nw=normalize(vec3((f2-.5)*.5,(f1-.5)*.5,1.));vec3 hv=normalize(Ld+vec3(0.,0.,1.));
  float sp=pow(max(dot(Nw,hv),0.),70.)/(1.+3.*d*d);
  vec3 riverc=gz*(.35+1.3*who)*(.5+1.7*lam)+vec3(.10,.55,.72)*Wt*who*(.22+.5*pow(f2,2.))+vec3(1.,.86,.6)*sp*(.25+.6*who);
  vec3 seac=mix(deep*.8,vec3(.03,.24,.34),f1)*Wt*(.75+1.8*lam)+vec3(1.,.86,.6)*sp*.35;
  col=mix(col,seac,sea);col=mix(col,riverc,r*(1.-sea));
  // gilt line where stone meets glaze
  float rim=smoothstep(.2,.36,bk)*(1.-r)*(1.-sea);col=mix(col,vec3(.93,.70,.36)*(.18+1.5*lam),rim*.5*(.35+.65*who));
  if(G.w>0.){float ms=fb(vec2(c.x*.0035-T*.012,c.y*.008+T*.004));col=mix(col,vec3(.62,.70,.66)*(.35+.9*lam),G.w*smoothstep(.36,.78,ms)*.62);}
  col*=1.-.97*smoothstep(.4,.85,mm.b);
  vec2 e2=c/R*dpr-.5;col*=1.-.55*dot(e2,e2);
  col=col/(col+.72)*1.42;gl_FragColor=vec4(pow(max(col,0.),vec3(.9)),1.);}`;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(o)); return o; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'a'); gl.vertexAttribPointer(gl.getAttribLocation(pr, 'a'), 2, gl.FLOAT, false, 0, 0);
  const U = k => gl.getUniformLocation(pr, k), tex = (i, img) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, img); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); };
  tex(0, water()); tex(1, land()); tex(2, landmark('')); gl.uniform1i(U('W'), 0); gl.uniform1i(U('L'), 1); gl.uniform1i(U('M'), 2);
  const u = Object.fromEntries(['R', 'V', 'on', 'lamp', 'T', 'dpr', 'G', 'B', 'St', 'Wt', 'q'].map(k => [k, U(k)]));
  let lamp = null, aim = null, last = 0, scale = 1, slow = 0;
  function size() {
    const r = canvas.getBoundingClientRect(); W = r.width; H = r.height; scale = Math.min(devicePixelRatio || 1, 1.5, Math.sqrt(2.2e6 / (W * H)));
    canvas.width = Math.round(W * scale); canvas.height = Math.round(H * scale); gl.viewport(0, 0, canvas.width, canvas.height); draw(performance.now());
  }
  function draw(t) {
    if (!view || !W) return;
    if (!aim) aim = near ? spot(near.at).map((v, i) => v - [W * .05, H * .1][i]) : spot([45.4, 32.4]); lamp ||= [...aim];
    for (const i of [0, 1]) lamp[i] += (aim[i] - lamp[i]) * (calm ? 1 : .06);
    for (const k in now) now[k] += ((want[k] ? 1 : .12) - now[k]) * (calm ? 1 : .07);
    gl.uniform2f(u.R, canvas.width, canvas.height); gl.uniform4f(u.V, view.x, view.y, view.w, view.h); gl.uniform3f(u.on, now.vassalia, now.agora, now.yew);
    const o = near || {}, [mx, my] = near ? spot(near.off ? near.at.map((v, i) => v + near.off[i]) : near.at) : [0, 0];
    gl.uniform4f(u.G, o.snow || 0, o.green || 0, o.dune || 0, o.mist || 0); gl.uniform4f(u.B, mx, my, view.s * (o.size || 1.5), o.mark ? 1 : 0); gl.uniform3f(u.St, ...o.stone || [1, 1, 1]); gl.uniform3f(u.Wt, ...o.water || [1, 1, 1]); gl.uniform1f(u.q, view.q);
    gl.uniform2f(u.lamp, ...lamp); gl.uniform1f(u.T, calm ? 0 : t / 1000 % 1000); gl.uniform1f(u.dpr, scale); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  // Thirty pictures a second is plenty for a lamp. A machine that can't keep up is given a smaller picture.
  function loop(t) {
    raf = requestAnimationFrame(loop); if (t - last < 32) return;
    if (last && t - last > 90 && ++slow > 12 && scale > .5) { slow = 0; const k = Math.max(.5, scale * .75); scale = k; canvas.width = Math.round(W * k); canvas.height = Math.round(H * k); gl.viewport(0, 0, canvas.width, canvas.height); }
    last = t; draw(t);
  }
  const start = () => { cancelAnimationFrame(raf); if (!calm) raf = requestAnimationFrame(loop); else draw(0); };
  // close({at, span, ...look}) moves in on one place; close(null) goes back to the whole land. Call fit() and size() after.
  const close = o => { near = o; aim = lamp = null; if (o) { gl.activeTexture(gl.TEXTURE2); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, landmark(o.mark)); } };
  return { fit, spot, size, start, close, stop: () => cancelAnimationFrame(raf), light(o) { Object.assign(want, o); if (calm) draw(0); }, aim(x, y) { aim = [x, y]; if (calm) draw(0); } };
}
