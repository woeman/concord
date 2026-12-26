// Yew in the Middle East • men of clay. The bodies are Yew's own; the paint is taken off them and river clay put on:
// raw and still wet, or fired hard, sooty and cracked. With it, what each side marches under, and the tall shields.
import * as T from '../../../yew/three.module.min.js';

const { sin, cos, max, min, floor, PI, random } = Math;
const LOOK = {      // colour of the clay in linear light, darker clay in the folds, how rough, how cracked, how sooty
  raw:   { body: [.330, .190, .098], deep: [.095, .054, .030], rough: .46, crack: 0, soot: 0 },
  fired: { body: [.480, .178, .078], deep: [.120, .040, .022], rough: .82, crack: 1, soot: .9 },
  spent: { body: [.250, .160, .098], deep: [.080, .050, .032], rough: .9, crack: .8, soot: .25 },
  horse: { body: [.330, .165, .085], deep: [.085, .042, .026], rough: .74, crack: .7, soot: .5 },
};
const v = a => `vec3(${a.map(n => n.toFixed(3)).join(',')})`;
const done = new WeakSet();

// Takes a crowd or the horses, and turns everything in it but the weapons, shields and flags to clay.
export function clay(root, kind) {
  const L = LOOK[kind];
  root.traverse(o => {
    if (!o.isMesh || (kind !== 'horse' && !/(far|near|small)$|helm/.test(o.name))) return;
    for (const m of [o.material].flat()) if (!done.has(m)) {
      done.add(m);
      const own = m.onBeforeCompile, key = m.customProgramCacheKey();
      m.customProgramCacheKey = () => key + '-clay-' + kind;
      m.onBeforeCompile = (s, r) => {
        own.call(m, s, r);
        s.vertexShader = 'varying vec3 vClay;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vClay=position*1.7+vec3(float(gl_InstanceID)*.37);');
        s.fragmentShader = `varying vec3 vClay;
          float ch(vec3 p){ p=fract(p*.3183+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
          float cn(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(ch(i),ch(i+vec3(1,0,0)),f.x),mix(ch(i+vec3(0,1,0)),ch(i+vec3(1,1,0)),f.x),f.y),mix(mix(ch(i+vec3(0,0,1)),ch(i+vec3(1,0,1)),f.x),mix(ch(i+vec3(0,1,1)),ch(i+vec3(1,1,1)),f.x),f.y),f.z); }\n` +
          s.fragmentShader.replace('#include <lights_physical_fragment>', `{
            float form=clamp(sqrt(dot(diffuseColor.rgb,vec3(.3,.59,.11)))*1.9,0.,1.), slab=cn(vClay*3.1), grit=cn(vClay*26.);
            vec3 c=mix(${v(L.deep)},${v(L.body)},.30+.70*form)*(.74+.40*slab)*(.86+.28*grit);
            float split=1.-smoothstep(.0,.035,abs(cn(vClay*4.6+9.)-.5)); c*=1.-.62*split*smoothstep(.45,.7,slab)*${L.crack.toFixed(2)};
            c=mix(c,vec3(.022,.018,.017),smoothstep(.56,.80,cn(vClay*1.5+4.))*${L.soot.toFixed(2)}*.8);
            diffuseColor.rgb=c; metalnessFactor=0.; roughnessFactor=clamp(${L.rough.toFixed(2)}+.3*(grit-.5),.2,1.); }
            #include <lights_physical_fragment>`);
      };
      m.needsUpdate = true;
    }
  });
}

