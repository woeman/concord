// Yew in the Middle East • the yard inside the Ishtar Gate, about 575 BC.
// On record: glazed blue brick with rows of bulls and dragons, lions along the road's walls, gold and white bands and
// rosettes; the road paved with pale limestone between strips of red stone; stepped battlements; cedar doors dressed with
// bronze; a palace on the west side and Ninmah's temple on the east; the ziggurat to the south; flat-roofed houses of
// mud brick, date palms, canals. Ours: the hole, the yard with its kiln, where the canal runs, and the sea at the wall.
import * as T from '../../../yew/three.module.min.js';
import { loadCrowd } from '../../../yew/line.js?v=6';
import { MOODS } from '../../../yew/render/mood.js';
import { makeMan, tread } from '../../../yew/render/gait.js';
import { folk, loadHeads } from '../../../yew/render/folk.js';
import { AT, Kit, kitMaterial, makeGrass, plantSheet } from '../../../yew/render/plants.js';
import { cart } from '../../../yew/render/camp.js';
import { makeDrift } from '../../../yew/render/wind.js';
import { height as built } from '../sim/rules.js';
import { SLUICE } from '../data/ishtar.js';
import { face } from './relief.js';
import { Site, palms } from '../../yew-short/render/build.js';
import { basket, beam, house as mudHouse } from '../../yew-short/render/things.js';
import { SKY, SKY_GLSL } from '../../yew-short/render/heavens.js';
import { reeds } from '../../yew-short/render/reeds.js';
import { ourHeads, wearing } from '../../yew-short/render/heads.js';
import { skin as dress } from '../../yew-short/render/skin.js';

const { sin, cos, abs, max, min, floor, round, PI, hypot, exp } = Math;
const V = (x, y, z) => new T.Vector3(x, y, z), C = (r, g, b) => new T.Color(r, g, b), sat = x => max(0, min(1, x));

// ---------------------------------------------------------------- the light of the day, and the ground
export const LOOK = { fog: [210, 980], season: 'september',
  ground: { green1: [.400, .300, .185], green2: [.300, .225, .130], straw: [.490, .375, .235], soil1: [.310, .220, .138], soil2: [.425, .318, .208], leaf: [.12, .08, .04], mud: [.150, .104, .066], paved: 1, damp: .06, woods: .60 } };
const FAR = { green1: [.150, .175, .055], green2: [.085, .125, .038], straw: [.36, .28, .14], soil1: [.24, .175, .105], wood: [.045, .075, .025], woods: .60 };
const M = (sky, mist, hemi, sun, fill, ground) => ({ sky, mist, hemi, sun, fill, ground });
MOODS.gate = [
  // Morning: a clear lapis sky, the glaze wet with light, long blue shadows across the yard.
  M({ low: [.80, .66, .52], high: [.030, .120, .33], dark: [.14, .20, .34], horizon: [.62, .54, .46], glow: [1.0, .62, .28], blush: [.13, .060, .045] },
    [.42, .41, .42], [0xaec6f0, 0x6e5a48, 1.45], [0xffcf9a, 3.1], [0xd0d6f2, 2.0], { key: [1.75, 1.24, .82], shade: [.42, .52, .78] }),
  // Midday: white heat and dust, and the wall the only cool thing in the yard.
  M({ low: [.90, .80, .60], high: [.040, .165, .38], dark: [.27, .32, .40], horizon: [.80, .70, .52], glow: [.95, .72, .38], blush: [.05, .035, .02] },
    [.58, .53, .43], [0xc4daf4, 0x8c7552, 1.55], [0xffe6b8, 3.6], [0xfff2dc, 2.5], { key: [2.05, 1.58, 1.02], shade: [.46, .56, .76] }),
  // Evening: amber along the wall, violet over the sea, the kiln the brightest thing in the yard.
  M({ low: [1.05, .47, .20], high: [.045, .060, .20], dark: [.070, .060, .135], horizon: [.62, .30, .22], glow: [1.20, .46, .12], blush: [.28, .070, .075] },
    [.33, .205, .215], [0xa4a4e0, 0x6b4a3e, 1.5], [0xff9c58, 3.6], [0xdcc4e4, 1.8], { key: [2.05, .98, .48], shade: [.38, .39, .70] }),
];

// ---------------------------------------------------------------- brick
const picture = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return texture(c); };
function texture(c, tile = true) { const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; if (tile) t.wrapS = t.wrapT = T.RepeatWrapping; return t; }
const TILE = 2.72;      // metres of wall in one repeat: eight bricks, twenty-four courses
const mudBrick = r => picture(512, 512, x => {
  x.fillStyle = '#8d7150'; x.fillRect(0, 0, 512, 512);
  for (let j = 0; j < 24; j++) for (let i = -1; i < 8; i++) { const v = r(.80, 1.08), X = i * 64 + (j % 2) * 32, Y = j * 21.333; x.fillStyle = `rgb(${200 * v | 0},${168 * v | 0},${124 * v | 0})`; x.fillRect(X + 1.4, Y + 1.4, 61.4, 18.6); x.fillStyle = 'rgba(255,240,205,.16)'; x.fillRect(X + 1.4, Y + 1.4, 61.4, 3); x.fillStyle = 'rgba(60,38,20,.20)'; x.fillRect(X + 1.4, Y + 16.6, 61.4, 3.4); }
  // Mud plaster still on in places, and rain runs down it.
  for (let k = 0; k < 26; k++) { const X = r(0, 512), Y = r(0, 512), R = r(20, 80), g = x.createRadialGradient(X, Y, 2, X, Y, R); g.addColorStop(0, `rgba(196,164,122,${r(.4, .85)})`); g.addColorStop(1, 'rgba(196,164,122,0)'); x.fillStyle = g; for (const [a, b] of [[0, 0], [512, 0], [-512, 0], [0, 512], [0, -512]]) { x.save(); x.translate(a, b); x.fillRect(X - R, Y - R, 2 * R, 2 * R); x.restore(); } }
  for (let k = 0; k < 500; k++) { x.fillStyle = r() < .6 ? 'rgba(70,46,26,.13)' : 'rgba(255,238,205,.12)'; x.fillRect(r(0, 508), r(0, 500), r(1, 3), r(3, 22)); }
});
class Bricks {
  constructor() { this.p = []; this.n = []; this.u = []; this.c = []; this.i = []; }
  // Corners in order round the edge, in metres. The picture is laid by the size of the wall, so every brick is one size.
  quad(a, b, c, d, tint, s = 1, foot = 1) {
    const k = this.p.length / 3, n = b.clone().sub(a).cross(d.clone().sub(a)).normalize(), w = a.distanceTo(b) / TILE * s, h = a.distanceTo(d) / TILE * s, u0 = (a.x + a.z) / TILE * s, v0 = a.y / TILE * s, t = tint;
    [[a, 0, 0, foot], [b, w, 0, foot], [c, w, h, 1], [d, 0, h, 1]].forEach(([p, u, v, f]) => { this.p.push(p.x, p.y, p.z); this.n.push(n.x, n.y, n.z); this.u.push(u0 + u, v0 + v); this.c.push(t.r * f, t.g * f, t.b * f); });
    this.i.push(k, k + 1, k + 2, k, k + 2, k + 3);
  }
  box(x, y, z, w, h, d, tint, yaw = 0, { batter = 0, foot = .74 } = {}) {
    const c = cos(yaw), s = sin(yaw), P = (a, b, e) => { const k = b ? 1 - batter : 1, X = a * w / 2 * k, Z = e * d / 2 * k; return V(x + X * c + Z * s, y + b * h, z - X * s + Z * c); }, f = y < .5 ? foot : 1;
    this.quad(P(-1, 0, 1), P(1, 0, 1), P(1, 1, 1), P(-1, 1, 1), tint, 1, f); this.quad(P(1, 0, -1), P(-1, 0, -1), P(-1, 1, -1), P(1, 1, -1), tint, 1, f);
    this.quad(P(1, 0, 1), P(1, 0, -1), P(1, 1, -1), P(1, 1, 1), tint, 1, f); this.quad(P(-1, 0, -1), P(-1, 0, 1), P(-1, 1, 1), P(-1, 1, -1), tint, 1, f);
    this.quad(P(-1, 1, 1), P(1, 1, 1), P(1, 1, -1), P(-1, 1, -1), tint, .6);
  }
  // Battlements that climb in three steps, from (x0, z0) to (x1, z1) along the top of a wall.
  crown(x0, z0, x1, z1, y, tint, gap = 2.5, s = 1) {
    const L = hypot(x1 - x0, z1 - z0), n = max(1, round(L / gap)), yaw = -Math.atan2(z1 - z0, x1 - x0);
    for (let i = 0; i < n; i++) { const u = (i + .5) / n, x = x0 + (x1 - x0) * u, z = z0 + (z1 - z0) * u; [[1.7, .55], [1.1, .5], [.5, .5]].reduce((h, [w, t]) => { this.box(x, h, z, w * s, t * s, .62 * s, tint, yaw); return h + t * s; }, y); }
  }
  draw(scene, name, mat) {
    const g = new T.BufferGeometry(); for (const [k, a, n] of [['position', this.p, 3], ['normal', this.n, 3], ['uv', this.u, 2], ['color', this.c, 3]]) g.setAttribute(k, new T.Float32BufferAttribute(a, n)); g.setIndex(this.i);
    const m = new T.Mesh(g, mat); m.name = name; m.frustumCulled = false; m.userData.casts = true; scene.add(m); return m;
  }
}

