// 6. The Confluence. Al-Qurnah, from the dark of the night to a misty dawn.
// On record: the Tigris and the Euphrates meet at al-Qurnah and run on as one. People of the marshes build halls of bundled
// giant reed, a row of arches with mats laid over them and lattice at the ends, and carvings from Uruk about 5,000 years old
// show the same buildings. They pole long slender boats skinned with pitch, live on islands of laid reed, and keep water
// buffalo. Ours: where all of it stands, and how the shallows run.
import { Mason, Site, V, curve, ease, flames, mix, n3, palms } from '../build.js';
import { basket, beam, pot } from '../things.js';
import { reeds } from '../reeds.js';
import { herd } from '../beasts.js';
import { wearFaces } from '../skin.js';
import { kitMaterial, makeGrass, plantSheet } from '../../../../yew/render/plants.js';
import * as T from '../../../../yew/three.module.min.js';

const { sin, cos, abs, max, min, floor, PI, hypot } = Math;
const M = (sky, mist, hemi, sun, fill, ground) => ({ sky, mist, hemi, sun, fill, ground });
// where the opening film's camera goes, kept clear of leaves
const FILM = [[-30, -50], [-26, -52], [-22, -54], [-17, -56], [-12, -58], [12, -96], [8, -99], [3, -102], [1, -108]];
const LEVEL = .05, shore = (x, n) => -27 + 7 * (n(40 + x * .05, 3) - .5) - 3 * cos(x * .05);