// ---------------------------------------------------------------- what they march under
const cloth = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d')); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; };
const weave = (x, w, h) => { for (let i = 0; i < 900; i++) { x.fillStyle = random() < .5 ? 'rgba(0,0,0,.05)' : 'rgba(255,240,210,.05)'; x.fillRect(random() * w, random() * h, 2 + random() * 26, 1.4); } };
// The kiln flies the gate's own flower, white and gold on blue.
export const kilnCloth = () => cloth(256, 320, x => {
  x.fillStyle = '#1c3f9c'; x.fillRect(0, 0, 256, 320); x.fillStyle = '#d9a137'; x.fillRect(0, 0, 256, 12); x.fillRect(0, 308, 256, 12); x.fillRect(0, 26, 256, 5); x.fillRect(0, 289, 256, 5);
  x.translate(128, 160); x.fillStyle = '#f5ecd4';
  for (let i = 0; i < 16; i++) { x.save(); x.rotate(i / 16 * 2 * PI); x.beginPath(); x.ellipse(58, 0, 34, 10.4, 0, 0, 7); x.fill(); x.restore(); }
  x.fillStyle = '#e0a63a'; x.beginPath(); x.arc(0, 0, 25, 0, 7); x.fill(); x.fillStyle = '#7b2a1a'; x.beginPath(); x.arc(0, 0, 9, 0, 7); x.fill(); x.setTransform(1, 0, 0, 1, 0, 0); weave(x, 256, 320);
});
// Theirs is a hide the colour of the river, with the sea on it and a tablet that no one is meant to read.
export const tabletFace = () => cloth(256, 256, x => {
  x.fillStyle = '#4a3524'; x.fillRect(0, 0, 256, 256);
  x.lineWidth = 7; for (let j = 0; j < 4; j++) { x.strokeStyle = j % 2 ? '#7fa6a0' : '#a9c4b8'; x.beginPath(); for (let i = 0; i <= 64; i++) x.lineTo(i * 4, 190 + j * 17 + 6 * sin(i * .55 + j * 1.4)); x.stroke(); }
  x.fillStyle = '#c39a68'; x.beginPath(); x.roundRect(74, 26, 108, 138, 20); x.fill(); x.fillStyle = '#5a3b22';
  for (let j = 0; j < 7; j++) for (let i = 0; i < 7; i++) if (random() < .84) { const a = 88 + i * 12.4 + random() * 3, b = 44 + j * 16; x.beginPath(); if (random() < .6) { x.moveTo(a - 3.4, b - 5); x.lineTo(a + 3.4, b - 5); x.lineTo(a, b + 7); } else { x.moveTo(a - 5, b - 3); x.lineTo(a - 5, b + 3); x.lineTo(a + 6, b); } x.fill(); }
  weave(x, 256, 256);
});

// A tall shield with a round head, of reed and fired clay, on the left arm. Nine nailed pegs hold it together.
export function wallShield() {
  const p = [], c = [], ix = [], rows = 8, cols = 6, w = .33, high = 1.16;
  for (let j = 0; j <= rows; j++) for (let i = 0; i <= cols; i++) {
    const t = j / rows, u = i / cols * 2 - 1, half = w * (t < .3 ? max(.02, (1 - (1 - t / .3) ** 2) ** .5) : 1), across = u * half, edge = Math.abs(u) > .8 || j === 0 || j === rows;
    p.push(-.45 + .26 * across * across / w, 1.52 - t * high, -.05 + across);
    const k = edge ? .55 : j % 3 === 1 ? .8 : 1; c.push(.40 * k, .16 * k, .075 * k);
    if (j < rows && i < cols) { const n = j * (cols + 1) + i; ix.push(n, n + cols + 2, n + 1, n, n + cols + 1, n + cols + 2); }
  }
  const boss = p.length / 3; p.push(-.53, 1.0, -.05); c.push(.55, .33, .13);
  for (let i = 0; i < 8; i++) { const a = i / 8 * 2 * PI; p.push(-.462, 1.0 + .10 * sin(a), -.05 + .10 * cos(a)); c.push(.36, .21, .08); ix.push(boss, boss + 1 + i, boss + 1 + (i + 1) % 8); }
  const g = new T.BufferGeometry(), n = p.length / 3, id = new Uint8Array(4 * n), weight = new Uint8Array(4 * n);
  for (let i = 0; i < n; i++) { id[4 * i] = 5; weight[4 * i] = 255; }
  g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals();
  g.setAttribute('jointId', new T.BufferAttribute(id, 4)); g.setAttribute('influence', new T.BufferAttribute(weight, 4, true));
  return g;
}
