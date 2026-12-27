// The last stage of the picture. Yew draws straight to the screen; here the field is drawn into light first, and then
//   things are seated on the ground by the dark that gathers where they touch it,
//   haze lies along the land and burns towards the sun,
//   the sun throws shafts past whatever stands in front of it,
//   fire, sparks and wet ground glow, and the whole is graded in the colours of the place.
// On a slow machine (pace.js says so) the costly parts are left out first.
import * as T from '../../../yew/three.module.min.js';
import { SKY, SKY_GLSL } from './heavens.js';

const { min, max, floor } = Math;
const FLAT = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }';
const DEEP = `uniform highp sampler2D deep; uniform vec4 lens; uniform vec2 clip;
  float away(vec2 u){ float z=texture2D(deep,u).r*2.-1.; return 2.*clip.x*clip.y/(clip.y+clip.x-z*(clip.y-clip.x)); }
  vec3 place(vec2 u,float d){ return vec3((u*2.-1.)*lens.xy*d,-d); }`;

// what a land may set: haze [how thick, how high it lies, how much of the sun is in it], glow, shafts, contrast, colour,
// dark and light (what the deep and the bright parts lean to).
const PLAIN = { haze: [.0022, 16, .8], glow: .5, shafts: .5, contrast: 1.05, colour: 1.08, dark: [.96, .98, 1.08], light: [1.05, 1.0, .93], exposure: 1.3 };

