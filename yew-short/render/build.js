// What the five places are built with: stuffs (stone, brick, glaze, bronze, reed) that are worked out in the shader and
// so stay sharp however close the camera comes, and the shapes that are cut from them. Nothing here is a picture file.
import * as T from '../../../yew/three.module.min.js';
import { AIR } from '../../../yew/render/wind.js';

const { sin, cos, abs, max, min, floor, round, PI, hypot, atan2, sqrt, sign } = Math;
export const V = (x, y, z) => new T.Vector3(x, y, z), C = (r, g, b) => new T.Color(r, g, b), sat = x => max(0, min(1, x)), ease = (a, b, x) => { const t = sat((x - a) / (b - a)); return t * t * (3 - 2 * t); }, mix = (a, b, u) => a + (b - a) * u;

// ---------------------------------------------------------------- noise for the shapes, the same each time
const fr = x => x - floor(x), h3 = (x, y, z) => fr(sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453);
export function n3(x, y, z) {
  const i = floor(x), j = floor(y), k = floor(z); let u = x - i, v = y - j, w = z - k; u *= u * (3 - 2 * u); v *= v * (3 - 2 * v); w *= w * (3 - 2 * w);
  const L = (a, b) => mix(h3(i, j + a, k + b), h3(i + 1, j + a, k + b), u), q = b => mix(L(0, b), L(1, b), v);
  return mix(q(0), q(1), w);
}
export const f3 = (x, y, z, n = 4) => { let s = 0, a = .5, t = 0; for (let i = 0; i < n; i++) { s += a * n3(x, y, z); t += a; x = x * 2.03 + 7.1; y = y * 2.03 + 3.3; z = z * 2.03 + 1.7; a *= .5; } return s / t; };