// ---------------------------------------------------------------- the reed hall
// Arches of bundled reed, thick as a man's body at the foot, tied every pace; mats over them; lattice in the end walls.
function hall() {
  const reed = new Mason(), mat = new Mason(), glow = [], n = 8, gap = 2.7, half = 3.1, high = 5.2, L = (n - 1) * gap, arch = (k, out = 0) => Array.from({ length: 33 }, (_, i) => { const u = i / 32 * 2 - 1, e = 1 - abs(u); return V((half + out) * Math.sign(u) * abs(u) ** .62 * (1 - .05 * e), (high + out) * (1 - abs(u) ** 2.7), k); });
  for (let i = 0; i < n; i++) reed.dye(1.05 + .2 * n3(i, 2, 1), .92 + .18 * n3(i, 2, 1), .70).tube(arch(i * gap - L / 2), u => mix(.40, .19, sin(u * PI) ** .7), 18);
  // mats, sagging a little between the arches, laid in overlapping strips from the ground up
  for (let i = 0; i < n - 1; i++) { const z0 = i * gap - L / 2; for (let s = 0; s < 5; s++) { const a0 = s / 5, a1 = (s + 1.12) / 5; mat.dye(.92 + .30 * n3(i * 3, s * 5, 7), .80 + .26 * n3(i * 3, s * 5, 7), .62).sheet(8, 10, (a, b) => { const t = min(1, mix(a0, a1, b / 10)), u = t * 2 - 1, v = a / 8, sag = .16 * sin(v * PI), o = .10 + (b / 10) * .05 - sag; return [V((half + o) * Math.sign(u) * abs(u) ** .62, (high + o) * (1 - abs(u) ** 2.7), z0 + v * gap), .72 + .28 * sin(b / 10 * PI) ** .4]; }); } }
  // long thin bundles running the length of the roof, holding the mats down
  for (const u of [-.86, -.66, -.42, -.16, .16, .42, .66, .86]) reed.dye(.72).tube(Array.from({ length: 22 }, (_, i) => { const o = .16 - .10 * abs(sin(i / 21 * (n - 1) * PI)); return V((half + o) * Math.sign(u) * abs(u) ** .62, (high + o) * (1 - abs(u) ** 2.7), mix(-L / 2 - .3, L / 2 + .3, i / 21)); }), .075, 9);
  // the ends: four tall bundles, lattice between them, a low arched door
  for (const e of [-1, 1]) { const z = e * (L / 2 + .10), top = x => high * (1 - (abs(x) / half) ** (2.7 / .62)); for (const x of [-2.15, -.85, .85, 2.15]) reed.dye(.95).tube([V(x, 0, z + e * .12), V(x, 2.6, z + e * .12), V(x * .98, top(x) + (abs(x) < 1 ? .95 : .55), z + e * .10)], u => .30 - .13 * u, 16);
    const bar = (a, b, r = .034) => reed.dye(.78).tube([a, b], r, 6); for (let y = .35; y < high - .3; y += .27) { let w = half; while (w > .1 && top(w) < y + .08) w -= .04; for (const s of [-1, 1]) { const door = y < 2.25 ? .85 : 0; if (w > door + .1) bar(V(s * door, y, z), V(s * w, y, z)); } } for (let x = -half + .2; x < half - .1; x += .27) { const h = top(x) - .06; if (h < .4) continue; const a = abs(x) < .80 ? 2.2 : 0; for (const lean of [0]) bar(V(x + lean, a, z + e * .05), V(x, h, z + e * .05)); }
    for (let x = -half + .1; x < half - .5; x += .54) for (const s of [-1, 1]) { const x1 = x + .5 * s; const y0 = 2.35, y1 = min(top(x), top(x1)) - .1; if (y1 > y0 + .3) bar(V(x, y0, z - e * .04), V(x1, y1, z - e * .04), .024); }
    reed.dye(1).tube(curve([[-.78, 0, z + e * .2], [-.74, 1.5, z + e * .2], [0, 2.32, z + e * .2], [.74, 1.5, z + e * .2], [.78, 0, z + e * .2]], 22), .12, 12); glow.push(z - e * .5); }
  mat.dye(.60, .50, .36).box(0, -.1, 0, half * 2 + 3.4, .16, L + 5, { bevel: .06 }); return { reed, mat, glow, half, high, L };
}
// ---------------------------------------------------------------- the marsh boat
function boat() {
  const pitch = new Mason(), wood = new Mason(), l = 3.7, wide = u => .50 * max(0, 1 - abs(u) ** 2.6) + .012, rim = u => .30 + (u > 0 ? 1.05 : .55) * abs(u) ** 5, keel = u => -.13 + (u > 0 ? 1.10 : .58) * abs(u) ** 6.5, at = (u, v, k) => { const s = v * 2 - 1, a = abs(s); return V(Math.sign(s) * wide(u) * k * min(1, a * 1.9) ** .8, mix(keel(u) + (1 - k) * .3, rim(u), a ** 2.2), u * l); };
  for (const [k, flip] of [[1, false], [.90, true]]) pitch.dye(k < 1 ? 1.5 : 1).sheet(14, 44, (i, j) => { const u = j / 44 * 2 - 1; return [at(u, i / 14, k), k < 1 ? .8 : 1]; }, { flip });
  for (const s of [-1, 1]) wood.dye(.5, .42, .36).tube(Array.from({ length: 33 }, (_, i) => { const u = i / 32 * 2 - 1; return V(s * wide(u) * .97, rim(u) + .01, u * l); }), .032, 8); for (const u of [-.62, -.36, -.1, .16, .42]) { wood.dye(.7).box(0, .17, u * l, wide(u) * 1.86, .035, .17, { bevel: .01 }); } for (let u = -.78; u < .8; u += .13) wood.dye(.45, .36, .30).tube(Array.from({ length: 9 }, (_, i) => at(u, .06 + i / 8 * .88, .88)), .018, 5);
  wood.dye(.8, .72, .55).tube([V(.30, .34, -2.4), V(.34, .36, 2.1)], .024, 7); return { pitch, wood };
}