export function makeFinish(renderer, scene, camera, live, sun, tune = {}) {
  const own = { ...PLAIN, ...tune }, quad = new T.Mesh(new T.PlaneGeometry(2, 2)), flat = new T.Scene(), eye = new T.Camera(); quad.frustumCulled = false; flat.add(quad);
  const half = o => ({ type: T.HalfFloatType, depthBuffer: false, ...o });
  const lit = new T.WebGLRenderTarget(4, 4, { type: T.HalfFloatType, samples: 4 }); lit.depthTexture = new T.DepthTexture(4, 4, T.UnsignedIntType);
  const nook = new T.WebGLRenderTarget(4, 4, { depthBuffer: false }), ray = new T.WebGLRenderTarget(4, 4, half()), steps = Array.from({ length: 5 }, () => new T.WebGLRenderTarget(4, 4, half())), back = Array.from({ length: 4 }, () => new T.WebGLRenderTarget(4, 4, half()));
  const U = { deep: { value: lit.depthTexture }, lens: { value: new T.Vector4() }, clip: { value: new T.Vector2() }, dot: { value: new T.Vector2() } };
  const pass = (fragmentShader, uniforms, more) => new T.ShaderMaterial({ vertexShader: FLAT, fragmentShader, uniforms, depthTest: false, depthWrite: false, toneMapped: false, ...more });

  // This picture is half the size, so its dots fall on the seams between the full one's. Each is moved to the middle of one,
  // or the rounding tips over every so many rows and draws a dark line across flat ground.
  const nookPass = pass(`varying vec2 v0; uniform vec2 dot_; ${DEEP}
    void main(){ vec2 v=(floor(v0/dot_+.5)+.5)*dot_; float d=away(v); if(d>260.){ gl_FragColor=vec4(1.); return; } vec3 p=place(v,d);
      vec2 e=dot_; float l=away(v-vec2(e.x,0.)),r=away(v+vec2(e.x,0.)),b=away(v-vec2(0.,e.y)),t=away(v+vec2(0.,e.y));
      vec3 X=abs(l-d)<abs(r-d)?p-place(v-vec2(e.x,0.),l):place(v+vec2(e.x,0.),r)-p, Y=abs(b-d)<abs(t-d)?p-place(v-vec2(0.,e.y),b):place(v+vec2(0.,e.y),t)-p, N=normalize(cross(X,Y));
      float reach=min(1.5+d*.012,3.2), spin=6.2831853*fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))), sum=0.; vec2 size=reach/(d*lens.xy*2.); size=min(size,vec2(.10));
      for(int i=0;i<12;i++){ float u=(float(i)+.5)/12., a=spin+float(i)*2.399963; vec2 q=v+vec2(cos(a),sin(a))*size*u; vec3 w=place(q,away(q))-p; float k=dot(w,w); sum+=max(0.,dot(w,N)-.02*d*.12-.03)/(k+.05)*smoothstep(reach*reach*1.6,0.,k)*sqrt(k); }
      gl_FragColor=vec4(clamp(1.-sum*.24,0.,1.)); }`, { deep: U.deep, lens: U.lens, clip: U.clip, dot_: U.dot }, { vertexShader: 'varying vec2 v0; void main(){ v0=uv; gl_Position=vec4(position.xy,0.,1.); }' });
  const at = { value: new T.Vector3() }, rayPass = pass(`varying vec2 v; uniform sampler2D pic; uniform vec3 at; ${DEEP}
    void main(){ vec2 step_=(at.xy-v)/26.*.92, q=v+step_*fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); vec3 s=vec3(0.); float w=1.;
      for(int i=0;i<26;i++){ q+=step_; vec2 c=clamp(q,vec2(.002),vec2(.998)); vec3 a=min(texture2D(pic,c).rgb,vec3(3.)); s+=a*step(700.,away(c))*w*smoothstep(1.3,.0,distance(c,at.xy)); w*=.945; } gl_FragColor=vec4(s/26.*at.z,1.); }`, { pic: { value: lit.texture }, at, deep: U.deep, lens: U.lens, clip: U.clip });
  const src = { value: null }, px = { value: new T.Vector2() }, first = { value: 0 }, downPass = pass(`varying vec2 v; uniform sampler2D src; uniform vec2 px; uniform float first;
    vec3 g(vec2 o){ vec3 c=min(texture2D(src,v+o*px).rgb,vec3(24.)); if(first>.5){ float l=max(c.r,max(c.g,c.b)); c*=smoothstep(.75,2.2,l)/(1.+l*.10); } return c; }
    void main(){ gl_FragColor=vec4(g(vec2(0.))*.25+(g(vec2(-1.,-1.))+g(vec2(1.,-1.))+g(vec2(-1.,1.))+g(vec2(1.,1.)))*.125+(g(vec2(-2.,0.))+g(vec2(2.,0.))+g(vec2(0.,-2.))+g(vec2(0.,2.)))*.0625,1.); }`, { src, px, first });
  const low = { value: null }, upPass = pass(`varying vec2 v; uniform sampler2D src,low; uniform vec2 px; void main(){ vec3 c=vec3(0.); for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++) c+=texture2D(low,v+vec2(i,j)*px).rgb*(i==0?2.:1.)*(j==0?2.:1.); gl_FragColor=vec4(texture2D(src,v).rgb+c/16.*.85,1.); }`, { src, low, px });
  const V3 = a => ({ value: new T.Vector3(...a) }), full = { value: 1 };
  const join = pass(`varying vec2 v; uniform sampler2D pic,nook,ray,glow; uniform vec2 dot_,grade; uniform vec3 haze,hazeTone,sunTone,sun,eye,dark,light; uniform vec2 power; uniform float full,t; uniform mat4 turn; ${DEEP}${SKY_GLSL}
    float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
    void main(){ vec3 c=texture2D(pic,v).rgb; float d=away(v); vec3 ray_=(turn*vec4(normalize(place(v,1.)),0.)).xyz;
      if(full>.5){ float o=0.,w=0.; for(int i=-1;i<=2;i++) for(int j=-1;j<=2;j++){ vec2 q=v+(vec2(i,j)-.5)*dot_*2.; float k=1./(.02+abs(away(q)-d)/d*8.); o+=texture2D(nook,q).r*k; w+=k; } o/=w; o=mix(1.,o,smoothstep(260.,120.,d)); c*=mix(vec3(.10,.10,.17),vec3(1.),o); }
      // Haze: thickest at the ground, thinning with height, so the far things stand in it up to the knees.
      float far=length(place(v,d)), y1=eye.y+ray_.y*far, y0=eye.y, dy=y1-y0, mean=abs(dy)<.5?exp(-max(y0,0.)/haze.y):haze.y*(exp(-max(min(y0,y1),0.)/haze.y)-exp(-max(y0,y1)/haze.y))/abs(dy);
      float to=max(dot(ray_,sun),0.), veil=d>900.?0.:1.-exp(-haze.x*max(0.,far-20.)*mean); vec3 air=hazeTone*(.80+.2*to)+sunTone*haze.z*(pow(to,6.)*.55+pow(to,40.)*.6);
      c=mix(c,air,clamp(veil,0.,.92));
      // The last of the land and the sea go into the foot of the sky, so there is no seam along the skyline.
      if(d<1500.) c=mix(c,skyAt(vec3(ray_.x,max(.012,ray_.y*.6),ray_.z),2.),smoothstep(420.,1150.,far)*mix(.96,.30,smoothstep(.012,.075,ray_.y)));
      c+=texture2D(ray,v).rgb*power.y+texture2D(glow,v).rgb*power.x*.16;
      vec2 u=v-.5; c*=1.-dot(u,u)*.62;
      float l=dot(c,vec3(.2126,.7152,.0722)); c=max(vec3(0.),mix(vec3(l),c,grade.y)); c*=mix(dark,light,smoothstep(.03,.55,l)); c=pow(c/.18,vec3(grade.x))*.18;
      gl_FragColor=vec4(c,1.);
      #include <tonemapping_fragment>
      gl_FragColor.rgb+=(h(gl_FragCoord.xy+fract(t)*61.)-.5)*.007*(1.2-gl_FragColor.rgb);
      #include <colorspace_fragment>
    }`, { ...SKY, pic: { value: lit.texture }, nook: { value: nook.texture }, ray: { value: ray.texture }, glow: { value: back[0].texture }, dot_: U.dot, grade: { value: new T.Vector2(own.contrast, own.colour) }, haze: V3(own.haze), hazeTone: { value: live.mist }, sunTone: { value: live.glow }, sun: { value: sun }, eye: { value: camera.position }, dark: V3(own.dark), light: V3(own.light), power: { value: new T.Vector2(own.glow, own.shafts) }, full, t: { value: 0 }, turn: { value: camera.matrixWorld }, deep: U.deep, lens: U.lens, clip: U.clip }, { toneMapped: true });
  renderer.toneMappingExposure = own.exposure;

  let W = 0, H = 0; const buf = new T.Vector2();
  function fit() {
    renderer.getDrawingBufferSize(buf); if (buf.x === W && buf.y === H) return; W = buf.x; H = buf.y;
    lit.setSize(W, H); nook.setSize(max(1, W >> 1), max(1, H >> 1)); ray.setSize(max(1, W >> 2), max(1, H >> 2)); let w = W >> 1, h = H >> 1; steps.forEach((s, i) => { s.setSize(max(1, w), max(1, h)); back[i]?.setSize(max(1, w), max(1, h)); w = floor(w / 2); h = floor(h / 2); });
  }
  const run = (mat, to) => { quad.material = mat; renderer.setRenderTarget(to); renderer.render(flat, eye); };
  // Some of the small lights and mists write colour as it should look on the screen. Here it is light again.
  const seen = new WeakSet();
  function adopt(root) { root.traverse(o => { const m = o.material; if (!m?.isShaderMaterial || seen.has(m)) return; seen.add(m); if (m.fragmentShader.includes('tonemapping_fragment')) return; const i = m.fragmentShader.lastIndexOf('}'); m.fragmentShader = `${m.fragmentShader.slice(0, i)} gl_FragColor.rgb=pow(max(gl_FragColor.rgb,vec3(0.)),vec3(${m.blending === T.AdditiveBlending ? '1.7' : '2.0'}))*${m.blending === T.AdditiveBlending ? '1.9' : '.95'}; }`; m.needsUpdate = true; }); }
  adopt(scene);
  const s = new T.Vector3(), f = new T.Vector3();
  return {
    lit, adopt,
    // Shaders are built for where they draw to, so they must be warmed with this set.
    begin() { fit(); renderer.setRenderTarget(lit); }, end() { renderer.setRenderTarget(null); },
    render(t, sharpness = 1) {
      fit(); full.value = sharpness > .8 ? 1 : 0;
      const p = camera.projectionMatrix.elements; U.lens.value.set(1 / p[0], 1 / p[5], 0, 0); U.clip.value.set(camera.near, camera.far); U.dot.value.set(1 / W, 1 / H); join.uniforms.t.value = t;
      renderer.setRenderTarget(lit); renderer.clear(); renderer.render(scene, camera);
      if (full.value) run(nookPass, nook);
      camera.getWorldDirection(f); s.copy(sun).multiplyScalar(500).add(camera.position).project(camera); const facing = f.dot(sun);
      at.value.set(s.x * .5 + .5, s.y * .5 + .5, facing > .1 ? min(1, (facing - .1) * 2.2) * max(0, 1 - max(0, max(Math.abs(s.x), Math.abs(s.y)) - 1) * 1.1) : 0); rayPass.uniforms.at.value = at.value; run(rayPass, ray);
      src.value = lit.texture; first.value = 1; px.value.set(1 / W, 1 / H); steps.forEach((to, i) => { if (i) { src.value = steps[i - 1].texture; first.value = 0; px.value.set(1 / steps[i - 1].width, 1 / steps[i - 1].height); } run(downPass, to); });
      for (let i = 3; i >= 0; i--) { src.value = steps[i].texture; low.value = (i === 3 ? steps[4] : back[i + 1]).texture; px.value.set(1 / low.value.image.width, 1 / low.value.image.height); run(upPass, back[i]); }
      run(join, null);
    },
  };
}