// ---------------------------------------------------------------- the stuffs
// Each returns colour, height for the relief, roughness and metal at a point. p: metres in the world. q: metres along
// the face (across, up). tint comes from the shape. up: how far the face looks at the sky.
const STUFF = {
  // Mud brick, eight centimetres to a course, with mud plaster still on in places and rain runs down it.
  mudbrick: `float row=floor(q.y/.125), off=mod(row,2.)*.5; vec2 b=vec2(q.x/.38+off,q.y/.125), id=vec2(floor(b.x),row), e=abs(fract(b)-.5)*vec2(.38,.125); vec2 g=vec2(.19,.0625)-e;
    float wear=N(p*1.7), joint=1.-smoothstep(.004,.017,min(g.x,g.y)+(N(p*31.)-.5)*.012), v=mix(.5,H2(id),fade); joint*=fade;
    c=mix(vec3(.285,.215,.140),vec3(.385,.305,.210),v)*(.80+.40*N(p*19.)); c*=1.-.45*joint; h=(1.-joint)*.010+.006*N(p*40.)+.004*v;
    float coat=smoothstep(.50,.57,F(p*.55+3.)+.10*(wear-.5)); vec3 mud=vec3(.415,.335,.235)*(.86+.26*N(p*7.)); c=mix(c,mud,coat*.92); h=mix(h,.016+.004*N(p*14.),coat);
    float run=smoothstep(.62,.9,N(vec3(q.x*3.4,q.y*.22,1.)))*(1.-up); c*=1.-.28*run; rough=.93;`,
  // Burnt brick laid in bitumen, as the quay at Ur was.
  burnt: `float row=floor(q.y/.10), off=mod(row,2.)*.5; vec2 b=vec2(q.x/.30+off,q.y/.10), id=vec2(floor(b.x),row), e=abs(fract(b)-.5)*vec2(.30,.10), g=vec2(.15,.05)-e; float joint=1.-smoothstep(.003,.012,min(g.x,g.y)+(N(p*37.)-.5)*.008), v=mix(.5,H2(id),fade); joint*=fade;
    c=mix(vec3(.225,.135,.085),vec3(.350,.235,.155),v)*(.76+.46*N(p*23.)); c=mix(c,vec3(.030,.025,.022),joint*.92); h=(1.-joint)*.009+.005*N(p*44.); rough=mix(.88,.45,joint);
    float weed=smoothstep(1.2,.1,p.y+.5*N(p*2.))*smoothstep(.4,.7,N(p*5.)); c=mix(c,vec3(.050,.068,.030),weed*.7); rough=mix(rough,.5,weed);`,
  // Lime plaster over brick, cracked and patched.
  plaster: `float a=F(p*.8), k=F(p*6.); c=vec3(.66,.60,.49)*(.84+.24*a+.10*k); float cr=1.-smoothstep(.0,.018,abs(F(p*1.9+11.)-.5)); c*=1.-.30*cr*step(.5,a); h=.006*k-.004*cr; float run=smoothstep(.58,.92,N(vec3(q.x*2.6,q.y*.16,4.)))*(1.-up); c=mix(c,vec3(.36,.29,.20),run*.45+.35*smoothstep(1.,.0,p.y)); rough=.9;`,
  // Grey limestone in thick beds, frost-split, lichen on it, and snow where it lies flat enough and high enough to hold it.
  limestone: `float a=F(p*.55), k=F(p*3.4), g=N(p*17.), bend_=p.y+F(p*.11)*6.+.5*N(p*.9), bed=bend_*.62, v=H2(vec2(floor(bed),3.)), in_=fract(bed), fine=N(vec3(bend_*6.,p.x*.10,p.z*.10)), here=smoothstep(.40,.62,N(vec3(p.x*.21,bend_*.3,p.z*.21)+5.));
    c=mix(vec3(.170,.176,.186),vec3(.360,.358,.348),clamp(v*.30+a*.75+.25*(fine-.5),0.,1.))*(.66+.46*k+.16*g); float gap=smoothstep(.055,.0,min(in_,1.-in_)+(k-.5)*.10)*here; c*=1.-.50*gap; c=mix(c,vec3(.34,.275,.205)*(.7+.5*k),smoothstep(.60,.80,F(p*vec3(.35,.16,.35)+31.))*(1.-up)*.45);
    float cr=smoothstep(.022,.0,abs(F(vec3(p.x*.62,p.y*.17,p.z*.62)+7.)-.5))*smoothstep(.45,.62,N(p*.37+3.)); c*=1.-.55*cr; h=-.05*gap+.055*k+.05*a+.016*fine+.006*g-.05*cr;
    float lic=smoothstep(.62,.72,F(p*2.6+20.))*(.4+.6*up); c=mix(c,vec3(.29,.27,.15),lic*.38); float damp_=smoothstep(.60,.85,N(vec3(q.x*.9,p.y*.07,2.)))*(1.-up); c*=1.-.5*damp_; rough=mix(.92,.36,damp_);
    float snow=smoothstep(.52,.68,up+.20*(a-.5)+.12*(k-.5))*smoothstep(snowline-1.5,snowline+4.,p.y+3.*(a-.5)); c=mix(c,vec3(.80,.85,.95)*(.90+.12*N(p*9.)),snow); h=mix(h,.05*F(p*1.2)+.01*N(p*22.),snow); rough=mix(rough,.68,snow);`,
  // Dressed grey stone, big blocks with fine joints.
  greyblock: `float row=floor(q.y/.62), off=H2(vec2(row,7.)); vec2 b=vec2(q.x/1.25+off,q.y/.62), id=vec2(floor(b.x),row), e=vec2(.625,.31)-abs(fract(b)-.5)*vec2(1.25,.62); float ed=min(e.x,e.y), joint=1.-smoothstep(.004,.022,ed+(N(p*23.)-.5)*.016), v=mix(.5,H2(id),fade), k=F(p*7.); joint*=fade;
    c=mix(vec3(.200,.205,.212),vec3(.335,.335,.325),v*.7+.3*N(p*1.4))*(.76+.44*k); c*=1.-.62*joint; h=.014*smoothstep(.0,.06,ed)+.012*k; float moss=smoothstep(.56,.70,F(p*1.6+4.))*(.35+.65*up); c=mix(c,vec3(.085,.105,.050),moss*.55);
    float snow=smoothstep(.72,.9,up+.3*(F(p*1.1)-.5))*step(snowline,40.); c=mix(c,vec3(.80,.85,.95),snow*.9); h=mix(h,.03*k,snow); rough=.86;`,
  // One face of the grey cliff, dressed flat for a carving a very long time ago.
  carved: `float a=F(p*.9), k=F(p*6.); c=mix(vec3(.215,.215,.212),vec3(.365,.355,.330),a)*(.80+.36*k); float run=smoothstep(.55,.85,N(vec3(q.x*2.1,q.y*.12,6.)))*(1.-up); c*=1.-.42*run; float lic=smoothstep(.60,.72,F(p*3.1+9.)); c=mix(c,vec3(.27,.255,.14),lic*.30); h=.004*k+.003*N(p*42.); rough=mix(.9,.45,run*.6);`,
  // Cypress: close dark leaf in upright locks.
  leaf: `float a=N(vec3(p.x*7.,p.y*2.1,p.z*7.)), g=N(p*26.), d=N(p*61.); c=mix(vec3(.012,.026,.012),vec3(.075,.120,.040),a*.65+g*.35)*(.55+.7*d); h=.05*a+.03*g+.012*d; rough=.95;`,
  ice: `float a=F(p*2.2), k=N(p*15.); c=mix(vec3(.36,.47,.58),vec3(.72,.80,.88),a)*(.9+.15*k); h=.006*k; rough=.16+.2*k;`,
  // Red sandstone: beds of rose, rust and cream that lean across each other, pitted by the wind.
  sandstone: `float a=F(p*.20), k=F(p*3.6), bend_=p.y+1.6*a+.10*p.x*.4+.22*N(p*.8); float bed=bend_*2.3, fine=bend_*17., v=H2(vec2(floor(bed),5.)), v2=mix(.5,N(vec3(fine,3.,1.)),fade);
    c=mix(vec3(.330,.125,.070),vec3(.500,.235,.130),v*.55+.45*a); c=mix(c,vec3(.60,.41,.27),smoothstep(.66,.9,N(vec3(bend_*.55,9.,p.x*.02)))*.70); c*=.84+.18*v2+.34*(k-.5)+.16*(N(p*15.)-.5); float ln=1.-smoothstep(.13,.0,min(fract(bed),1.-fract(bed))+.10*(k-.5))*smoothstep(.42,.66,N(vec3(p.x*.23,bend_*.5,p.z*.23))); c*=.66+.34*ln;
    float pit=smoothstep(.60,.72,F(p*vec3(1.5,2.2,1.5)+13.))*(1.-dressed); c*=1.-.50*pit; float varnish=smoothstep(.50,.74,F(p*vec3(.45,.10,.45)+30.))*(1.-up)*(1.-.75*dressed); c=mix(c,vec3(.115,.055,.040),varnish*.62);
    h=(.030*ln*(1.-dressed)+.010*v2*(1.-.7*dressed)+.075*k*(1.-.8*dressed)-.055*pit)+.004*N(p*48.); rough=.93; float sand_=smoothstep(.70,.95,up)*(1.-dressed); c=mix(c,vec3(.60,.36,.20)*(.9+.2*N(p*20.)),sand_*.7);`,
  // The same stone, worked smooth with a chisel. The strokes lean one way, then the other.
  chiselled: `float a=F(p*.20), bend_=p.y+1.6*a+.10*p.x*.4; float v=H2(vec2(floor(bend_*2.3),5.)), v2=N(vec3(bend_*17.,3.,1.)); c=mix(vec3(.430,.200,.115),vec3(.560,.310,.180),v*.6+.4*a)*(.86+.16*v2+.12*N(p*9.));
    float band=floor(q.y/.34), dir=mod(band,2.)*2.-1., st=sin((q.x*dir+q.y*1.25)*95.+N(p*6.)*5.); h=.0016*st+.002*v2; c*=.965+.035*st; float wash=smoothstep(.52,.86,N(vec3(q.x*1.7,p.y*.11,8.)))*(1.-up); c=mix(c,vec3(.17,.080,.052),wash*.42); rough=.9;`,
  // Pale dressed limestone of the palace, polished by hands and feet.
  marble: `float a=F(p*.9), k=N(p*13.), vein=1.-smoothstep(.0,.03,abs(F(p*1.3+5.)-.5)); c=mix(vec3(.56,.52,.44),vec3(.74,.70,.62),a)*(.93+.10*k); c*=1.-.14*vein; h=.0018*k+.001*vein; float dirt_=smoothstep(.62,.80,F(p*2.2+17.)); c=mix(c,vec3(.36,.29,.20),dirt_*.30+.22*smoothstep(.5,.0,p.y)); rough=.52+.2*k;`,
  // Pavers and plinths of the same stone.
  ashlar: `float row=floor(q.y/.55), off=mod(row,2.)*.5; vec2 b=vec2(q.x/1.1+off,q.y/.55), id=vec2(floor(b.x),row), e=vec2(.55,.275)-abs(fract(b)-.5)*vec2(1.1,.55); float ed=min(e.x,e.y), joint=1.-smoothstep(.003,.014,ed), v=mix(.5,H2(id),fade), k=F(p*8.); joint*=fade; c=mix(vec3(.50,.45,.365),vec3(.66,.61,.51),v)*(.86+.22*k); c*=1.-.5*joint; h=.010*smoothstep(.0,.04,ed)+.004*k; c=mix(c,vec3(.33,.25,.16),.35*smoothstep(1.2,.0,p.y)*N(p*3.)); rough=.8;`,
  // Glazed brick, each one its own shade of turquoise, with a skin of glass that crazes.
  glaze: `float row=floor(q.y/.125), off=mod(row,2.)*.5; vec2 b=vec2(q.x/.36+off,q.y/.125), id=vec2(floor(b.x),row), e=vec2(.18,.0625)-abs(fract(b)-.5)*vec2(.36,.125); float ed=min(e.x,e.y), joint=1.-smoothstep(.003,.010,ed), v=mix(.5,H2(id),fade), v2=H2(id+40.); joint*=fade;
    c=mix(vec3(.010,.165,.205),vec3(.030,.330,.340),v)*tint; c=mix(c,vec3(.018,.095,.235)*tint,step(.90,v2)); c*=.82+.36*N(p*6.); float lost=step(.955,H2(id+9.))*step(.5,N(p*3.)); c=mix(c,vec3(.44,.27,.16),lost); c=mix(c,vec3(.36,.29,.20),joint); float cz=1.-smoothstep(.0,.02,abs(F(p*16.)-.5)); c*=1.-.16*cz;
    h=.007*smoothstep(.0,.018,ed)*(1.-.6*lost)+.0016*N(p*24.); rough=mix(.16+.18*N(p*5.),.85,max(joint,lost)); tint=vec3(1.);`,
  // The same glaze, painted in the colour the shape asks for: saffron, white, deep blue.
  enamel: `float k=N(p*9.); vec2 b=vec2(q.x/.36+mod(floor(q.y/.125),2.)*.5,q.y/.125), e=vec2(.18,.0625)-abs(fract(b)-.5)*vec2(.36,.125); float joint=1.-smoothstep(.002,.008,min(e.x,e.y)); joint*=fade; c=vec3(.86+.22*k+.10*(H2(floor(b))-.5)); c*=1.-.30*joint; h=.005*(1.-joint)+.001*k; rough=mix(.20+.15*k,.7,joint);`,
  bronze: `float a=F(p*1.6), k=N(p*17.); c=mix(vec3(.44,.255,.090),vec3(.60,.385,.150),a)*(.85+.25*k); float green=smoothstep(.56,.74,F(p*2.6+8.))*(.55+.45*up); c=mix(c,vec3(.095,.225,.170),green*.75); metal=1.-.85*green; rough=mix(.30+.14*k,.85,green); h=.0025*k+.002*green;`,
  gold: `float k=N(p*21.); c=vec3(.86,.555,.180)*(.85+.25*k); metal=1.; rough=.24+.16*N(p*7.); h=.0015*k;`,
  // Cedar and poplar: grain along the piece, checks, and grey where the weather has been at it.
  timber: `float g=N(vec3(q.x*46.,q.y*1.5,2.))*.6+N(vec3(q.x*130.,q.y*3.,5.))*.4, ck=1.-smoothstep(.0,.05,abs(N(vec3(q.x*15.,q.y*.7,9.))-.5)); c=mix(vec3(.175,.098,.052),vec3(.345,.220,.128),g); c=mix(c,vec3(.27,.245,.215)*(.7+.5*g),.45*F(p*.9)); c*=1.-.45*ck*step(.5,N(p*2.)); h=.004*g-.005*ck; rough=.86;`,
  // Bundled reed, tied at every hand's breadth.
  reed: `float st=q.x*62., id=floor(st), f_=fract(st)-.5, v=H2(vec2(id,2.)); c=mix(vec3(.34,.255,.120),vec3(.58,.465,.245),v)*(.72+.40*(1.-4.*f_*f_)); float kn=1.-smoothstep(.0,.012,abs(fract(q.y*1.9+v*3.)-.5)*.5); c*=1.-.30*kn; float tie=smoothstep(.030,.018,abs(fract(q.y/.62)-.5)*.62); c=mix(c,vec3(.20,.135,.070)*(.8+.5*N(vec3(q.x*40.,q.y*90.,1.))),tie); h=.006*(1.-4.*f_*f_)*(1.-tie)+.012*tie; rough=.82; c=mix(c,vec3(.23,.215,.175),.40*F(p*1.1));`,
  // Reed matting, plaited over and under.
  mat: `vec2 w=q/.085; float a=mod(floor(w.x)+floor(w.y),2.); vec2 f_=fract(w)-.5; float v=H2(floor(w)), s=a>.5?f_.x:f_.y, l=a>.5?w.y:w.x, r=1.-3.2*s*s; c=mix(vec3(.40,.30,.145),vec3(.63,.51,.28),v)*(.66+.38*r)*(.90+.16*sin(l*50.)); c=mix(c,vec3(.25,.235,.19),.38*F(p*1.3)); h=.008*r; rough=.84;`,
  // Bitumen over reed: the skin of a boat.
  pitch: `float a=F(p*2.4), k=N(p*30.); float rib=sin(q.y*21.+a*3.); c=mix(vec3(.020,.017,.015),vec3(.058,.046,.036),a)*(.8+.4*k); c=mix(c,vec3(.20,.15,.09),smoothstep(.66,.8,F(p*3.+4.))*.55); h=.006*rib+.004*k; rough=.34+.4*k;`,
  // A date palm's trunk: the stubs of every leaf it has ever dropped, in a crossed spiral.
  palmbark: `vec2 w=vec2(q.x*5.2+q.y*2.6,q.y*5.2-q.x*2.6), f_=fract(w)-.5; float v=H2(floor(w)), ed=max(abs(f_.x),abs(f_.y)); float stub=smoothstep(.50,.30,ed); c=mix(vec3(.105,.075,.050),vec3(.36,.285,.195),stub*(.55+.45*v))*(.75+.45*N(p*24.)); h=.022*stub*(.6+.4*f_.y+.4*v)+.004*N(p*50.); rough=.95;`,
  cloth: `float w=sin(q.x*420.)*sin(q.y*420.), f_=F(p*1.3); c=vec3(.84+.22*f_)*(.95+.05*w); float st=smoothstep(.62,.8,F(p*2.1+12.)); c*=1.-.16*st; h=.0008*w+.004*N(p*3.); rough=.94;`,
  clayjar: `float k=N(p*24.), a=F(p*3.); c=mix(vec3(.36,.195,.105),vec3(.52,.32,.185),a)*(.85+.25*k); float ring_=sin(p.y*150.); c*=.97+.03*ring_; h=.0012*ring_+.001*k; rough=.82;`,
  basalt: `float k=F(p*9.), a=F(p*1.1); c=mix(vec3(.030,.032,.036),vec3(.075,.078,.084),a)*(.8+.4*k); h=.002*k; rough=.38+.25*k;`,
  // Black diorite cut with columns of small wedges, line after line of them.
  script: `float k=F(p*9.); c=vec3(.040,.042,.047)*(.8+.5*k); rough=.32+.2*k; vec2 w=vec2(q.x/.075,q.y/.105), id=floor(w), f_=fract(w)-.5; float v=mix(.5,H2(id),fade), ln=smoothstep(.46,.42,abs(f_.y)), t=0.; if(v<.88){ float s=v<.45?1.:0.; vec2 r=s>.5?f_:f_.yx*vec2(1.,.8); r.x+=(v-.4)*.3; t=smoothstep(.10,.02,abs(r.x)-(.20*smoothstep(-.10,.42,r.y)))*step(-.34,r.y)*step(r.y,.36); r+=vec2(-.26,.0); t=max(t,smoothstep(.10,.02,abs(r.x)-(.16*smoothstep(-.10,.42,r.y)))*step(-.30,r.y)*step(r.y,.2)*step(.3,H2(id+5.))); } h=-.010*t*ln+.0014*k; c=mix(c,vec3(.17,.155,.13),t*ln*.75); c*=1.-.35*smoothstep(.44,.5,abs(f_.y)); `,
};
const NOISE = `
  float H2(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
  float H3(vec3 p){ p=fract(p*.1031); p+=dot(p,p.zyx+31.32); return fract((p.x+p.y)*p.z); }
  float N(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(H3(i),H3(i+vec3(1,0,0)),f.x),mix(H3(i+vec3(0,1,0)),H3(i+vec3(1,1,0)),f.x),f.y),mix(mix(H3(i+vec3(0,0,1)),H3(i+vec3(1,0,1)),f.x),mix(H3(i+vec3(0,1,1)),H3(i+vec3(1,1,1)),f.x),f.y),f.z); }
  float F(vec3 p){ return (N(p)*.5+N(p*2.03+7.1)*.27+N(p*4.1+3.7)*.15+N(p*8.3+1.9)*.08); }`;
