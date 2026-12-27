// 4. The Sun Court. The king's terrace at Susa, at noon in high summer.
// On record: Darius built a palace at Susa about 520 BC. Its hall had columns some twenty metres high, fluted, standing on
// bell-shaped feet, with two bulls back to back on top; its walls had archers and beasts in coloured glazed brick. The stone
// with Hammurabi's laws was dug up at Susa. The Zagros lies to the north-east. Ours: the open court, the mirror, the seats,
// and the way all of it stands together.
import { Mason, Site, V, curve, ease, f3, flames, mix, n3 } from '../build.js';
import { beam, merlons, pot } from '../things.js';
import { glazed } from '../carving.js';
import { kitMaterial, makeGrass, plantSheet } from '../../../../yew/render/plants.js';
import * as T from '../../../../yew/three.module.min.js';

const { sin, cos, abs, max, min, floor, PI, hypot } = Math;
const M = (sky, mist, hemi, sun, fill, ground) => ({ sky, mist, hemi, sun, fill, ground });
const WALL = 72, GATE = -160, RILL = [51.5, 56.5], RUN = [-134, -36], rill = (x, z) => ease(RILL[0] - .1, RILL[0] + .1, abs(x)) * ease(RILL[1] + .1, RILL[1] - .1, abs(x)) * ease(RUN[0] - .1, RUN[0] + .1, z) * ease(RUN[1] + .1, RUN[1] - .1, z);
const TALL = [-46, -72, -98, -124].flatMap(z => [[-21, z], [21, z]]);

// ---------------------------------------------------------------- the column
// One bull, from the shoulders forward, kneeling. He looks along +x.
function bull(m, gold) {
  m.dye(1.02).loft([[-.05, 1.22, .50, .60, 0], [.55, 1.22, .52, .66, 0], [1.05, 1.16, .52, .70, .15], [1.42, 1.28, .44, .60, .70], [1.60, 1.70, .33, .44, 1.15], [1.68, 2.05, .27, .33, 1.0], [1.72, 2.26, .20, .22, .7]], 26, 7, { square: 2.3 });
  m.loft([[1.46, 2.36, .15, .16, -.20], [1.60, 2.36, .245, .25, -.25], [1.80, 2.29, .250, .255, -.32], [2.02, 2.17, .185, .20, -.42], [2.22, 2.05, .145, .150, -.42], [2.36, 1.98, .150, .140, -.40], [2.44, 1.95, .115, .105, -.38], [2.475, 1.94, .060, .055, -.38]], 22, 6, { square: 2.4 });
  for (const s of [-1, 1]) {
    gold.tube(curve([[1.60, 2.52, s * .15], [1.62, 2.66, s * .34], [1.74, 2.82, s * .42], [1.92, 3.0, s * .34], [2.02, 3.12, s * .24]], 14), u => .075 * (1 - u * .86) + .006, 10);
    m.loft([[1.52, 2.40, .03, .03, 0], [1.50, 2.42, .05, .07, .2], [1.46, 2.42, .04, .08, .2], [1.40, 2.40, .01, .02, .2]], 10, 3); m.dye(1.02);
    m.tube(curve([[1.58, 2.42, s * .22], [1.53, 2.42, s * .40], [1.47, 2.38, s * .53]], 8), u => .035 + .045 * sin(u * PI) * (1 - u * .4), 9, { flat: .55 });
    m.lathe(1.86, 2.33, s * .215, [[.001, -.05], [.035, -.035], [.05, 0], [.035, .035], [.001, .05]], 12, { crisp: -1 }); m.tube(curve([[1.76, 2.38, s * .235], [1.86, 2.42, s * .235], [1.97, 2.35, s * .205]], 6), .022, 7);
    m.lathe(2.385, 1.985, s * .075, [[.001, -.03], [.028, 0], [.001, .03]], 9, { crisp: -1 });
    // the leg, folded under: shoulder, knee, cannon, hoof
    m.tube(curve([[.92, 1.02, s * .30], [1.35, .74, s * .43], [1.72, .60, s * .40], [1.98, .56, s * .38]], 16), u => (.225 - .11 * u + .03 * ease(.8, 1, u)) * ease(-.05, .12, u) * (1 - .5 * ease(.94, 1, u)), 14); m.tube(curve([[1.98, .56, s * .38], [1.80, .34, s * .38], [1.52, .20, s * .38], [1.36, .17, s * .38]], 12), u => (.110 - .03 * sin(u * PI)) * (1 - .3 * ease(.06, 0, u)), 12); m.lathe(2.0, .55, s * .38, Array.from({ length: 11 }, (_, i) => { const q = (i / 10 - .5) * PI; return [max(.001, .135 * cos(q)), .135 * sin(q)]; }), 16, { crisp: -1 }); m.tube([V(1.40, .17, s * .38), V(1.24, .14, s * .38), V(1.12, .12, s * .38), V(1.08, .12, s * .38)], u => u > .99 ? .09 : .09 + .045 * u, 12);
  }
  // curls on the brow, in rows, as the masons did them
  const curl = (x, y, z, r) => m.lathe(x, y, z, [[.001, -r], [r * .8, -r * .5], [r, 0], [r * .8, r * .5], [.001, r]], 9, { crisp: -1 }); for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) curl(1.67 + j * .085, 2.625 - j * .030, (i - 2) * .075, .042);
  // a collar, with a rosette to it
  gold.tube(Array.from({ length: 33 }, (_, i) => { const a = i / 32 * 2 * PI, sq = q => Math.sign(q) * abs(q) ** .87; return V(1.60 - .425 * sq(sin(a)), 1.70 + .19 * sq(sin(a)), sq(cos(a)) * .345); }), .034, 8, { cap: false });
}
export function column() {
  const m = new Mason(), gold = new Mason(), bell = [[.98, 0], [1.24, .02], [1.27, .14], [1.22, .22]]; for (let i = 0; i <= 14; i++) { const u = i / 14; bell.push([1.20 - .42 * u ** 1.9 + .05 * sin(u * PI), .24 + 1.02 * u]); }
  m.lathe(0, 0, 0, [[1.42, 0], [1.42, .26], [1.38, .30], [.9, .30]], 48, { shade: () => .92 }); m.lathe(0, .30, 0, bell, 24, { flutes: 24, cut: .055 }); m.lathe(0, 1.54, 0, [[.80, 0], [.92, .05], [.94, .12], [.90, .19], [.80, .23]], 48);
  const shaft = Array.from({ length: 15 }, (_, i) => { const u = i / 14; return [.775 - .115 * u - .012 * sin(u * PI) * -1, 11.9 * u]; }); m.lathe(0, 1.77, 0, shaft, 36, { flutes: 36, cut: .055 });
  const y0 = 13.67; m.lathe(0, y0, 0, [[.66, 0], [.76, .05], [.76, .13], [.68, .18]], 48); m.lathe(0, y0 + .18, 0, [[.66, 0], [.74, .10], [.98, .34], [1.02, .44], [.96, .50], [.74, .52]], 24, { flutes: 24, cut: .10 }); m.lathe(0, y0 + .68, 0, [[.70, 0], [.68, .3], [.76, .62], [.98, .84], [1.03, .92], [.95, .98], [.6, 1.0]], 24, { flutes: 24, cut: .10 });
  // the block with its scrolls
  const y1 = y0 + 1.68; m.box(0, y1, 0, .92, 1.62, .92, { bevel: .05, foot: .8 }); for (const [ax, turn] of [[0, 0], [1, PI / 2], [2, PI], [3, -PI / 2]]) { void ax; for (const s of [-1, 1]) for (const [up, h] of [[1, y1 + 1.24], [-1, y1 + .40]]) { const P = []; for (let i = 0; i <= 44; i++) { const a = i / 44 * PI * 4.4, r = .34 * (1 - i / 44) + .035; P.push([s * (.56 - cos(a) * r * 1), h + up * (sin(a) * r), .57]); } gold.at(0, 0, 0, turn); m.at(0, 0, 0, turn).tube(P.map(p => V(...p)), .060, 8); m.tube([V(s * .56, h, .40), V(s * .56, h, .56)], .30, 20); gold.lathe(s * .56, h, .56, [[.001, -.05], [.05, -.03], [.06, 0], [.05, .03], [.001, .05]], 12, { crisp: -1 }); } m.at(0, 0, 0, turn).box(0, y1 + .05, .50, .30, 1.5, .12, { bevel: .03 }); } gold.at();
  const y2 = y1 + 1.62; m.at().box(0, y2, 0, 1.5, .20, 1.22, { bevel: .03 }); for (const a of [0, PI]) { m.at(0, y2 - .44, 0, a); gold.at(0, y2 - .44, 0, a); bull(m, gold); } m.at(0, y2 - .44, 0).box(0, .58, 0, .86, 1.64, 1.16, { bevel: .05, foot: .9 }); m.at(); gold.at();
  return { m, gold, top: y2 + 1.78 };
}

