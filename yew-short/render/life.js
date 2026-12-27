// What moves in each place besides the armies: its own birds, and the cloaks of those who lead.
import * as T from '../../../yew/three.module.min.js';
import { HERE } from '../data/index.js';
import { HEM } from './limbs.js';

const { sin, cos, PI, abs, min, max } = Math;
// n birds in f flocks. wing: half the span in metres. beat: wing beats a second. glide: how much of the time the wings are held
// still. high, ring: how high they keep and how wide they wheel. at: the middle of it. back and tip: the colours of body and wing end.
const BIRDS = {
  sundering: { n: 34, f: 3, wing: .62, beat: 2.3, glide: .55, high: 13, ring: 46, pace: 8, at: [0, -100], back: [.62, .60, .57], tip: [.10, .10, .11] },            // gulls over the tide line
  shrine: { n: 12, f: 2, wing: .58, beat: 2.6, glide: .45, high: 24, ring: 30, pace: 7, at: [0, -80], back: [.025, .027, .034], tip: [.012, .013, .018] },             // ravens in the gorge
  treasury: { n: 7, f: 1, wing: 1.25, beat: .9, glide: .93, high: 34, ring: 44, pace: 8, at: [0, -96], back: [.17, .095, .055], tip: [.035, .024, .020] },            // griffon vultures on the warm air
  court: { n: 40, f: 2, wing: .33, beat: 5.2, glide: .22, high: 15, ring: 40, pace: 11, at: [0, -78], back: [.56, .55, .56], tip: [.24, .25, .29] },                 // rock doves
  confluence: { n: 26, f: 2, wing: .80, beat: 2.7, glide: .15, high: 15, ring: 64, pace: 10, at: [0, -110], back: [.46, .49, .46], tip: [.06, .07, .07] },             // herons and egrets going over
  gate: { n: 44, f: 2, wing: .33, beat: 5.2, glide: .22, high: 22, ring: 42, pace: 11, at: [0, -120], back: [.50, .46, .42], tip: [.19, .17, .17] },                  // doves about the wall
};
export function makeBirds(scene, clock, tone) {
  const B = BIRDS[HERE.id], v = a => new T.Vector3(...a), p = [], ix = [];
  // A body with a tail and a beak, and on each side a wing with a bend in it.
  const put = (x, y, z) => { p.push(x, y, z); return p.length / 3 - 1; };
  const nose = put(0, .02, -.42), back = put(0, .075, -.05), belly = put(0, -.07, -.08), tail = put(0, .01, .40), l = put(-.075, 0, -.1), r = put(.075, 0, -.1), tl = put(-.09, .01, .58), tr = put(.09, .01, .58);
  ix.push(nose, l, back, nose, back, r, nose, belly, l, nose, r, belly, back, l, tail, back, tail, r, belly, tail, l, belly, r, tail, tail, tl, tr);
  for (const s of [-1, 1]) { const a = put(s * .05, .03, -.20), b = put(s * .05, .02, .14), c = put(s * .50, .04, -.27), d = put(s * .52, .02, .06), e = put(s * .82, .02, -.13), f = put(s, .01, .10); ix.push(a, b, c, c, b, d, c, d, e, e, d, f); }
  const g = new T.InstancedBufferGeometry(), seed = new Float32Array(B.n * 4); let k = 7; for (let i = 0; i < seed.length; i++) { k = (Math.imul(k, 1664525) + 1013904223) >>> 0; seed[i] = k / 4294967296; } for (let i = 0; i < B.n; i++) seed[4 * i] = i % B.f;
  g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.setAttribute('seed', new T.InstancedBufferAttribute(seed, 4)); g.instanceCount = B.n;
  const m = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { t: clock, mid: { value: v([B.at[0], B.high, B.at[1]]) }, back: { value: v(B.back) }, tip: { value: v(B.tip) }, sky: { value: tone.low }, glow: { value: tone.glow } },
    vertexShader: `attribute vec4 seed; uniform float t; uniform vec3 mid; varying float o,lit;
      vec3 path(float s){ float f=seed.x, a=s*${(B.pace / B.ring).toFixed(4)}*(f>.5&&f<1.5?-1.:1.)+f*2.6, r=${B.ring.toFixed(1)}*(.72+.20*f+.22*sin(s*.071+f*2.));
        return mid+vec3(cos(a)*r+sin(s*.05+f)*18., sin(s*.13+f*2.)*4.+f*4., sin(a)*r*.62+cos(s*.043+f*3.)*14.); }
      void main(){ float s=t-seed.y*${(B.n / B.f > 9 ? 1.5 : 4.5).toFixed(1)}; vec3 a=path(s), b=path(s+.35), go=normalize(b-a), c=path(s+.7), side=normalize(cross(go,vec3(0.,1.,0.)));
        vec3 off=vec3(seed.z-.5,(seed.w-.5)*.5,fract(seed.z*7.3+seed.w)-.5)*${(B.wing * 11).toFixed(1)}; off+=vec3(sin(t*.7+seed.w*40.),sin(t*.9+seed.z*30.),cos(t*.6+seed.y*50.))*.8;
        float bank=clamp(dot(c+a-2.*b,side)*2.2,-.7,.7); vec3 up=normalize(cross(side,go)); vec3 S=side*cos(bank)-up*sin(bank), U=up*cos(bank)+side*sin(bank);
        float hold=smoothstep(${(B.glide - .14).toFixed(2)},${(B.glide + .14).toFixed(2)},.5+.5*sin(t*(.45+.3*seed.z)+seed.w*30.)), ph=t*${(B.beat * 6.2832).toFixed(2)}*(.9+.2*seed.z)+seed.w*40.;
        float x=abs(position.x), lift=(sin(ph-x*1.1)*.62*hold+.13)*x*(1.+.35*x)*step(.2,x);
        vec3 q=vec3(position.x*(1.-.16*abs(sin(ph))*hold),position.y+lift,position.z); float sz=${B.wing.toFixed(2)}*(.86+.28*seed.z);
        vec3 at=a+off+(S*q.x+U*q.y-go*q.z)*sz; o=x; lit=.5+.5*U.y*(.6+.4*sin(ph)*hold);
        gl_Position=projectionMatrix*viewMatrix*vec4(at,1.); }`,
    fragmentShader: `uniform vec3 back,tip,sky,glow; varying float o,lit; void main(){ vec3 c=mix(back,tip,smoothstep(.55,.85,o)); gl_FragColor=vec4(c*(sky*.55+glow*.55*lit+.10),1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }` });
  const birds = new T.Mesh(g, m); birds.frustumCulled = false; birds.name = 'Birds'; scene.add(birds); return birds;
}

