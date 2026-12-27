// The sky over the battles: cloud with depth to it, lit from where the sun really stands, in the colours of the hour
// (the same `moods` the rest of the field uses). It is also painted small, once in a while, into a picture of the whole
// sky, so water and wet ground can hold the very sky that is above them.
import * as T from '../../../yew/three.module.min.js';

// For a shader that mirrors the sky: skyAt(direction, blur), blur 0 sharp to 6 only the colour of that part of it.
export const SKY = { heaven: { value: null } };
export const SKY_GLSL = `
  uniform sampler2D heaven;
  vec3 skyAt(vec3 d,float blur){ d=normalize(vec3(d.x,max(d.y,.002),d.z)); return textureLod(heaven,vec2(atan(d.z,d.x)/6.2831853+.5,sqrt(d.y)),blur).rgb; }`;

const HEAVEN = `
  uniform sampler2D cloud; uniform float t; uniform vec4 weather; uniform vec3 c_low,c_high,c_dark,c_horizon,c_glow,c_blush,sun;
  float n(vec2 p){ vec2 f=fract(p); return texture2D(cloud,(floor(p)+f*f*(3.-2.*f)+.5)/256.).r; }
  float fb(vec2 p){ float s=0.,a=.5; for(int i=0;i<6;i++){ s+=a*n(p); p=mat2(1.62,1.18,-1.18,1.62)*p+5.7; a*=.5; } return s; }
  // How thick the cloud is at a point of the layer. weather: cover, size, how drawn out it is, bars along the skyline.
  float bank(vec2 p){ p*=weather.y; p.x*=mix(1.,.34,weather.z); vec2 q=vec2(fb(p*.55+3.),fb(p*.55+19.)); return fb(p+q*1.25)+.20*n(p*6.3+q*3.); }
  // The bars along the skyline: how thick, and how much thicker than just below.
  vec2 bars(float turn,float up){ float w=n(vec2(turn*5.+t*.006,floor(up*30.)*3.7))*.5; vec2 b=vec2(turn*3.1+t*.004,up*34.); float a=fb(vec2(b.x,b.y*.9)+w*.2); return vec2(a,a-fb(vec2(b.x,b.y*.9-.55)+w*.2)); }
  vec3 heavens(vec3 d){
    float up=max(d.y,0.), s=max(dot(d,sun),0.), side=dot(normalize(d.xz+1e-4),normalize(sun.xz))*.5+.5, near_=side*side;
    vec3 low=c_low*mix(vec3(.50,.56,.74),vec3(1.08,1.,.94),near_), col=mix(low,c_high,smoothstep(.0,.46,up)*.65+.35*smoothstep(.0,.20,up));
    col=mix(mix(c_horizon*mix(.62,1.,side),low,.45),col,smoothstep(-.01,.13,up));
    col+=c_glow*(pow(s,5.)*.08+pow(s,34.)*.26+pow(s,260.)*1.0)*(1.-.5*up);
    // the high layer, laid out flat overhead and running away to the skyline
    vec2 p=d.xz/(up+.10)*.62+vec2(t*.0045,-t*.0025); float cover=1.-weather.x, far=smoothstep(.015,.17,up), a=bank(p), thick=smoothstep(cover*.78+.18,cover*.78+.50,a)*far;
    vec2 to=normalize(sun.xz)*.16; float shade=clamp((a-bank(p+to))*3.4+.5,0.,1.), rim=thick*(1.-thick)*4.;
    vec3 dim=mix(c_dark,c_high,.22)+c_horizon*.10, lit=c_low*.55+c_glow*(.30+.85*near_)+c_blush*2.2;
    vec3 body=mix(dim,lit,clamp(shade*.62+.30*rim*near_+.10-.24*thick,0.,1.)); body+=c_glow*rim*(pow(s,9.)*1.3+.10*near_);
    col=mix(col,body,thick*.90);
    // long bars low down, dark against the glow with their lower edges alight
    // (they run round the whole skyline, so behind the camera, where the two ends of the circle meet, one end fades into the other)
    float turn=atan(d.x,-d.z), join=.5*smoothstep(2.4,3.14159,abs(turn)), low_=smoothstep(.02,.055,up)*smoothstep(.30,.12,up);
    vec2 bar=bars(turn,up); if(join>0.) bar=mix(bar,bars(turn-sign(turn)*6.2831853,up),join);
    float g=smoothstep(.50,.72,bar.x)*low_*weather.w, under=smoothstep(.0,.16,bar.y);
    col=mix(col,mix(dim*1.05+c_horizon*.22,c_glow*(.35+1.2*near_)+c_blush*2.,under*.75),g*.85);
    // the sun itself
    float disc=smoothstep(.99972,.99984,dot(d,sun)); col+=(c_glow+vec3(.45,.30,.16))*(disc*16.*(1.-.75*thick)+pow(s,1400.)*2.4);
    return col*mix(.96,1.,n(d.xz*90.+d.y*60.));
  }`;

export function heavens(scene, renderer, clock, noise, tone, sun, weather = [.5, 1, .5, .8]) {
  const uniforms = { t: clock, cloud: { value: noise }, sun: { value: sun }, weather: { value: new T.Vector4(...weather) }, ...Object.fromEntries(['low', 'high', 'dark', 'horizon', 'glow', 'blush'].map(k => ['c_' + k, { value: tone[k] }])) };
  const dome = new T.Mesh(new T.SphereGeometry(1, 30, 19), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, uniforms,
    vertexShader: 'varying vec3 dir; void main(){ dir=position; gl_Position=(projectionMatrix*vec4(mat3(viewMatrix)*position,1.)).xyww; }',
    fragmentShader: `varying vec3 dir; ${HEAVEN}
      void main(){ gl_FragColor=vec4(heavens(normalize(dir)),1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` }));
  dome.frustumCulled = false; dome.renderOrder = 100; dome.name = 'Sky'; scene.add(dome);
  const to = new T.WebGLRenderTarget(512, 256, { type: T.HalfFloatType, depthBuffer: false, generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, wrapS: T.RepeatWrapping });
  const quad = new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({ uniforms, depthTest: false, depthWrite: false, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }',
    fragmentShader: `varying vec2 v; ${HEAVEN} void main(){ float y=v.y*v.y, a=(v.x-.5)*6.2831853, r=sqrt(max(0.,1.-y*y)); gl_FragColor=vec4(min(heavens(vec3(cos(a)*r,y,sin(a)*r)),vec3(6.)),1.); }` }));
  quad.frustumCulled = false; const flat = new T.Scene(), eye = new T.Camera(); flat.add(quad); SKY.heaven.value = to.texture;
  let left = 0;
  return { dome, tick(dt) { left -= dt; if (left > 0) return; left = .4; const was = renderer.getRenderTarget(); renderer.setRenderTarget(to); renderer.render(flat, eye); renderer.setRenderTarget(was); } };
}