// What years do to a mud brick wall: whole stretches of another making, plaster still on in places, rain run down from the
// top, salt and damp at the foot, and each brick standing a little proud or a little back. Used in world metres.
const AGED = `
  float ah(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
  float an(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(ah(i),ah(i+vec2(1,0)),f.x),mix(ah(i+vec2(0,1)),ah(i+vec2(1,1)),f.x),f.y); }
  float af(vec2 p){ return an(p)*.5+an(p*2.1+7.)*.27+an(p*4.3+3.)*.15+an(p*9.1)*.08; }
  float proud(vec2 w){ vec2 g=vec2(w.x/.34,w.y/.1133); g.x+=.5*mod(floor(g.y),2.); vec2 id=floor(g), e=abs(fract(g)-.5); return smoothstep(.5,.40,e.x)*smoothstep(.5,.34,e.y)*(.5+.5*ah(id))+.35*an(w*19.); }
  vec3 aged(vec3 c,vec2 w,float y,float far){
    float big=af(w*vec2(.045,.09)+3.), mid=af(w*vec2(.21,.34)+20.), run=an(vec2(w.x*1.9,y*.10))*.6+an(vec2(w.x*5.3,y*.22+4.))*.4;
    c*=mix(vec3(.74,.70,.68),vec3(1.16,1.10,1.02),smoothstep(.30,.68,big)); float lime=smoothstep(.55,.60,mid+.10*(an(w*3.1)-.5)); float grey=dot(c,vec3(.33)); c=mix(c,vec3(.80,.68,.50)*(.30+.95*grey)*(.88+.24*an(w*2.3)),lime*.62);
    c*=1.-.34*smoothstep(.50,.80,run)*smoothstep(0.,3.,y); c*=mix(.52,1.,smoothstep(-.2,2.6,y+1.4*(an(w*.5)-.5))); c=mix(c,vec3(.74,.68,.58),smoothstep(1.5,2.0,y+.9*(an(w*.7+9.)-.5))*smoothstep(3.1,2.2,y)*.20*an(w*6.));
    float k=proud(w); c*=mix(1.,.66+.50*k,smoothstep(70.,14.,far)*(1.-lime*.7)); return c; }
  vec3 pushed(vec3 n,vec3 view,vec2 w,float far,float how){ float s=smoothstep(60.,10.,far)*how; if(s<.01) return n; float h=proud(w)*.016; vec3 X=dFdx(view),Y=dFdy(view),A=cross(Y,n),B=cross(n,X); float det=dot(X,A); vec3 t=sign(det)*(dFdx(h)*A+dFdy(h)*B); return normalize(mix(n,normalize(abs(det)*n-t),s)); }`;
