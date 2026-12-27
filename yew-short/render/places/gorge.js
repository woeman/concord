// 2. The Drowned Shrine. A gorge under the snow, where a river comes out of a cave.
// On record: at Birkleyn, in south-east Turkey, a branch of the Tigris runs through a mountain and out of a cave. Assyrian
// kings, Tiglath-Pileser I and Shalmaneser III, had themselves carved there with their names, about 1100 and 850 BC, and
// took it for the source of the river. The rock is limestone. Ours: the causeway, the lamps, the paved ground and the stone
// that stands on it.
import { Site, V, ease, f3, flames, n3, mix, sat } from '../build.js';
import { basket, beam, lashing, pot, sack } from '../things.js';
import { king } from '../carving.js';
import { herd } from '../beasts.js';
import { kitMaterial, makeGrass, plantSheet } from '../../../../yew/render/plants.js';
import * as T from '../../../../yew/three.module.min.js';

const { sin, cos, abs, max, min, floor, PI, hypot } = Math;
const M = (sky, mist, hemi, sun, fill, ground) => ({ sky, mist, hemi, sun, fill, ground });
const BACK = -151, EDGE = -30.6, CAVE = { half: 15.5, high: 19 }, SNOW = 17;
// The two arms of the river each side of the causeway, and the one river they make again behind the shrine.
const arm = (x, z) => { const a = abs(x), up = ease(8.3, 9.3, a + .35 * sin(z * .4)) * ease(17.4, 16.0, a + .8 * sin(z * .19 + x)) * ease(-127, -121, z) * ease(EDGE + .2, EDGE - .2, z), c = 12.6 * (1 - ease(26, 54, z)), d = abs(a - c), w = 3.6 + 2.4 * ease(40, 60, z), down = ease(w + 1.3, w - .5, d + .6 * sin(z * .3)) * ease(24.6, 25, z); return max(up, down); };
const foot = (hw, z) => hw + 7 + 4 * sin(z * .05 + 1);
const arch = x => { const u = sat(1 - abs(x) / CAVE.half); return u <= 0 ? 0 : CAVE.high * u ** .46 * (1 + .10 * sin(x * .9) + .05 * sin(x * 2.3)); };
// Where the carvings are: on the back wall by the cave, and on the two sides. s: along that wall. y: how high its foot is.
const PANELS = [{ wall: 0, s: -24, y: 5.6, w: 6.6, h: 11, kind: 0 }, { wall: 0, s: 25.5, y: 4.4, w: 4.6, h: 7.7, kind: 1 }, { wall: -1, s: -104, y: 5.2, w: 4.6, h: 7.7, kind: 1 }, { wall: 1, s: -76, y: 5.8, w: 4.8, h: 8, kind: 0 }];