// ---------------------------------------------------------------- the pictures in the brick
const ARCHER = [120, 230], archer = kind => (g, w, h) => {
  const robe = kind ? '#e9a63a' : '#efe6cf', mark = kind ? '#1c5f78' : '#d98a22', dark = '#1b2438', skin = '#7b4427', X = (x, y) => [x / 120 * w, y / 230 * h], shape = (c, ...p) => { g.fillStyle = c; g.beginPath(); p.forEach((q, i) => (q.length === 2 ? (i ? g.lineTo(...X(...q)) : g.moveTo(...X(...q))) : g.quadraticCurveTo(...X(q[0], q[1]), ...X(q[2], q[3])))); g.closePath(); g.fill(); }, line = (c, t, ...p) => { g.strokeStyle = c; g.lineWidth = t; g.lineCap = 'round'; g.beginPath(); p.forEach((q, i) => (q.length === 2 ? (i ? g.lineTo(...X(...q)) : g.moveTo(...X(...q))) : g.quadraticCurveTo(...X(q[0], q[1]), ...X(q[2], q[3])))); g.stroke(); }, dot = (c, x, y, r) => { g.fillStyle = c; g.beginPath(); g.arc(...X(x, y), r, 0, 7); g.fill(); };
  // the bow over his shoulder and the quiver on his back
  line('#d98a22', 5, [30, 44], [14, 84, 34, 128]); shape('#5b2d18', [22, 62], [36, 58], [44, 116], [32, 120]); for (let i = 0; i < 4; i++) line('#efe6cf', 2.4, [23 + i * 4, 62], [21 + i * 4, 48]); for (let i = 0; i < 3; i++) line('#e9a63a', 2, [26 + i * 4, 76 + i * 14], [38 + i * 3, 73 + i * 14]);
  // robe to the ankle, with a fold down the front; wide sleeves
  shape(robe, [40, 72], [72, 70], [80, 120], [86, 204], [38, 204], [36, 120]); for (let y = 0; y < 8; y++) for (let x = 0; x < 3; x++) { const cx = 46 + x * 13 + (y % 2) * 5, cy = 112 + y * 11.4; if (cx > 82) continue; dot(mark, cx, cy, 4.3); dot(robe, cx, cy, 2.2); dot(mark, cx, cy, 1); } line(mark, 4, [38, 200], [86, 200]); line(mark, 2.4, [72, 104], [80, 196]); line(mark, 5, [38, 105], [78, 104]);
  shape(robe, [44, 74], [76, 74], [92, 92], [84, 118], [58, 112], [50, 96]); for (let i = 0; i < 5; i++) line(mark, 1.8, [56 + i * 6, 82 + i * 2], [62 + i * 5, 110 - i]); line(mark, 3, [58, 112], [84, 118]);
  shape(skin, [84, 92], [97, 90], [98, 100], [86, 104]); shape(skin, [80, 106], [96, 107], [96, 116], [80, 115]);
  // feet, face, beard, hair, the twisted band
  shape('#e9a63a', [42, 204], [60, 204], [66, 214], [42, 214]); shape('#e9a63a', [66, 204], [84, 204], [92, 214], [66, 214]); shape(skin, [54, 40], [73, 40], [74, 49], [80, 54], [74, 57], [74, 64], [66, 72], [52, 70]); shape(dark, [60, 57], [74, 58], [76, 66], [72, 82], [62, 82], [56, 68]); shape(dark, [40, 40], [58, 38], [58, 58], [54, 72], [40, 74], [34, 60]); for (let y = 0; y < 3; y++) for (let x = 0; x < 3; x++) dot('#3c5578', 42 + x * 6, 48 + y * 8, 2); line('#d98a22', 6, [38, 40], [74, 40]); for (let i = 0; i < 6; i++) line('#5b2d18', 1.6, [41 + i * 6, 37], [44 + i * 6, 43]); dot('#fff6e0', 68, 49, 2.1); dot(dark, 68.6, 49, 1.2);
  // the spear he holds in both hands, a silver apple at its foot
  line('#8a5226', 4, [91, 26], [91, 212]); shape('#efe6cf', [91, 4], [97, 20], [91, 30], [85, 20]); dot('#efe6cf', 91, 212, 5);
};
const roses = (g, w, h) => { const n = 8, s = w / n; for (let i = 0; i < n; i++) { const X = (i + .5) * s, Y = h / 2; g.fillStyle = '#1c5f78'; g.beginPath(); g.arc(X, Y, s * .47, 0, 7); g.fill(); for (let k = 0; k < 12; k++) { g.save(); g.translate(X, Y); g.rotate(k * PI / 6); g.fillStyle = '#f3ead4'; g.beginPath(); g.ellipse(0, -s * .26, s * .07, s * .17, 0, 0, 7); g.fill(); g.restore(); } g.fillStyle = '#e9a63a'; g.beginPath(); g.arc(X, Y, s * .12, 0, 7); g.fill(); } g.fillStyle = '#e9a63a'; g.fillRect(0, 0, w, h * .08); g.fillRect(0, h * .92, w, h * .08); };
const steps = (g, w, h) => { const n = 10, s = w / n; for (let i = 0; i < n; i++) for (const [c, k] of [['#f3ead4', 1], ['#e9a63a', .66], ['#1c5f78', .34]]) { g.fillStyle = c; const H = h * .92 * k, W = s * .96 * k; for (let q = 0; q < 4; q++) g.fillRect((i + .5) * s - W / 2 * (1 - q / 4), h - H * (q + 1) / 4, W * (1 - q / 4), H / 4 + 1); } };