const ALONG = 'vec2 along=vec2(abs(vTurn.x)>abs(vTurn.z)?vAt.z:vAt.x,vAt.y); if(vTurn.y>.7) along=vAt.xz; float away_=distance(cameraPosition,vAt);';
export function weathered(m) {
  m.customProgramCacheKey = () => 'mud-weathered';
  m.onBeforeCompile = s => {
    s.vertexShader = 'varying vec3 vAt,vTurn;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vAt=(modelMatrix*vec4(position,1.)).xyz; vTurn=normalize(mat3(modelMatrix)*normal);');
    s.fragmentShader = `varying vec3 vAt,vTurn;${AGED}\n` + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>\n ${ALONG} diffuseColor.rgb=aged(diffuseColor.rgb,along,vTurn.y>.7?4.:vAt.y,away_);`)
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal=pushed(normal,-vViewPosition,along,away_,1.);');
  };
  return m;
}
// Blue glaze up to the height the masons have reached; bare burnt brick above. rise is that height in metres.
function glazed(map, rise, bare) {
  const m = new T.MeshPhongMaterial({ map, shininess: 90, specular: 0x33415c });
  m.customProgramCacheKey = () => 'gate-glaze';
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, SKY); s.uniforms.rise = rise; s.uniforms.bare = { value: bare };
    s.vertexShader = 'varying vec3 vAt,vTurn;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vAt=(modelMatrix*vec4(position,1.)).xyz; vTurn=normalize(mat3(modelMatrix)*normal);');
    s.fragmentShader = `varying vec3 vAt,vTurn; uniform float rise; uniform sampler2D bare; float laid;${AGED}${SKY_GLSL}\n` + s.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
      ${ALONG}
      { float run=vAt.x+vAt.z, brick=floor(run/.68), step_=fract(sin(brick*91.7)*4375.5)*.55+.30*sin(run*.7)+.16*sin(run*2.1);
      laid=step(floor(vAt.y/.115)*.115,rise+step_*min(1.,rise*.4));
      vec3 raw=texture2D(bare,vec2(run,vAt.y)/${TILE}).rgb*vec3(.86,.62,.46); raw*=.80+.20*smoothstep(0.,3.,vAt.y);
      float wet=smoothstep(.9,.0,vAt.y-rise-step_)*(1.-laid); raw=mix(raw,aged(raw,along,vAt.y,away_),.55); raw*=1.-.45*wet;       // fresh bitumen over the last course
      vec3 gl=diffuseColor.rgb; float tone=ah(floor(vec2(run/.34+.5*mod(floor(vAt.y/.115),2.),vAt.y/.115))+3.), blue_=smoothstep(.02,.12,gl.b-gl.r);
      gl=mix(gl,mix(vec3(.010,.040,.150),vec3(.030,.120,.270),tone*.7+.3*an(along*.6)),blue_*.80); gl*=.80+.34*an(along*1.3+5.);       // no two firings came out the same blue
      diffuseColor.rgb=mix(raw,gl,laid); }`)
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal=pushed(normal,-vViewPosition,along,away_,1.-.55*laid);')
      .replace('#include <opaque_fragment>', `{ vec3 look_=normalize(vAt-cameraPosition), up_=normalize(vTurn+vec3(ah(floor(along/vec2(.34,.115)))-.5,ah(floor(along/vec2(.34,.115))+9.)-.5,ah(floor(along/vec2(.34,.115))+4.)-.5)*.10), R_=reflect(look_,up_); R_.y=abs(R_.y); float f_=.045+.75*pow(1.-max(0.,dot(-look_,up_)),4.); outgoingLight+=skyAt(R_,2.)*f_*laid*.9; }
      #include <opaque_fragment>`)
      .replace('#include <specularmap_fragment>', 'float specularStrength=laid*(.55+.45*fract(sin(floor((vAt.x+vAt.z)/.34)*17.3+floor(vAt.y/.115)*7.7)*933.1));')
      .replace('#include <fog_fragment>', '#ifdef USE_FOG\n gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,min(.55,smoothstep(fogNear,fogFar,vFogDepth)));\n#endif');
  };
  return m;
}

// ---------------------------------------------------------------- the gate itself
const FACE = -158.2, BACK = -172, HIGH = 20.5, MID = 17;      // the front of the towers, the sea side, the heights
function makeGate(scene, r, brick, tan) {
  const rise = { value: 0 }, bare = brick.map, g = new T.Group(), px = 50, hide = [];
  g.name = 'The Ishtar Gate'; scene.add(g);
  const plane = (map, w, h, x, y, z, yaw) => { const m = new T.Mesh(new T.PlaneGeometry(w, h).translate(0, h / 2, 0), map.isMaterial ? map : glazed(map, rise, bare)); m.position.set(x, y, z); m.rotation.y = yaw; g.add(m); return m; };
  const front = [false, true].map(t => glazed(texture(face(8.8, HIGH, px, { turned: t, each: 2 }), false), rise, bare)), side = [false, true].map(t => glazed(texture(face(13.8, HIGH, 40, { turned: t, each: 3 }), false), rise, bare));
  const core = new Bricks();
  for (const s of [-1, 1]) {
    core.box(s * 9, 0, (FACE + BACK) / 2, 8.2, HIGH, FACE - BACK - .7, tan);
    plane(front[s < 0 ? 0 : 1], 8.8, HIGH, s * 9, 0, FACE, 0);
    plane(side[s < 0 ? 1 : 0], 13.8, HIGH, s * 13.4, 0, (FACE + BACK) / 2, s * PI / 2); plane(side[s < 0 ? 0 : 1], 13.8, HIGH, s * 4.6, 0, (FACE + BACK) / 2, -s * PI / 2);
    for (const [a, b, c, d] of [[s * 4.8, FACE + .15, s * 13.2, FACE + .15], [s * 4.8, BACK - .1, s * 13.2, BACK - .1], [s * 13.3, FACE, s * 13.3, BACK], [s * 4.7, FACE, s * 4.7, BACK]]) core.crown(min(a, c), b, max(a, c), d, HIGH, tan, 2.1);
  }
  core.crown(-4.4, -161.2, 4.4, -161.2, MID, tan, 2.2);
  // The arch between them.
  const arch = new T.Shape(); arch.moveTo(-4.6, 0); arch.lineTo(-3.4, 0); arch.lineTo(-3.4, 6.6); arch.absarc(0, 6.6, 3.4, PI, 0, true); arch.lineTo(3.4, 0); arch.lineTo(4.6, 0); arch.lineTo(4.6, MID); arch.lineTo(-4.6, MID); arch.closePath();
  const map = texture(face(9.2, MID, px, { each: 2, skip: (x, y) => y < 10.4 }), false), ag = new T.ShapeGeometry(arch, 20), uv = ag.attributes.uv, at = ag.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, (at.getX(i) + 4.6) / 9.2, at.getY(i) / MID);
  const am = new T.Mesh(ag, glazed(map, rise, bare)); am.position.z = -161; g.add(am);
  const solid = new T.Mesh(new T.ExtrudeGeometry(arch, { depth: 9.4, bevelEnabled: false, curveSegments: 20 }), new T.MeshLambertMaterial({ color: 0x8a6c4c, map: bare, side: T.DoubleSide })); const su = solid.geometry.attributes.uv; for (let i = 0; i < su.count; i++) su.setXY(i, su.getX(i) / TILE, su.getY(i) / TILE); solid.position.z = -171.05; g.add(solid);
  // A ring of gold and white bricks round the arch, which rises with the rest.
  const ring = new T.Shape(); ring.absarc(0, 6.6, 3.95, PI, 0, true); ring.absarc(0, 6.6, 3.42, 0, PI, false); ring.closePath();
  const gold = new T.Mesh(new T.ShapeGeometry(ring, 24), new T.MeshPhongMaterial({ color: 0xd59c34, shininess: 60 })); gold.position.z = -160.94; gold.visible = false; g.add(gold);
  core.draw(g, 'The core of the gate', brick);
  g.traverse(o => { if (o.isMesh) o.userData.casts = true; });

  // Lion walls either side, as they lined the road outside the real gate.
  const lions = [false, true].map(t => { const c = face(16, 5.75, 40, { turned: t, each: 3 }); return glazed(texture(c, false), rise, bare); });
  for (const s of [-1, 1]) plane(lions[s < 0 ? 0 : 1], 16, 5.75, s * 21.6, 0, -161.55, 0);

  // The doors: cedar planks and bronze bands with bulls' heads for nails. They swing out into the passage.
  const cedar = picture(256, 640, (x, w, h) => {
    for (let i = 0; i < 6; i++) { const v = r(.84, 1.1); x.fillStyle = `rgb(${112 * v | 0},${66 * v | 0},${38 * v | 0})`; x.fillRect(i * 43, 0, 42, h); for (let k = 0; k < 40; k++) { x.fillStyle = r() < .6 ? 'rgba(40,18,8,.16)' : 'rgba(230,170,110,.12)'; x.fillRect(i * 43 + r(0, 39), r(-80, h), r(1, 2.6), r(40, 220)); } }
    for (let j = 0; j < 7; j++) { const y = 26 + j * 92, g = x.createLinearGradient(0, y, 0, y + 34); g.addColorStop(0, '#f0c377'); g.addColorStop(.35, '#b87f33'); g.addColorStop(1, '#5e3a14'); x.fillStyle = g; x.fillRect(0, y, w, 34); x.fillStyle = '#4b2c0e'; x.fillRect(0, y + 34, w, 3); for (let i = 0; i < 7; i++) { x.fillStyle = '#ffdf9d'; x.beginPath(); x.arc(20 + i * 36, y + 16, 7, 0, 7); x.fill(); x.fillStyle = '#7a4d1c'; x.beginPath(); x.arc(21 + i * 36, y + 18, 5, 0, 7); x.fill(); } }
  });
  const leafMat = new T.MeshPhongMaterial({ map: cedar, shininess: 34, specular: 0x6b4a22 });
  const doors = [-1, 1].map(s => { const h = new T.Group(); h.position.set(s * 3.42, 0, -163.2); const leaf = new T.Mesh(new T.BoxGeometry(3.42, 10.2, .34).translate(-s * 1.71, 5.1, 0), leafMat); h.add(leaf); h.rotation.y = s * 1.5; g.add(h); return { h, s }; });

  // Scaffolding of poplar poles lashed up the front, with a working floor that goes up as the glaze does.
  const poles = new Kit(), wood = [C(.62, .48, .32), C(.86, .69, .47)];
  for (const s of [-1, 1]) {
    for (let i = 0; i < 4; i++) for (const z of [FACE + .7, FACE + 2.3]) { const x = s * (5 + i * 2.7) + r(-.1, .1); poles.rod(V(x, -.3, z + r(-.1, .1)), V(x + r(-.2, .2), HIGH + r(.4, 2.2), z), .10, .06, AT.bark, wood, 5); }
    for (let y = 2.4; y < HIGH; y += 2.6) for (const z of [FACE + .7, FACE + 2.3]) poles.rod(V(s * 4.6, y + r(-.1, .1), z + .12), V(s * 13.6, y + r(-.1, .1), z + .12), .065, .06, AT.bark, wood[1], 4);
    for (let i = 0; i < 3; i++) poles.rod(V(s * (5 + i * 2.7), .6 + i * 5, FACE + 2.45), V(s * (7.7 + i * 2.7), 7 + i * 5, FACE + 2.45), .06, .05, AT.bark, wood[0], 4);
  }
  const floors = new Kit();
  for (const s of [-1, 1]) {
    for (let i = 0; i < 4; i++) floors.box(s * 9.1 + r(-.2, .2), -.08, FACE + .85 + i * .42, 8.8, .07, .36, AT.plank, C(.55, .43, .29).multiplyScalar(r(.8, 1.15)), r(-.01, .01));
    for (const [x, n] of [[5.7, 4], [12.3, 3]]) for (let j = 0; j < n; j++) floors.box(s * x, j * .16, FACE + .95, 1.0, .15, .5, AT.plain, j % 2 ? C(.06, .15, .52) : C(.08, .22, .62), r(-.1, .1));
  }
  return { g, rise, doors, gold, poles, floors, hide, shut: 0, closing: false };
}