// A cloak from the shoulders to the calf, open in front, on the bones the tunic hangs from. Only those who lead have one.
const smooth = (a, b, x) => { const u = max(0, min(1, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
const DYES = { sundering: [[.34, .055, .035], [.055, .085, .080]], shrine: [[.30, .075, .050], [.150, .185, .205]], treasury: [[.060, .110, .245], [.29, .055, .030]], court: [[.62, .30, .035], [.030, .030, .034]], confluence: [[.42, .39, .28], [.085, .105, .045]], gate: [[.045, .085, .32], [.33, .125, .055]] };
export function cloak(theirs) {
  const dye = DYES[HERE.id][theirs ? 1 : 0], edge = theirs ? dye.map(x => x * .4) : [.50, .36, .13], p = [], c = [], id = [], w = [], ix = [], cols = 26;
  const ROWS = [[1.500, .100, .098, 1.9], [1.470, .165, .118, 1.95], [1.425, .222, .140, 1.75], [1.33, .232, .160, 1.45], [1.18, .222, .172, 1.30], [1.02, .220, .186, 1.22], [.86, .230, .206, 1.18], [.68, .246, .232, 1.15], [.50, .262, .258, 1.12], [.34, .274, .280, 1.10], [.315, .275, .282, 1.10]];
  ROWS.forEach(([y, a, b, span], r) => { for (let i = 0; i <= cols; i++) {
    const u = i / cols * 2 - 1, t = PI / 2 + u * span, loose = smooth(1.42, .7, y), fold = .10 * loose * sin(u * 15 + .8 * sin(u * 4)) + .03 * sin(u * 27 + y * 3), x = cos(t) * a * (1 + fold), z = sin(t) * b * (1 + fold); p.push(x, y + .02 * loose * sin(u * 6), z + .02);
    const rim = abs(u) > .93 || r > ROWS.length - 3, k = (.78 + 3.0 * fold) * (.80 + .28 * y); c.push(...(rim ? edge : dye).map(q => max(.004, q * k)));
    let j, e; if (y > 1.30) { j = [3, 2, 0]; e = [1, 0, 0]; } else if (y > .98) { const q = smooth(.98, 1.30, y); j = [3, 2, 1]; e = [q, 1 - q, 0]; } else { const q = smooth(.98, .40, y) * .55, s = smooth(-.12, .12, x); j = [1, 18, 15]; e = [1 - q, q * s, q * (1 - s)]; }
    const n = e.map(q => Math.round(q * 255)); n[0] = 255 - n[1] - n[2]; id.push(...j, 0); w.push(...n, 0);
    if (r + 1 < ROWS.length && i < cols) { const n = r * (cols + 1) + i; ix.push(n, n + cols + 2, n + 1, n, n + cols + 1, n + cols + 2); }
  } });
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals();
  g.setAttribute('jointId', new T.BufferAttribute(new Uint8Array(id), 4)); g.setAttribute('influence', new T.BufferAttribute(new Uint8Array(w), 4, true)); return g;
}