const made = new Map();
// o: { air: the ground's air uniforms, so cloud shadow falls on buildings too; snow: the height snow begins; side }
export function stuff(kind, o = {}) {
  const key = kind + JSON.stringify([o.snow, o.dressed, o.double, o.glow, o.pic?.name]); if (made.has(key)) return made.get(key);
  const m = new T.MeshStandardMaterial({ vertexColors: true, side: o.double ? T.DoubleSide : T.FrontSide });
  m.customProgramCacheKey = () => 'short-' + key;
  m.onBeforeCompile = s => {
    if (o.air) Object.assign(s.uniforms, o.air); if (o.pic) s.uniforms.pic = { value: o.pic.map };
    s.vertexShader = 'attribute vec2 metre; varying vec2 vMetre,vPic; varying vec3 vAt,vUp;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      vec4 at_=vec4(position,1.); vec3 up_=normal;\n#ifdef USE_INSTANCING\n at_=instanceMatrix*at_; up_=mat3(instanceMatrix)*up_;\n#endif\n vAt=(modelMatrix*at_).xyz; vUp=normalize(mat3(modelMatrix)*up_); vMetre=metre; vPic=${o.pic ? `vec2(position.x/${o.pic.w.toFixed(3)}+.5,position.y/${o.pic.h.toFixed(3)})` : 'vec2(0.)'};`);
    s.fragmentShader = `varying vec2 vMetre,vPic; ${o.pic ? 'uniform sampler2D pic;' : ''} varying vec3 vAt,vUp; float stuffRough,stuffMetal,stuffHigh; const float snowline=${(o.snow ?? 99).toFixed(1)},dressed=${o.dressed ? '1.' : '0.'};${NOISE}${o.air ? AIR : ''}\n` + s.fragmentShader
      .replace('#include <color_fragment>', `{ vec3 p=vAt,c=vec3(.5),tint=vColor${o.pic ? '*texture2D(pic,vPic).rgb' : ''}; vec2 q=vMetre; float h=0.,rough=.9,metal=0.,up=clamp(normalize(vUp).y,0.,1.), fade=1.-smoothstep(.018,.06,length(fwidth(q))); ${STUFF[kind]}
        c*=tint; ${o.air ? 'c*=.66+.36*cloudAt(p.xz);' : ''} diffuseColor.rgb=c; stuffRough=clamp(rough,.06,1.); stuffMetal=metal; stuffHigh=h; }`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=stuffRough;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=stuffMetal;')
      // The relief is felt out from how the height changes between one dot of the screen and the next. It fades with distance.
      .replace('#include <normal_fragment_maps>', `{ vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),R1=cross(Y,normal),R2=cross(normal,X); float det=dot(X,R1), hx=dFdx(stuffHigh),hy=dFdy(stuffHigh), far_=1.-smoothstep(12.,48.,length(vViewPosition));
        vec3 g=sign(det)*(hx*R1+hy*R2); g*=1.-smoothstep(.05,.11,abs(hx)+abs(hy)); float lim=abs(det)*1.5, gl=length(g); if(gl>lim) g*=lim/gl; normal=normalize(abs(det)*normal-g*far_); }`)
      // A metal with nothing to mirror goes black, so it is given a sky.
      .replace('#include <opaque_fragment>', `{ vec3 R=reflect(-normalize(vViewPosition),normal); float s=smoothstep(-.35,.8,(vec4(R,0.)*viewMatrix).y), fr=pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),4.); vec3 sky=mix(vec3(.10,.085,.07),${o.sky ? `vec3(${o.sky})` : 'vec3(.62,.66,.72)'},s); float gl=(1.-stuffRough); outgoingLight+=sky*mix(vec3(.04+.5*fr),diffuseColor.rgb*1.3,stuffMetal)*gl*gl; }\n#include <opaque_fragment>`);
  };
  made.set(key, m); return m;
}

// ---------------------------------------------------------------- the shapes
export class Mason {
  // One mason works in one stuff. at(...) sets where and which way round the next pieces go.
  constructor() { this.p = []; this.n = []; this.u = []; this.c = []; this.i = []; this.m = new T.Matrix4(); this.r = new T.Matrix3(); this.tint = C(1, 1, 1); }
  at(x = 0, y = 0, z = 0, yaw = 0, s = 1, pitch = 0, roll = 0) { this.m.compose(V(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(pitch, yaw, roll, 'YXZ')), typeof s === 'number' ? V(s, s, s) : V(...s)); this.r.getNormalMatrix(this.m); return this; }
  dye(r, g, b) { if (r.isColor) this.tint.copy(r); else this.tint.setRGB(r, g ?? r, b ?? r); return this; }
  get count() { return this.p.length / 3; }
  vert(p, n, u, v, k = 1) { const a = p.clone().applyMatrix4(this.m), b = n.clone().applyMatrix3(this.r).normalize(); this.p.push(a.x, a.y, a.z); this.n.push(b.x, b.y, b.z); this.u.push(u, v); this.c.push(this.tint.r * k, this.tint.g * k, this.tint.b * k); }
  // Corners in order round the edge, seen from outside against the clock. shade: how light each corner is.
  quad(a, b, c, d, shade = [1, 1, 1, 1], u0 = null, v0 = null) {
    const k = this.count, n = b.clone().sub(a).cross(d.clone().sub(a)), w = a.distanceTo(b), h = a.distanceTo(d); if (n.lengthSq() < 1e-12) n.copy(c.clone().sub(b).cross(a.clone().sub(b))); n.normalize();
    const flat = abs(n.y) > .8, U = u0 ?? (flat ? a.x : a.x * abs(n.z) + a.z * abs(n.x)), W = v0 ?? (flat ? a.z : a.y);
    [[a, 0, 0], [b, w, 0], [c, w, h], [d, 0, h]].forEach(([p, u, v], i) => this.vert(p, n, U + u, W + v, shade[i])); this.i.push(k, k + 1, k + 2, k, k + 2, k + 3);
    return this;
  }
  // A block on its base with its edges worn. batter: how far the walls lean in. foot: how dark it is where it meets the ground.
  box(x, y, z, w, h, d, { bevel = .02, batter = 0, foot = .72, yaw = 0, high = min(1.6, h * .5) } = {}) {
    const e = min(bevel, w * .3, d * .3, h * .3), c = cos(yaw), s = sin(yaw), P = (a, b, q) => V(x + a * c + q * s, y + b, z - a * s + q * c);
    const ring = (b, inset) => { const k = 1 - batter * b / h, W = w / 2 * k - inset, D = d / 2 * k - inset, o = max(0, e - inset); return [[-W + o, D], [W - o, D], [W, D - o], [W, -D + o], [W - o, -D], [-W + o, -D], [-W, -D + o], [-W, D - o]].map(([a, q]) => P(a, b, q)); };
    const lo = ring(0, 0), m = ring(high, 0), hi = ring(h - e, 0), top = ring(h, e);
    for (let i = 0; i < 8; i++) { const j = (i + 1) % 8; if (e < .002 && i % 2) continue; this.quad(lo[i], lo[j], m[j], m[i], [foot, foot, 1, 1]); this.quad(m[i], m[j], hi[j], hi[i]); if (e > .002) this.quad(hi[i], hi[j], top[j], top[i], [1.06, 1.06, 1.1, 1.1]); }
    const k = this.count, up = V(0, 1, 0); for (const p of top) this.vert(p, up, p.x, p.z, 1); for (let i = 1; i < 7; i++) this.i.push(k, k + i, k + i + 1);
    return this;
  }
  // A shape cut from a flat outline (points [x, y], against the clock) and given depth from z to z - deep.
  slab(points, z, deep, { shade = 1, back = false } = {}) {
    const tris = T.ShapeUtils.triangulateShape(points.map(([x, y]) => new T.Vector2(x, y)), []), k = this.count, n = V(0, 0, 1); for (const [x, y] of points) this.vert(V(x, y, z), n, x, y, shade); for (const [a, b, c] of tris) this.i.push(k + a, k + b, k + c);
    if (back) { const q = this.count, m = V(0, 0, -1); for (const [x, y] of points) this.vert(V(x, y, z - deep), m, x, y, shade); for (const [a, b, c] of tris) this.i.push(q + c, q + b, q + a); }
    points.forEach(([x, y], i) => { const [a, b] = points[(i + 1) % points.length]; this.quad(V(x, y, z - deep), V(a, b, z - deep), V(a, b, z), V(x, y, z), [shade * .8, shade * .8, shade, shade]); });
    return this;
  }
  // Turned on a wheel. profile: [[radius, height], ...] from the foot up. flutes: how many hollows run up it, and how deep.
  lathe(x, y, z, profile, sides = 24, { flutes = 0, cut = 0, from = 0, to = 2 * PI, shade = () => 1, crisp = .5 } = {}) {
    let v = 0; const N = flutes ? flutes * 6 : sides, closed = to - from > 6.28;
    for (let j = 0; j < profile.length - 1; j++) {
      const [r0, y0] = profile[j], [r1, y1] = profile[j + 1], L = hypot(r1 - r0, y1 - y0); if (L < 1e-6) continue; const k = this.count, R = max(r0, r1);
      const slope = (a, b) => { const l = hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[1] - a[1]) / l, -(b[0] - a[0]) / l]; }, here = slope(profile[j], profile[j + 1]);
      // Where the profile turns gently it is rounded over. Where it turns sharply it stays sharp.
      const join = (o) => { if (!o) return here; const l = o[0] * here[0] + o[1] * here[1]; return l > crisp ? [(o[0] + here[0]) / 2, (o[1] + here[1]) / 2] : here; }, n0 = join(j ? slope(profile[j - 1], profile[j]) : null), n1 = join(j < profile.length - 2 ? slope(profile[j + 1], profile[j + 2]) : null);
      for (let i = 0; i <= N; i++) { const t = from + (to - from) * i / N, w = flutes ? 1 - cut * abs(sin(t * flutes / 2)) ** .6 : 1, g = flutes ? cut * 1.6 * cos(t * flutes / 2) * (sin(t * flutes / 2) >= 0 ? 1 : -1) : 0, c = sin(t), s = cos(t), dim = flutes ? .78 + .22 * (1 - abs(sin(t * flutes / 2))) : 1;
        this.vert(V(x + c * r0 * w, y + y0, z + s * r0 * w), V(c * n0[0] + s * g, n0[1], s * n0[0] - c * g), (t - from) * R, v, shade(y0) * dim); this.vert(V(x + c * r1 * w, y + y1, z + s * r1 * w), V(c * n1[0] + s * g, n1[1], s * n1[0] - c * g), (t - from) * R, v + L, shade(y1) * dim);
        if (i < N) { const a = k + i * 2; this.i.push(a, a + 2, a + 3, a, a + 3, a + 1); } }
      v += L;
    }
    return this;
  }
  // A round bar that follows a path. radius is a number or a function of how far along it is, 0 to 1.
  tube(path, radius, sides = 8, { cap = true, shade = 1, flat = 1 } = {}) {
    const R = typeof radius === 'function' ? radius : () => radius, k = this.count, n = path.length; let v = 0, side = null;
    path.forEach((p, j) => {
      const d = path[min(n - 1, j + 1)].clone().sub(path[max(0, j - 1)]).normalize(); if (!side) side = V(0, 1, 0).cross(d).lengthSq() > .02 ? V(0, 1, 0).cross(d) : V(1, 0, 0); side = side.clone().addScaledVector(d, -side.dot(d)).normalize(); const up = d.clone().cross(side); if (j) v += p.distanceTo(path[j - 1]);
      for (let i = 0; i <= sides; i++) { const t = i / sides * 2 * PI, q = side.clone().multiplyScalar(cos(t)).addScaledVector(up, sin(t) * flat), r = R(j / (n - 1)); this.vert(p.clone().addScaledVector(q, r), q, i / sides * 2 * PI * r, v, shade * (typeof shade === 'number' ? 1 : 1)); if (j < n - 1 && i < sides) { const a = k + j * (sides + 1) + i; this.i.push(a, a + 1, a + sides + 2, a, a + sides + 2, a + sides + 1); } }
      if (cap && (j === 0 || j === n - 1)) { const e = [], f = j ? 1 : -1; const c = this._cap || (this._cap = []); c.push([p.clone(), d.clone().multiplyScalar(f), side.clone(), up.clone(), R(j / (n - 1)), f]); }
    });
    for (const [p, d, s, u, r, f] of this._cap || []) { const q = this.count; this.vert(p, d, 0, 0, shade); for (let i = 0; i <= sides; i++) { const t = i / sides * 2 * PI; this.vert(p.clone().addScaledVector(s, cos(t) * r).addScaledVector(u, sin(t) * r * flat), d, cos(t) * r, sin(t) * r, shade); if (i < sides) this.i.push(q, q + (f > 0 ? i + 1 : i + 2), q + (f > 0 ? i + 2 : i + 1)); } } this._cap = null;
    return this;
  }
  // A skin over a grid of points: at(i, j) gives [Vector3, shade]. The light runs smoothly over it.
  sheet(cols, rows, at, { flip = false, wrap = false } = {}) {
    const k = this.count, pts = []; for (let j = 0; j <= rows; j++) for (let i = 0; i <= cols; i++) pts.push(at(i, j));
    const P = (i, j) => pts[max(0, min(rows, j)) * (cols + 1) + (wrap ? (i + cols) % cols : max(0, min(cols, i)))][0], us = []; let acc = [];
    for (let j = 0; j <= rows; j++) { let u = 0; for (let i = 0; i <= cols; i++) { if (i) u += pts[j * (cols + 1) + i][0].distanceTo(pts[j * (cols + 1) + i - 1][0]); us.push(u); } }
    const vs = Array(cols + 1).fill(0);
    for (let j = 0; j <= rows; j++) for (let i = 0; i <= cols; i++) { const [p, s = 1, dye] = pts[j * (cols + 1) + i]; if (dye) this.tint.setRGB(...dye); if (j) vs[i] += p.distanceTo(pts[(j - 1) * (cols + 1) + i][0]); const n = P(i + 1, j).clone().sub(P(i - 1, j)).cross(P(i, j + 1).clone().sub(P(i, j - 1))); if (flip) n.negate(); if (n.lengthSq() < 1e-12) n.set(0, 1, 0); this.vert(p, n.normalize(), us[floor(rows / 2) * (cols + 1) + i], vs[i], s);
      if (j < rows && i < cols) { const a = k + j * (cols + 1) + i; if (flip) this.i.push(a, a + cols + 2, a + 1, a, a + cols + 1, a + cols + 2); else this.i.push(a, a + 1, a + cols + 2, a, a + cols + 2, a + cols + 1); } }
    return this;
  }
  // A body drawn from the side: sections along it, each [x, y, how deep across, how high, lean], joined in one smooth skin.
  loft(parts, sides = 20, per = 6, { square = 2 } = {}) {
    const at = (k, i) => parts[max(0, min(parts.length - 1, k))][i] ?? 0, n = (parts.length - 1) * per, cr = (u, i) => { const k = min(parts.length - 2, floor(u)), t = u - k, a = at(k - 1, i), b = at(k, i), c = at(k + 1, i), d = at(k + 2, i); return b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a))); };
    return this.sheet(sides, n + 2, (i, j) => { const e = j === 0 || j === n + 2, u = max(0, min(n, j - 1)) / per, t = i / sides * 2 * PI, c = cos(t), s = sin(t), p = 2 / square, X = sign(c) * abs(c) ** p * (e ? .001 : 1), Y = sign(s) * abs(s) ** p * (e ? .001 : 1), w = max(.001, cr(u, 2)), h = max(.001, cr(u, 3)), a = cr(u, 4); return [V(cr(u, 0) - sin(a) * Y * h, cr(u, 1) + cos(a) * Y * h, X * w), .80 + .24 * s]; }, { wrap: true, flip: true });
  }
  // A boulder: a ball pushed about by noise and split along flat planes, as rock breaks.
  rock(x, y, z, rx, ry, rz, seed, { detail = 5, rough = .34, planes = 7, sink = .25 } = {}) {
    const g = new T.IcosahedronGeometry(1, detail), a = g.attributes.position, k = this.count, cut = []; for (let i = 0; i < planes; i++) { const t = h3(seed, i, 1) * 2 * PI, u = h3(seed, i, 2) * 1.5 - .5; cut.push([V(cos(t) * sqrt(max(0, 1 - u * u)), u, sin(t) * sqrt(max(0, 1 - u * u))).normalize(), .60 + .26 * h3(seed, i, 3)]); }
    const key = new Map(), pts = [], idx = [];
    for (let i = 0; i < a.count; i++) { const p = V(a.getX(i), a.getY(i), a.getZ(i)).normalize(), id = `${p.x.toFixed(3)},${p.y.toFixed(3)},${p.z.toFixed(3)}`; let q = key.get(id); if (q === undefined) { q = pts.length; key.set(id, q); let r = 1 + rough * 2 * (f3(p.x * 1.4 + seed * 9.1, p.y * 1.4, p.z * 1.4, 3) - .5); for (const [n, d] of cut) { const l = p.dot(n) * r; if (l > d) r *= mix(1, d / l, .88); } r += rough * .16 * (f3(p.x * 6 + seed, p.y * 6, p.z * 6, 2) - .5); pts.push(V(x + p.x * r * rx, y + (p.y * r + 1 - sink * 2) * ry, z + p.z * r * rz)); } idx.push(q); }
    const n = pts.map(() => V(0, 0, 0)); for (let i = 0; i < idx.length; i += 3) { const [A, B, D] = [idx[i], idx[i + 1], idx[i + 2]], f = pts[B].clone().sub(pts[A]).cross(pts[D].clone().sub(pts[A])); n[A].add(f); n[B].add(f); n[D].add(f); }
    pts.forEach((p, i) => { n[i].normalize(); this.vert(p, n[i], p.x + p.z, p.y, .55 + .45 * ease(y - ry * .1, y + ry * .7, p.y)); }); for (const i of idx) this.i.push(k + i);
    return this;
  }
  geometry() { const g = new T.BufferGeometry(); for (const [k, a, n] of [['position', this.p, 3], ['normal', this.n, 3], ['metre', this.u, 2], ['color', this.c, 3]]) g.setAttribute(k, new T.Float32BufferAttribute(a, n)); g.setIndex(this.i); return g; }
}
// Everything built in one place, sorted by what it is made of, so each stuff is one draw.
export class Site {
  constructor(scene, air, o = {}) { this.scene = scene; this.o = { air, ...o }; this.by = new Map(); }
  of(kind, o = {}) { const key = kind + JSON.stringify(o); if (!this.by.has(key)) this.by.set(key, [kind, o, new Mason()]); return this.by.get(key)[2].at().dye(1); }
  stuff(kind, o = {}) { return stuff(kind, { ...this.o, ...o }); }
  draw() { for (const [kind, o, m] of this.by.values()) if (m.count) { const mesh = new T.Mesh(m.geometry(), this.stuff(kind, o)); mesh.name = 'Built of ' + kind; mesh.userData.casts = o.casts ?? true; this.scene.add(mesh); } this.by.clear(); }
  // Many of one thing. list: [[x, y, z, yaw, size, tint], ...]
  many(name, mason, kind, list, o = {}) {
    if (!list.length) return null; const m = new T.InstancedMesh(mason.geometry(), this.stuff(kind, o), list.length), q = new T.Quaternion(), e = new T.Euler(), mm = new T.Matrix4(), c = new T.Color();
    list.forEach(([x, y, z, yaw = 0, s = 1, t = 1, pitch = 0, roll = 0], i) => { m.setMatrixAt(i, mm.compose(V(x, y, z), q.setFromEuler(e.set(pitch, yaw, roll, 'YXZ')), typeof s === 'number' ? V(s, s, s) : V(...s))); m.setColorAt(i, typeof t === 'number' ? c.setScalar(t) : t); }); m.name = name; m.userData.casts = o.casts ?? true; m.computeBoundingSphere(); this.scene.add(m); return m;
  }
}
export const curve = (points, n = 24) => new T.CatmullRomCurve3(points.map(p => (p.isVector3 ? p : V(...p)))).getPoints(n);