export const COURTYARD = {
  place: 4, wild: 4, snow: 74,
  sun: [-.62, .46, -.85], weather: [.44, 1.1, .45, .35], sheen: .62, calm: .7,
  finish: { haze: [.0008, 14, .6], glow: .26, shafts: .16, contrast: 1.20, colour: 1.14, dark: [.88, .97, 1.12], light: [1.04, 1.0, .93], exposure: 1.02 },
  // Close to, the slabs are veined and rubbed smooth, with a cut edge to each, so the sky lies in them; sand has blown over the rest.
  close: `
    void closeUp(vec2 p,float far,inout vec3 colour,inout vec2 slope,inout float wet,float rise_){
      float in_=step(abs(p.x),72.8)*step(-161.8,p.y)*step(p.y,58.), on=smoothstep(170.,50.,far), n1=cloud_(p*2.3), n2=cloud_(p*9.+7.), n3=cloud_(p*37.+3.);
      vec2 s=p/2., id=floor(s), f=fract(s)-.5; vec2 e=.5-abs(f); float m=min(e.x,e.y)*2., v=hash_(id+3.), rim=smoothstep(.10,.03,m)*smoothstep(.012,.03,m), jo=smoothstep(.030,.008,m), sand=(1.-.8*smoothstep(15.,12.,length(p-vec2(0.,2.))))*smoothstep(.50,.70,cloud_(p*.12+9.)*.55+cloud_(p*.6+2.)*.30+n2*.15);
      float ve=abs(cloud_(p*vec2(.8,.5)+vec2(v*40.,n1*.9))-.5), vein=smoothstep(.045,.0,ve)*(.4+.6*n2); vec3 c=colour; c*=mix(1.,(.80+.34*v)*(.90+.20*n1),smoothstep(260.,120.,far)); c=mix(c,c*vec3(.66,.60,.56),vein*.62*on); c*=1.-.45*jo*on; c*=1.+.22*rim*on;
      c=mix(c,vec3(.44,.325,.195)*(.80+.40*n3),sand*.50); slope+=in_*on*((vec2(v,hash_(id+8.))-.5)*.05*(1.-sand)+vec2(e.x<e.y?-sign(f.x):0.,e.x<e.y?0.:-sign(f.y))*rim*-.5+(vec2(n3,cloud_(p*37.+50.))-.5)*.5*sand);
      colour=mix(colour*mix(1.,.72+.56*n2,on),c,in_); wet=mix(wet,(1.-sand)*(.78-.4*jo)*smoothstep(240.,90.,far),in_);
    }`,
  look: { fog: [210, 1250], season: 'summer', wide: 20, ground: { green1: [.330, .225, .120], green2: [.235, .165, .085], straw: [.440, .315, .165], soil1: [.240, .180, .115], soil2: [.360, .285, .190], leaf: [.1, .1, .04], mud: [.240, .190, .130], wood: [.205, .165, .125], damp: .02, woods: .99 } },
  bank(x, z, { n }) { const out_ = max(ease(WALL + 3, WALL + 30, abs(x)), ease(GATE - 6, GATE - 40, z), ease(62, 90, z)); return -1.2 * rill(x, z) - out_ * (.3 + .8 * n(20 + x * .02, 30 - z * .02)); },
  fine: (z, depth) => false,
  far(x, z, roll, step) { const d = hypot(x, z + 40), east = step(-160, -480, z + x * .35); return 1.4 + 6 * roll * step(150, 500, d) + east * (24 + 210 * roll * roll * step(300, 900, d) + 60 * roll + 70 * step(250, 600, d) * roll * (1 - abs(2 * f3(x * .0075, z * .0075, 4, 4) - 1)) + 26 * step(250, 600, d) * roll * (1 - abs(2 * f3(x * .024, z * .024, 9, 3) - 1))); },
  paint: `
    float ax=abs(p.x), bk=p.y, lane=min(abs(ax-41.),ax), court_=(1.-smoothstep(72.6,73.,ax))*smoothstep(-162.,-161.6,bk)*(1.-smoothstep(58.,58.4,bk));
    // big pale slabs, two sorts laid turn about, set on the square
    vec2 s=p/2.0, id=floor(s), f=abs(fract(s)-.5); float ed=(.5-max(f.x,f.y))*2.0+(quick-.5)*.02, joint=1.-smoothstep(.012,.045,ed), v=h1(id), chk=mod(id.x+id.y,2.);
    vec3 pale=mix(vec3(.50,.445,.340),vec3(.62,.560,.445),v)*(.90+.16*rough), warm=mix(vec3(.44,.335,.215),vec3(.52,.405,.265),v)*(.90+.18*rough); vec3 floor_=mix(pale,warm,chk*.60);
    // the three roads: smooth stone, edged with turquoise and white
    float half_=ax<20.?8.:6.2, road=1.-smoothstep(half_-.02,half_+.02,lane); road*=step(bk,-31.)*step(-158.,bk); float rim=smoothstep(half_+1.12,half_+1.08,lane)*step(half_,lane)*step(bk,-31.)*step(-158.,bk);
    vec3 way=mix(vec3(.60,.535,.42),vec3(.68,.62,.50),h1(floor(vec2(p.x/1.34,bk/2.7))))*(.90+.16*rough); vec2 wf=abs(fract(vec2(p.x/1.34,bk/2.7))-.5); float wj=smoothstep(.485,.497,wf.x)+smoothstep(.492,.498,wf.y); floor_=mix(floor_,way*(1.-.45*min(wj,1.)),road); joint*=1.-road;
    vec2 tq=vec2(lane-half_,bk)/.36; float tile=h1(floor(tq)), tj=smoothstep(.44,.49,max(abs(fract(tq.x)-.5),abs(fract(tq.y)-.5))); vec3 glaze_=mix(vec3(.012,.190,.215),vec3(.030,.320,.330),tile); glaze_=mix(glaze_,vec3(.66,.60,.48),step(.5,mod(floor(tq.y*.5)+floor(tq.x),2.))*step(1.,floor(tq.x))*step(floor(tq.x),1.)); floor_=mix(floor_,mix(glaze_,vec3(.36,.30,.21),tj),rim);
    // a great rosette where the court sits, saffron and turquoise
    vec2 c_=p-vec2(0.,2.); float R_=length(c_), A_=atan(c_.y,c_.x), pet=cos(A_*16.)*.5+.5; float ros=smoothstep(13.2,13.1,R_); vec3 rc=mix(vec3(.66,.60,.48),vec3(.030,.260,.275),step(12.3,R_)); rc=mix(rc,vec3(.62,.330,.070),step(R_,12.3)*step(11.7,R_)); rc=mix(rc,vec3(.030,.235,.260),step(R_,11.7)*step(4.6,R_)*step(.5+.45*smoothstep(8.4,11.6,R_),1.-pet)); rc=mix(rc,vec3(.62,.330,.070),step(R_,4.6)*step(3.9,R_)); rc=mix(rc,vec3(.030,.235,.260),step(R_,3.9)*step(1.4,R_)*step(.5,cos(A_*8.)*.5+.5)); rc=mix(rc,vec3(.62,.330,.070),step(R_,1.4)); vec2 ts=p/.5; float tj2=smoothstep(.46,.49,max(abs(fract(ts.x)-.5),abs(fract(ts.y)-.5))); floor_=mix(floor_,rc*(.80+.3*h1(floor(ts)))*(1.-.35*tj2),ros); joint*=1.-ros;
    floor_*=.70-.32*joint; float sand=smoothstep(.56,.76,mid*.6+quick*.4+.10*smoothstep(20.,60.,ax)); floor_=mix(floor_,vec3(.52,.405,.255)*(.85+.3*quick),sand*.42); floor_=mix(floor_,floor_*.80,spread*.35);
    vec3 dry=mix(green1,straw,smoothstep(.3,.7,slow*.5+quick*.5))*(.72+.5*rough); dry=mix(dry,green2*.9,smoothstep(.56,.70,fbm(o*.07+31.)));
    vec3 deepw=vec3(.020,.150,.165)*(.7+.5*rough); float r_=smoothstep(51.4,51.6,ax)*(1.-smoothstep(56.4,56.6,ax))*smoothstep(-134.1,-133.9,bk)*(1.-smoothstep(-36.1,-35.9,bk)); floor_=mix(floor_,deepw,r_);
    col=mix(dry,floor_,court_); grass=(1.-court_)*.8; hollow=.06; high=mix(.05*quick,.012*(1.-joint)+.004*v,court_);`,
  moods: [
    M({ low: [.66, .76, .76], high: [.014, .130, .37], dark: [.24, .33, .43], horizon: [.66, .72, .68], glow: [.90, .78, .46], blush: [.03, .03, .02] }, [.46, .54, .56], [0xb8d8f4, 0xb89a6c, 1.55], [0xffeccb, 3.6], [0xfff0d6, 2.3], { key: [1.95, 1.62, 1.16], shade: [.44, .57, .76] }),
    M({ low: [.80, .76, .60], high: [.014, .120, .34], dark: [.23, .30, .39], horizon: [.80, .72, .54], glow: [1.0, .80, .40], blush: [.05, .035, .02] }, [.54, .53, .48], [0xbcd6f0, 0xb8945e, 1.5], [0xffdfa8, 3.8], [0xffe8c2, 2.2], { key: [2.15, 1.60, .98], shade: [.42, .54, .74] }),
    M({ low: [1.0, .68, .36], high: [.020, .110, .29], dark: [.19, .22, .31], horizon: [.88, .62, .34], glow: [1.20, .72, .26], blush: [.14, .060, .025] }, [.56, .44, .32], [0xb8c8ec, 0xb0864e, 1.45], [0xffc67e, 3.8], [0xffdcae, 2.1], { key: [2.35, 1.42, .72], shade: [.42, .48, .72] }),
  ],
  async build({ scene, b, look, r, ground, clock, noise, makeLand, makeFarLand, makeWater }) {
    const land = makeLand(b, look, ground.bank, noise), y = land.at, site = new Site(scene, ground.air.uniforms), sheet = plantSheet(r);
    makeFarLand(scene, land, look, ground);
    for (const s of [-1, 1]) makeWater(scene, land, ground, clock, [...(s < 0 ? [-RILL[1], -RILL[0]] : RILL), ...RUN], -.22, { calm: .35, grain: 1.2, tint: [.020, .135, .150] });
    // stone kerbs to the water
    for (const s of [-1, 1]) { for (const x of [RILL[0] - .3, RILL[1] + .3]) for (let z = RUN[0] - .6; z < RUN[1] + .6; z += 2.02) site.of('marble').dye(r(.94, 1.04)).box(s * x, -.9, z + 1, .62, 1.08, 2.0, { bevel: .03 }); for (const z of [RUN[0] - .3, RUN[1] + .3]) site.of('marble').box(s * (RILL[0] + RILL[1]) / 2, -.9, z, RILL[1] - RILL[0], 1.08, .62, { bevel: .03 }); }

    // ---- the great columns, and the lesser ones that carry the shade along the walls
    const C = column(), big = TALL.map(([x, z]) => [x, 0, z, 0, 1, r(.96, 1.04)]), small = []; for (let z = -146; z <= 44; z += 19) for (const s of [-1, 1]) small.push([s * 65, 0, z, 0, .56, r(.94, 1.04)]);
    site.many('Columns', C.m, 'marble', [...big, ...small]); site.many('Columns • gilding', C.gold, 'gold', [...big, ...small]);
    // cedar beams from bull to bull, rafters to the wall, and saffron cloth between them
    const bh = C.top * .56 - .20; for (const s of [-1, 1]) { for (let z = -146; z < 44; z += 19) site.of('timber').dye(.82, .58, .46).box(s * 65, bh, z + 9.5, .62, .56, 19, { bevel: .04, foot: 1 }); for (let z = -146; z <= 44; z += 4.75) { site.of('timber').dye(.78, .55, .44).box(s * 68.3, bh + .56, z, 7.8, .34, .32, { bevel: .03, foot: 1 }); }
      for (let k = 0; k < 40; k++) { const z = -146 + k * 4.75; if (k % 4 === 3 && r() < .7) continue; const col = k % 2 ? [.80, .40, .060] : [.74, .66, .50]; site.of('cloth', { double: true }).dye(...col).sheet(14, 10, (i, j) => { const u = i / 14, v = j / 10, sag = .75 * sin(u * PI) * (.8 + .2 * sin(k * 3)) + .05 * sin(v * 9 + k); return [V(s * mix(64.2, 71.4, v), bh + .93 - sag * .9, z + .2 + u * 4.35), .86 + .22 * sin(u * PI)]; }, { flip: s > 0 }); } }

    // ---- the walls: glazed brick, archers standing in rows, rosettes over and under them, stepped tops
    const H = 12.4, wall = (x0, z0, x1, z1, yaw, len) => { const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, at = (kind, out = 0) => site.of(kind).at(cx + sin(yaw) * out, 0, cz + cos(yaw) * out, yaw); at('marble').box(0, -1.5, 0, len, 2.5, 2.2, { bevel: .05 }); at('glaze').box(0, 1.0, 0, len, H - 1.0, 1.8, { bevel: .02, foot: 1 }); at('marble').dye(1.04).box(0, H, 0, len + .1, .34, 2.3, { bevel: .05 }); };
    const face = [], strips = [[], []]; const along = (x, z, yaw, len, out = .915) => { const n = floor(len / 1.62); for (let i = 0; i < n; i++) { const a = (i + .5 - n / 2) * len / n; face.push([x + sin(yaw) * out + cos(yaw) * a, 1.98, z + cos(yaw) * out - sin(yaw) * a, yaw, 1.18, 1, i % 2]); } const m = Math.max(1, Math.round(len / 5)), w = len / m; for (let i = 0; i < m; i++) { const a = (i + .5 - m / 2) * w, P = [x + sin(yaw) * out + cos(yaw) * a, 0, z + cos(yaw) * out - sin(yaw) * a, yaw, [w / 5, 1, 1]]; for (const h of [1.12, 4.95]) strips[0].push([P[0], h, P[2], P[3], P[4]]); for (const h of [9.7]) strips[0].push([P[0], h, P[2], P[3], P[4]]); strips[1].push([P[0], 5.85, P[2], P[3], P[4]]); } };
    for (const s of [-1, 1]) for (let k = 0; k < 5; k++) { const z = -139 + k * 41; wall(s * WALL, z, s * WALL, z, -s * PI / 2, 41); along(s * WALL, z, -s * PI / 2, 40.4); for (let i = 0; i < 1; i++) { site.of('marble').box(s * WALL, -1, z + 20.5, 3.0, H + 2.0, 2.0, { bevel: .06, batter: .01 }); merlons(site, 'plaster', s * WALL, z + 19.6, s * WALL, z + 21.4, H + 1, { gap: 1.7, s: .7, deep: 2.4 }); } merlons(site, 'glaze', s * WALL, z - 19.2, s * WALL, z + 19.2, H + .34, { gap: 2.4, s: 1.05, deep: 1.1 }); }
    // the gate the stones come in by: two towers and the wall each side of them, open to the sky between
    for (const s of [-1, 1]) { wall(s * 49, GATE, s * 49, GATE, 0, 44); along(s * 49, GATE, 0, 43.4); merlons(site, 'glaze', s * 28, GATE, s * 70, GATE, H + .34, { gap: 2.4, s: 1.05, deep: 1.1 }); const X = s * 22, Z = GATE + 1.5; site.of('marble').box(X, -1.5, Z, 12.6, 3.2, 10.6, { bevel: .08 }); site.of('glaze').box(X, 1.7, Z, 12, 17.6, 10, { bevel: .03, batter: .03, foot: 1 }); site.of('marble').dye(1.04).box(X, 19.3, Z, 12.3, .5, 10.3, { bevel: .06 }); merlons(site, 'glaze', X - 5.8, Z + 4.4, X + 5.8, Z + 4.4, 19.8, { gap: 2.3, s: 1.1, deep: 1.0 }); merlons(site, 'glaze', X - s * 5.4, Z - 4, X - s * 5.4, Z + 4, 19.8, { gap: 2.2, s: 1.1, deep: 1.0 });
      for (const [h, o] of [[2.4, 5.0], [7.0, 4.96], [11.6, 4.925]]) { for (let i = 0; i < 6; i++) face.push([X + (i - 2.5) * 1.75, h + .5, Z + o, 0, 1.24, 1, i % 2]); for (let i = 0; i < 2; i++) strips[0].push([X + (i - .5) * 5.5, h - .55, Z + o + .02, 0, [1.1, 1, 1]]); } for (let i = 0; i < 2; i++) { strips[1].push([X + (i - .5) * 5.5, 15.7, Z + 4.89, 0, [1.1, 1, 1]]); strips[0].push([X + (i - .5) * 5.5, 17.3, Z + 4.875, 0, [1.1, 1, 1]]); } }
    for (const k of [0, 1]) { const m = new Mason(); const pic = glazed(m, 'archer' + k, ARCHER, archer(k), 1.18, 2.26, .11, { cols: 40, rows: 72, fine: 5 }); site.many('Archers in the brick', m, 'enamel', face.filter(q => q[6] === k).map(q => q.slice(0, 6)), { pic }); } { const m = new Mason(); const pic = glazed(m, 'roses', [512, 64], roses, 5, .62, .05, { cols: 150, rows: 18 }); site.many('Rosettes', m, 'enamel', strips[0], { pic }); const q = new Mason(); const pics = glazed(q, 'steps', [512, 128], steps, 5, 1.3, .06, { cols: 120, rows: 32 }); site.many('Stepped triangles', q, 'enamel', strips[1], { pic: pics }); }

    // ---- where the court sits: three curved steps behind the standard, saffron cushions, a jar for the votes, and the
    //      foot of a stone that is not there any more
    const seat = (R, h, t) => { const n = 26; for (let i = 0; i < n; i++) { const a = mix(.62, PI - .62, (i + .5) / n), w = R * (PI - 1.24) / n; if (abs(a - PI / 2) < .09) continue; site.of('marble').dye(r(.72, .80)).at(cos(a) * R, 0, 15 + sin(a) * R, PI / 2 - a).box(0, 0, 0, w + .02, h, t, { bevel: .025, foot: .8 }); if (i % 2 === 0) site.of('cloth').dye(...(i % 4 ? [.80, .40, .06] : [.05, .36, .38])).at(cos(a) * R, h + .015, 15 + sin(a) * R, PI / 2 - a).loft([[-.36, .05, .20, .01, 0], [-.33, .06, .27, .055, 0], [0, .075, .29, .075, 0], [.33, .06, .27, .055, 0], [.36, .05, .20, .01, 0]], 16, 3, { square: 3.4 }); } }; seat(12.5, .46, .95); seat(14.2, .92, .95); seat(15.9, 1.38, .95);
    site.of('basalt').dye(1.3).box(0, 0, 21.6, 1.9, .22, 1.5, { bevel: .03 }); site.of('basalt').dye(1.2).box(0, .22, 21.6, 1.5, .26, 1.1, { bevel: .03 }); site.of('basalt').at(0, .46, 21.6).sheet(16, 12, (i, j) => { const u = i / 16 - .5, v = j / 12 - .5, e = max(abs(u), abs(v)) * 2; return [V(u * .96, (1 - ease(.86, 1, e)) * (.05 + .16 * n3(u * 9, v * 9, 2) + .10 * (u + .5)), v * .62), .9]; }, { flip: true });
    pot(site, 'store', 1.75, 0, 21.4, 1, 1.05, 0, 1); for (let i = 0; i < 46; i++) { const a = i * 2.4, q = .8 * r() ** .7; site.of(i % 2 ? 'basalt' : 'plaster').dye(1.2).lathe(1.75 + cos(a) * (q + .3), .02, 21.4 + sin(a) * (q + .3), [[.001, -.02], [.028, -.008], [.032, .004], [.02, .016], [.001, .02]], 8, { crisp: -1 }); }

    // ---- the mirror: a disc of bronze taller than a man, on a cedar frame that turns
    const mx = -8.6, mz = 19.8, tray = new Site(scene, ground.air.uniforms), turn = new T.Group(); turn.position.set(mx, 0, mz); scene.add(turn); const inner = { scene: turn, by: new Map(), o: { air: ground.air.uniforms } }, hold = new Site(turn, ground.air.uniforms); void tray; void inner;
    site.of('marble').lathe(mx, 0, mz, [[1.7, 0], [1.7, .22], [1.62, .28], [.001, .28]], 40); for (const s of [-1, 1]) { beam(hold, [s * 1.62, .28, -.9], [s * 1.62, 2.25, 0], .09, .08, 10, .8); beam(hold, [s * 1.62, .28, .9], [s * 1.62, 2.25, 0], .09, .08, 10, .8); hold.of('bronze').tube([V(s * 1.80, 2.25, 0), V(s * 1.36, 2.25, 0)], .075, 12); } beam(hold, [-1.7, .42, -.8], [1.7, .42, -.8], .07, .07, 9, .8); beam(hold, [-1.7, .42, .8], [1.7, .42, .8], .07, .07, 9, .8); hold.draw();
    const tilt = new T.Group(); tilt.position.y = 2.25; turn.add(tilt); const dish = new Site(tilt, ground.air.uniforms); { const m = dish.of('gold'); m.sheet(48, 12, (i, j) => { const a = i / 48 * 2 * PI, q = j / 12 * 1.36; return [V(cos(a) * q, sin(a) * q, -.10 + .10 * (q / 1.36) ** 2), 1.05]; }, { wrap: true, flip: true }); const b_ = dish.of('gold').dye(.78, .74, .70), k = dish.of('bronze'); b_.sheet(48, 12, (i, j) => { const a = i / 48 * 2 * PI, q = j / 12 * 1.36; return [V(cos(a) * q, sin(a) * q, -.02 + .10 * (q / 1.36) ** 2), .9]; }, { wrap: true }); k.tube(Array.from({ length: 65 }, (_, i) => { const a = i / 64 * 2 * PI; return V(cos(a) * 1.38, sin(a) * 1.38, .04); }), .07, 12, { cap: false }); for (let i = 0; i < 24; i++) { const a = i / 24 * 2 * PI; k.lathe(cos(a) * 1.38, sin(a) * 1.38, .11, [[.001, -.04], [.04, 0], [.001, .04]], 8, { crisp: -1 }); } } dish.draw();
    // its light, laid down the road, and the shaft of it in the dusty air
    const beamU = { on: { value: 0 }, t: clock }, lane = new T.Mesh(new T.PlaneGeometry(1, 1, 1, 1).rotateX(-PI / 2), new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: beamU, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying vec2 v; uniform float on,t; void main(){ float x=abs(v.x-.5)*2., e=smoothstep(1.,.62,x)*(.72+.28*smoothstep(.3,.0,x)); float l=smoothstep(.0,.05,v.y)*smoothstep(1.,.93,v.y); float w=.90+.10*sin(v.y*60.+sin(v.x*22.+t*2.)*1.6+t*3.); gl_FragColor=vec4(vec3(1.,.80,.40)*e*l*w*on*.36,1.); }' })); lane.renderOrder = 2; lane.visible = false; lane.name = 'Mirror light'; scene.add(lane);
    const shaft = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 28, 1, true), new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.AdditiveBlending, uniforms: beamU, vertexShader: 'varying vec2 v; varying vec3 n,q; void main(){ v=uv; n=normalize(normalMatrix*normal); vec4 p=modelViewMatrix*vec4(position,1.); q=normalize(-p.xyz); gl_Position=projectionMatrix*p; }', fragmentShader: 'varying vec2 v; varying vec3 n,q; uniform float on; void main(){ float e=abs(dot(normalize(n),q)); gl_FragColor=vec4(vec3(1.,.84,.52)*pow(e,1.6)*(.05+.20*pow(1.-v.y,2.))*on,1.); }' })); shaft.renderOrder = 4; shaft.visible = false; shaft.frustumCulled = false; shaft.name = 'Mirror shaft'; scene.add(shaft);

    // ---- cypresses beyond the walls and in tubs along the water
    const cy = new Mason(); cy.sheet(30, 44, (i, j) => { const a = i / 30 * 2 * PI, u = j / 44, R = (.95 * sin(min(1, u * 1.9 + .10) * PI / 2) * (1 - u) ** .62 + .02) * (1 + .55 * (f3(cos(a) * 2.6, u * 9, sin(a) * 2.6, 3) - .5) + .16 * sin(a * 9 + u * 20)); return [V(cos(a) * R, .5 + u * 8.4, sin(a) * R), .70 + .5 * f3(cos(a) * 3, u * 14, sin(a) * 3, 2)]; }, { wrap: true, flip: true }); const trees = []; for (const s of [-1, 1]) { for (let z = -130; z <= -40; z += 15) trees.push([s * 59.6, .45, z, r(0, 6), [.62, r(.62, .74), .62], r(.85, 1.15)]); for (let i = 0; i < 26; i++) { const x = s * r(80, 104), z = r(-170, 60); trees.push([x, y(x, z) - .4, z, r(0, 6), [r(1.3, 1.7), r(1.7, 2.5), r(1.3, 1.7)], r(.75, 1.1)]); } } site.many('Cypresses', cy, 'leaf', trees); { const tub = new Mason(); tub.lathe(0, 0, 0, [[.001, 0], [.50, 0], [.62, .10], [.70, .42], [.80, .74], [.84, .80], [.78, .84], [.66, .80], [.001, .76]], 30); site.many('Tubs', tub, 'clayjar', trees.filter(q => q[1] === .45).map(q => [q[0], 0, q[2], 0, 1.1])); }
    // ---- banners on the gate towers
    const flags = []; for (const s of [-1, 1]) for (const dx of [-3, 3]) { const X = s * 22 + dx, Z = GATE + 5.6; beam(site, [X, 19.8, Z], [X, 27, Z], .10, .06, 9, .8); const g = new T.PlaneGeometry(3.6, 1.7, 24, 8).translate(1.8, 0, 0); flags.push([X, 25.9, Z, g]); }
    const fm = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { t: clock }, vertexShader: 'uniform float t; varying vec2 v; varying float l; void main(){ v=uv; vec3 p=position; float a=p.x*1.5-t*4.+modelMatrix[3].x; p.z+=sin(a)*.24*p.x*.5; p.y+=sin(a*.7)*.06*p.x; l=.86+.22*cos(a); gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }', fragmentShader: 'varying vec2 v; varying float l; void main(){ vec3 c=mix(vec3(.85,.42,.06),vec3(.04,.36,.38),step(.80,abs(v.y-.5)*2.)); vec2 q=(v-vec2(.32,.5))*vec2(2.1,1.); float R=length(q), A=atan(q.y,q.x); c=mix(c,vec3(.93,.88,.74),step(R,.30)*step(.34,cos(A*12.)*.5+.5+step(R,.12))); gl_FragColor=vec4(pow(c*l,vec3(.4545)),1.); }' }); for (const [x, h, z, g] of flags) { const m = new T.Mesh(g, fm); m.position.set(x, h, z); m.name = 'Gate banners'; scene.add(m); }

    const tufts = []; for (let i = 0; i < 900; i++) { const s = i % 2 ? 1 : -1, x = s * r(WALL + 3, WALL + 34), z = r(-190, 80); tufts.push({ x, y: y(x, z) - .03, z, kind: 'stubble', need: -1, s: r(.4, .9) }); }
    const thin = makeGrass(scene, ground, sheet, r, tufts), mat = kitMaterial(sheet, clock, ground.air.uniforms); void flames; site.draw();
    let on = 0, x = 0, yaw = 0;
    return { mat, thin, tick(dt) {
      const m = b.mirror, lit = m && b.t < m.until && m.road, to = lit ? { left: -41, centre: 0, right: 41 }[m.road] : x; if (lit && on < .02) x = to; else x += (to - x) * min(1, dt * 4);
      on += ((lit ? 1 : 0) - on) * min(1, dt * 5); beamU.on.value = on; lane.visible = shaft.visible = on > .01; const M_ = b.data.mirror, z0 = M_.from, z1 = M_.to; lane.position.set(x, .09, (z0 + z1) / 2); lane.scale.set(x ? 15 : 18, 1, z1 - z0);
      const A = V(mx, 2.3, mz), B = V(x, 0, -62), D = B.clone().sub(A), L = D.length(); shaft.position.copy(A).addScaledVector(D, .5); shaft.quaternion.setFromUnitVectors(V(0, 1, 0), D.clone().normalize()); shaft.scale.set(1.3, L, 1.3);
      const want = lit || on > .05 ? Math.atan2(-(x - mx), 62 + mz) : .5 * sin(clock.value * .06); yaw += (want - yaw) * min(1, dt * 3); turn.rotation.y = yaw; tilt.rotation.x = -.32 - .10 * on;
    } };
  },
};