export const MARSH = {
  place: 6, wild: 6,
  sun: [-.30, .25, -1], weather: [.50, 1.0, .8, .8], sheen: .9, calm: .92,
  finish: { haze: [.0030, 5, .55], glow: .34, shafts: .22, contrast: 1.16, colour: 1.08, dark: [.88, 1.0, 1.03], light: [1.05, 1.01, .93] },
  // Close to, it is blade over blade: sedge, last year's stalks lying every way, and black mud that shines between.
  close: `
    void closeUp(vec2 p,float far,inout vec3 colour,inout vec2 slope,inout float wet,float rise_){
      float on=smoothstep(120.,30.,far); float n1=cloud_(p*1.1+4.), n2=cloud_(p*6.+7.), n3=cloud_(p*31.); colour*=mix(1.,.66+.68*n2,smoothstep(260.,80.,far)); if(on<.01) return;
      float lay=0.; vec2 tilt=vec2(0.); for(int i=0;i<3;i++){ float a=float(i)*1.05+.4+(n1-.5)*1.4; vec2 d=vec2(cos(a),sin(a)), q=vec2(dot(p,d),dot(p,vec2(-d.y,d.x))); vec2 g=q*vec2(.9,7.)+float(i)*13.; g.x+=hash_(vec2(floor(g.y),float(i)+2.))*7.; vec2 id=floor(g), f=fract(g)-.5; float b=smoothstep(.34,.10,abs(f.y))*smoothstep(.5,.40,abs(f.x))*step(.52,hash_(id+3.)); if(b>.05){ colour=mix(colour,mix(vec3(.17,.16,.065),vec3(.42,.36,.19),hash_(id+7.))*(.75+.5*n3),b*.55*on*smoothstep(.34,.60,n1)); lay=max(lay,b); tilt+=vec2(-d.y,d.x)*f.y*b; } }
      slope+=on*(tilt*1.6+(vec2(n3,cloud_(p*31.+50.))-.5)*.55); float mud_=smoothstep(.56,.68,cloud_(p*.26+70.)*.7+n2*.3)*(1.-lay*.8); colour*=1.-.45*mud_*on; wet=max(wet,mud_*.95); slope*=1.-.7*mud_;
    }`,
  look: { fog: [70, 520], season: 'summer', wide: 14, ground: { green1: [.120, .150, .060], green2: [.070, .100, .042], straw: [.245, .225, .120], soil1: [.085, .080, .055], soil2: [.140, .125, .085], leaf: [.06, .09, .03], mud: [.070, .070, .050], wood: [.05, .07, .03], damp: .4, woods: .99 } },
  bank(x, z, { hw, n }) {
    const s = shore(x, n), wet = ease(s + 2.5, s - 5, z), ax = abs(x), isle = ease(.60, .70, n(11 + x * .055, 21 + z * .055)) * ease(hw + 1, hw + 9, ax), edge = 9 * (n(33 + z * .09, x > 0 ? 7 : 1) - .4), levee = ease(hw + 1 + edge, hw + 7 + edge, ax) * ease(hw + 19, hw + 11, ax) * ease(.38, .52, n(70 + z * .06, x > 0 ? 4 : 9)), side = ease(hw + 40, hw + 28, ax), back = ease(46, 62, z);
    return mix(mix(0, .30, ease(hw - 2, hw + 8, ax)) * side - 1.1 * (1 - side), -.42 + max(isle, levee) * .74, wet) * (1 - back) - 1.1 * back;
  },
  fine: (z, depth) => z > -44 && z < -16,
  far(x, z, roll, step) { return -1.6 + 2.5 * step(.52, .66, roll) * step(150, 260, hypot(x, z + 40)); },
  paint: `
    float s_=field.y*0.+(-27.+(slow-.5)*5.), dry=smoothstep(-31.,-24.,p.y+(quick-.5)*4.+(mid-.5)*5.), ax=abs(p.x);
    vec3 mud=mix(vec3(.050,.049,.034),vec3(.125,.112,.074),mid*.6+rough*.4), sedge=mix(green1,green2,smoothstep(.3,.7,quick))*(.65+.7*rough); float turf=smoothstep(.44,.62,slow*.45+quick*.55+.12*smoothstep(20.,54.,ax));
    // cut reed laid down to walk on, all ways, in the trodden places
    vec2 q=p+(vec2(vn(o*.3),vn(o*.3+9.))-.5)*1.6; float w1=vn(vec2(q.x*2.2+q.y*.5,q.y*26.-q.x*5.)), w2=vn(vec2(q.x*24.+q.y*7.,q.y*1.9)); vec3 laid=mix(vec3(.19,.155,.080),vec3(.40,.335,.185),max(w1,w2))*(.62+.5*rough); float path=smoothstep(.40,.62,fbm(o*.09+13.)+.42*smoothstep(17.,5.,length(p-vec2(0.,14.)))+.16*spread);
    vec3 land_=mix(mix(mud,sedge,turf*.85),laid,path*.88);
    // woven mats by the fire, four big ones laid edge to edge
    vec2 m=p-vec2(0.,15.); float on=step(abs(m.x),11.)*step(abs(m.y),7.5), gap_=smoothstep(.05,.0,min(abs(abs(m.x)-5.5*step(3.,abs(m.x))),abs(m.y))); vec2 w=m/.34, i_=floor(w), g=fract(w)-.5; float a_=mod(i_.x+i_.y,2.), st=a_>.5?g.x:g.y; vec3 weave=mix(vec3(.30,.235,.115),vec3(.47,.385,.205),h1(i_))*(.70+.45*(1.-3.6*st*st)); float band=step(.5,fract(m.y/2.5+.25))*step(abs(fract(m.x/5.5)-.5),.36); weave=mix(weave,weave*vec3(.62,.34,.26),band*step(.5,a_)*.8); weave*=1.-.6*gap_; land_=mix(land_,weave*(.85+.3*quick),on*(1.-.35*smoothstep(.62,.75,mid)));
    vec3 bed=mix(vec3(.018,.026,.018),vec3(.045,.055,.032),quick); col=mix(bed,land_,dry); grass=turf*(1.-path*.9)*dry*(1.-on)*.8; hollow=mix(.9,.20+.25*(1.-mid)*(1.-turf),dry)*(1.-on*.8); high=(.05*max(w1,w2)*path+.03*quick)*dry;`,
  moods: [
    // The moon, and nothing else.
    M({ low: [.105, .180, .185], high: [.008, .028, .048], dark: [.014, .030, .038], horizon: [.095, .165, .165], glow: [.40, .52, .46], blush: [.0, .01, .012] }, [.060, .108, .108], [0x8fc0c4, 0x26382a, 1.35], [0xc4ece6, 2.6], [0x9cc4c4, 1.4], { key: [.80, 1.0, .92], shade: [.27, .41, .43] }),
    // The hour before light. A line of gold under the grey.
    M({ low: [.62, .54, .34], high: [.050, .110, .130], dark: [.070, .110, .110], horizon: [.38, .40, .29], glow: [.90, .66, .30], blush: [.10, .040, .020] }, [.200, .265, .235], [0xacd0c8, 0x46503a, 1.5], [0xffe2ac, 2.7], [0xc4d8cc, 1.6], { key: [1.45, 1.20, .74], shade: [.34, .46, .44] }),
    // Mist with the sun behind it.
    M({ low: [.80, .74, .62], high: [.060, .190, .265], dark: [.19, .25, .23], horizon: [.60, .60, .50], glow: [1.10, .72, .36], blush: [.14, .060, .025] }, [.33, .42, .42], [0xb4d4e4, 0x78805e, 1.6], [0xffe2b4, 3.1], [0xe6ece0, 1.8], { key: [1.95, 1.56, 1.04], shade: [.46, .58, .54] }),
  ],
  async build({ scene, b, look, r, ground, clock, noise, makeLand, makeFarLand, makeWater }) {
    const land = makeLand(b, look, ground.bank, noise), y = land.at, f = b.field, site = new Site(scene, ground.air.uniforms), sheet = plantSheet(r), routes = Object.values(b.routes), clear = (x, z) => routes.reduce((m, rt) => min(m, rt.project(x, z).d - rt.half), 99);
    makeFarLand(scene, land, look, ground); makeWater(scene, land, ground, clock, [-1250, 1250, -1330, 420], LEVEL, { calm: .75, grain: 3.4, tint: [.034, .060, .054] });

    // ---- reed halls: three across the water where the others come from, one each side of the fire, small ones on islands
    const H = hall(), at = [[0, .30, -186, 0, 1.25, 1], [-34, .28, -196, .10, 1.1, .94], [36, .28, -200, -.12, 1.15, .97], [-77, .22, 4, PI / 2 - .12, 1.12, 1.02], [80, .22, -2, -PI / 2 + .16, 1.12, .96], [-104, .25, -74, .9, .8, .9], [110, .25, -96, -.8, .85, .95], [-118, .25, -150, .5, .9, .9], [96, .25, -168, -.35, .9, 1]];
    site.many('Reed halls', H.reed, 'reed', at); site.many('Reed halls • mats', H.mat, 'mat', at); const isle = new Mason(); isle.lathe(0, 0, 0, [[1.10, -1.2], [1.06, -.3], [1.0, -.02], [.94, .04], [.5, .06], [.001, .06]], 40, { shade: () => .7 }); site.many('Reed islands', isle, 'mat', at.map(([x, h, z, a, s]) => [x, h - .12, z, a, [8 * s, 1, 14 * s], new T.Color(.52, .44, .31)]));
    // the lamplight inside, seen through the lattice
    const lit = { value: 1 }, gm = new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { on: lit, t: clock }, vertexShader: 'varying vec2 v; varying float d; void main(){ v=uv; vec4 p=modelViewMatrix*vec4(position,1.); d=-p.z; gl_Position=projectionMatrix*p; }', fragmentShader: 'varying vec2 v; varying float d; uniform float on,t; void main(){ vec2 q=(v-vec2(.5,.0))*vec2(2.,1.); float in_=smoothstep(1.,.9,pow(abs(q.x),4.35)+q.y); float g=exp(-3.*length((v-vec2(.5,.32))*vec2(1.,.9)))*(.94+.06*sin(t*7.+sin(t*3.)*2.)); vec3 c=mix(vec3(.50,.15,.03),vec3(1.,.66,.28),g*1.5)*(.35+1.5*g); gl_FragColor=vec4(c,in_*on*exp(-d*.0016)); }' });
    for (const [x, h, z, a, s] of at) for (const e of H.glow) { const m = new T.Mesh(new T.PlaneGeometry(H.half * 1.94, H.high * .97).translate(0, H.high * .485, e), gm); m.position.set(x, h, z); m.rotation.y = a; m.scale.setScalar(s); m.name = 'Lamplight in the halls'; scene.add(m); }

    // ---- boats: drawn up by the fire, out among the reeds, and one across the water with nobody in it
    const B = boat(), boats = [[-19, .16, -23, .5, 1, 1], [-22.6, .14, -22, .8, 1.05, .9], [21, .16, -23.5, -.6, 1, 1], [55, .14, -24, -1.2, 1, .95], [-58, .12, -30, 1.1, 1, 1], [-70, .03, -56, .3, 1.1, 1], [73, .03, -62, 2.9, 1.1, .9], [-76, .03, -112, 2.6, 1, 1], [79, .03, -124, .4, 1.05, 1], [-14, .03, -168, 1.3, 1.1, 1], [17, .03, -170, -1.0, 1.1, 1], [-92, .03, -30, .1, 1.2, 1], [94, .03, -44, 3.0, 1.15, 1]];
    site.many('Marsh boats', B.pitch, 'pitch', boats); site.many('Marsh boats • timber', B.wood, 'timber', boats);

    // ---- the fire: a ring of hearth clay, logs, and what people had with them
    const F = [-7.6, 20]; for (let i = 0; i < 15; i++) { const a = i / 15 * 2 * PI; site.of('clayjar').dye(r(.42, .62)).at(F[0] + cos(a) * 1.15, -.04, F[1] + sin(a) * 1.15, -a, 1, r(-.1, .1), r(-.1, .1)).box(0, 0, 0, .24, r(.20, .30), .44, { bevel: .06 }); } for (let i = 0; i < 9; i++) { const a = i * .7 + .2, q = r(.55, .85); beam(site, [F[0] + cos(a) * q, .08, F[1] + sin(a) * q], [F[0] - cos(a) * .12, r(.42, .72), F[1] - sin(a) * .12], .075, .055, 9, .34); } site.of('basalt').dye(.7).at(F[0], .0, F[1]).lathe(0, 0, 0, [[1.0, 0], [.7, .07], [.3, .12], [.001, .13]], 24);
    pot(site, 'store', -10.4, 0, 21.4, .9, .9, 0, 1); pot(site, 'jar', -9.7, 0, 22.1, 1.05, .8); pot(site, 'jar', -5.2, 0, 21.6, 1, 1); basket(site, -11.3, 0, 20.3, 1.15, [.44, .40, .30], 2); basket(site, 9.8, 0, 20.8, 1.2, [.18, .24, .10], 3); pot(site, 'store', 10.8, 0, 21.6, .95, 1, 0, 2); for (let k = 0; k < 7; k++) { const x = 13.5 + (k % 4) * .52 + (k > 3 ? .26 : 0), h = k > 3 ? .62 : .22; site.of('reed').dye(r(.7, .95)).tube([V(x, h, 18.5), V(x + r(-.05, .05), h + .02, 20.4), V(x, h, 22.3)], u => .23 + .03 * sin(u * 9), 14); }
    // ---- poles with lamps on them at the landing and out along the shallows
    const lamps = [[F[0], .50, F[1], 1.7, 26], [F[0] + .34, .32, F[1] + .22, 1.15, 0], [F[0] - .36, .34, F[1] - .12, 1.2, 0], [F[0] + .1, .36, F[1] - .34, 1.1, 0], [F[0] - .14, .3, F[1] + .38, 1.05, 0]], posts = [[-15, -25], [15, -25.5], [-36, -24], [37, -24.5], [-58, -21], [58, -20], [-64, -52], [66, -50], [-70, -92], [72, -96], [-19, -172], [21, -174]]; for (const [x, z] of posts) { const g = max(-.5, y(x, z)) - .2, lean = r(-.12, .12); beam(site, [x, g, z], [x + lean, 2.5, z], .055, .042, 8, .5); beam(site, [x + lean, 2.42, z], [x + lean + .5, 2.52, z], .03, .024, 7, .5); site.of('bronze').lathe(x + lean + .46, 2.10, z, [[.02, 0], [.10, .02], [.13, .06], [.115, .07], [.001, .05]], 14); for (let k = 0; k < 4; k++) { const a = k * PI / 2 + .4; site.of('bronze').tube([V(x + lean + .46 + cos(a) * .11, 2.15, z + sin(a) * .11), V(x + lean + .46, 2.50, z)], .009, 5); } lamps.push([x + lean + .46, 2.20, z, .50, 11]); } const fire = flames(scene, lamps.map(l => (l[4] ? l : [l[0], l[1], l[2], l[3], 1])), clock, { tone: [1, .52, .20] });

    // ---- reeds: thick along the edges and on the islands, thin between the ways over
    const tufts = [], canes = [], add = (kind, x, z, s) => { const h = y(x, z); if (kind === 'reeds') canes.push([x, max(-.45, h) - .06, z, s, r(.78, 1.2)]); else tufts.push({ x, y: max(-.45, h) - .05, z, kind, need: -1, s }); };
    for (let i = 0; i < 60000 && canes.length < 6200; i++) { const z = r(-205, -24), hw = f.halfWidth(z), x = r(-1, 1) * (hw + 36), ax = abs(x), c = clear(x, z), cl = noise(60 + x * .075, 20 + z * .075); if (z > -156 && c < 1.2) continue; if (at.some(h => hypot(h[0] - x, h[2] - z) < 13) || boats.some(q => hypot(q[0] - x, q[2] - z) < 3.6)) continue; if (z > -36 && cl < .5 || FILM.some(q => hypot(q[0] - x, q[1] - z) < 5)) continue; const inside = ax < hw + 1; if (cl < (inside ? .635 : .50)) continue; add('reeds', x, z, inside ? r(.40, .72) : r(.75, 1.25)); }
    for (let i = 0; i < 2600; i++) { const x = r(-1, 1) * 96, z = r(-27, 48); if (abs(x) < 57 && z > -20 && z < 38) { if (i % 4 === 0 && hypot(x, z - 15) > 15) add('stubble', x, z, r(.25, .5)); continue; } if (at.some(h => hypot(h[0] - x, h[2] - z) < 12.5)) continue; if (noise(5 + x * .08, z * .08) > .42) add('reeds', x, z, r(.6, 1.05)); }
    for (let i = 0; i < 9000; i++) { const x = r(-60, 60), z = r(-22, 46), c = noise(70 + x * .11, 8 + z * .11); if (c < .47 || hypot(x, z - 15) < 13) continue; if (at.some(h => hypot(h[0] - x, h[2] - z) < 10)) continue; add(i % 5 ? 'grass' : 'meadow', x, z, r(.55, .95) + 1.2 * max(0, c - .5)); }
    for (let i = 0; i < 900; i++) { const x = r(-1, 1) * 52, z = r(24, 46); if (noise(5 + x * .1, 40 + z * .1) < .60 || abs(x) < 15) continue; add('reeds', x, z, r(.55, .9)); }
    reeds(scene, canes, clock, p => hypot(p[0], p[2] - 6) < 74 || FILM.some(q => hypot(q[0] - p[0], q[1] - p[2]) < 17));
    const thin = makeGrass(scene, ground, sheet, r, tufts), mat = kitMaterial(sheet, clock, ground.air.uniforms);
    const grove = []; for (let i = 0; i < 46; i++) { const s = i % 2 ? 1 : -1, x = s * r(98, 150), z = r(-210, 30); if (at.every(h => hypot(h[0] - x, h[2] - z) > 11)) grove.push([x, max(-.3, y(x, z)), z, r(.85, 1.35)]); } for (const [x, z] of [[-88, 20], [-85, 26], [90, 16], [87, 23], [-68, -18], [70, -20]]) grove.push([x, y(x, z), z, r(.9, 1.2)]); palms(site, grove, clock);
    const wade = []; for (let i = 0; i < 12; i++) { const s = i % 2 ? 1 : -1, z = r(-120, -36), x = s * (f.halfWidth(z) + r(-2, 9)); wade.push([x, max(-.28, y(x, z)) - .02, z, r(0, 6.3), r(.9, 1.1), r(.85, 1.05)]); }
    await Promise.all([herd(scene, 'heron', wade), herd(scene, 'buffalo', [[-84, -.75, -66, .6, 1, .9], [-88, -.85, -70, 1.4, 1.05, .8], [-81, -.70, -72, 2.6, .92, 1], [90, -.80, -76, -.9, 1.02, .9], [86, -.72, -82, .4, .95, .8], [94, -.9, -84, 2.2, 1, 1], [70, y(70, 14), 16, 4.2, 1, .9]])]);

    // ---- mist lying on the water: upright banks from low down, flat drifts from high up, since an upright bank is a line from there
    const mu = { ...ground.air.uniforms, t: clock, thick: { value: .5 }, hue: { value: new T.Color(.56, .68, .67) } }, mm = new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: mu, vertexShader: 'varying vec2 v; varying vec3 w; varying float e; void main(){ v=uv; vec4 p=modelMatrix*vec4(position,1.); w=p.xyz; vec3 n=normalize(mat3(modelMatrix)*vec3(0.,0.,1.)); e=abs(dot(normalize(cameraPosition-w),n)); gl_Position=projectionMatrix*viewMatrix*p; }', fragmentShader: 'varying vec2 v; varying vec3 w; varying float e; uniform float t,thick; uniform vec3 hue; float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5); } float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y); } void main(){ vec2 q=vec2(w.x*.030+w.z*.17+t*.030,w.y*.20-t*.02); float a=n(q)*.55+n(q*2.3+7.)*.30+n(q*5.1+3.)*.15; float top=smoothstep(1.,.35,v.y+(.5-a)*.7); float d=distance(cameraPosition,w); gl_FragColor=vec4(hue,top*smoothstep(.22,.62,a)*smoothstep(.0,.12,v.x)*smoothstep(1.,.88,v.x)*smoothstep(.12,.5,e)*smoothstep(10.,40.,d)*smoothstep(0.,.62,v.y+(a-.5)*.5)*thick*1.25*smoothstep(.30,.10,(cameraPosition.y-w.y)/max(1.,length(cameraPosition.xz-w.xz)))); }' });
    [-44, -62, -80, -99, -120, -143, -166, -192, -228].forEach((z, i) => { const m = new T.Mesh(new T.PlaneGeometry(330 + i * 24, 5 + i * .9).translate(0, 2.4 + i * .45, 0), mm); m.position.set((i % 2 ? 9 : -9), .02, z); m.renderOrder = 3; m.name = 'Mist on the water'; scene.add(m); });
    const flat = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: mu, vertexShader: 'varying vec3 w; void main(){ vec4 p=modelMatrix*vec4(position,1.); w=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }', fragmentShader: 'varying vec3 w; uniform float t,thick; uniform vec3 hue; float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5); } float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y); } float fb(vec2 p){ float s=0.,a=.5; for(int i=0;i<5;i++){ s+=a*n(p); p=mat2(1.6,1.2,-1.2,1.6)*p+3.1; a*=.5; } return s; } void main(){ vec2 p=vec2(w.x*.019+t*.018,w.z*.034); vec2 q=vec2(fb(p+t*.006),fb(p+vec2(5.2,1.3)-t*.008)); float a=fb(p*1.15+q*1.5); vec3 e=cameraPosition-w; float up=e.y/max(1.,length(e.xz)); float shore=smoothstep(-24.,-46.,w.z+(q.x-.5)*26.)*smoothstep(-330.,-250.,w.z)*smoothstep(260.,170.,abs(w.x)); gl_FragColor=vec4(hue,smoothstep(.36,.74,a)*shore*smoothstep(.07,.26,up)*min(.62,thick*.85)); }' });
    for (const [h, x] of [[.9, 0], [2.1, 37]]) { const m = new T.Mesh(new T.PlaneGeometry(600, 330).rotateX(-PI / 2), flat); m.position.set(x, h, -175); m.renderOrder = 3; m.name = 'Mist on the water'; scene.add(m); }
    site.draw(); let was = -1, thick = .5; const hues = [new T.Color(.56, .68, .67), new T.Color(.72, .79, .75), new T.Color(.70, .755, .73)];
    return { mat, thin, tick(dt) {
      const w = max(0, min(2, b.wave)), late = b.wave >= 2, day = [1, .8, .38][w]; if (day !== was) { was = day; lamps.forEach((_, i) => fire.set(i, i < 5 ? max(.8, day) : day)); lit.value = [1, .85, .4][w]; } wearFaces(late);
      const want = b.parted ? .05 : [.50, .66, .80][w]; thick += (want - thick) * min(1, dt * .5); mu.thick.value = thick; mu.hue.value.lerp(hues[w], min(1, dt * .8));
    } };
  },
};