export const GORGE = {
  place: 2, wild: 2, snow: 6,
  sun: [-.42, .62, -1], weather: [.42, .9, .35, .5], sheen: .85, calm: .6,
  finish: { haze: [.0030, 14, .5], glow: .55, shafts: .20, contrast: 1.16, colour: .94, dark: [.90, .98, 1.10], light: [1.07, 1.0, .90] },
  // Close to, the slabs are chipped and pitted, lichen has got a hold on them, and snowmelt stands wherever they have sunk.
  close: `
    void closeUp(vec2 p,float far,inout vec3 colour,inout vec2 slope,inout float wet,float rise_){
      float on=smoothstep(150.,40.,far); if(on<.01) return; float n1=cloud_(p*3.1), n2=cloud_(p*11.+7.), n3=cloud_(p*37.+3.);
      slope+=on*(vec2(cloud_(p*7.+20.),cloud_(p*7.+60.))-.5)*.34+on*(vec2(n3,cloud_(p*37.+50.))-.5)*.26; colour*=mix(1.,(.82+.36*n2)*(.90+.20*n3),on);
      float cr=abs(cloud_(p*.9+vec2(n1*.5,30.))-.5), crack=smoothstep(.016,.002,cr)*smoothstep(.45,.6,cloud_(p*.3+77.)); colour*=1.-.55*crack*on;
      { float lay=smoothstep(-31.4,-30.6,p.y)*smoothstep(24.,23.,p.y)*smoothstep(44.,38.,abs(p.x)+n1*4.)*smoothstep(95.,45.,far); if(lay>.01){ vec2 q=p/1.75+(vec2(n1,cloud_(p*3.1+40.))-.5)*.16, c=floor(q), who=c; float a=9., b=9.; vec2 to=vec2(0.);
        for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++){ vec2 k=c+vec2(i,j), d=k+.5+(vec2(hash_(k+3.),hash_(k+71.))-.5)*.78-q; float l=max(abs(d.x),abs(d.y))*.6+length(d)*.4; if(l<a){ b=a; a=l; who=k; to=d; } else if(l<b) b=l; }
        float e=b-a, gap=smoothstep(.075,.02,e), v=hash_(who+11.); colour*=mix(1.,(.70+.62*v)*(1.-.74*gap)*(1.+.24*smoothstep(.17,.09,e)*(1.-gap)),lay); colour=mix(colour,vec3(.055,.075,.032)*(.6+.8*n3),gap*lay*.6*step(.45,n1)); slope+=lay*((vec2(v,hash_(who+19.))-.5)*.22-normalize(to+.001)*smoothstep(.17,.07,e)*(1.-gap)*.55); wet=max(wet,lay*(.30+.35*step(.7,v))*(1.-gap)); } }
      vec2 g=p*2.3+vec2(n1,n2)*.5, id=floor(g), f=fract(g)-.5-(vec2(hash_(id+5.),hash_(id+9.))-.5)*.5; float spot=step(.80,hash_(id+21.))*smoothstep(.30,.18,length(f)+(n3-.5)*.22); colour=mix(colour,mix(vec3(.26,.25,.17),vec3(.33,.20,.07),step(.93,hash_(id+21.)))*(.6+.7*n3),spot*.42*on);
      float melt=smoothstep(.60,.68,cloud_(p*.17+8.)*.72+cloud_(p*.8+3.)*.28)*step(dot(colour,vec3(.33)),.32); wet=max(wet,melt*.98); slope*=1.-.88*melt; colour*=1.-.25*melt;
    }`,
  look: { fog: [110, 620], season: 'late', ground: { green1: [.105, .118, .072], green2: [.070, .084, .054], straw: [.185, .170, .115], soil1: [.105, .105, .105], soil2: [.185, .182, .175], leaf: [.06, .05, .03], mud: [.070, .068, .066], wood: [.115, .118, .125], damp: .40, woods: .99 } },
  bank(x, z, { hw, hill, n }) { const scree = ease(0, 1, (abs(x) - hw - .5) / 10) * (1.6 + 3.4 * n(9 + z * .09, x > 0 ? 6 : 2)), under = ease(foot(hw, z) + 10, foot(hw, z) + 24, abs(x)) * 6 * (1 - ease(40, 62, z)); return (scree + under) * (1 - .9 * ease(44, 80, z)) + ease(60, 110, z) * 1.5 * hill - 1.05 * arm(x, z); },
  fine: (z, depth) => z > -130 && z < -26 || z > 22 && z < 60,
  far(x, z, roll, step) { const d = hypot(x, z + 40), side = max(step(44, 190, abs(x)), step(-150, -210, z)), out = step(100, 620, d); return side * (16 + 60 * roll + 170 * out * roll * roll * 1.7) + (1 - side) * 6 * roll; },
  paint: `
    float ax=abs(p.x), bk=p.y; vec3 stone=mix(vec3(.105,.107,.112),vec3(.225,.222,.214),smoothstep(.3,.7,mid*.5+quick*.5))*(.74+.42*rough);
    // river cobbles, each its own grey
    vec2 g=o*2.6+vec2(vn(o*1.3),vn(o*1.3+9.))*.8, id=floor(g), f=fract(g)-.5; f+=(h2(id)-.5)*.35; float cob=smoothstep(.46,.20,length(f)), cv=h1(id+4.), stones=smoothstep(.40,.58,fbm(o*.09+60.)); stone=mix(stone*mix(1.,.62,stones),mix(vec3(.10,.105,.115),vec3(.31,.305,.29),cv*cv)*(.8+.3*rough),cob*stones*.85);
    float turf=smoothstep(.55,.70,fbm(o*.10+12.)+.10*(quick-.5)); vec3 grassy=mix(green1,straw,quick*.8)*(.7+.5*rough);
    vec3 wild_=mix(stone,grassy,turf*.75);
    // the causeway and the paved ground: worn slabs of three sizes, laid by eye
    float onRoad=(1.-smoothstep(7.8,8.4,ax))*smoothstep(-130.,-124.,bk+(quick-.5)*6.)*step(bk,-30.), terr=smoothstep(-31.2,-30.8,bk)*(1.-smoothstep(23.6,24.3,bk))*(1.-smoothstep(field.x-3.,field.x+1.,ax+(mid-.5)*9.)); float paved=max(onRoad,terr);
    vec2 pv=p+(vec2(vn(o*.16),vn(o*.16+40.))-.5)*1.5+(vec2(vn(o*.6),vn(o*.6+11.))-.5)*.42; float rw=floor(pv.y/1.15), w_=1.25+1.5*h1(vec2(rw,2.)); vec2 s=vec2(pv.x/w_+h1(vec2(rw,7.)),pv.y/1.15), sid=vec2(floor(s.x),rw), e=vec2(w_*.5,.575)-abs(fract(s)-.5)*vec2(w_,1.15); float ed=min(e.x,e.y)+(quick-.5)*.07, joint=1.-smoothstep(.015,.075,ed), v=h1(sid+11.);
    vec3 slab_=mix(vec3(.150,.153,.160),vec3(.300,.295,.280),v*.75+.25*mid)*(.76+.42*rough); slab_*=1.-.22*smoothstep(.62,.72,fbm(o*.9+33.)); vec3 moss=vec3(.070,.092,.042)*(.6+.8*rough); slab_=mix(slab_,moss,max(joint*.75,smoothstep(.60,.74,fbm(o*.33+81.))*.6)); slab_=mix(slab_,vec3(.36,.35,.33)*(.7+.4*rough),spread*.35*(1.-joint));
    float half_=step(.62,h1(sid+77.)), hx=abs(fract(s.x)-.5)*w_; joint=max(joint,half_*smoothstep(.07,.012,hx+(quick-.5)*.05)); float gone=step(.93,h1(sid+31.)); slab_=mix(slab_,stone*.8,gone);
    col=mix(wild_,slab_,paved);
    // the last of the snow, in the corners the sun never gets to
    float lie=smoothstep(.50,.66,fbm(o*.055+140.)*.62+fbm(o*.6+5.)*.22+.26*smoothstep(field.x*.55,field.x+4.,ax)-.03*paved); float snow=lie*(1.-spread*.8); col=mix(col,vec3(.60,.66,.76)*(.86+.2*rough),snow);
    float wet=smoothstep(-108.,-134.,bk)*(1.-smoothstep(12.,20.,ax)); col*=1.-.4*wet;
    grass=turf*(1.-paved)*(1.-snow)*.55; hollow=mix(.36+.22*(1.-mid)-.12*cob*stones,.20+.16*joint+.14*smoothstep(.6,.75,mid),paved)*(1.-.8*snow)+.36*wet;
    high=mix(.05*quick+.09*cob*stones,.055*(1.-joint)+.02*v-.05*gone,paved)+snow*.07;`,
  moods: [
    // The sun has gone behind the mountain. The snow still has it.
    M({ low: [.86, .50, .34], high: [.060, .125, .235], dark: [.070, .095, .140], horizon: [.46, .36, .35], glow: [1.05, .50, .24], blush: [.24, .080, .070] }, [.220, .235, .275], [0xa9c0e0, 0x4a4a4c, 1.70], [0xffb588, 2.5], [0xa9c0e8, 1.75], { key: [1.35, .86, .62], shade: [.40, .52, .70] }),
    // Blue hour.
    M({ low: [.23, .29, .36], high: [.018, .050, .110], dark: [.024, .044, .076], horizon: [.150, .195, .250], glow: [.40, .27, .22], blush: [.07, .035, .035] }, [.070, .105, .150], [0x7fa0c8, 0x2c323a, 1.30], [0xa4c0ea, 1.35], [0x88a8d6, 1.05], { key: [.46, .56, .72], shade: [.20, .31, .46] }),
    // Night, clear, with a moon on the snow.
    M({ low: [.070, .120, .175], high: [.006, .018, .044], dark: [.010, .021, .038], horizon: [.052, .086, .125], glow: [.26, .34, .42], blush: [.008, .016, .026] }, [.032, .056, .086], [0x7ba0cc, 0x2a3038, 1.6], [0xb8d2f4, 1.9], [0x7fa4d2, 1.3], { key: [.50, .62, .80], shade: [.165, .255, .40] }),
  ],
  async build({ scene, b, look, r, ground, clock, noise, makeLand, makeFarLand, makeWater }) {
    const land = makeLand(b, look, ground.bank, noise), y = land.at, f = b.field, site = new Site(scene, ground.air.uniforms, { snow: SNOW }), sheet = plantSheet(r);
    makeFarLand(scene, land, look, ground);
    makeWater(scene, land, ground, clock, [-18.5, 18.5, -128, EDGE + .4], -.17, { calm: .9, grain: 1.6, tint: [.030, .062, .074] });
    makeWater(scene, land, ground, clock, [-30, 30, 24.4, 150], -.30, { calm: .8, grain: 2.6, tint: [.030, .062, .074] });
    const routes = Object.values(b.routes), clear = (x, z) => routes.reduce((m, rt) => min(m, rt.project(x, z).d - rt.half), 99);

    // ---- the cliffs. Beds of limestone set back one over the other, with buttresses and clefts; flat where a king was cut.
    const rough = (s, h, k) => { const bed = h / 6.1 + 3.4 * f3(s * .024, 3 + k, h * .03, 3), t = bed - floor(bed), step = ease(.80, 1, t); const back = (floor(bed) + step - 1.7) * 1.9 * (.45 + 1.1 * n3(s * .05, bed * .4, k)) + h * .05, butt = 9 * (f3(s * .055 + k * 7, h * .012, 2, 3) - .5), cleft = -4.5 * ease(.10, .0, abs(f3(s * .075 + 20, h * .010, k + 5, 3) - .5)), mid = 2.6 * (f3(s * .20, h * .22, k + 9, 4) - .5), small = .8 * (f3(s * .75, h * .95, k + 14, 3) - .5); return -back + butt + cleft + mid + small; };
    const flat = (wall, s, h, d) => { for (const q of PANELS) if (q.wall === wall) { const e = max(abs(s - q.s) - q.w / 2 - .25, (q.y - .3) - h, h - q.y - q.h - .3); d = mix(rough(q.s, q.y + q.h * .4, wall + 2) + .9, d, ease(0, 1.7, e)); } return d; };
    const seat = q => rough(q.s, q.y + q.h * .4, q.wall + 2) + .9;
    const tall = (s, k) => 31 + 20 * f3(s * .022 + 3, k * 3, 1, 3) - 6 + 7 * (f3(s * .12, k, 4, 2) - .5), rows = 74, up = 58;
    // Above the edge the hill goes on, snow on it, rising away.
    const cap = (h, j) => { const u = (j - up) / (rows - up); return [h + 26 * u ** 1.25, 62 * u ** 1.3]; };
    for (const w of [-1, 1]) { const z0 = BACK - 22, z1 = 78, cols = 300; site.of('limestone').sheet(cols, rows, (i, j) => { const z = z0 + (z1 - z0) * i / cols, end = ease(44, 78, z), H = tall(z, w) * (1 - .55 * end), h0 = min(j, up) / up * H, [h, away] = j > up ? cap(H, j) : [h0, 0], d = flat(w, z, min(h, H), rough(z, min(h, H), w + 2)) + 0, x = foot(f.halfWidth(z), z) + 4 + 26 * end - d * (1 - .85 * ease(0, 14, away)) + away; const hump = away ? 13 * ease(0, 14, away) * (f3(z * .045, away * .05, w + 4, 4) - .42) : 0; return [V(w * x, h + hump - 1.2, z), (.62 + .38 * ease(0, 4, h)) * (.80 + .3 * ease(-3, 2, d + h * .33))]; }, { flip: w < 0 }); }
    // The back wall, with the mouth of the cave in it.
    { const cols = 150, wide = 58; site.of('limestone').sheet(cols, rows, (i, j) => { const x = (i / cols * 2 - 1) * wide, a = arch(x), H = max(a + 12, tall(x, 5) + 10 * ease(34, 4, abs(x))), h0 = a + min(j, up) / up * (H - a), [h, away] = j > up ? cap(H, j) : [h0, 0], lip = ease(6, 0, h - a) * (a > 0 ? 1 : 0), d = mix(flat(0, x, min(h, H), rough(x, min(h, H), 2)), 1.2 + 1.2 * n3(x * .5, h * .5, 3), lip * .8); const hump = away ? 15 * ease(0, 14, away) * (f3(x * .045, away * .05, 9, 4) - .42) : 0; return [V(x, h + hump - (a > 0 ? 0 : 1.2), BACK - 2 + d * (1 - .85 * ease(0, 14, away)) - away), (a > 0 ? 1 - .45 * lip : 1) * (.62 + .38 * ease(0, 4, h))]; }); }
    // The cave itself goes back into the dark.
    site.of('limestone', { snow: 999 }).sheet(64, 40, (i, j) => { const t = i / 64, x0 = (t * 2 - 1) * CAVE.half * 1.02, v = j / 40, n = 1 + .55 * (f3(t * 6, v * 14, 1, 4) - .5) * sat(v * 12), smooth_ = CAVE.high * sat(1 - abs(x0 / 1.02) / CAVE.half) ** .46, X = x0 * (1 - .30 * v) * n, Y = mix(arch(x0 / 1.02), smooth_, sat(v * 9)) * (1 - .35 * v) * n; return [V(X, max(-.4, Y - .1), BACK + .6 - 74 * v), .72 * (1 - ease(0, .52, v)) + .004]; }, { flip: true });
    site.of('basalt').dye(.02).box(0, -2, BACK - 72, 60, 30, 1, { bevel: 0 });

    // ---- the kings
    for (const q of PANELS) { const m = site.of('carved'), d = seat(q); if (q.wall) { const z = q.s; m.at(q.wall * (foot(f.halfWidth(z), z) + 4 - d - .40), q.y - 1.2, z, -q.wall * PI / 2); } else m.at(q.s, q.y - 1.2, BACK - 2 + d + .40, 0); king(m, q.w, q.h, .42, q.kind); }

    // ---- ice and dripstone along the lip of the cave
    for (let i = 0; i < 210; i++) { const x = r(-14.4, 14.4), h = arch(x) + .3, l = r(.4, 1) ** 2 * (i % 3 ? 2.6 : 4.2), w = l * .038 + .025; site.of(i % 3 ? 'ice' : 'limestone', i % 3 ? {} : { snow: 999 }).lathe(x, h, BACK + r(-3.5, 1.8), [[.001, -l], [w * .22, -l * .7], [w * .5, -l * .34], [w * (i % 3 ? 1 : 1.8), 0], [w * 1.3, .9]], 9, { crisp: -1 }); }

    // ---- fallen rock along the foot of the cliffs, and in the river
    for (let i = 0; i < 190; i++) { const w = i % 2 ? 1 : -1, z = r(-146, 60), hw = f.halfWidth(z), s = .35 + 2.6 * r() ** 3.2, x = w * (hw + 1 + s + r() * 8); site.of('limestone', { snow: 4 }).dye(r(.85, 1.1)).rock(x, y(x, z) - .1, z, s * r(.9, 1.4), s * r(.6, 1), s * r(.9, 1.3), i, { detail: s > 1.4 ? 7 : 4 }); }
    for (let i = 0; i < 74; i++) { const w = i % 2 ? 1 : -1, z = i < 60 ? r(-120, -33) : r(28, 60), x = i < 60 ? w * r(9.6, 16.2) : w * 12.6 * (1 - ease(26, 54, z)) + r(-3, 3), s = r(.22, .75); if (clear(x, z) < s + .2) continue; site.of('limestone', { snow: 999 }).dye(.62).rock(x, -.55, z, s * 1.3, s, s * 1.1, i + 300, { detail: 4 }); }

    const block = () => site.of('greyblock', { snow: r() < .22 ? 0 : 999 });
    for (const [x, z, s] of [[-16.4, BACK + 1.6, 2.3], [16.6, BACK + 1.2, 2.6], [-18.6, BACK + 3.4, 1.4], [19.4, BACK + 3.6, 1.7], [-15.2, BACK - 2, 2], [15.4, BACK - 2.4, 2]]) site.of('limestone', { snow: 4 }).rock(x, -.4, z, s * 1.2, s, s, x, { detail: 9 });
    // ---- the causeway's kerb: long stones, some leaning, some in the river
    for (const w of [-1, 1]) for (let z = -124; z < EDGE - .8;) { const l = r(1.1, 2.0); if (r() < .09) { block().dye(.7).at(w * r(9.6, 11), -.75, z + l / 2, r(-1, 1), 1, r(-.3, .3), r(-.4, .4)).box(0, 0, 0, .55, .5, l, { bevel: .05 }); } else block().dye(r(.8, 1.05)).at(w * 8.5, -1.1, z + l / 2, r(-.02, .02), 1, 0, r(-.025, .025)).box(0, 0, 0, .62, 1.1 + r(.16, .30), l - .03, { bevel: .05, foot: .5 }); z += l; }
    // ---- the edge of the paved ground, with a low mouth where each arm of the river goes under
    for (let x = -46; x < 46;) { const l = r(1.2, 2), m = x + l / 2, over = abs(m) > 8 && abs(m) < 17.6; if (over) block().dye(.95).box(m, -.12, EDGE + .15, l - .03, .27, 1.0, { bevel: .05 }); else if (clear(m, EDGE) > .4) block().dye(r(.75, 1)).box(m, -.5, EDGE + .1, l - .03, .60 + r(0, .05), .7, { bevel: .05 }); x += l; }
    for (const w of [-1, 1]) { site.of('basalt').dye(.05).box(w * 12.8, -1.4, EDGE + .5, 9.4, 1.32, .2, { bevel: 0 }); for (let k = 0; k < 4; k++) block().dye(.7).box(w * (9 + k * 2.6), -1.4, EDGE + .1, .42, 1.3, .8, { bevel: .05 }); for (let x = -5; x <= 5; x += 1.45) block().dye(r(.8, 1)).box(w * 12.6 + x, -.5, 24.6, 1.4, .58, .7, { bevel: .05 }); }

    // ---- the shrine: a stepped base, a tall stone with a king on both faces, bowls of fire, and what people have left
    const Z = 20.4; for (let k = 0; k < 3; k++) site.of('greyblock', { snow: 999 }).dye(1.02 - k * .02).box(0, k * .30, Z, 8.4 - k * 1.5, .30, 4.6 - k * 1.05, { bevel: .035, foot: .8 });
    { const w = 2.1, h = 3.5, S = [], n = 18; for (let i = 0; i <= n; i++) { const a = i / n * PI; S.push([cos(a) * w * .56, h - .45 + sin(a) * .62]); } site.of('carved').at(0, .9, Z).slab([[-w * .56, 0], [w * .56, 0], ...S], .26, .52, { back: true }); king(site.of('carved').at(0, .92, Z + .33), w, h - .02, .16, 0, 1.3); king(site.of('carved').at(0, .92, Z - .33, PI), w, h - .02, .16, 0, .8); }
    const give = [[-2.6, .3, 22.42, 'jar'], [-2.2, .3, 22.5, 'jar'], [2.3, .3, 22.45, 'jar'], [-3.7, 0, 23.3, 'store'], [3.6, 0, 23.2, 'store'], [4.4, 0, 22.9, 'store'], [-1.5, .6, 21.9, 'bowl'], [-1.02, .6, 21.94, 'bowl'], [.4, .6, 21.9, 'bowl'], [1.5, .3, 22.42, 'bowl'], [1.05, .6, 21.92, 'jar']]; give.forEach(([x, h, z, k], i) => pot(site, k, x, h, z, k === 'store' ? .9 : 1, r(.8, 1.1), 0, i)); basket(site, -4.7, 0, 23.1, 1, [.42, .10, .06], 1); basket(site, 2.7, 0, 23.5, .9, [.30, .32, .10], 2);

    // ---- the lamps. A stone post and a bronze bowl on three feet, in pairs on the causeway.
    const lampAt = (x, z, h = 1.15) => { const g = max(-.1, y(x, z)); site.of('greyblock', { snow: 999 }).dye(.9).box(x, g - .2, z, .62, .42, .62, { bevel: .04 }); site.of('greyblock', { snow: 999 }).dye(.98).box(x, g + .2, z, .40, h, .40, { bevel: .05, batter: .12 }); const t = g + .2 + h; for (let k = 0; k < 3; k++) { const a = k * 2.094 + .5; site.of('bronze').tube([V(x + cos(a) * .17, t, z + sin(a) * .17), V(x + cos(a) * .13, t + .22, z + sin(a) * .13), V(x + cos(a) * .22, t + .42, z + sin(a) * .22)], .020, 7); } site.of('bronze').lathe(x, t + .26, z, [[.001, 0], [.10, .01], [.22, .07], [.31, .17], [.335, .24], [.315, .24], [.20, .13], [.001, .10]], 24); return [x, t + .46, z]; };
    const L = b.data.lamps, lamps = [], tie = [], rows_ = L.rows.length; for (let row = 0; row < rows_; row++) for (const [road, side] of Object.entries(L.roads)) { const rt = b.routes[road], z = L.rows[row], x = rt.at(rt.project(rt.end.x * .9, z).s).x; for (const s of side ? [side] : [-1, 1]) { const at = lampAt(side ? x + s * (rt.half + 1.1) : s * 7.5, z); lamps.push([...at, .95, side ? 15 : 13]); tie.push([row, road]); } }
    const own = [[-3.08, .6, 19.3], [3.08, .6, 19.3], [-3.08, .6, 21.5], [3.08, .6, 21.5]].map(([x, h, z]) => { site.of('bronze').lathe(x, h, z, [[.001, 0], [.16, 0], [.05, .06], [.045, .55], [.12, .60], [.26, .72], [.28, .78], [.25, .78], [.10, .68], [.001, .66]], 22); return [x, h + .72, z, .7, 11, .95]; });
    for (const x of [-36, -24, 24, 36]) own.push([...lampAt(x, 19.5), .85, 13]);
    const fire = flames(scene, [...lamps, ...own], clock, { tone: [1, .56, .22] }); own.forEach((_, i) => fire.set(lamps.length + i, i < 4 ? .72 : 1));
    // What the lamps do to the people near them: one light to a row, pulled toward the lamps still burning.
    const glow = [...L.rows, 25].map(z => { const p = new T.PointLight(0xffa860, 0, 44, 1.5); p.position.set(0, z > 0 ? 4.4 : 6, z + 1); scene.add(p); return p; });

    // ---- behind: the herders' camp. A shelter of poles and felt, firewood, animals.
    for (const [X, W] of [[-27, 1], [29, -1]]) { const z = 34, P = [[-3, -2], [3, -2], [-3, 2], [3, 2]]; for (const [a, c] of P) beam(site, [X + a, -.3, z + c], [X + a * .96, c < 0 ? 2.5 : 1.7, z + c], .08, .06, 9, .8); for (const c of [-2, 2]) beam(site, [X - 3.4, c < 0 ? 2.5 : 1.7, z + c], [X + 3.4, c < 0 ? 2.52 : 1.72, z + c], .065, .055, 9, .85); for (const [a, c] of P) lashing(site, X + a * .96, (c < 0 ? 2.5 : 1.7) - .06, z + c, .10);
      site.of('cloth', { double: true }).dye(.13, .105, .085).sheet(30, 18, (i, j) => { const u = i / 30, v = j / 18, sag = .26 * sin(u * PI) * sin(v * PI) + .05 * sin(u * 19 + v * 4); return [V(X + (u - .5) * 7.4, mix(2.62, 1.30, v) - sag, z + mix(-2.6, 3.2, v)), .85 + .2 * sin(u * PI)]; }, { flip: true });
      for (let k = 0; k < 16; k++) beam(site, [X - 1.4 + r(-.05, .05), .10 + floor(k / 6) * .17, z - .8 + (k % 6) * .19], [X + .3 + r(-.1, .1), .10 + floor(k / 6) * .17, z - .8 + (k % 6) * .19], .085, .075, 8, r(.6, .9)); sack(site, X + 1.8, 0, z, 1, 1, 1); sack(site, X + 2.3, 0, z + .5, 1, .85, 2); void W; }
    const goats = []; for (let i = 0; i < 15; i++) { const s = i % 2 ? 1 : -1, z = i < 9 ? r(-118, 6) : r(28, 44), x = i < 9 ? s * (f.halfWidth(z) + r(3, 7)) : s * r(21, 36); goats.push([x, y(x, z), z, r(0, 6.3), r(.85, 1.1), r(.55, 1.05)]); }
    await Promise.all([herd(scene, 'goat', goats), herd(scene, 'donkey', [[-20, 0, 30, 1.2, 1, .75], [22, 0, 29, 4.4, .98, .9], [24, 0, 31, 3.6, 1.02, .7]])]);

    // ---- dead grass and reeds along the water
    const tufts = []; for (let i = 0; i < 1500; i++) { const s = i % 2 ? 1 : -1, z = r(-140, 60), x = s * (i % 5 < 3 ? f.halfWidth(z) + r(0, 9) : r(16.4, 18.4)); if (noise(60 + z * .13, 20 + s * 5 + x * .1) < .44) continue; if (arm(x, z) > .25 || i % 5 >= 3 && (z > EDGE - 1 || z < -120)) continue; tufts.push({ x, y: y(x, z) - .03, z, kind: i % 5 < 3 ? 'stubble' : 'reeds', need: -1, s: r(.35, .75) }); }
    const thin = makeGrass(scene, ground, sheet, r, tufts), mat = kitMaterial(sheet, clock, ground.air.uniforms);

    // ---- a little snow in the air
    const N = 900, at = new Float32Array(N * 3), seed = new Float32Array(N); for (let i = 0; i < N; i++) { at[i * 3] = r(-50, 50); at[i * 3 + 1] = r(0, 26); at[i * 3 + 2] = r(-150, 50); seed[i] = r(); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(at, 3)); g.setAttribute('seed', new T.BufferAttribute(seed, 1)); const day = { value: 1 };
    const flakes = new T.Points(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: clock, day }, vertexShader: 'attribute float seed; uniform float t; varying float a; void main(){ vec3 p=position; p.y=mod(p.y-t*(.55+.5*seed),26.); p.x+=sin(t*.5+seed*40.)*1.2; p.z+=cos(t*.37+seed*70.)*1.0; vec4 q=viewMatrix*vec4(p,1.); gl_Position=projectionMatrix*q; float d=-q.z; gl_PointSize=clamp(46./d,1.,5.)*(.6+.8*seed); a=smoothstep(1.5,6.,d)*(1.-smoothstep(60.,130.,d)); }', fragmentShader: 'uniform float day; varying float a; void main(){ float d=length(gl_PointCoord-.5); gl_FragColor=vec4(vec3(.80,.86,.95)*day,a*.6*smoothstep(.5,.15,d)); }' })); flakes.frustumCulled = false; flakes.renderOrder = 4; flakes.name = 'Snow'; scene.add(flakes);

    site.draw(); const now = lamps.map(() => 1), power = [95, 140, 165];
    return { mat, thin, tick(dt) {
      const w = max(0, min(2, b.wave)), strong = power[w]; day.value += ([1, .55, .38][w] - day.value) * min(1, dt);
      lamps.forEach((_, i) => { const [row, road] = tie[i], l = b.lamps?.find(q => q.row === row && q.road === road), want = !l || l.lit ? 1 : 0; now[i] += (want - now[i]) * min(1, dt * (want ? 2.2 : 5)); if (abs(want - now[i]) < .01) now[i] = want; fire.set(i, now[i]); });
      glow.forEach((p, k) => { let n = 0, x = 0; if (k < rows_) { lamps.forEach((l, i) => { if (tie[i][0] === k) { n += now[i]; x += now[i] * l[0]; } }); p.position.x += ((n ? max(-15, min(15, x / n)) : 0) - p.position.x) * min(1, dt * 3); n /= 4; } else n = .8; p.intensity = (k < rows_ ? strong : 62) * n * (.95 + .05 * sin(clock.value * 9 + k * 2)); });
    } };
  },
};
