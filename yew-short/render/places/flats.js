// 1. The Sundering. The harbour at Ur at first light, with the sea come back to it.
// On record: Ur stood by the sea or close to it and had two harbours; quays of burnt brick laid in bitumen; boats of bundled
// reed skinned with bitumen, known from clay models; the ziggurat of Ur-Nammu, 64 by 46 metres, with three stairs that meet;
// flat-roofed houses of mud brick; date palms. Ours: where all of it stands, and the drowned part of the town.
import { Site, V, curve, palms, flames } from '../build.js';
import { basket, beam, house, lashing, merlons, plank, pot, reedBoat, sack } from '../things.js';
import { herd } from '../beasts.js';
import { AT, Kit, kitMaterial, makeGrass, plantSheet } from '../../../../yew/render/plants.js';

const { sin, cos, abs, max, min, floor, PI, hypot } = Math, sat = x => max(0, min(1, x)), ease = (a, b, x) => { const t = sat((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const M = (sky, mist, hemi, sun, fill, ground) => ({ sky, mist, hemi, sun, fill, ground });
const DOCK = { from: 23, to: 39, floor: -1.7, water: -.62 };

export const FLATS = {
  place: 1, wild: 1, sun: [-.25, .27, -1], weather: [.56, 1.25, .75, .9], sheen: .95, calm: .8, wash: [.016, .058, .066],
  finish: { haze: [.0022, 11, .7], glow: .30, shafts: .13, contrast: 1.15, colour: 1.12, dark: [.95, .96, 1.07], light: [1.06, 1.0, .91] },
  // Close to, the quay is brick by brick: each with its own colour, worn corners, and bitumen standing in the joints.
  close: `
    void closeUp(vec2 p,float far,inout vec3 colour,inout vec2 slope,inout float wet,float rise_){
      float on=smoothstep(-9.4,-9.0,p.y)*(1.-smoothstep(38.,41.,p.y))*smoothstep(230.,120.,far); if(on<.01) return; float fine_=smoothstep(120.,35.,far);
      vec2 s=vec2(p.x,p.y+step(.5,fract(floor(p.x/.66)*.5))*.33), g=s/.66, id=floor(g), f=(fract(g)-.5)*.66; float v=hash_(id+3.), w=hash_(id+41.), n1=cloud_(p*9.), n2=cloud_(p*31.+7.), sand=smoothstep(.42,.74,cloud_(p*.55+20.)*.62+cloud_(p*2.7)*.38);
      vec2 e=abs(f)-.315+.020*(n1-.5); float j=smoothstep(-.030,.004,max(e.x,e.y))*(.25+.75*fine_), rim=smoothstep(-.075,-.012,max(e.x,e.y))*(1.-j);
      vec2 out_=vec2(e.x>e.y?sign(f.x):0.,e.x>e.y?0.:sign(f.y)); slope+=on*fine_*(1.-.75*sand)*(out_*rim*.85+(vec2(v,w)-.5)*.16+(vec2(n2,cloud_(p*31.+50.))-.5)*.34);
      vec3 b=mix(vec3(.74,.60,.52),vec3(1.62,1.12,.80),v)*(.80+.42*n1)*(.90+.2*n2); b=mix(b,vec3(.16,.15,.17),j*(1.-.6*sand)); b*=1.+.30*rim*(1.-sand); b=mix(b,vec3(1.18,1.08,.92)*(.86+.28*n2),sand*.62);
      float pud=smoothstep(.60,.70,cloud_(p*.21+4.)*.7+cloud_(p*1.1+9.)*.3)*(1.-smoothstep(-2.,12.,p.y)*.5); wet=max(wet,pud*.95*on); wet=mix(wet,max(pud*.95,.10+.16*w),on); b*=1.-.35*pud; colour*=mix(vec3(1.),b,on); slope*=1.-.8*pud*on;
    }`,
  look: { fog: [150, 900], season: 'september', ground: { green1: [.150, .128, .096], green2: [.100, .090, .070], straw: [.190, .160, .118], soil1: [.105, .088, .068], soil2: [.165, .138, .104], leaf: [.07, .06, .04], mud: [.082, .072, .058], wood: [.10, .088, .068], damp: .47, woods: .99 } },
  bank(x, z, { hw, depth, hill, n }) {
    const sea = ease(0, 1, (-z - depth - 2) / 26), out = ease(0, 1, (abs(x) - hw - 1 - 15 * ease(-34, -52, z) * n(5 + z * .035, x > 0 ? 3 : 9) - 5 * n(9 + z * .11, x > 0 ? 6 : 2)) / 11), dock = ease(DOCK.from - .5, DOCK.from + .1, z) * ease(DOCK.to + .5, DOCK.to - .1, z), town = ease(41, 52, z), lump = n(30 + x * .09, 12 - z * .08);
    const side = out * (.55 + 1.5 * lump * hill * 1.6) * (1 - ease(-60, -150, z) * .55);
    return (side * (1 - sea) - 2.8 * sea) * (1 - dock) * (1 - town) + town * (1.5 + .8 * hill) + dock * DOCK.floor;
  },
  fine: (z, depth) => z < -depth + 2 && z > -depth - 34 || z > 20 && z < 54,
  far(x, z, roll, step) { const inland = step(-150, -60, z + abs(x) * .10); return -3 * (1 - inland) + inland * (1.6 + 5 * roll * step(200, 700, hypot(x, z - 60))) + (1 - inland) * step(.60, .74, roll) * 3.4 * step(900, 300, hypot(x, z)); },
  paint: `
    float ax=abs(p.x), quay=smoothstep(-9.6,-9.1,p.y+(quick-.5)*.4)*step(p.y,40.)*(1.-smoothstep(field.x-1.,field.x+3.,ax+(mid-.5)*6.));
    vec2 q=p+(vec2(fbm(o*.045),fbm(o*.045+50.))-.5)*15.; float rip=sin(q.y*6.2832/.62+vn(o*.35)*6.+sin(q.x*.5)*1.4)*.5+.5, ripOn=smoothstep(.34,.6,fbm(o*.06+20.));
    float a=abs(fbm(vec2(o.x*.050,o.y*.021)+3.)-.5), b_=abs(fbm(vec2(o.x*.13,o.y*.060)+17.)-.5), creek=max(smoothstep(.030,.006,a),.85*smoothstep(.020,.004,b_)*smoothstep(.16,.02,a)), lip=smoothstep(.055,.034,a)*(1.-creek);
    vec3 silt=mix(vec3(.090,.074,.056),vec3(.255,.205,.145),smoothstep(.30,.72,mid*.6+slow*.4))*(.80+.30*quick); silt*=1.-.26*(1.-rip)*ripOn; silt=mix(silt,vec3(.205,.178,.138)*(.8+.4*rough),lip*.7);
    float weed=smoothstep(.55,.70,fbm(o*.16+44.))*smoothstep(.0,.05,a); silt=mix(silt,vec3(.050,.066,.030)*(.7+.7*rough),weed*.34); silt=mix(silt,vec3(.040,.038,.034),creek);
    float shell=step(.955,h1(floor(o*6.5)))*smoothstep(.52,.70,fbm(o*.21+70.)); silt=mix(silt,vec3(.52,.48,.40)*(.6+.5*rough),shell*.5);
    // salt marsh where nobody walks: glasswort in its two colours, green in the hollows and red where the salt dries on it
    float marsh=smoothstep(-6.,9.,ax-mix(field.x,field.y,clamp(-p.y/field.z,0.,1.))+(mid-.5)*22.)*(1.-smoothstep(.0,.03,.03-a))*smoothstep(.30,.46,fbm(o*.085+61.))*smoothstep(-area.x,-area.x-16.,ax); float tuft=smoothstep(.30,.72,fbm(o*1.9+12.));
    vec3 wort=mix(mix(vec3(.072,.088,.040),vec3(.150,.150,.070),quick),mix(vec3(.150,.050,.042),vec3(.230,.105,.062),quick),smoothstep(.40,.66,fbm(o*.17+25.)*.7+fbm(o*.6+5.)*.3)*.85); silt=mix(silt,wort*(.45+.9*tuft),marsh*.88);
    float worn=spread*(.5+.5*quick); silt=mix(silt,silt*.72,worn*.5);
    // the quay: burnt bricks laid flat in bitumen, silted over where no one has swept
    vec2 s=vec2(p.x,p.y+step(.5,fract(floor(p.x/.66)*.5))*.33), id=floor(s/vec2(.66,.66)), f=abs(fract(s/vec2(.66,.66))-.5); float j=smoothstep(.455,.495,max(f.x,f.y)), v=h1(id);
    vec3 brick=mix(vec3(.215,.128,.080),vec3(.345,.215,.135),v)*(.78+.40*rough); brick=mix(brick,vec3(.035,.030,.027),j*.5); float over=smoothstep(.50,.72,mid*.7+quick*.4+.25*smoothstep(-5.,-9.,p.y)); brick=mix(brick,vec3(.135,.115,.088)*(.8+.4*quick),over*.8);
    float kerb=smoothstep(.75,.6,abs(p.y+8.6)); brick=mix(brick,vec3(.30,.20,.135)*(.7+.5*rough)*(1.-.5*step(.44,abs(fract(p.x/1.3)-.5))),kerb*step(-9.4,p.y));
    float town=smoothstep(41.,46.,p.y); vec3 street=mix(vec3(.235,.185,.125),vec3(.330,.265,.185),quick)*(.8+.35*rough);
    col=mix(silt,brick,quay); col=mix(col,street,town); grass=max(weed*.18,marsh*.75)*(1.-quay)*(1.-town); hollow=mix(.44+.50*creek-.16*lip-.10*ripOn*rip+.10*(1.-mid),.18+.08*j,quay); hollow=mix(hollow,.15,town);
    high=mix(.16*tuft*marsh+.05*rip*ripOn+.10*lip-.20*creek+.05*quick,.10-.02*j+.015*v,quay)+.03*shell;`,
  moods: [
    // The first of the sun. Rose and slate.
    M({ low: [.82, .42, .34], high: [.085, .13, .29], dark: [.085, .085, .165], horizon: [.60, .36, .34], glow: [1.10, .47, .18], blush: [.22, .070, .065] },
      [.36, .265, .295], [0xb9c4e8, 0x6a5c50, 1.8], [0xffa873, 3.1], [0xb7c4ee, 2.2], { key: [2.05, 1.12, .70], shade: [.52, .57, .80] }),
    // It comes up out of the water.
    M({ low: [1.0, .62, .34], high: [.13, .19, .33], dark: [.13, .11, .16], horizon: [.62, .43, .34], glow: [1.05, .56, .22], blush: [.20, .075, .05] },
      [.44, .335, .30], [0xd6d6ea, 0x77675a, 1.75], [0xffcb98, 3.1], [0xe8e2ee, 2.3], { key: [2.35, 1.50, .92], shade: [.60, .66, .86] }),
    // A clean cold morning, the flats like pewter.
    M({ low: [.60, .55, .46], high: [.12, .23, .38], dark: [.30, .34, .40], horizon: [.44, .43, .41], glow: [.62, .52, .34], blush: [.05, .035, .025] },
      [.375, .375, .375], [0xe0e8f2, 0x80735f, 1.85], [0xfff0d8, 2.7], [0xf6f2ee, 2.7], { key: [2.10, 1.72, 1.28], shade: [.68, .77, .92] }),
  ],
  async build({ scene, b, look, r, ground, clock, noise, makeLand, makeFarLand, makeWater, fx }) {
    const land = makeLand(b, look, ground.bank, noise), y = land.at, f = b.field, site = new Site(scene, ground.air.uniforms), sheet = plantSheet(r), mat = kitMaterial(sheet, clock, ground.air.uniforms), kit = new Kit();
    makeFarLand(scene, land, look, ground);
    const up = { value: 0 }; makeWater(scene, land, ground, clock, [-1250, 1250, -1330, -120], -.42, { calm: 1.1, grain: 6, tint: [.014, .052, .062], up });
    makeWater(scene, land, ground, clock, [-900, 900, DOCK.from - .4, DOCK.to + .4], DOCK.water, { calm: .45, grain: 2.6, tint: [.030, .046, .040] });
    const routes = Object.values(b.routes), clear = (x, z) => routes.reduce((m, rt) => min(m, rt.project(x, z).d - rt.half), 99);

    // ---- the dock: brick walls, mooring posts, steps down
    for (const [z, s] of [[DOCK.from, 1], [DOCK.to, -1]]) for (let x = -84; x < 84; x += 12) { if (s < 0 && abs(x + 6) > 80) continue; site.of('burnt').box(x + 6, -2.2, z - s * .55, 12, 2.36, 1.3, { bevel: .03, foot: .5 }); site.of('ashlar').dye(.74, .66, .55).box(x + 6, .10, z - s * .55, 12, .16, 1.42, { bevel: .03 }); }
    for (let x = -57; x < 60; x += 9.5) { const X = x + r(-1, 1); if (abs(X) < 3) continue; beam(site, [X, -1.8, DOCK.from + .42], [X + r(-.05, .05), 1.15, DOCK.from + .42], .16, .14, 12, .85); lashing(site, X, .86, DOCK.from + .42, .165, 'y', 4); }
    // ---- the edge of the quay: worn stone coping, a drop to the mud, steps down, posts to tie up to
    for (let x = -112; x < 112;) { const w = r(1.1, 1.9), step_ = abs(((x + 300) % 34) - 17) < 1.9; if (!step_) { site.of('ashlar').dye(r(.62, .86), r(.56, .72), r(.46, .58)).at(x + w / 2, -.32, -9.25 + r(-.03, .03), r(-.012, .012), 1, r(-.012, .012), r(-.012, .012)).box(0, 0, 0, w - .035, .46 + r(-.03, .03), .92, { bevel: .05, foot: .55 }); } else for (let k = 0; k < 3; k++) site.of('ashlar').dye(.62, .55, .46).box(x + w / 2, -.34, -9.35 - k * .42, w - .02, .34 - k * .11, .44, { bevel: .03, foot: .6 }); x += w; }
    for (let x = -106; x < 108; x += 17) { const X = x + r(-2, 2); if (clear(X, -9) < .8) continue; beam(site, [X, -.5, -8.2], [X + r(-.05, .05), 1.05, -8.2], .19, .16, 12, .85); for (let q = 0; q < 2; q++) lashing(site, X, .62 + q * .16, -8.2, .185, 'y', 4); site.of('reed').dye(.75, .65, .45).tube(curve([[X, .66, -8.2], [X + r(.3, .8), .2, -9.4], [X + r(.6, 1.6), -.02, -10.6], [X + r(1.4, 3), .03, -12.4]], 16), .035, 7); }
    // ---- what a harbour leaves lying about: boats turned over to dry, nets on poles, coils, jars, bales
    for (const [x, z, a] of [[-61, -2, .5], [-66, 8, 1.2], [63, 0, -.4], [69, 11, 2.0]]) reedBoat(site, x, y(x, z) - .1, z, a, .92, { mast: false, load: 0 });
    for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const x = s * (57 + i * 3.1), z = 15 + (i % 2) * 2.4, h = r(1.9, 2.3), g = y(x, z); beam(site, [x, g - .1, z], [x + r(-.1, .1), g + h, z], .05, .04, 7, .7); beam(site, [x + 2.6, g - .1, z + .3], [x + 2.6, g + h, z + .3], .05, .04, 7, .7); for (let q = 0; q < 9; q++) { const u = q / 8; site.of('reed').dye(.55, .55, .5).tube(curve([[x + u * 2.6, g + h - .1 - .5 * sin(u * PI) * .5, z + u * .3], [x + u * 2.6 + .06, g + h * .45, z + u * .3 + .1], [x + u * 2.6, g + .25 + .1 * sin(q * 2), z + u * .3 + .05]], 6), .012, 4); } for (let q = 0; q < 5; q++) { const Y = g + .4 + q * .36; site.of('reed').dye(.55, .55, .5).tube(curve([[x, Y + .1, z], [x + 1.3, Y - .15, z + .25], [x + 2.6, Y + .1, z + .3]], 8), .012, 4); } }
    for (let i = 0; i < 34; i++) { const s = i % 2 ? 1 : -1, x = s * r(47, 74), z = r(-6, 20), g = y(x, z); if (g > .5) continue; [() => pot(site, 'store', x, g, z, r(.85, 1.1), r(.8, 1.1), 0, i), () => basket(site, x, g, z, r(1, 1.4), [.42, .32, .17], i), () => sack(site, x, g, z, r(1, 1.3), r(.8, 1.05), i), () => pot(site, 'jar', x, g, z, r(1, 1.3), r(.85, 1.1), 0, i)][i % 4](); }
    // ---- the last boat, the plank to it, and what is still to go aboard
    const boat = { z: DOCK.from + 2.15, y: DOCK.water - .12 }; reedBoat(site, 0, boat.y, boat.z, 0, 1.12);
    plank(site, [.9, .16, DOCK.from - .7], [.8, .28, DOCK.from + 1.6], .85, .07); for (let k = 0; k < 6; k++) { const u = (k + .5) / 6; site.of('timber').dye(.8).box(.9 - u * .1, .235 + u * .11, DOCK.from - .7 + u * 2.3, .85, .035, .06, { bevel: .008 }); }
    site.of('reed').dye(.8, .7, .5).tube(curve([[-5.7, 1.9, boat.z], [-6.6, .7, boat.z - 1.2], [-7.4, .92, DOCK.from + .42]], 14), .028, 7); site.of('reed').dye(.8, .7, .5).tube(curve([[5.8, 1.9, boat.z], [6.7, .7, boat.z - 1.2], [7.4, .92, DOCK.from + .42]], 14), .028, 7);
    const cargo = [[-3.4, 20.6], [-4.3, 20.2], [-3.9, 21.4], [3.2, 20.9], [4.1, 20.4], [4.0, 21.5], [5.0, 21.1], [-5.3, 21.1], [-6.2, 20.4], [6.4, 20.6], [7.2, 21.3], [-7.1, 21.4]]; cargo.forEach(([x, z], i) => (i % 4 === 3 ? basket(site, x, 0, z, 1.15, i % 8 === 3 ? [.62, .44, .20] : [.30, .12, .06], i) : i % 3 === 1 ? sack(site, x, 0, z, 1.1, r(.8, 1.05), i) : pot(site, 'store', x, 0, z, r(.82, 1), r(.85, 1.1), 0, i)));
    for (const [x, z] of [[-4.8, 19.4], [5.6, 19.6], [2.5, 21.9]]) for (let k = 0; k < 3; k++) pot(site, 'jar', x + k * .4, 0, z + (k % 2) * .3, 1.05, r(.85, 1.1), 0, k * 2);
    // tablets in a tray, drying
    site.of('timber').box(-2.3, 0, 21.2, 1.1, .12, .7, { bevel: .015 }); for (let i = 0; i < 8; i++) site.of('clayjar').dye(1.05).box(-2.68 + (i % 4) * .25, .12, 21.05 + floor(i / 4) * .3, .19, .05, .25, { bevel: .018, yaw: r(-.1, .1) });

    // ---- other boats: two in the dock, two left lying on the flats
    reedBoat(site, 34, DOCK.water - .12, DOCK.to - 2.6, PI + .04, 1, { load: .3 }); reedBoat(site, -38, DOCK.water - .12, DOCK.to - 2.8, .05, .94, { mast: false, load: .6 });
    for (const [x, z, a, s] of [[-72, -52, .9, 1], [77, -92, 2.3, 1.05], [-81, -118, 2.0, .9]]) reedBoat(site, x, y(x, z) - .28, z, a, s, { house: s > .95, load: 0, mast: s === 1 });

    // ---- the drowned town: walls of houses the sea has been through, standing out on both sides of the flats
    const ruin = (x, z, w, d, yaw) => { const c = cos(yaw), s = sin(yaw), g = y(x, z) - .5; for (const [a, q, l, t] of [[0, d / 2, w, 0], [0, -d / 2, w, 0], [w / 2, 0, d, 1], [-w / 2, 0, d, 1]]) { // each wall is one ragged piece, highest at the corners where it was bonded
        const top = [], n = Math.ceil(l / .22), gap = r(-.3, .3); for (let k = 0; k <= n; k++) { const u = k / n - .5; top.push([u * l, max(.3, (abs(u - gap) < .09 && !t ? .35 : Math.round((1.15 + 2.1 * ease(.25, .75, noise(x * .37 + k * .075, z * .3 + t * 9)) + .7 * ease(.55, 1, abs(u * 2))) / .17) * .17) + .05 * noise(k * .9, x + a))]); }
        site.of('mudbrick').dye(.68).at(x + a * c + q * s, g, z - a * s + q * c, yaw + (t ? PI / 2 : 0)).slab([[-l / 2, 0], [l / 2, 0], ...top.reverse()], .31, .62, { back: true }); } for (let k = 0; k < 7; k++) { const X = x + r(-w, w) * .6, Z = z + r(-d, d) * .6; site.of('mudbrick').dye(.55).at(X, y(X, Z) - .08, Z, r(0, 6), 1, r(-.2, .2), r(-.2, .2)).box(0, 0, 0, r(.4, .9), r(.25, .5), r(.3, .7), { bevel: .08 }); } };
    for (let z = -136; z < -14; z += 13.5) for (const s of [-1, 1]) { const x = s * (f.halfWidth(z) + r(7, 15)); if (hypot(x + 72, z + 52) < 13 || hypot(x - 77, z + 92) < 13 || hypot(x + 81, z + 118) < 11) continue; ruin(x, z + r(-2, 2), r(5, 8), r(4.5, 7), r(-.25, .25)); }
    // ---- fish weirs of woven stakes, V-shaped, open to the sea; and the posts of a jetty that is gone
    const weir = (x, z, a, l) => { for (const s of [-1, 1]) { const P = u => { const X = s * u * .62, Z = u * .8; return [x + X * cos(a) + Z * sin(a), z - X * sin(a) + Z * cos(a)]; }, n = Math.round(l / .85); for (let k = 0; k <= n; k++) { const [X, Z] = P(1.2 + k * .85); if (clear(X, Z) < .3) continue; const h = r(.75, 1.25); beam(site, [X, -.4, Z], [X + r(-.09, .09), h, Z + r(-.09, .09)], .045, .035, 6, r(.55, .8)); if (k < n && r() < .9) { const [X2, Z2] = P(2.05 + k * .85); for (let q = 0; q < 6; q++) if (.14 + q * .13 < h - .06 && r() < .92) site.of('timber').dye(r(.5, .85)).tube([V(X, .10 + q * .13, Z), V((X + X2) / 2 + (q % 2 ? .05 : -.05), .11 + q * .13, (Z + Z2) / 2 + (q % 2 ? .05 : -.05)), V(X2, .10 + q * .13, Z2)], .019, 5, { cap: false }); } } } };
    for (const [x, z, a, l] of [[-19, -72, .15, 9], [24, -104, -.1, 10], [-15, -118, .3, 8], [27, -58, -.3, 8], [-58, -88, .4, 8], [66, -40, -.4, 7]]) weir(x, z, a, l);
    for (let i = 0; i < 26; i++) { const x = 17 + (i % 2) * 2.6 + r(-.1, .1), z = -13 - floor(i / 2) * 3.4; if (clear(x, z) < .5) continue; const h = r(.5, 1.9) * (i % 5 ? 1 : .4); beam(site, [x, -.5, z], [x + r(-.14, .14), h, z + r(-.14, .14)], .15, .12, 10, .6); if (i % 7 === 2 && r() < .8) lashing(site, x, h - .3, z, .15, 'y', 3); }
    for (let i = 0; i < 4; i++) plank(site, [17 + r(0, .3), r(.02, .3), -14 - i * 11], [19.8, r(.02, .5), -13.6 - i * 11 + r(-.4, .4)], .26, .06, .7);

    // ---- Ur behind: a street of houses, the wall of the sacred ground, and the ziggurat
    const lots = []; for (let k = 0; k < 700 && lots.length < 74; k++) { const x = r(-135, 135), z = r(47, 104), w = r(7, 12), d = r(7, 11), e = max(w, d); if (abs(x + 14) < 6 + w / 2 || lots.some(([a, c, q]) => hypot(a - x, c - z) < (q + e) * .56)) continue; lots.push([x, z, e]); house(site, r, x, max(0, y(x, z)) - .15, z, w, d, r(3.2, 4.4) * (r() < .22 ? 1.7 : 1), r(-.07, .07), r(.82, 1.12), { door: z < 70 ? -1 : 1, plaster: r() < .3, shade: r() < .4 }); }
    { const X = -14, Z = 158, W = 62, D = 43, g = 1.6, tier = (w, d, h, y0, n) => { site.of('burnt').at(X, g, Z).box(0, y0, 0, w, h, d, { bevel: .15, batter: .075, foot: .7, high: 3 }); const lean = .075; for (const s of [-1, 1]) { for (let k = 0; k < n; k++) { const u = (k + .5) / n - .5; site.of('burnt').at(X, g, Z).box(u * w * .96, y0, s * (d / 2 - .1), w / n * .5, h - .4, 1.5, { bevel: .08, batter: 0, foot: .7, high: 3 }); } for (let k = 0, m = Math.round(n * d / w); k < m; k++) { const u = (k + .5) / m - .5; site.of('burnt').at(X, g, Z).box(s * (w / 2 - .1), y0, u * d * .94, 1.5, h - .4, d / m * .5, { bevel: .08, foot: .7, high: 3 }); } } merlons(site, 'burnt', X - w * .455, Z - d * .455, X + w * .455, Z - d * .455, g + y0 + h, { gap: 3.4, s: .9 }); };
      tier(W, D, 11, 0, 15); tier(W * .60, D * .60, 6, 11, 9); tier(W * .36, D * .36, 4, 17, 5); site.of('glaze').dye(.5, .62, 1.5).at(X, g, Z).box(0, 21, 0, 13, 6.4, 9.6, { bevel: .1 }); for (let k = -2; k <= 2; k++) site.of('glaze').dye(.5, .62, 1.5).at(X, g, Z).box(k * 2.7, 21, -4.9, 1.2, 6.2, .7, { bevel: .05 }); site.of('basalt').at(X, g, Z).box(0, 21, -4.82, 1.5, 3.6, .2, { bevel: 0 }); merlons(site, 'plaster', X - 6.2, Z - 4.7, X + 6.2, Z - 4.7, g + 27.4, { gap: 1.7, s: .7 });
      // three stairs of a hundred steps, meeting at the gate
      const steps = 50; for (let i = 0; i < steps; i++) { const u = (i + .5) / steps, h = 11 * (i + 1) / steps; site.of('burnt').at(X, g, Z).box(0, 0, -D / 2 - 26 * (1 - u) + 1, 5.4, h, 26 / steps + .02, { bevel: .015, foot: .8 }); for (const s of [-1, 1]) site.of('burnt').at(X, g, Z).box(s * (4.2 + 23 * (1 - u)), 0, -D / 2 - 1.7, 23 / steps + .02, h, 3.4, { bevel: .015, foot: .8 }); }
      for (const s of [-1, 1]) { site.of('burnt').at(X, g, Z).box(s * 4.0, 0, -D / 2 - 2.2, 3, 12.6, 5.4, { bevel: .08, batter: .02 }); merlons(site, 'burnt', X + s * 4 - 1.5, Z - D / 2 - 4.7, X + s * 4 + 1.5, Z - D / 2 - 4.7, g + 12.6, { gap: 1.5, s: .6 }); } }
    // ---- palms: along the far bank of the dock, among the houses, a few on the drowned side
    const grove = []; for (let i = 0; i < 36; i++) { const x = r(-120, 120), z = r(40.8, 44.5); if (abs(x + 14) > 5) grove.push([x, y(x, z), z, r(.85, 1.25)]); } for (let i = 0; i < 26; i++) { const x = r(-130, 130), z = r(50, 120); if (!lots.some(([a, c, e]) => hypot(a - x, c - z) < e * .6)) grove.push([x, y(x, z), z, r(.9, 1.35)]); } for (let i = 0; i < 15; i++) { const s = i % 3 ? 1 : -1, z = r(-122, 14), x = s * (f.halfWidth(z) + r(16, 30)); grove.push([x, y(x, z), z, r(.7, 1.1)]); }
    palms(site, grove, clock);
    // ---- reed and sedge along the edges of the mud
    const tufts = [], add = (kind, x, z, need, s) => { const h = y(x, z); if (h > -1) tufts.push({ x, y: max(-.5, h) - .03, z, kind, need, s }); };
    for (let i = 0; i < 2600; i++) { const s = i % 2 ? 1 : -1, z = r(-146, 16), cl = noise(60 + z * .11, 20 + s * 5), x = s * (f.halfWidth(z) + r(1.5, 26)); if (cl > .47) add('reeds', x, z, -1, r(.55, 1.05)); else if (i % 3 === 0) add('stubble', x, z, -1, r(.3, .6)); }
    for (let i = 0; i < 900; i++) { const x = r(-140, 140), z = r(39.6, 43); if (abs(x + 14) > 5) add('reeds', x, z, -1, r(.45, .8)); }
    const thin = makeGrass(scene, ground, sheet, r, tufts);

    // ---- lamps on the quay, still burning
    const lamps = []; for (let x = -52; x <= 52; x += 13) { const X = x + (abs(x) < 1 ? 9.5 : 0), Z = 20.4; beam(site, [X, 0, Z], [X, 2.35, Z], .06, .045, 8, .8); site.of('bronze').lathe(X, 2.33, Z, [[.02, 0], [.07, .03], [.20, .12], [.225, .17], [.205, .17], [.10, .08], [.001, .07]], 18); lamps.push([X, 2.50, Z, .62, 13]); }
    const fire = flames(scene, lamps, clock, { tone: [1, .55, .22] });
    // ---- herons on the wet edges, donkeys that brought the last loads down, goats nobody has caught
    const wade = []; for (let i = 0; i < 16; i++) { const s = i % 2 ? 1 : -1, z = r(-104, -22), x = s * (f.halfWidth(z) - r(-7, 5)); wade.push([x, max(-.05, y(x, z)) - .04, z, r(0, 6.3), r(.85, 1.1), r(.85, 1.05)]); }
    await Promise.all([herd(scene, 'heron', wade),
      herd(scene, 'donkey', [[17.5, 0, 19.2, 2.5, 1, .95], [19.6, 0, 20.4, 2.9, .96, .8], [-25, 0, 20.6, -.9, 1.02, .9], [-16.5, y(-16.5, 47), 47, .3, 1, .85], [30, y(30, 45.5), 45.5, 1.7, .97, .95]]),
      herd(scene, 'goat', [[-11.6, y(-11.6, 46), 46, 1, 1, 1], [-9.8, y(-9.8, 47.2), 47.2, 2.4, .9, .8], [-13, y(-13, 49), 49, 4, .95, .95], [38, 0, 20.8, 4.4, 1, .9], [39.4, 0, 19.7, 5.3, .85, 1]])]);
    site.draw(); if (kit.count) kit.draw(scene, 'Odds and ends', mat);
    let was = -1; void AT; void fx;
    return { mat, thin, tick(dt) { const t = b.tide ? b.tide.level : 0; up.value += (t * .30 - up.value) * min(1, dt * 2); const day = b.wave < 1 ? 1 : b.wave < 2 ? .75 : .4; if (day !== was) { was = day; lamps.forEach((_, i) => fire.set(i, day)); } } };
  },
};
