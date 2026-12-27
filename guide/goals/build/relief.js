// The carver. It takes figures standing in a flat scene, presses them into a slab of basalt as a sculptor would (their depth
// kept, but shallow), then lights the slab with one lamp: true slopes, shadows cast by the stone itself, soot in the hollows,
// bronze worn bright on the edges, and gold where a scene asks for it. T is the copy of three the figures were made with.
//   const R = makeRelief(T, { w, h, stone }), g = R.group({ x0, y0, high })
//   g.scene.add(...); R.draw({ t, lamp, ... })
export const SIZE = 1080;
const VS = 'out vec2 uv0; void main(){ uv0=uv; gl_Position=vec4(position.xy,0.,1.); }';
const NOISE = `
float h1(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ float s=0.,a=.5; for(int i=0;i<5;i++){ s+=a*vn(p); p=p*2.03+vec2(7.1,3.7); a*=.5; } return s; }`;

export function makeRelief(T, { w = SIZE, h = SIZE, canvas, stone, layers = 3, cracks = '2.4', extra = '', shape = '', uniforms = {} } = {}) {
  const R = new T.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true }); R.setSize(w, h, false); R.setPixelRatio(1); R.toneMapping = T.NoToneMapping; R.outputColorSpace = T.LinearSRGBColorSpace;
  R.setClearColor(0, 0);
  const quad = new T.Mesh(new T.PlaneGeometry(2, 2)), flat = new T.Scene(), cam = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1); flat.add(quad); quad.frustumCulled = false;
  const pass = (fs, u) => new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: VS, fragmentShader: 'precision highp float; in vec2 uv0; layout(location=0) out vec4 o;\n' + fs, uniforms: u, depthTest: false, depthWrite: false });
  const run = (m, to) => { quad.material = m; R.setRenderTarget(to); R.render(flat, cam); };
  const S = 1.5, W = Math.round(w * S), H = Math.round(h * S); // carved finer than it is shown
  const half = (mips, count = 1) => new T.WebGLRenderTarget(W, H, { count, type: T.HalfFloatType, format: T.RGBAFormat, minFilter: mips ? T.LinearMipmapLinearFilter : T.LinearFilter, magFilter: T.LinearFilter, generateMipmaps: mips, depthBuffer: false });
  const clay = half(true, 2), lit = half(true); // the clay keeps two pictures: its shape, and the colour of any metal let into it
  const groups = [];
  // One layer of figures. `tall` is how many units of the scene fit the height of the slab; the middle of the slab is (x, y).
  function group({ tall = 2, x = 0, y = 0, near = 0, far = 1, lights = 0 } = {}) {
    const scene = new T.Scene(), wide = tall * w / h, c = new T.OrthographicCamera(x - wide / 2, x + wide / 2, y + tall / 2, y - tall / 2, 0, 20); c.position.z = 10; scene.add(c);
    if (lights) scene.add(new T.AmbientLight(0xffffff, lights));
    const rt = new T.WebGLRenderTarget(W, H, { minFilter: T.LinearFilter, magFilter: T.LinearFilter }); rt.depthTexture = new T.DepthTexture(W, H, T.UnsignedIntType); rt.texture.colorSpace = T.LinearSRGBColorSpace;
    const g = { scene, camera: c, rt, near, far, high: 26, gold: 0, sink: 0, glow: 0, base: 0 }; groups.push(g); return g;
  }
  const none = new T.DataTexture(new Uint8Array(4), 1, 1); none.needsUpdate = true;
  const U = { uStone: { value: stone }, uT: { value: 0 }, uPx: { value: new T.Vector2(1 / W, 1 / H) }, uSize: { value: new T.Vector2(W, H) }, ...uniforms };
  for (let i = 0; i < layers; i++) { U['uC' + i] = { value: none }; U['uB' + i] = { value: .5 }; U['uD' + i] = { value: none }; U['uZ' + i] = { value: new T.Vector4() }; U['uG' + i] = { value: new T.Vector4() }; U['uM' + i] = { value: new T.Vector4() }; }
  const each = f => Array.from({ length: layers }, (_, i) => f(i)).join('\n');
  // ---- the shape of the stone: r height, g gold, b glow, a how light the figure's own paint was
  const [first, then = ''] = shape.split('/*then*/'); // what lies under the figures, and what lies over them
  const shaper = pass(`layout(location=1) out vec4 o1; uniform sampler2D uStone; uniform float uT; uniform vec2 uPx,uSize; ${each(i => `uniform sampler2D uC${i},uD${i}; uniform vec4 uZ${i},uG${i},uM${i}; uniform float uB${i};`)}
    ${NOISE} float ss(float a,float b,float x){ return smoothstep(a,b,x); } ${extra}
    void main(){ vec2 uv=uv0, q=uv*uSize/uSize.y; float grain=fbm(q*9.)*2.4+fbm(q*46.)*1.1+fbm(q*160.)*.5; float H=grain-2., gold=0., glow=0., al=.5; vec4 inlay=vec4(0.); float crack=abs(fbm(q*3.1+4.)-.5); H-=${cracks}*(1.-ss(.0,.009,crack))*ss(.42,.62,fbm(q*2.3+9.));
      ${first}
      ${each(i => `if(uZ${i}.w>.5){ vec4 c=texture(uC${i},uv); float z=10.-20.*texture(uD${i},uv).r, soft=0.; for(int k=0;k<8;k++){ float a=float(k)*.785; soft+=texture(uC${i},uv+vec2(cos(a),sin(a))*uPx*4.).a; } soft/=8.;
        float k=clamp((z-uZ${i}.x)/(uZ${i}.y-uZ${i}.x),0.,1.), sunk=uG${i}.y, up=uG${i}.w+uZ${i}.z*(.22+.78*k)+grain*.35, lum=dot(c.rgb,vec3(.3,.6,.1)); up+=(lum-.4)*uB${i}*7.;
        if(c.a>.5||soft>.02){ float edge=c.a>.5?1.:0.; float down=-7.*ss(.1,.9,soft)+grain*.4; float hh=mix(edge>.5?max(H,up):H,mix(H,down,min(1.,sunk*1.6)),ss(0.,1.,sunk)); H=hh; if(edge>.5){ gold=max(gold*0.,uG${i}.x*(1.-sunk)); glow=uG${i}.z*(1.-sunk); al=mix(lum,.42,sunk); inlay=vec4(uM${i}.rgb,uM${i}.w*(1.-sunk)); } } }`)}
      ${then}
      o=vec4(H,gold,glow,al); o1=inlay; }`, U);
  // ---- the light
  const L = { uH: { value: clay.textures[0] }, uE: { value: clay.textures[1] }, uStone: U.uStone, uPx: U.uPx, uSize: U.uSize, uT: U.uT, uLamp: { value: new T.Vector3(.3, .8, .5) }, uPower: { value: 1 }, uWarm: { value: new T.Color(1, .80, .56) }, uCold: { value: new T.Color(.20, .27, .36) }, uGold: { value: new T.Color(.86, .52, .19) }, uFade: { value: 1 } };
  const lighter = pass(`uniform sampler2D uH,uE,uStone; uniform vec2 uPx,uSize; uniform vec3 uLamp,uWarm,uCold,uGold; uniform float uPower,uT,uFade; ${NOISE}
    float hh(vec2 u){ return textureLod(uH,u,0.).r; }
    void main(){ vec2 uv=uv0, px=uv*uSize; vec4 m=textureLod(uH,uv,0.); float h=m.r;
      float e=1.; vec3 n=normalize(vec3(hh(uv-vec2(uPx.x*e,0))-hh(uv+vec2(uPx.x*e,0)),hh(uv-vec2(0,uPx.y*e))-hh(uv+vec2(0,uPx.y*e)),2.*e*.9));
      vec3 nb=normalize(vec3(textureLod(uH,uv-vec2(uPx.x*4.,0),2.).r-textureLod(uH,uv+vec2(uPx.x*4.,0),2.).r,textureLod(uH,uv-vec2(0,uPx.y*4.),2.).r-textureLod(uH,uv+vec2(0,uPx.y*4.),2.).r,8.)); n=normalize(n+nb*.55);
      float ao=1.; float a1=textureLod(uH,uv,3.).r-h, a2=textureLod(uH,uv,4.6).r-h, a3=textureLod(uH,uv,6.).r-h; ao*=exp(-max(0.,a1)*.16)*exp(-max(0.,a2)*.055)*exp(-max(0.,a3)*.026);
      float wear=smoothstep(.6,4.6,-(textureLod(uH,uv,2.2).r-h));
      vec3 P=vec3(px,h), Lp=vec3(uLamp.xy*uSize,uLamp.z*uSize.y), d=Lp-P; float far=length(d); vec3 l=d/far;
      float sh=1.; vec2 dir=normalize(d.xy)*uPx; float slope=l.z/max(.05,length(l.xy)), j=h1(px)*.8+.3; for(int i=0;i<34;i++){ float s=(float(i)+j)*(1.4+float(i)*.16); float over=hh(uv+dir*s)-(h+slope*s+.6); sh=min(sh,1.-clamp(over*.55/(1.+s*.05),0.,1.)); }
      float fall=1./(1.+pow(far/(uSize.y*.62),2.)*1.7);
      vec3 v=vec3(0,0,1), hv=normalize(l+v); float nl=max(0.,dot(n,l)), nh=max(0.,dot(n,hv));
      vec3 st=pow(texture(uStone,uv*vec2(1.7)).rgb,vec3(2.2)); float sl=dot(st,vec3(.33)); vec3 rock=mix(vec3(.022,.027,.036),vec3(.088,.098,.116),clamp(sl*3.2,0.,1.))*(.55+.9*m.a);
      vec3 bronze=vec3(.40,.28,.16); rock=mix(rock,bronze*.8,wear*.30);
      vec3 lamp=uWarm*uPower*fall*4.2, col=rock*(lamp*nl*sh+uCold*(.55+.45*n.y)*ao*.75)*mix(.5,1.,ao);
      col+=lamp*sh*pow(nh,60.)*.045*(1.+wear*3.);
      // metal: beaten, so it shows the lamp and the dark of the room in patches rather than a colour of its own
      vec4 in1=texture(uE,uv); float met=max(m.g,in1.a); if(met>.002){ vec3 mc=mix(in1.rgb,uGold,clamp(m.g,0.,1.));
        vec2 k=px*.021; float b0=fbm(k),bx=fbm(k+vec2(.09,0)),by=fbm(k+vec2(0,.09)); float f0=vn(px*.085),fx=vn(px*.085+vec2(.12,0)),fy=vn(px*.085+vec2(0,.12)); vec3 g=normalize(n+vec3((b0-bx)*2.1+(f0-fx)*.42,(b0-by)*2.1+(f0-fy)*.42,0.)*(1.-.72*m.g));
        vec3 r=reflect(-v,g); float ng=max(0.,dot(g,l)), hg=max(0.,dot(g,hv)), sky=smoothstep(-.5,.75,r.y+r.x*.25), rough=smoothstep(.25,.8,b0);
        vec3 c=mc*(uCold*(.16+1.5*sky*sky)+lamp*(.10+.30*ng*sh+.16*sky))+mc*lamp*sh*(pow(hg,14.)*.42+pow(hg,70.)*1.1*rough); c*=mix(.18,1.,ao)*(.30+1.15*m.a)*.8*mix(.62+.26*m.g,1.,smoothstep(.2,.55,b0)); c+=mc*vec3(1.,.72,.42)*m.b*(.25+.75*ao)*.8; col=mix(col,c,met); }
      float vig=smoothstep(1.02,.38,length((uv-vec2(.5,.52))*vec2(1.,1.04))); col*=mix(.32,1.,vig);
      o=vec4(col*uFade,m.b*m.g); }`, L);
  const P = { uA: { value: lit.texture }, uT: U.uT, uSize: U.uSize };
  const finish = pass(`uniform sampler2D uA; uniform float uT; uniform vec2 uSize; ${NOISE}
    void main(){ vec3 c=texture(uA,uv0).rgb; vec3 b=vec3(0.); for(int k=3;k<7;k++) b+=max(vec3(0.),textureLod(uA,uv0,float(k)).rgb-.32); c+=b*.16; c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14); c=pow(clamp(c,0.,1.),vec3(1./2.2)); c+=(h1(uv0*uSize+fract(uT)*91.)-.5)*.016; o=vec4(c,1.); }`, P);
  function draw(t) {
    U.uT.value = t;
    groups.forEach((g, i) => { R.setRenderTarget(g.rt); R.clear(); R.render(g.scene, g.camera); U['uC' + i].value = g.rt.texture; U['uD' + i].value = g.rt.depthTexture; U['uZ' + i].value.set(g.near, g.far, g.high * S, g.hide ? 0 : 1); U['uG' + i].value.set(g.gold, g.sink, g.glow, g.base * S); U['uB' + i].value = g.paint ?? .5; U['uM' + i].value.set(...(g.metal || [0, 0, 0, 0])); });
    run(shaper, clay); run(lighter, lit); run(finish, null);
  }
  return { R, group, draw, light: L, uniforms: U, scale: S };
}