// ---------------------------------------------------------------- everything
export async function babylon({ scene, b, look, r, ground, fx, clock, noise, makeLand, makeFarLand, makeWater }) {
  const land = makeLand(b, look, ground.bank, noise), sheet = plantSheet(r), mat = kitMaterial(sheet, clock, ground.air.uniforms), kit = new Kit(), site = new Site(scene, ground.air.uniforms), live = look.live, y = land.at, f = b.field;
  makeFarLand(scene, land, { ...look, ground: { ...look.ground, ...FAR } }, ground);
  const routes = Object.values(b.routes), clear = (x, z) => routes.reduce((m, rt) => min(m, rt.project(x, z).d - rt.half), 99), off = (x, z) => min(clear(x, z), abs(x) - 10);
  const brick = weathered(new T.MeshPhongMaterial({ map: mudBrick(r), vertexColors: true, shininess: 4, specular: 0x000000 })), tan = C(.90, .87, .78), pale = C(1.04, 1.01, .92), city = new Bricks();
  const gate = makeGate(scene, r, brick, tan);

  // ---- the city wall, running from the gate to both sides
  for (const s of [-1, 1]) {
    city.box(s * 87, 0, -165, 146.6, 13, 6.8, tan); city.crown(s < 0 ? -160 : 13.8, -161.9, s < 0 ? -13.8 : 160, -161.9, 13, tan);
    for (let x = 34; x < 160; x += 15.5) { city.box(s * x, 0, -164.6, 5.4, 15.2, 9, pale, 0, { batter: .03 }); city.crown(s * x - 2.6, -160.4, s * x + 2.6, -160.4, 15.2, pale, 1.8, .9); city.crown(s * x - 2.6, -168.8, s * x + 2.6, -168.8, 15.2, pale, 1.8, .9); }
  }
  // ---- the palace on the west: one long wall of niches, and halls behind it
  city.box(-91, 0, -68, 7, 12.5, 180, pale); city.crown(-87.7, -158, -87.7, 22, 12.5, pale);
  for (let z = -150; z < 20; z += 8.6) city.box(-87.2, 0, z, 1.4, 11.6, 3.6, tan);
  for (const [x, z, w, h, d] of [[-120, -120, 44, 18, 50], [-128, -50, 52, 22, 58], [-116, 0, 34, 16, 34]]) { city.box(x, 0, z, w, h, d, tan, 0, { batter: .02 }); city.crown(x + w / 2, z - d / 2, x + w / 2, z + d / 2, h, tan); city.crown(x - w / 2, z + d / 2, x + w / 2, z + d / 2, h, tan); }
  // ---- Ninmah's temple on the east, white with lime
  { const white = C(1.34, 1.27, 1.12); city.box(104, 0, -104, 36, 13, 52, white); for (let z = -127; z < -80; z += 5.2) city.box(85.6, 0, z, 1.2, 13.4, 2.4, white); city.box(86, 0, -104, 5, 16.5, 15, white); city.crown(86.2, -130, 86.2, -78, 13, white, 2.2, .9); city.crown(83.8, -111, 83.8, -97, 16.5, white, 2, .9); kit.box(83.4, 0, -104, .3, 7.4, 4.2, AT.plain, C(.07, .045, .03)); }
  // ---- houses: flat roofs, thick walls, small high windows, a mat for shade on the roof
  const wood = C(.40, .30, .20), dark = C(.055, .04, .03);
  function house(x, z, w, d, h, yaw, t) {      // the near streets are built whole; far roofs are only shapes
    if (z < 118) return mudHouse(site, r, x, max(0, y(x, z)) - .1, z, w, d, h * .92, yaw, t * 1.12, { door: z > 40 ? -1 : 1, plaster: r() < .25, shade: r() < .4 });
    const g = max(0, y(x, z)) - .1, tone = tan.clone().multiplyScalar(t * .86).lerp(C(.42, .37, .31), .35), c = cos(yaw), s = sin(yaw), P = (a, e) => [x + a * c + e * s, z - a * s + e * c];
    city.box(x, g, z, w, h, d, tone, yaw, { batter: .02 });
    for (const [a, e, ww, dd] of [[0, d / 2 - .18, w, .36], [0, -d / 2 + .18, w, .36], [w / 2 - .18, 0, .36, d], [-w / 2 + .18, 0, .36, d]]) { const [X, Z] = P(a * .97, e * .97); city.box(X, g + h, Z, ww * .98, .75, dd, tone, yaw); }
    for (const e of [1, -1]) { let [X, Z] = P(r(-.25, .25) * w, e * (d / 2 + .02)); kit.box(X, g, Z, 1.15, 2.1, .12, AT.plain, dark, yaw); for (let k = 0; k < 2; k++) { [X, Z] = P((k - .5) * w * .56, e * (d / 2 - .02)); kit.box(X, g + h * .7, Z, .5, .6, .12, AT.plain, dark, yaw); } }
    if (r() < .45) { const [X, Z] = P(r(-.15, .15) * w, r(-.15, .15) * d); kit.box(X, g + h + 1.9, Z, w * .5, .1, d * .42, AT.thatch, C(.8, .7, .5), yaw); for (const [i, j] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const [q, e] = P(i * w * .22, j * d * .18); kit.rod(V(q, g + h, e), V(q, g + h + 1.95, e), .06, .05, AT.bark, wood, 4); } }
    else if (r() < .5) { const [X, Z] = P(w * .2, d * .18); city.box(X, g + h, Z, w * .42, 2.4, d * .46, tone, yaw); }
  }
  const lots = [];
  for (let k = 0; k < 900 && lots.length < 190; k++) {
    const south = k % 4, x = south ? r(-190, 190) : r(84, 175), z = south ? r(56, 330) : r(-66, 26), w = r(7, 13), d = r(7, 13);
    if (south && abs(x) < 15 + w / 2 || hypot(x + 60, z - 262) < 74 || z < 26 && x < 84 + w / 2 || lots.some(([a, c, e]) => hypot(a - x, c - z) < (e + max(w, d)) * .56)) continue;
    lots.push([x, z, max(w, d)]); house(x, z, w, d, r(3.4, 5.6) * (r() < .2 ? 1.6 : 1), r(-.08, .08) + (south ? 0 : .02), r(.80, 1.12));
  }
  for (let i = 0; i < 9; i++) house(80 + r(0, 3) + (i % 2) * 11, -60 + i * 9.6, 9.4, 8.4, r(3.6, 6.4), r(-.05, .05) + PI / 2, r(.85, 1.1));
  // ---- Etemenanki, the ziggurat: six great steps and a blue house on top
  { const X = -60, Z = 262; let h = 0; [[92, 26], [78, 16], [62, 8], [50, 8], [38, 8], [27, 8]].forEach(([w, t], i) => { city.box(X, h, Z, w, t, w, i % 2 ? pale : tan, 0, { batter: .035 }); for (let k = -3; k <= 3; k++) for (const [a, c] of [[k / 7 * w, -w / 2], [k / 7 * w, w / 2]]) city.box(X + a, h, Z + c * .985, w * .045, t * .96, 1.2, tan); h += t; });
    city.box(X, h, Z, 17, 11, 15, C(.22, .40, 1.05)); city.crown(X - 8, Z - 7, X + 8, Z - 7, h + 11, C(.3, .5, 1.2), 2.4, 1.2);
    for (let i = 0; i < 26; i++) { const u = i / 26; city.box(X, 0, Z - 46 - (1 - u) * 34, 9, .5 + u * 26, 34 / 26 + .1, pale); } }

  // ---- the canal, its bridge, and the two gates that let it down the roads
  const lap = { value: 0 }, fall = { value: 0 };
  makeWater(scene, land, ground, clock, [-900, 900, 33.6, 46.4], -.62, { calm: .5, grain: 2.6, tint: [.036, .060, .046], up: fall });
  makeWater(scene, land, ground, clock, [-1250, 1250, -1330, -176], -1.35, { calm: 1.5, grain: 6, tint: [.018, .052, .062], up: lap });
  city.box(0, -.42, 40, 19.4, .5, 13.4, C(1.25, 1.12, .92)); for (const s of [-1, 1]) { city.box(s * 9.6, -.2, 40, .7, 1.15, 13.6, pale); for (const z of [33.6, 46.4]) city.box(s * 9.6, -.2, z, 1.3, 2, 1.3, pale); for (const z of [37.8, 42.2]) city.box(s * 5, -2.4, z, 3, 2.1, 1, tan); }
  const paddles = {};
  for (const s of [-1, 1]) {
    const x = s * 24; for (const e of [-1, 1]) city.box(x + e * 2.1, -2, 34.2, 1.1, 5.2, 2.2, pale); city.box(x, 2.9, 34.2, 5.4, .5, 1.6, pale);
    const p = new T.Mesh(new T.BoxGeometry(3.2, 2.7, .22).translate(0, .2, 0), new T.MeshLambertMaterial({ color: 0x6d4b2c })); p.position.set(x, -.9, 34.4); p.userData.casts = true; scene.add(p); paddles[s < 0 ? 'left' : 'right'] = p;
    kit.rod(V(x, 1.2, 34.4), V(x, 5, 34.4), .09, .08, AT.bark, wood, 5); kit.rod(V(x - 1.2, 4.6, 34.4), V(x + 1.2, 4.6, 34.4), .07, .07, AT.bark, wood, 5);
  }
  // The covered drains come up in a brick mouth at the head of each road.
  const mouths = { left: [], centre: [], right: [] };
  for (const [k, rt] of Object.entries(b.routes)) for (const e of [-1, 1]) { const p = rt.at(rt.total - 1.5), x = p.x + e * (rt.half + (k === 'centre' ? 3.4 : 1)), z = SLUICE.to + 2.5; mouths[k].push([x, z]); city.box(x, 0, z + .6, 2.4, 1.15, 1.6, pale); kit.box(x, .02, z - .22, 1.3, .8, .12, AT.plain, dark); }

  // ---- the kiln, and its bricks
  const K = b.data.standard, prof = [[4.1, 0], [4.1, 1.3], ...Array.from({ length: 12 }, (_, i) => [.95 + 3.15 * cos((i + 1) / 12 * PI / 2) ** .92, 1.3 + 3.9 * sin((i + 1) / 12 * PI / 2)]), [.95, 5.9], [.7, 5.9], [.7, 5.2]].map(([a, h]) => new T.Vector2(a, h));
  const dome = new T.LatheGeometry(prof, 48), du = dome.attributes.uv, dp = dome.attributes.position; for (let i = 0; i < du.count; i++) du.setXY(i, du.getX(i) * 8, dp.getY(i) / TILE);
  const kiln = new T.Mesh(dome, weathered(new T.MeshPhongMaterial({ color: 0xc09064, map: brick.map, side: T.DoubleSide, shininess: 4, specular: 0x000000 }))); kiln.position.set(K.x, 0, K.z + 1.2); kiln.userData.casts = true; kiln.name = 'The kiln'; scene.add(kiln);
  const glare = picture(128, 192, x => { x.fillStyle = '#b8300a'; x.fillRect(0, 0, 128, 192); const g = x.createRadialGradient(64, 150, 6, 64, 128, 104); g.addColorStop(0, '#fff6c8'); g.addColorStop(.3, '#ffc04a'); g.addColorStop(.62, '#f06a16'); g.addColorStop(1, '#5c1204'); x.fillStyle = g; x.fillRect(0, 0, 128, 192); x.fillStyle = '#2a0c06'; for (let j = 0; j < 4; j++) for (let i = 0; i < 5; i++) { x.globalAlpha = .62 - j * .12; x.fillRect(8 + i * 24 + (j % 2) * 9, 168 - j * 21, 17, 13); } x.globalAlpha = 1; });      // bricks stacked in the fire
  const heat = new T.MeshBasicMaterial({ map: glare, fog: false }), hole = new T.Shape(); hole.moveTo(-.85, 0); hole.lineTo(-.85, 1); hole.absarc(0, 1, .85, PI, 0, true); hole.lineTo(.85, 0); hole.closePath();
  const mouth = new T.ShapeGeometry(hole, 14); { const u = mouth.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) / 1.7 + .5, u.getY(i) / 1.85); }
  for (let i = 0; i < 6; i++) { const a = i / 6 * 2 * PI, m = new T.Mesh(mouth, heat); m.position.set(K.x + sin(a) * 4.16, .12, K.z + 1.2 + cos(a) * 4.16); m.rotation.y = a; scene.add(m); const c = cos(a), s = sin(a); for (const e of [-1, 1]) city.box(K.x + s * 4.3 + c * e * 1.15, 0, K.z + 1.2 + c * 4.3 - s * e * 1.15, .55, 2.2, .9, tan, a); city.box(K.x + s * 4.3, 2.0, K.z + 1.2 + c * 4.3, 2.9, .45, .9, tan, a); }
  const throat = new T.Mesh(new T.CircleGeometry(.72, 16).rotateX(-PI / 2), heat); throat.position.set(K.x, 5.72, K.z + 1.2); scene.add(throat);
  const fire = new T.PointLight(0xff8a3a, 0, 34, 1.5); fire.position.set(K.x, 3.2, K.z - 4.5); scene.add(fire);
  const blue = [C(.026, .085, .25), C(.045, .135, .34), C(.019, .058, .18), C(.050, .180, .35)], burnt = [C(.46, .25, .13), C(.55, .32, .18), C(.38, .20, .10)], raw = [C(.47, .36, .24), C(.40, .30, .195)];
  // A stack is laid brick by brick, but only the bricks that can be seen.
  const lay = [];       // [x, y, z, turn, wide, high, colour]
  const stack = (x, z, w, h, d, tones, yaw = 0) => {
    const nx = max(2, round(w / .44)), nz = max(2, round(d / .44)), n = max(2, round(h / .19)), g = y(x, z), c = cos(yaw), s = sin(yaw), gone = floor(r(1, nx));
    for (let j = 0; j < n; j++) for (let i = 0; i < nx; i++) for (let k = 0; k < nz; k++) {
      if (j < n - 2 && i && k && i < nx - 1 && k < nz - 1 || j === n - 1 && i >= gone || j === n - 2 && i > gone + 1 && r() < .5) continue;
      const a = (i - (nx - 1) / 2 + (j % 2) * .22) * .445 + r(-.02, .02), e = (k - (nz - 1) / 2) * .445 + r(-.014, .014);
      lay.push([x + a * c + e * s, g + j * .188, z - a * s + e * c, yaw + r(-.04, .04), 1, 1.38, tones[floor(r(0, tones.length))].clone().multiplyScalar(r(.8, 1.2))]);
    }
  };
  for (const [dx, dz, a] of [[-7.4, 2, .1], [7.4, 2, -.1], [-8, 5.6, 0], [8, 5.6, 0], [-5, 8, 1.5], [5, 8, 1.5]]) stack(K.x + dx, K.z + dz, 2.2, r(1, 1.8), 1.1, blue, a);

  // ---- the brickyards between the roads: bricks laid out to dry, stacks waiting, baskets of straw, a cart or two
  const yards = [], dry = C(.56, .42, .275);
  for (let k = 0; k < 700 && yards.length < 30; k++) { const z = r(-140, -40), x = r(-1, 1) * (f.halfWidth(z) - 4), w = r(3, 5.4), d = r(3.4, 7), R = hypot(w, d) * .62; if (off(x, z) < R + .6 || yards.some(([a, c, e]) => hypot(a - x, c - z) < e + R + 1.6)) continue; yards.push([x, z, R]); const yaw = r(-.12, .12), tone = r(.72, 1.1), kind = r();
    for (let i = -w / 2; i < w / 2; i += .56) for (let j = -d / 2; j < d / 2; j += .56) if (r() < .93) { const up = kind < .25 && j < 0; lay.push([x + i * cos(yaw) + j * sin(yaw), 0, z - i * sin(yaw) + j * cos(yaw), yaw + r(-.05, .05), up ? .45 : 1, up ? 2.6 : 1, dry.clone().multiplyScalar(tone * r(.9, 1.1))]); };
    if (r() < .7) stack(x + w * .5 + .9, z + r(-1, 1), 1.0, r(.7, 1.7), 2.0, r() < .45 ? burnt : r() < .5 ? blue : raw, yaw); if (r() < .4) basket(site, x - w / 2 - .8, 0, z + r(-2, 2), 1.5, [.50, .39, .18], r(0, 6)); }
  for (const [x, z, a, l] of [[-70, -30, 1.2, 'hay'], [71, -76, .4, 'cover'], [-66, -96, 2.4, 'hay'], [30, 27, 1.2, 'hay'], [-46, 28, .5, 'cover'], [14, 52, .2, 'hay'], [-15, 56, 2.9, 'cover']]) if (clear(x, z) > 3) cart(kit, r, x, y(x, z), z, a, l);
  for (let i = 0; i < 26; i++) { const s = i % 2 ? 1 : -1, z = -146 + i * 7, x = s * (f.halfWidth(z) + r(3, 8)); stack(x, z, r(1.4, 3), r(1, 2.4), 1.2, i % 5 ? burnt : raw, r(-.2, .2)); }
  const skin = picture(128, 128, x => { x.fillStyle = '#cfc8bd'; x.fillRect(0, 0, 128, 128); for (let i = 0; i < 900; i++) { x.fillStyle = r() < .55 ? `rgba(30,22,14,${r(.05, .22)})` : `rgba(255,250,238,${r(.05, .25)})`; x.fillRect(r(0, 128), r(0, 128), r(1, 12), r(1, 3)); } const e = x.createRadialGradient(64, 64, 56, 64, 64, 92); e.addColorStop(0, 'rgba(20,12,6,0)'); e.addColorStop(1, 'rgba(20,12,6,.4)'); x.fillStyle = e; x.fillRect(0, 0, 128, 128); x.strokeStyle = 'rgba(16,10,6,.7)'; x.lineWidth = 6; x.strokeRect(0, 0, 128, 128); });
  const one = new T.InstancedMesh(new T.BoxGeometry(.425, .13, .425).translate(0, .065, 0), new T.MeshLambertMaterial({ map: skin }), lay.length), m4 = new T.Matrix4(), q4 = new T.Quaternion(), up = V(0, 1, 0);
  lay.forEach(([x, h, z, a, wide, high, t], i) => { one.setMatrixAt(i, m4.compose(V(x, h, z), q4.setFromAxisAngle(up, a), V(1, high, wide))); one.setColorAt(i, t); }); one.userData.casts = true; one.name = 'Bricks'; one.frustumCulled = false; scene.add(one);
  // Wrack the sea has already left inside the wall
  // grey driftwood with thickness to it, each piece in a tangle of torn reeds.
  for (let i = 0; i < 18; i++) {
    const x = r(-16, 16), z = r(-157, -140), dx = r(-1.4, 1.4), dz = r(-.8, .8), L = hypot(dx, dz) || 1, ux = dx / L, uz = dz / L, h = k => { const v = sin(i * 12.99 + k * 78.23) * 43758.5; return v - Math.floor(v); };
    if (i % 3 === 0) { const R = .07 + .05 * h(1); beam(site, [x, R * .75, z], [x + dx * 1.3, R * .6, z + dz * 1.3], R, R * .55, 10, C(2.0, 1.85, 1.65)); if (h(2) < .6) beam(site, [x + dx * .6, R, z + dz * .6], [x + dx * .6 - uz * .45 + ux * .2, .24, z + dz * .6 + ux * .45 + uz * .2], R * .5, .014, 7, C(2.0, 1.85, 1.65)); }
    for (let k = 0; k < 9; k++) { const a = h(k + 9) * 1.1 - .55, l = .5 + .9 * h(k + 20), ox = (h(k + 31) - .5) * .8, oz = (h(k + 42) - .5) * .5, cx = ux * cos(a) - uz * sin(a), cz = uz * cos(a) + ux * sin(a), at = (t, y) => V(x + ox + cx * l * t - cz * .07 * sin(t * PI), y, z + oz + cz * l * t + cx * .07 * sin(t * PI)); site.of('reed').dye(.75 + .35 * h(k + 53)).tube([at(0, .02), at(.5, .03 + .05 * h(k + 64)), at(1, .02)], .013, 5); }
  }

  // ---- lamps down the road and along the palace, each with a pool of light under it
  const lamps = [];
  for (let z = -150; z < 34; z += 17) for (const s of [-1, 1]) for (const x of [10.6, 13, 15.5, 18, 21]) if (clear(s * x, z) > .7) { lamps.push([s * x, 2.7, z, 1]); break; }
  for (let z = -140; z < 20; z += 26) lamps.push([-85.4, 5.2, z, 1.25]); for (const x of [-4.1, 4.1]) lamps.push([x, 4.6, FACE + .5, 1.5]); for (const z of [-111, -97]) lamps.push([82.6, 5, z, 1.3]);
  for (let z = 54; z < 150; z += 19) for (const s of [-1, 1]) lamps.push([s * 11.4, 2.7, z, 1]);
  for (const [x, h, z] of lamps) { if (h < 3) kit.rod(V(x, 0, z), V(x, h - .3, z), .07, .05, AT.bark, wood, 5); kit.rod(V(x, h - .34, z), V(x, h - .12, z), .08, .26, AT.plain, C(.42, .25, .11), 8); }
  const spark = picture(64, 128, x => { const g = x.createRadialGradient(32, 88, 2, 32, 76, 46); g.addColorStop(0, 'rgba(255,246,205,1)'); g.addColorStop(.22, 'rgba(255,190,84,.95)'); g.addColorStop(.6, 'rgba(240,96,22,.35)'); g.addColorStop(1, 'rgba(200,40,0,0)'); x.fillStyle = g; x.beginPath(); x.moveTo(32, 2); x.bezierCurveTo(62, 60, 62, 120, 32, 124); x.bezierCurveTo(2, 120, 2, 60, 32, 2); x.fill(); });
  const pool = picture(128, 128, x => { const g = x.createRadialGradient(64, 64, 2, 64, 64, 63); g.addColorStop(0, 'rgba(255,170,80,.62)'); g.addColorStop(.35, 'rgba(255,130,50,.26)'); g.addColorStop(1, 'rgba(255,90,20,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
  const glowMat = o => new T.MeshBasicMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, fog: false, ...o });
  const flame = new T.InstancedMesh(new T.PlaneGeometry(.62, 1.24).translate(0, .42, 0), glowMat({ map: spark, side: T.DoubleSide, blending: T.NormalBlending }), lamps.length), pools = new T.InstancedMesh(new T.PlaneGeometry(1, 1).rotateX(-PI / 2), glowMat({ map: pool }), lamps.length + 1);
  flame.frustumCulled = pools.frustumCulled = false; pools.renderOrder = 1; scene.add(flame, pools);
  lamps.forEach(([x, h, z, s], i) => pools.setMatrixAt(i, m4.compose(V(x, .09, z), q4.identity(), V(13 * s, 1, 13 * s)))); pools.setMatrixAt(lamps.length, m4.compose(V(K.x, .1, K.z + 1), q4.identity(), V(44, 1, 44)));

  // ---- what grows
  const palm = [];
  for (let i = 0; i < 46; i++) { const s = i % 2 ? 1 : -1, x = s * r(13, 150), z = i % 4 < 2 ? r(48.6, 53) : r(29.6, 32.6); if (z < 33 && abs(x) < 62 || abs(abs(x) - 24) < 4) continue; palm.push([x, y(x, z), z, r(.85, 1.35)]); }
  for (let i = 0; i < 26; i++) { const z = r(-150, 20), x = f.halfWidth(z) + r(4, 9); if (abs(z + 104) > 12) palm.push([x, y(x, z), z, r(.8, 1.25)]); }
  for (let i = 0; i < 12; i++) palm.push([-83, 0, -150 + i * 14 + r(-3, 3), r(.8, 1.1)]);
  for (let i = 0; i < 40; i++) { const x = r(-180, 180), z = r(60, 210); if (abs(x) > 14 && !lots.some(([a, c, e]) => hypot(a - x, c - z) < e * .62)) palm.push([x, y(x, z), z, r(.9, 1.4)]); }
  palms(site, palm, clock, p => p[2] > -60 && p[2] < 56 && abs(p[0]) < 110);
  const canes = [], tufts = [], add = (kind, x, z, need, s) => { const h = y(x, z); if (h > -1.2) tufts.push({ x, y: max(-.55, h), z, kind, need, s }); };
  for (let i = 0; i < 1500; i++) { const n = i % 2, z = n ? r(45, 47.2) : r(33, 35.2), x = r(-150, 150); if (abs(x) > 10.5 && abs(abs(x) - 24) > 3.4) { const h = y(x, z), cl = noise(x * .13, n * 9); if (h > -1.2 && cl > .40) canes.push([x, max(-.55, h) - .05, z, r(.5, .85) * (.7 + .5 * cl), r(.85, 1.2)]); } }
  reeds(scene, canes, clock, p => abs(p[0]) < 66);
  for (let i = 0; i < 2600; i++) { const n = i % 2, z = n ? r(46.6, 52) : r(29, 34), x = r(-150, 150); if (abs(x) > 10.5) add(r() < .6 ? 'grass' : 'meadow', x, z, .35, r(.7, 1.1)); }
  for (let i = 0; i < 900; i++) { const z = r(-150, 26), x = (i % 2 ? 1 : -1) * (f.halfWidth(z) + r(-3, 12)); if (off(x, z) > 2) add(r() < .5 ? 'stubble' : 'weed', x, z, -1, r(.5, .9)); }
  for (let i = 0; i < 700; i++) { const z = r(-140, -34), x = r(-1, 1) * f.halfWidth(z); if (off(x, z) > 1 && off(x, z) < 4) add('stubble', x, z, -1, r(.5, .9)); }
  const thin = makeGrass(scene, ground, sheet, r, tufts), drift = makeDrift(scene, ground, 'ash');

  city.draw(scene, 'The city', brick); site.draw(); kit.draw(scene, 'What stands in the yard', mat);
  const poles = gate.poles.draw(scene, 'Scaffolding', mat), deck = gate.floors.draw(scene, 'The working floor', mat); deck.userData.casts = false; poles.frustumCulled = deck.frustumCulled = false;

  // ---- the masons, up on the working floor. They do not come down.
  const N = 10, men = await loadCrowd('Billman', false, N, { palette: true, normal: true, bare: true, folk: folk(), kit: (await ourHeads(await loadHeads()))() }), crew = [];
  const linen = [C(.62, .55, .43), C(.52, .42, .30), C(.40, .20, .12)];
  for (let i = 0; i < N; i++) { men.is(i, 7000 + i); men.cap(i, wearing(i)); men.colour(i, linen[i % 3]); men.walk(i, crew[i] = makeMan(7000 + i)); crew[i].slope = 0; }
  dress(men.mesh, 'guard'); men.mesh.name = 'The masons'; scene.add(men.mesh);
  const doing = { run: 0, flee: false, fight: 0, tired: .2, mud: 0, duck: 0, ready: 0 };

  // ---------------------------------------------------------------- as time goes by
  // The height of the glaze in metres, from how many courses are done (sim/works.js).
  const STEPS = [[0, .55], [1, 5.75], [2, 10.15], [3, 14.6], [4, HIGH + 1.2]];
  const metres = h => { const i = min(3, floor(h)), u = h - i; return STEPS[i][1] + (STEPS[i + 1][1] - STEPS[i][1]) * u; };
  let ash = 0, tide = null, t0 = 0;
  const place = {
    mat, gate,
    // The end of it: the last bricks go on, the scaffolding comes down, the doors swing shut.
    shut() { gate.closing = true; poles.visible = deck.visible = men.mesh.visible = false; },
    thin(camera) { thin(camera); drift(camera); },
    tick(dt, t, big) {
      const won = gate.closing, goal = won ? HIGH + 1.2 : metres(built(b));
      gate.rise.value += (goal - gate.rise.value) * (t0 ? 1 - exp(-dt * (won ? 1.6 : .55)) : 1); t0 = 1;
      gate.gold.visible = gate.rise.value > 10.2;
      deck.position.y = max(1.3, min(HIGH - 1.8, gate.rise.value - .9));
      if (won) gate.shut = min(1, gate.shut + dt / 2.7);
      for (const { h, s } of gate.doors) h.rotation.y = s * 1.5 * (1 - gate.shut ** 2.2);
      if (men.mesh.visible) {
        for (let i = 0; i < N; i++) { const s = i % 2 ? 1 : -1, o = i * .618 % 1, walk = sin(t * .16 + i * 2.1), x = s * (6.4 + (i >> 1) * 1.25 + .45 * walk), z = FACE + 1.35 + .3 * o, man = crew[i]; if (men.place(i, x, deck.position.y, z, man.yaw, 1)) tread(man, x, z, PI + .5 * sin(t * .2 + i), 1, t, 1, doing); men.animate(i, floor(o * 4), t / 4 + o, 5, 0, 0); }
        men.commit(N);
      }
      // The sea is a little higher at every wave.
      const wave = max(0, b.wave) + (b.phase === 'battle' ? 1 : 0), high = won ? .5 : .16 * wave + .05 * (b.sluices || 0); tide = tide === null ? high : tide + (high - tide) * (1 - exp(-dt * .25)); lap.value = tide + .10 * sin(t * .5);
      // Lamps and fire: bright in the dark hours, pale at midday.
      const day = (live.key.x + live.key.y + live.key.z) / 3, night = sat((1.12 - day) / .42), flick = .86 + .14 * sin(t * 11) * sin(t * 7.3), out = b.standard.alive ? 1 : 0;
      flame.material.opacity = .45 + .55 * night; pools.material.opacity = (.10 + .75 * night) * flick;
      lamps.forEach(([x, h, z, s], i) => { const w = .8 + .2 * sin(t * 9 + i * 2.7) * sin(t * 5.1 + i); flame.setMatrixAt(i, m4.compose(V(x, h - .1, z), q4.identity(), V(s * (.9 + .1 * w), s * w, s))); }); flame.instanceMatrix.needsUpdate = true;
      heat.color.setScalar(1.7 * flick * out + .03); fire.intensity = (90 + 170 * night) * flick * out;
      ash -= dt;
      if (ash <= 0) { ash = .34; fx.burst('smoke', K.x, 6.2, K.z + 1.2, 1, out ? 1.1 : 2); if (out && Math.random() < .7) fx.burst('ember', K.x, 6, K.z + 1.2, 1, .6); }
      // The water.
      const w = b.water, on = w && b.t < w.until;
      for (const [k, p] of Object.entries(paddles)) p.position.y += ((on && (w.road === k || w.road === 'centre') ? 1.5 : -.9) - p.position.y) * (1 - exp(-dt * 4));
      fall.value += ((on ? -.55 : 0) - fall.value) * (1 - exp(-dt * .5));
      if (on && dt > 0) {
        for (const [x, z] of mouths[w.road]) if (Math.random() < dt * 26) fx.burst('water', x, .5, z - .8, 1, 1.5 * big);
        const rt = b.routes[w.road], c = w.cells;
        for (let i = 0; i < 5; i++) if (w.wet && Math.random() < dt * 22) { const e = c[max(0, w.wet - 1 - floor(Math.random() * 46))], x = -f.half + (e.k % f.cols + .5) * f.cell; fx.burst(Math.random() < .6 ? 'water' : 'drop', x, .15, e.z, 1, (w.wet < c.length ? 1.6 : .7) * big); }
      }
    },
  };
  return place;
}