// ---------------------------------------------------------------- date palms
// Leaves are built leaflet by leaflet along a bent rib, folded in a V as they grow. list: [x, y, z, size]
function crown(seed, near) {
  const p = [], n = [], c = [], ix = [], R = i => h3(seed, i, 7), fronds = near ? 34 : 24, pairs = near ? 34 : 11, green = [C(.055, .095, .022), C(.105, .150, .038), C(.165, .185, .060)], dead = C(.33, .235, .115);
  const tri = (a, b, d, e, nn, t0, t1) => { const k = p.length / 3; for (const [q, t] of [[a, t0], [b, t0], [d, t1], [e, t1]]) { p.push(q.x, q.y, q.z); n.push(nn.x, nn.y, nn.z); c.push(t.r, t.g, t.b); } ix.push(k, k + 1, k + 2, k, k + 2, k + 3); };
  for (let i = 0; i < fronds; i++) {
    const old = i / fronds, turn = i * 2.39996 + R(i) * .3, lift = 1.35 - old * 1.75 + .15 * (R(i + 50) - .5), L = 3.3 + R(i + 90) * .9 - .5 * (1 - old), sad = old > .90, tone = sad ? dead : green[old < .25 ? 2 : old < .65 ? 1 : 0].clone().multiplyScalar(.8 + .5 * R(i + 20)), out = V(cos(turn), 0, sin(turn)), side = V(-sin(turn), 0, cos(turn)), steps = 9, rib = [];
    let at = out.clone().multiplyScalar(.12), a = lift; for (let k = 0; k <= steps; k++) { rib.push(at.clone()); const s = L / steps; at = at.clone().add(out.clone().multiplyScalar(cos(a) * s)).add(V(0, sin(a) * s, 0)); a -= (.075 + .12 * k / steps) * (1 + old * .6); }
    const P = u => { const f = min(steps - .001, u * steps), k = floor(f); return rib[k].clone().lerp(rib[k + 1], f - k); }, D = u => P(min(1, u + .05)).sub(P(max(0, u - .05))).normalize();
    for (let k = 0; k < steps; k++) { const w0 = .036 * (1 - k / steps * .85), w1 = .036 * (1 - (k + 1) / steps * .85), t = C(.26, .235, .10); tri(rib[k].clone().addScaledVector(side, -w0), rib[k].clone().addScaledVector(side, w0), rib[k + 1].clone().addScaledVector(side, w1), rib[k + 1].clone().addScaledVector(side, -w1), V(0, 1, 0), t, t); }
    for (let k = 0; k < pairs; k++) for (const s of [-1, 1]) {
      const u = .14 + .86 * (k + .5) / pairs, d = D(u), up = side.clone().cross(d).normalize(); if (up.y < 0) up.negate(); const long = (near ? .62 : .72) * sin(PI * min(1, .16 + u * .80)) ** .7 * (.85 + .3 * R(i * 40 + k + (s > 0 ? 500 : 0))), wide = near ? .027 : .075, root = P(u), dir = side.clone().multiplyScalar(s * .74).add(d.clone().multiplyScalar(.52)).add(up.clone().multiplyScalar(.36 - .5 * old)).normalize(), tip = root.clone().addScaledVector(dir, long).add(V(0, -.16 * long * (1 + old * 1.4), 0));
      const mid = root.clone().addScaledVector(dir, long * .55), nn = dir.clone().cross(d).multiplyScalar(-s).normalize(); if (nn.y < 0) nn.negate(); const t0 = tone.clone().multiplyScalar(.72), t1 = tone.clone().multiplyScalar(1.22);
      tri(root.clone().addScaledVector(d, -wide * .6), root.clone().addScaledVector(d, wide * .6), mid.clone().addScaledVector(d, wide), mid.clone().addScaledVector(d, -wide), nn, t0, tone); tri(mid.clone().addScaledVector(d, -wide), mid.clone().addScaledVector(d, wide), tip, tip, nn, tone, t1);
    }
  }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setIndex(ix); return g;
}
export function palms(site, list, clock, near = p => hypot(p[0], p[2] + 40) < 95) {
  const leaf = new T.MeshLambertMaterial({ vertexColors: true, side: T.DoubleSide });
  leaf.onBeforeCompile = s => { s.uniforms.wind = clock; s.vertexShader = 'uniform float wind;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n { vec3 at=vec3(instanceMatrix[3]); float far=length(position.xz); transformed.y+=far*far*.016*sin(wind*1.6+at.x+position.x*1.3+position.z); transformed.x+=far*.045*sin(wind*1.05+at.z)+.05*sin(wind*2.7+position.z*3.+at.x)*far*.3; }'); };
  const sets = [[list.filter(near), true], [list.filter(p => !near(p)), false]];
  for (const [set, close] of sets) for (let v = 0; v < 2; v++) {
    const mine = set.filter((_, i) => i % 2 === v); if (!mine.length) continue;
    const high = v ? 8.6 : 7.2, lean = v ? .9 : .35, path = curve([[0, -.5, 0], [lean * .25, high * .3, .08], [lean * .75, high * .7, .02], [lean, high, 0]], close ? 26 : 8), trunk = new Mason();
    trunk.tube(path, u => (.235 - .07 * u) * (1 + (u < .06 ? (1 - u / .06) * .45 : 0)) + (u > .93 ? .07 : 0), close ? 14 : 7);
    const rows = mine.map(([x, y, z, s = 1], i) => [x, y, z, x * 7.7 + z * 1.3, s, .82 + .3 * h3(x, z, 2)]);
    site.many('Palms • trunks', trunk, 'palmbark', rows);
    const g = crown(v + 3, close); g.translate(lean, high, 0); const m = new T.InstancedMesh(g, leaf, mine.length), q = new T.Quaternion(), mm = new T.Matrix4(); rows.forEach(([x, y, z, a, s, t], i) => { m.setMatrixAt(i, mm.compose(V(x, y, z), q.setFromAxisAngle(V(0, 1, 0), a), V(s, s, s))); m.setColorAt(i, C(t, t, t)); }); m.name = 'Palms • leaves'; m.userData.casts = true; m.computeBoundingSphere(); site.scene.add(m);
    if (close) { const fruit = new Mason(), stem = new Mason(); for (let i = 0; i < 6; i++) { const a = i * 1.05 + v, o = V(lean, high - .1, 0), e = V(lean + cos(a) * .62, high - .55, sin(a) * .62); stem.tube(curve([o, o.clone().lerp(e, .6).add(V(0, .22, 0)), e], 5), .02, 4); for (let k = 0; k < 46; k++) { const t = h3(i, k, 3) * 6.28, d = h3(i, k, 4), q = e.clone().add(V(cos(t) * .15 * (1 - d * .4), -.06 - d * .62, sin(t) * .15 * (1 - d * .4))), s = .024 + .012 * h3(k, i, 5); fruit.dye(.36 + .3 * h3(k, i, 6), .13 + .12 * h3(k, i, 7), .035); fruit.lathe(q.x, q.y, q.z, [[.001, -s * 1.5], [s, 0], [.001, s * 1.5]], 5, { crisp: -1 }); } } site.many('Palms • dates', fruit, 'enamel', rows); site.many('Palms • stalks', stem, 'timber', rows); }
  }
}

