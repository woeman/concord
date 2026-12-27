// Water that holds the sky above it (heavens.js) and knows how deep it lies: the bed shows through at the edge, further
// out it is the colour of its own depth, and the low sun lays a broken road across it.
import * as T from '../../../yew/three.module.min.js';
import { bend } from '../../../yew/render/ridge.js';
import { AIR } from '../../../yew/render/wind.js';
import { SKY, SKY_GLSL } from './heavens.js';

const { abs, max, min } = Math;
// How water looks, for the sea here and for the tide and the pools on the ground (ground.js takes this too). It needs AIR and SKY_GLSL
// before it. p where, depth, shadow 0 to 1, calm how rough, tint its own colour, bed what lies under it.
export const WATER_GLSL = `
      float wh(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
      // noise and its slope together: x how high, yz which way it falls
      vec3 nd(vec2 p){ vec2 i=floor(p),f=fract(p),u=f*f*(3.-2.*f),du=6.*f*(1.-f); float a=wh(i),b=wh(i+vec2(1,0)),c=wh(i+vec2(0,1)),e=wh(i+vec2(1,1)); return vec3(a+(b-a)*u.x+(c-a)*u.y+(a-b-c+e)*u.x*u.y,du*(vec2(b-a,c-a)+(a-b-c+e)*u.yx)); }
      vec3 waterLook(vec3 p,float d,float shadow,float calm,vec3 tint,vec3 bed,vec3 key,vec3 shade,vec3 sun,float t,float day){
        float far=distance(cameraPosition,p), gust=gustAt(p.xz), cloud=cloudAt(p.xz); vec2 q=p.xz, s=vec2(0.); float crest=0., a=1., f=.16;
        // Long swell first, then smaller water riding on it. What is too small to be seen from here is left out, and blurs the mirror instead.
        mat2 turn=mat2(.80,.60,-.60,.80); vec2 r=q*vec2(.62,1.25); float lost=0.;
        for(int i=0;i<6;i++){ float seen=smoothstep(1.,.25,far*f*.0042); vec3 k=nd(r*f+vec2(t*.21,t*.34)*(1.+float(i)*.45)); s+=k.yz*a*seen; crest+=(k.x-.5)*a*seen*(i<2?.15:1.); lost+=a*(1.-seen); r=turn*r+k.yz*.35; f*=1.93; a*=.80; }
        s*=calm*(.040+.045*gust); vec3 V=normalize(cameraPosition-p), N=normalize(vec3(-s.x,1.,-s.y)); float flat_=max(.02,dot(V,N));
        float rough=clamp(lost*calm*.9,0.,3.), fres=.02+.98*pow(1.-flat_,5.)/(1.+rough*1.1); vec3 R=reflect(-V,N); R.y=abs(R.y)+rough*.045*(1.-flat_);
        vec3 sky=skyAt(R,mix(1.3,4.2,smoothstep(.15,.6,R.y))+rough*.6);
        float depth=d+crest*.06, open=smoothstep(.0,1.3,depth); vec3 light=shade+key*.5*(1.-.7*shadow);
        vec3 body=mix(bed,tint,open)*light; body+=tint*vec3(1.1,1.3,1.2)*max(0.,crest)*1.5*light;
        vec3 c=mix(body,sky,clamp(fres*1.15+.085,0.,1.)*(1.-.35*shadow));
        // the road the sun lays: a gathering of small mirrors, each turned the right way for a moment
        vec3 H=normalize(V+sun); vec2 tilt=H.xz/max(.05,H.y)+s*2.2; float spread=.010+.016*calm+rough*.008, road=exp(-dot(tilt*vec2(1.,.55),tilt*vec2(1.,.55))/spread), spark=nd(q*vec2(1.7,3.4)+vec2(t*.9,-t*1.5)).x*.6+nd(q*vec2(5.1,8.3)-vec2(t*1.6,t*.8)).x*.4;
        c+=key*road*(.05+1.5*smoothstep(.60,.84,spark)*smoothstep(190.,30.,far)+.17*smoothstep(60.,240.,far)*(.55+.9*spark))*cloud*(1.-shadow)*mix(.35,1.,day);
        // small water everywhere catches a little of it
        c+=key*.10*smoothstep(.66,.86,spark)*smoothstep(260.,60.,far)*(1.-shadow)*cloud;
        // two thin lines of foam ride in and draw back along the shore
        float lap=.10+.07*sin(t*.9+nd(q*.25).x*7.), edge_=smoothstep(.040,.0,abs(depth-lap))+.55*smoothstep(.035,.0,abs(depth-lap-.17-.05*sin(t*.7+q.x*.3)));
        return c+edge_*smoothstep(.35,.7,nd(q*2.1+t*.2).x)*.20*(shade+key*.5);
      }`;

export function makeWater(scene, land, ground, clock, [x0, x1, z0, z1], y, { tint = [.040, .046, .036], calm = 1, grain = 4, up = { value: 0 } } = {}) {
  const line = (a, b) => { const out = [a]; for (let v = a; v < b;) { const far = max(0, abs(v) - land.W); v = min(b, v + grain + far * .28); out.push(v); } return out; };
  const xs = line(x0, x1), zs = line(z0, z1), pos = [], deep = [], ix = [], w = xs.length;
  zs.forEach(z => xs.forEach(x => { pos.push(x, y, z); deep.push(y - land.at(x, z)); }));
  for (let i = 0; i < zs.length - 1; i++) for (let j = 0; j < w - 1; j++) { const k = i * w + j; if (max(deep[k], deep[k + 1], deep[k + w], deep[k + w + 1]) < -2.05) continue; ix.push(k, k + w, k + 1, k + 1, k + w, k + w + 1); }
  if (!ix.length) return;
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('deep', new T.Float32BufferAttribute(deep, 1)); g.setIndex(ix);
  const mat = new T.ShaderMaterial({
    transparent: true, depthWrite: false, uniforms: { ...ground.uniforms, ...SKY, tint: { value: new T.Vector3(...tint) }, calm: { value: calm }, up },
    vertexShader: `attribute float deep; uniform float up; varying vec3 p; varying float d;${bend()} void main(){ p=vec3(position.x,position.y+up+ridge(position.z),position.z); d=deep+up; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`,
    fragmentShader: `varying vec3 p; varying float d; uniform float t,fogNear,fogFar,day,calm; uniform vec3 tint,key,shade,fogTint,sun; uniform vec4 area; uniform sampler2D paintB;${AIR}${SKY_GLSL}
${WATER_GLSL}
      void main(){
        vec2 uv=(p.xz-area.xy)/area.zw; float shadow=(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.)?texture2D(paintB,uv).b:0., far=distance(cameraPosition,p);
        vec3 c=waterLook(p,d,shadow,calm,tint,tint*2.4+vec3(.030,.024,.012),key,shade,sun,t,day);
        gl_FragColor=vec4(mix(c,fogTint,min(.85,smoothstep(fogNear,fogFar,far))),smoothstep(-.02,.26,d)*.97);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
  });
  const m = new T.Mesh(g, mat); m.renderOrder = 1; m.name = 'Water'; m.frustumCulled = false; scene.add(m); return m;
}