// ---------------------------------------------------------------- small lights
// Flames that lean and flicker, each with a pool of light on the ground under it. list: [x, y, z, size, reach]
export function flames(scene, list, clock, { tone = [1, .56, .2], under = .06 } = {}) {
  const lit = new Float32Array(list.length).fill(1), g = new T.PlaneGeometry(1, 1).translate(0, .42, 0), a = new T.InstancedBufferAttribute(lit, 1); g.setAttribute('lit', a);
  const uniforms = { t: clock, tone: { value: V(...tone) } }, blend = { transparent: true, depthWrite: false, blending: T.AdditiveBlending };
  const fire = new T.InstancedMesh(g, new T.ShaderMaterial({ ...blend, uniforms, vertexShader: `attribute float lit; varying vec2 v; varying float s,on; void main(){ v=uv; vec3 at=vec3(instanceMatrix[3]); s=at.x*3.1+at.z*1.7; on=lit; float size=length(vec3(instanceMatrix[0]))*(.35+.65*lit); vec4 q=viewMatrix*vec4(at,1.); vec3 up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz); q.xyz+=(vec3(1.,0.,0.)*position.x*.62+up*position.y*1.15)*size; gl_Position=projectionMatrix*q; }`,
    fragmentShader: `varying vec2 v; varying float s,on; uniform float t; uniform vec3 tone; float h(float n){ return fract(sin(n)*43758.5); } float n(float x){ float i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(h(i),h(i+1.),f); }
      void main(){ vec2 p=v*2.-1.; p.y=v.y; float w=(n(t*3.1+s+v.y*2.2)-.5)*.55*v.y+(n(t*8.+s*2.+v.y*5.)-.5)*.22*v.y; float x=abs(p.x*1.05-w), tall=.72+.24*n(t*5.+s*3.), body=.44*pow(max(0.,1.-v.y/tall),.62)*smoothstep(-.02,.20,v.y); float f=smoothstep(body,body*.25,x)*step(v.y,tall); float core=smoothstep(body*.6,.0,x)*smoothstep(tall*.7,.05,v.y);
      float halo=exp(-dot(vec2(p.x,(v.y-.3)*1.5),vec2(p.x,(v.y-.3)*1.5))*5.)*.30; gl_FragColor=vec4((mix(tone*vec3(1.,.55,.35),tone,core)*f*1.5+vec3(1.,.86,.58)*core*1.5+tone*halo)*on,1.); if(on<.02) discard; }` }), list.length);
  const pools = new T.InstancedMesh(new T.PlaneGeometry(1, 1).rotateX(-PI / 2), new T.ShaderMaterial({ ...blend, uniforms, vertexShader: `attribute float lit; varying vec2 v; varying float s,on; void main(){ v=uv*2.-1.; on=lit; vec3 at=vec3(instanceMatrix[3]); s=at.x*3.1+at.z*1.7; gl_Position=projectionMatrix*viewMatrix*instanceMatrix*vec4(position,1.); }`,
    fragmentShader: `varying vec2 v; varying float s,on; uniform float t; uniform vec3 tone; void main(){ float d=dot(v,v), k=max(0.,1.-d); k=k*k*(.16+.84*k*k*k); float f=.86+.09*sin(t*7.+s)+.07*sin(t*12.7+s*2.); gl_FragColor=vec4(tone*k*f*on*.62,1.); }` }), list.length);
  pools.geometry.setAttribute('lit', a); const m = new T.Matrix4(), q = new T.Quaternion();
  list.forEach(([x, y, z, s = .5, reach = 11, ground = under], i) => { fire.setMatrixAt(i, m.compose(V(x, y, z), q, V(s, s, s))); pools.setMatrixAt(i, m.compose(V(x, ground, z), q, V(reach, 1, reach))); });
  fire.frustumCulled = pools.frustumCulled = false; fire.renderOrder = 3; pools.renderOrder = 2; fire.name = 'Flames'; pools.name = 'Light on the ground'; scene.add(fire, pools);
  return { set(i, v) { if (lit[i] !== v) { lit[i] = v; a.needsUpdate = true; } } };
}
