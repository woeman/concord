// What the other side is made of in each battle, and what each side carries. The bodies are Yew's own: the cloth and
// flesh are taken off them in the shader and silt, river water, sand, stone or reed put on.
import * as T from '../../../yew/three.module.min.js';
import { unman, HEM } from './limbs.js';
import { HERE } from '../data/index.js';

const { sin, cos, max, min, floor, PI, abs, random } = Math;
// f: how light the body under it was, which keeps the folds. p: a point on the body, in metres, that moves with it.
// each: a number from 0 to 1 that is this man's own. seen: how squarely he is seen. Sets c (colour), R (roughness), G (its own light).
const MADE = {
  // Harbour silt, still wet: dark, sliding, with shell and weed in it and a skin of water that catches the sky.
  silt: `float a=cn(p*2.1), g=cn(p*24.), slide=cn(vec3(p.x*9.,p.y*1.6,p.z*9.)); c=mix(vec3(.040,.040,.036),vec3(.175,.160,.130),.22+.60*f+.22*slide)*(.74+.42*a)*(.80+.40*g)*(.90+.22*cn(p*70.)); c=mix(c,vec3(.050,.075,.030),smoothstep(.60,.78,cn(p*3.3+9.))*.35);
    float run=smoothstep(.40,.85,cn(vec3(p.x*22.,p.y*2.6,p.z*22.))); c*=1.-.22*run; float weed=.5*smoothstep(.030,.0,abs(cn(vec3(p.x*13.,p.y*3.,p.z*13.)+5.)-.5))*smoothstep(.45,.62,cn(p*2.6+1.)); c=mix(c,vec3(.040,.062,.022)*(.5+g),weed*.9); float shell=smoothstep(.86,.89,cn(p*60.+4.))*smoothstep(.40,.62,cn(p*4.)); c=mix(c,vec3(.40,.37,.31)*(.7+.5*g),shell*.75); R=mix(.20,.62,smoothstep(.35,.75,slide))+.12*g; R=mix(R,.5,shell); H=.006*slide+.004*g-.004*run+.006*weed+.004*shell; c*=.72+.40*smoothstep(-.1,1.4,p.y);`,
  // River clay, still wet from the bank: thumbed into shape, with chopped straw in it and a slip that shines.
  raw: `float a=cn(p*2.2+each*7.), g=cn(p*27.), thumb=cn(vec3(p.x*15.,p.y*8.,p.z*15.)+each*5.), wet=smoothstep(.40,.72,cn(vec3(p.x*7.,p.y*1.8,p.z*7.)+3.)); c=mix(vec3(.082,.046,.027),vec3(.325,.200,.115),clamp(.16+.62*f+.30*(a-.5),0.,1.))*(.72+.30*thumb+.24*g); float straw=smoothstep(.026,.008,abs(cn(vec3(p.x*34.+p.y*21.,p.y*9.,p.z*34.)+each*3.)-.5))*smoothstep(.54,.68,cn(p*9.+2.)); c=mix(c,vec3(.50,.39,.19)*(.7+.5*g),straw*.75); c*=1.-.24*wet; float dry_=smoothstep(.60,.76,cn(p*3.1+11.)); c=mix(c,vec3(.44,.31,.20)*(.75+.4*g),dry_*.45*(1.-wet)); H=.010*thumb+.0025*g+.004*straw; R=mix(.74,.27,wet)+.1*g; c*=.74+.32*smoothstep(-.1,1.3,p.y);`,
  // The same man out of the kiln: brick red, split by the heat, black where the fire touched him, a drip of blue where the glaze ran.
  fired: `float a=cn(p*2.+each*9.), g=cn(p*33.), g2=cn(p*11.); c=mix(vec3(.105,.034,.020),vec3(.47,.175,.080),clamp(.16+.64*f+.36*(a-.5),0.,1.))*(.74+.26*g+.22*g2); float cr=smoothstep(.034,.0,abs(cn(p*vec3(5.2,3.4,5.2)+each*13.)-.5))*smoothstep(.36,.58,cn(p*2.4+each*5.)); c*=1.-.72*cr; float soot=smoothstep(.54,.80,cn(vec3(p.x*2.2,p.y*1.3,p.z*2.2)+4.+each*3.)); c=mix(c,vec3(.020,.017,.016),soot*.72); float run=smoothstep(1.50,1.30,vBody.y)*smoothstep(1.02,1.30,vBody.y+.42*cn(vec3(atan(p.x,p.z)*7.+each*9.,1.,2.)))*step(.62,fract(each*7.7)); c=mix(c,mix(vec3(.010,.030,.165),vec3(.020,.095,.30),g2),run*.9); H=.003*g+.004*g2-.009*cr+.003*run; R=mix(mix(.84,.62,soot),.20,run);`,
  // Cold river stone with water running over it, ice where it stands still.
  river: `float a=cn(p*2.3+each*9.), g=cn(p*26.), g2=cn(p*61.), y=p.y+.20*cn(p*2.6)+.22*p.x*(each-.5)+.10*p.z, bed=y*7.5, v=fract(sin(floor(bed)*91.7+floor(each*40.))*4375.5), in_=fract(bed), gap=.7*smoothstep(.13,.0,min(in_,1.-in_)+.13*(g-.5))*smoothstep(.46,.66,cn(p*4.3+each*3.))*smoothstep(1.58,1.50,vBody.y); float cr=smoothstep(.05,.0,abs(cn(p*vec3(6.,3.4,6.)+each*11.)-.5))*(.25+.75*smoothstep(1.58,1.50,vBody.y));
    c=mix(vec3(.022,.029,.034),vec3(.135,.155,.160),clamp(.10+.50*f+.34*v+.4*(a-.5),0.,1.))*(.55+.65*g+.30*g2); c*=1.-.62*max(gap,cr); c=mix(c,vec3(.052,.066,.022)*(.6+.8*g),smoothstep(.56,.70,cn(p*4.7+15.))*.7);
    float run=smoothstep(.60,.78,cn(vec3(p.x*24.,p.y*1.3,p.z*24.)+each*7.))*(1.-gap); c=mix(c,c*1.5+vec3(.020,.036,.044),run); float rime=smoothstep(.52,.66,cn(p*7.+3.)*.45+g*.25+.30*smoothstep(1.18,1.62,vBody.y)); c=mix(c,vec3(.40,.47,.52)*(.75+.4*g2),rime*.72);
    H=-.012*max(gap,cr)+.0065*g+.0030*g2+.006*v+.002*rime; R=mix(mix(.74,.24,run),.62,rime); G=vec3(.010,.022,.030)*pow(1.-seen,3.);`,
  // Desert sand that has kept the beds it was laid in. It blows off at the edges.
  sand: `float g=cn(p*52.), g2=cn(p*19.), y=p.y+.42*cn(p*1.7+each*7.)+.30*p.x*(each-.5)+.16*p.z, band=cn(vec3(3.,y*5.5+each*20.,1.))*.65+cn(vec3(7.,y*17.,2.))*.35, slip=smoothstep(.44,.72,cn(vec3(p.x*13.,p.y*2.1,p.z*13.)+each*5.)); c=mix(vec3(.275,.105,.050),vec3(.600,.330,.170),smoothstep(.18,.82,band*.62+.38*f)); c=mix(c,vec3(.66,.43,.255),slip*.45); c*=(.50+.66*f)*(.70+.36*g+.28*g2);
    float hole=smoothstep(.70,.82,cn(p*8.5+each*13.)); c*=1.-.26*hole; H=.005*g+.006*g2+.006*band+.005*slip-.012*hole; R=.97;`,
  // Dressed desert sandstone, darker, cut square, for the guards.
  tomb: `float a=cn(p*1.9+each*8.), g=cn(p*31.), g2=cn(p*9.), wide=dot(fwidth(p),vec3(1.)), st=sin((p.x+p.z+p.y*1.2)*330.)*(1.-smoothstep(.003,.010,wide)); c=mix(vec3(.17,.075,.048),vec3(.47,.250,.145),.18+.62*f)*(.70+.40*a+.26*g2)*(.90+.05*st)*(.84+.3*g); float cr=smoothstep(.040,.0,abs(cn(p*vec3(5.,3.,5.)+9.+each*17.)-.5))*smoothstep(.38,.6,cn(p*2.6+each*4.)); c*=1.-.6*cr; float worn=smoothstep(.58,.74,cn(p*6.3+each*6.)); c=mix(c,vec3(.52,.335,.215)*(.7+.5*g),worn*.40);
    c=mix(c,vec3(.10,.045,.035),smoothstep(.58,.8,cn(vec3(p.x*4.,p.y*.8,p.z*4.)+2.))*.6); H=.0006*st+.0035*g+.005*g2-.010*cr-.004*worn; R=.92;`,
  // Black diorite, polished once, with the law cut into every part of it in small wedges.
  stone: `float a=cn(p*1.9), g=cn(p*30.); c=mix(vec3(.022,.023,.027),vec3(.125,.125,.132),.15+.62*f)*(.80+.40*a); vec2 w=vec2(atan(p.x,p.z)*2.6,p.y*17.), id=floor(vec2(w.x*3.1,w.y)), t=fract(vec2(w.x*3.1,w.y))-.5; float v=fract(sin(dot(id,vec2(12.9,78.2)))*43758.5), k=step(v,.80)*smoothstep(.12,.02,abs(t.x+.3*(v-.4))-.20*smoothstep(-.2,.4,t.y))*step(-.34,t.y)*step(t.y,.34); c=mix(c,vec3(.50,.43,.31),k*.62); float chip=smoothstep(.70,.80,cn(p*5.+3.)); c=mix(c,vec3(.17,.165,.16),chip*.6); H=-.004*k-.006*chip+.0015*g; R=mix(.26+.2*g,.8,max(k,chip));`,
  // Reeds bound at every hand's breadth, green at the foot and gold at the head.
  reed: `float r=atan(p.x-.02,p.z)*15.+p.x*30., s=fract(r)-.5, v=fract(sin(floor(r)*71.3)*937.1), g=cn(p*30.); c=mix(vec3(.115,.125,.040),vec3(.52,.415,.190),clamp(.12+.45*v+.42*p.y/1.7,0.,1.))*(.36+.80*f)*(.70+.42*(1.-4.*s*s))*(.86+.24*g); float tie=smoothstep(.10,.06,abs(fract(p.y*4.6+.15*sin(each*40.))-.5)); c=mix(c,vec3(.12,.075,.036)*(.7+.6*f),tie*.9); H=.007*(1.-4.*s*s)*(1.-tie)+.010*tie; R=.86;`,
  // The others. Your own men, with the colour gone out of them and the mist coming through.
  other: `c=mix(vec3(dot(base,vec3(.3,.59,.11))),base,.42)*vec3(.80,.92,1.02)*1.25; R=.8; G=vec3(.060,.080,.092)*pow(1.-seen,2.)+vec3(.012,.018,.021);`,
};
// Your own spearmen: bare arms and legs, sandals tied to the shin, a tunic with a woven border and a real fringe, and on
// some a coat of scales. STYLE is what the place adds: how many have the coat, its metal, two dyes, and a pattern in the weave.
// The weave of each place: rosettes for the court, tiers of fleece for the south, checked wool for the hills, steps for the
// people of the rocks, and running water for the marshes.
const WEAVES = {
  rosettes: `vec2 k=vec2(ang*5.,y*11.); k.x+=.5*mod(floor(k.y),2.); vec2 e=fract(k)-.5; float ro=smoothstep(.27,.23,length(e)*(1.+.18*cos(atan(e.x,e.y)*8.)))*(1.-smoothstep(.09,.07,length(e))*.8); c=mix(mix(c,dyeA*lum*1.5,.72),dyeB*lum*1.6,ro*.8);`,
  tiers: `if(y<.97){ float k=y*15.+.0, u=fract(k), tongue=abs(fract(ang*4.2+.5*mod(floor(k),2.))-.5)*2.; c*=mix(.55,1.18,smoothstep(.0,.75,u))*(1.-.45*smoothstep(.16,.0,abs(u-.24*tongue)))*(.86+.24*cn(vec3(q.x*90.,y*14.,q.z*90.))); }`,
  bands: `vec2 k=vec2(ang*4.4,y*10.); vec2 e=abs(fract(k)-.5); float a_=smoothstep(.30,.27,e.x), b_=smoothstep(.30,.27,e.y); c=mix(c,dyeB*lum*1.25,(a_+b_)*.36); c=mix(c,vec3(.42,.36,.27)*lum,max(smoothstep(.035,.02,e.x),smoothstep(.045,.03,e.y))*.6);`,
  steps: `vec2 k=vec2(ang*3.2,y*7.5); vec2 e=fract(k)-.5; float st=step(floor(abs(e.x)*10.)*.1,.42-abs(e.y)); float in_=step(floor(abs(e.x)*10.)*.1,.22-abs(e.y)); c=mix(c,dyeB*lum*1.35,(st-in_)*.75);`,
  water: `float k=y*13.+.22*sin(ang*13.), u=abs(fract(k)-.5), alt=mod(floor(k),3.); c=mix(c,(alt<1.?dyeB:dyeA)*lum*1.35,smoothstep(.17,.13,u)*.85);`,
};
const STYLE = {
  gate: { share: .40, metal: [.46, .27, .095], dyes: [[.040, .075, .235], [.30, .075, .035]] },
  sundering: { share: .55, metal: [.44, .255, .095], dyes: [[.24, .050, .035], [.045, .080, .200]], pattern: 'tiers' },
  shrine: { share: .45, metal: [.20, .195, .19], dyes: [[.20, .055, .045], [.10, .115, .13]], pattern: 'bands' },
  treasury: { share: .25, metal: [.36, .19, .075], dyes: [[.045, .085, .175], [.30, .095, .035]], pattern: 'steps' },
  court: { share: .30, metal: [.52, .33, .10], dyes: [[.020, .190, .195], [.50, .235, .035]], pattern: 'rosettes' },
  confluence: { share: .20, metal: [.34, .225, .10], dyes: [[.030, .105, .085], [.25, .235, .175]], pattern: 'water' },
}[HERE.id], v3 = a => `vec3(${a.map(x => x.toFixed(3)).join()})`;
MADE.guard = `float g=cn(p*60.), y=vBody.y; vec3 q=vBody; float ang=atan(q.x,q.z); vec3 dyeA=${v3(STYLE.dyes[0])}, dyeB=${v3(STYLE.dyes[1])}; if(each<.5){ vec3 t=dyeA; dyeA=dyeB; dyeB=t; }
    if(vLimb<.5){ c=mix(vec3(.36,.195,.120),vec3(.200,.104,.064),fract(each*5.3))*(.66+.34*f)*(.86+.16*cn(p*7.))*(.93+.14*cn(p*34.)); R=.60;
      float shoe=smoothstep(.085,.065,y)+(1.-smoothstep(.10,.16,abs(fract(y*11.+ang*.32)-.5)))*step(y,.36)*step(.07,y)*.95; c=mix(c,vec3(.105,.056,.030)*(.75+.5*g),clamp(shoe,0.,1.)); }
    else { float lum=.20+.80*base.r; if(y<${(HEM + .035).toFixed(3)}&&fract(ang*34.)<.42) discard;
      vec3 clothOf=mix(dyeOf,dyeA*1.25,step(.66,fract(each*11.3))*.85); c=clothOf*lum*(.95+.05*sin(y*900.))*(.95+.05*sin(ang*330.))*(.88+.2*cn(vec3(q.x*30.,y*5.,q.z*30.))); R=.9;
      ${WEAVES[STYLE.pattern] || ''}
      float b1=smoothstep(.026,.022,abs(y-${(HEM + .075).toFixed(3)})), b2=smoothstep(.006,.004,abs(y-${(HEM + .118).toFixed(3)})); c=mix(c,dyeA*lum*1.35,b1); c=mix(c,dyeB*lum*1.4,b1*step(.5,abs(fract(ang*9.)-.5)+abs(y-${(HEM + .075).toFixed(3)})*14.)); c=mix(c,dyeB*lum*1.3,b2);
      vec2 sc=vec2(ang*7.6,y*31.); sc.x+=mod(floor(sc.y),2.)*.5; vec2 t=fract(sc)-.5; t.y-=.12; float plate=smoothstep(.56,.44,length(t*vec2(1.05,.86))), worn=step(1.-${STYLE.share.toFixed(2)},fract(each*3.7))*smoothstep(1.015,1.022,y); c=mix(c,${v3(STYLE.metal)}*(.30+.75*plate-.35*t.y)*lum*(.85+.3*fract(sin(dot(floor(sc),vec2(12.9,78.2)))*437.5)),worn); R=mix(R,.40,worn*plate); shine=worn*plate*.72;
      float belt=smoothstep(.026,.023,abs(y-.985)); c=mix(c,vec3(.115,.058,.030)*(.7+.6*lum),belt); R=mix(R,.62,belt); shine*=1.-belt; }
    float dust=smoothstep(.55,.0,y+.12*cn(q*9.)); c=mix(c,vec3(.24,.185,.125),dust*.42);`;
// What they hold. Bronze is found by its colour and made to shine, dull where it was hammered; shafts get their grain.
MADE.arms = `float m=smoothstep(.20,.26,base.r-base.b)*step(.30,base.r), g=cn(vBody*90.), a=cn(vBody*21.); vec3 bronze=mix(vec3(.78,.47,.175),vec3(.52,.33,.14),smoothstep(.45,.8,a))*(.72+.30*g); vec3 wood=base*(.62+.55*cn(vec3(vBody.x*130.,vBody.y*7.,vBody.z*130.))); c=mix(wood,bronze,m); R=mix(.80,.30+.22*a,m); shine=m*.80;`;
// The faces of the big shields, by what they are made of.
MADE.shield_reed = `float back=step(base.r,.12), s=vBody.z*62.+.4*sin(vBody.y*5.), r=abs(fract(s)-.5)*2., v=fract(sin(floor(s)*71.3)*937.1), row=vBody.y*7.2+.12*sin(vBody.z*8.), tie=smoothstep(.13,.09,abs(fract(row)-.5)); c=mix(vec3(.20,.165,.060),vec3(.50,.385,.170),v)*(1.12-.80*r*r)*(.8+.3*cn(vec3(vBody.z*90.,vBody.y*6.,1.))); vec3 rope=vec3(.16,.095,.045)*(.6+.8*abs(fract(vBody.z*44.+vBody.y*30.)-.5)*2.); c=mix(c,rope,tie); c=mix(c,c*.35,back); float boss=smoothstep(.26,.30,base.r-base.b)*step(.38,base.r); c=mix(c,vec3(.52,.29,.10)*(.75+.35*cn(vBody*60.)),boss); R=mix(.86,.34,boss); shine=boss*.85; c*=.65+.35*smoothstep(.36,.9,vBody.y);`;
MADE.shield_other = `float boss=smoothstep(.20,.26,base.r-base.b)*step(.38,base.r); c=base*(.72+.5*cn(vBody*31.))*(.85+.25*cn(vBody*110.)); c=mix(c,vec3(.52,.29,.10)*(.75+.35*cn(vBody*60.)),boss); R=mix(.84,.34,boss); shine=boss*.85;`;
const GRIP_X = '-.285';       // where the pole of a carried banner stands
const done = new WeakSet(), theirs = { value: 0 };
// Called as a wave of the others comes on, and when it has gone.
export const wearFaces = on => { theirs.value = on ? 1 : 0; };
// The wind's clock, for the cloth they carry. render/ranks.js keeps it going.
export const breeze = { value: 0 };
export const isOther = a => !!a.def?.other;
export function skin(root, kind, spent = false) {
  const whole = kind; const both = HERE.id === 'confluence' && kind !== 'guard';
  root.traverse(o => {
    if (o.isMesh && /flag$/.test(o.name)) for (const m of [o.material].flat()) if (!done.has(m)) {
      done.add(m); const own = m.onBeforeCompile, key = m.customProgramCacheKey(); m.customProgramCacheKey = () => key + '-streams';
      m.onBeforeCompile = (s, r) => { own.call(m, s, r); s.uniforms.breeze = breeze; s.vertexShader = 'uniform float breeze;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
        { float k=abs(position.x-(${GRIP_X})), loose=k*(1.5-.5*k), a=k*7.5-breeze*5.2+position.y*1.4; transformed.z+=(.11*sin(a)+.04*sin(a*1.9+1.))*loose; transformed.y+=(.030*sin(a+.7)-.05*k)*loose; }`); }; m.needsUpdate = true; return; }
    if (o.isMesh && /cloak$/.test(o.name)) { o.material.metalness = 0; o.material.roughness = .94; return; }
    const bundle = HERE.foe.carry !== 'jar' && /torch$/.test(o.name); if (!o.isMesh || !bundle && !/(far|near|small)$|helm|limb|shield$|(lance|axe|sword|spear|falchion)$/.test(o.name) || whole === 'guard' && /helm/.test(o.name)) return;
    if (/^Billman . (near|far|small)$/.test(o.name) && !done.has(o.geometry)) { done.add(o.geometry); unman(o.geometry); }
    const kind = /shield$/.test(o.name) ? (HERE.foe.shield === 'reed' ? 'shield_reed' : 'shield_other') : bundle || /(lance|axe|sword|spear|falchion)$/.test(o.name) ? 'arms' : whole, limb = /limb/.test(o.name);
    for (const m of [o.material].flat()) if (!done.has(m)) {
      done.add(m); const own = m.onBeforeCompile, key = m.customProgramCacheKey();
      m.customProgramCacheKey = () => `${key}-short-${kind}-${spent}-${limb}`;
      m.onBeforeCompile = (s, r) => {
        own.call(m, s, r); s.uniforms.theirs = theirs;
        s.vertexShader = 'varying vec3 vBody; varying float vEach,vLimb; varying vec3 vDrawn; attribute float part; attribute vec3 paint;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vBody=position; vLimb=part; vDrawn=paint;\n#ifdef USE_INSTANCING_COLOR\n vEach=fract(dot(instanceColor,vec3(917.31,431.77,263.13)));\n#else\n vEach=' + (/attribute vec4 who/.test(s.vertexShader) ? 'fract(dot(who,vec4(17.3,9.7,5.1,3.3)))' : 'fract(sin(float(gl_InstanceID)*12.9898)*43758.5453)') + ';\n#endif');
        s.fragmentShader = `varying vec3 vBody,vDrawn; varying float vEach,vLimb; uniform float theirs;
          float ch(vec3 p){ p=fract(p*.3183+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
          float cn(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(ch(i),ch(i+vec3(1,0,0)),f.x),mix(ch(i+vec3(0,1,0)),ch(i+vec3(1,1,0)),f.x),f.y),mix(mix(ch(i+vec3(0,0,1)),ch(i+vec3(1,0,1)),f.x),mix(ch(i+vec3(0,1,1)),ch(i+vec3(1,1,1)),f.x),f.y),f.z); }\n` +
          (limb ? s.fragmentShader.replace(/float cell=[\s\S]*?\.06\);/, 'diffuseColor.rgb=vDrawn;') : s.fragmentShader).replace('#include <lights_physical_fragment>', `${limb && kind !== 'guard' ? `if(vLimb>.5&&vBody.y<${(HEM - .02).toFixed(3)}+.13*cn(vBody*19.+vEach*40.)) discard;` : ''}{
            vec3 base=diffuseColor.rgb, p=vBody+vec3(0.,vEach*.9,0.), c=base, G=vec3(0.); float each=vEach, R=.8, shine=0., H=0.;
            #ifdef USE_INSTANCING_COLOR
            vec3 dyeOf=vColor;
            #else
            vec3 dyeOf=vec3(.5);
            #endif
            float f=clamp(sqrt(dot(base,vec3(.3,.59,.11)))*1.9,0.,1.), seen=clamp(dot(normalize(vViewPosition),normal),0.,1.);
            ${both ? `if(theirs>.5){ ${MADE.other} } else { ${MADE[kind]} }` : MADE[kind]}
            c=max(c,vec3(0.)); float own1=fract(each*23.7), own2=fract(each*57.3); diffuseColor.rgb=c*(${whole === 'guard' ? '.86+.28*own1' : '.66+.68*own1*own1+.18*own2'})*mix(vec3(1.),${whole === 'guard' ? 'vec3(1.)' : 'mix(vec3(1.10,.98,.86),vec3(.90,1.0,1.10),own2)'},.8)${spent ? '*.86' : ''}; totalEmissiveRadiance+=G; metalnessFactor=shine; roughnessFactor=clamp(R,.08,1.);
            // The relief: how the height changes from one dot of the screen to the next, less of it the further off he is.
            { vec3 X=dFdx(-vViewPosition), Y=dFdy(-vViewPosition), A=cross(Y,normal), B=cross(normal,X); float det=dot(X,A), hx=dFdx(H), hy=dFdy(H); vec3 t=sign(det)*(hx*A+hy*B); t*=1.-smoothstep(.006,.014,abs(hx)+abs(hy)); float lim=abs(det)*1.3, l=length(t); if(l>lim) t*=lim/l; normal=normalize(abs(det)*normal-t*(1.-smoothstep(9.,30.,length(vViewPosition)))); } }
            #include <lights_physical_fragment>`);
      };
      m.needsUpdate = true;
    }
  });
}

// ---------------------------------------------------------------- cloth
const cloth = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; };
const weave = (x, w, h) => { for (let i = 0; i < 2600; i++) { x.fillStyle = random() < .5 ? 'rgba(0,0,0,.055)' : 'rgba(255,240,210,.055)'; if (i % 2) x.fillRect(random() * w, random() * h, 2 + random() * 40, 1.2); else x.fillRect(random() * w, random() * h, 1.2, 2 + random() * 40); }
  for (let i = 0; i < 9; i++) { const X = random() * w, Y = random() * h, r = 30 + random() * 70, g = x.createRadialGradient(X, Y, 3, X, Y, r); g.addColorStop(0, 'rgba(40,26,14,.16)'); g.addColorStop(1, 'rgba(40,26,14,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); } };
const edge = (x, w, h, col, t = 12) => { x.strokeStyle = col; x.lineWidth = t; x.strokeRect(t / 2, t / 2, w - t, h - t); };
const star = (x, cx, cy, r, n, col, inner = .42) => { x.fillStyle = col; x.beginPath(); for (let i = 0; i < n * 2; i++) { const a = i / n * PI - PI / 2, q = i % 2 ? r * inner : r; x.lineTo(cx + cos(a) * q, cy + sin(a) * q); } x.fill(); };
const wavy = (x, w, y, amp, col, t) => { x.strokeStyle = col; x.lineWidth = t; x.beginPath(); for (let i = -4; i <= w + 4; i += 4) x.lineTo(i, y + amp * sin(i / w * 6 * PI)); x.stroke(); };
const OURS = {
  // The moon over Ur, silver on lapis
  sundering: (x, w, h) => { x.fillStyle = '#1b2f6b'; x.fillRect(0, 0, w, h); edge(x, w, h, '#c9a45a'); x.fillStyle = '#e8e2d0'; x.beginPath(); x.arc(w / 2, h * .44, w * .30, .12 * PI, .88 * PI); x.quadraticCurveTo(w / 2, h * .66, w / 2 + w * .30 * cos(.12 * PI), h * .44 + w * .30 * sin(.12 * PI)); x.fill(); for (let i = 0; i < 3; i++) wavy(x, w, h * .80 + i * 15, 5, '#8fb0c9', 5); },
  // A lamp, on wool dyed with madder
  shrine: (x, w, h) => { x.fillStyle = '#5a1f1e'; x.fillRect(0, 0, w, h); edge(x, w, h, '#b9b3a2'); x.fillStyle = '#c9c2b0'; x.beginPath(); x.moveTo(w * .24, h * .62); x.quadraticCurveTo(w * .5, h * .86, w * .78, h * .60); x.lineTo(w * .24, h * .60); x.fill(); x.fillStyle = '#f0b44a'; x.beginPath(); x.moveTo(w * .5, h * .20); x.quadraticCurveTo(w * .66, h * .44, w * .5, h * .57); x.quadraticCurveTo(w * .34, h * .44, w * .5, h * .20); x.fill(); },
  // Five steps up and five steps up, as the tombs have it, cream on indigo
  treasury: (x, w, h) => { x.fillStyle = '#20304f'; x.fillRect(0, 0, w, h); edge(x, w, h, '#d6a24c'); x.fillStyle = '#eadfc4'; for (const s of [-1, 1]) for (let i = 0; i < 5; i++) x.fillRect(w / 2 + (s < 0 ? -w * .38 : w * .38 - (5 - i) * w * .07), h * .62 - (i + 1) * h * .075, (5 - i) * w * .07, h * .078); x.fillRect(w * .12, h * .62, w * .76, h * .05); x.fillRect(w * .43, h * .70, w * .14, h * .16); },
  // The sun, saffron on turquoise
  court: (x, w, h) => { x.fillStyle = '#0f6f74'; x.fillRect(0, 0, w, h); edge(x, w, h, '#e3a02d', 16); star(x, w / 2, h / 2, w * .37, 16, '#e9a92f', .60); x.fillStyle = '#f7ecd0'; x.beginPath(); x.arc(w / 2, h / 2, w * .15, 0, 7); x.fill(); x.fillStyle = '#b4451d'; x.beginPath(); x.arc(w / 2, h / 2, w * .06, 0, 7); x.fill(); },
  // Two rivers into one, silver on reed green
  confluence: (x, w, h) => { x.fillStyle = '#2f4a34'; x.fillRect(0, 0, w, h); edge(x, w, h, '#cfc7a6'); x.lineCap = 'round'; for (const [col, t] of [['#d7dfdc', 26], ['#2f4a34', 6]]) { x.strokeStyle = col; x.lineWidth = t; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(w / 2 + s * w * .30, h * .12); x.quadraticCurveTo(w / 2 + s * w * .28, h * .44, w / 2, h * .56); x.lineTo(w / 2, h * .88); x.stroke(); } } },
};
const THEIRS = {
  sea: (x, w, h) => { x.fillStyle = '#20302f'; x.fillRect(0, 0, w, h); for (let i = 0; i < 7; i++) wavy(x, w, h * .16 + i * h * .115, 9, i % 2 ? '#5d7f79' : '#8ea79a', 7); },
  river: (x, w, h) => { x.fillStyle = '#30404a'; x.fillRect(0, 0, w, h); for (let i = 0; i < 5; i++) { x.strokeStyle = i % 2 ? '#8aa4b0' : '#c6d3d6'; x.lineWidth = 6; x.beginPath(); for (let j = 0; j <= 40; j++) x.lineTo(w * (.18 + i * .16) + 10 * sin(j * .5 + i), j / 40 * h); x.stroke(); } },
  sand: (x, w, h) => { x.fillStyle = '#7a3a1e'; x.fillRect(0, 0, w, h); x.fillStyle = '#d9a566'; x.beginPath(); x.moveTo(w * .1, h * .8); x.lineTo(w * .5, h * .2); x.lineTo(w * .9, h * .8); x.fill(); x.fillStyle = '#5a2614'; x.fillRect(w * .43, h * .56, w * .14, h * .24); },
  law: (x, w, h) => { x.fillStyle = '#1b1a1d'; x.fillRect(0, 0, w, h); x.fillStyle = '#c2a56c'; for (let j = 0; j < 9; j++) for (let i = 0; i < 8; i++) if (random() < .86) { const X = 26 + i * (w - 52) / 7.4 + random() * 4, Y = 34 + j * (h - 68) / 8; x.beginPath(); if (random() < .6) { x.moveTo(X - 6, Y - 9); x.lineTo(X + 6, Y - 9); x.lineTo(X, Y + 11); } else { x.moveTo(X - 9, Y - 5); x.lineTo(X - 9, Y + 5); x.lineTo(X + 11, Y); } x.fill(); } },
  mist: (x, w, h) => { x.fillStyle = '#6c7f78'; x.fillRect(0, 0, w, h); star(x, w / 2, h / 2, w * .3, 8, '#c9d2c9'); },
};
export const ourCloth = () => cloth(256, 320, (x, w, h) => { OURS[HERE.id](x, w, h); weave(x, w, h); });
export const theirCloth = () => cloth(256, 256, (x, w, h) => { (THEIRS[HERE.foe.cloth] || THEIRS.sea)(x, w, h); weave(x, w, h); });
// Undyed linen and wool, with the odd one dyed.
const LINEN = [[.62, .55, .43], [.52, .44, .33], [.68, .62, .52], [.44, .35, .25], [.30, .17, .11], [.17, .20, .29]], tone = new T.Color();
const spun = new Map();
export const linen = id => { if (spun.has(id)) return spun.get(id); const [r, g, b] = LINEN[id * 7 % LINEN.length], k = .84 + .3 * ((id * 13 % 17) / 17); const c = tone.setRGB(r * k, g * k, b * k).clone(); spun.set(id, c); return c; };

// ---------------------------------------------------------------- what they carry
// Tall shields on the left arm. Each is a curved board with a face of its own.
const SHIELD = {
  reed: { w: .34, high: 1.18, top: 1.54, round: .12, face: (u, t) => { const k = (t * 7) % 1 < .16 ? .45 : .78 + .3 * abs(sin(u * 24)); return [.34 * k, .27 * k, .13 * k]; } },
  river: { w: .36, high: 1.05, top: 1.48, round: .5, face: (u, t) => { const k = .7 + .4 * abs(sin(u * 3 + t * 9)); return [.24 * k, .28 * k, .30 * k]; } },
  tomb: { w: .35, high: 1.22, top: 1.56, round: 0, steps: true, face: (u, t) => { const k = abs(u) > .8 || t > .94 ? .6 : abs(u) < .28 && t > .5 ? .34 : 1; return [.46 * k, .22 * k, .12 * k]; } },
  // Fired brick, tall as a man's chest, glazed blue at the head with a row of flowers, as the wall behind it is.
  wall: { w: .36, high: 1.24, top: 1.58, round: .26, rows: 72, cols: 36, face: (u, t) => { const X = u * 3, row = t * 11, j = floor(row), i = X + (j % 2) * .5, mortar = row % 1 < .16 || Math.abs(i - Math.round(i)) < .07; if (abs(u) > .90 || t > .965 || t < .045) return [.40, .235, .085]; if (t > .20 && t < .34) { const cx = (Math.round(u * 2.2) / 2.2 - u) * .36, cy = (t - .27) * 1.24, q = Math.hypot(cx, cy); return q < .018 ? [.55, .33, .07] : q < .052 ? [.62, .57, .46] : [.016, .040, .20]; } if (t <= .20 || t > .34 && t < .37 || t > .80 && t < .83) return t > .34 ? [.50, .31, .07] : [.018, .050, .235]; const v = Math.abs(sin(j * 41.3 + floor(i + .5) * 17.9) * 43758.5) % 1; return mortar ? [.075, .050, .035] : [.29 + .13 * v, .105 + .06 * v, .050 + .03 * v]; } },
  // A slab of black stone with lines of wedge writing cut in it, ruled off, five rows of points to a line.
  slab: { w: .37, high: 1.30, top: 1.60, round: .28, rows: 72, cols: 36, face: (u, t) => { const j = Math.round(t * 72), i = Math.round((u + 1) * 18), line = floor(j / 6), r = j % 6, cell = floor(i / 3), at = i % 3, v = Math.abs(sin(line * 41.3 + cell * 17.9) * 43758.5) % 1; if (abs(u) > .88 || t > .96 || t < .06) return [.115, .115, .122]; if (r === 0) return [.030, .031, .035]; const cut = v < .16 ? false : v < .62 ? (r === 2 || (at === 1 && r > 1 && r < 5)) && !(r === 2 && at === 2) : v < .84 ? r === 3 && at < 2 : at === (r % 3); return cut ? [.52, .45, .32] : [.052 + .012 * sin(u * 5 + t * 7), .052, .057]; } },
};
export function bigShield(kind) {
  const S = SHIELD[kind] || SHIELD.reed, p = [], c = [], ix = [], rows = S.rows || 26, cols = S.cols || 18;
  const half = t => (S.steps ? S.w * (t < .05 ? .45 : t < .10 ? .72 : 1) : S.w * (t < S.round ? max(.05, (1 - (1 - t / S.round) ** 2) ** .5) : 1));
  for (const back of [0, 1]) for (let j = 0; j <= rows; j++) for (let i = 0; i <= cols; i++) {
    const t = j / rows, u = i / cols * 2 - 1, across = u * half(t); p.push(-.45 + .26 * across * across / S.w + back * .035, S.top - t * S.high, -.05 + across);
    c.push(...(back ? [.10, .065, .038] : S.face(u, t)));
    if (j < rows && i < cols) { const n = back * (rows + 1) * (cols + 1) + j * (cols + 1) + i; if (back) ix.push(n, n + 1, n + cols + 2, n, n + cols + 2, n + cols + 1); else ix.push(n, n + cols + 2, n + 1, n, n + cols + 1, n + cols + 2); }
  }
  const off = (rows + 1) * (cols + 1), rim = (a, b) => ix.push(a, b, b + off, a, b + off, a + off, a, b + off, b, a, a + off, b + off); for (let i = 0; i < cols; i++) { rim(i, i + 1); rim(rows * (cols + 1) + i, rows * (cols + 1) + i + 1); } for (let j = 0; j < rows; j++) { rim(j * (cols + 1), (j + 1) * (cols + 1)); rim(j * (cols + 1) + cols, (j + 1) * (cols + 1) + cols); }
  const boss = p.length / 3; for (let j = 0; j <= 4; j++) for (let i = 0; i <= 14; i++) { const a = i / 14 * 2 * PI, q = j / 4 * PI / 2; p.push(-.452 - .085 * sin(q), S.top - S.high * .44 + .105 * cos(q) * sin(a), -.05 + .105 * cos(q) * cos(a)); c.push(.40, .235, .085); if (j < 4 && i < 14) { const n = boss + j * 15 + i; ix.push(n, n + 15, n + 1, n + 1, n + 15, n + 16); } }
  const g = new T.BufferGeometry(), n = p.length / 3, id = new Uint8Array(4 * n), weight = new Uint8Array(4 * n); for (let i = 0; i < n; i++) { id[4 * i] = 5; weight[4 * i] = 255; }
  g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); g.setAttribute('jointId', new T.BufferAttribute(id, 4)); g.setAttribute('influence', new T.BufferAttribute(weight, 4, true)); return g;
}
// What a man with work to do has on his shoulder: a jar of the sea, a sack for other people's gold, a wet bundle of reeds.
export function carried(s) {
  const turn = (list, col, sides = 20) => list.reduce(([y, r], [y2, r2]) => (s.rod(y, y2, r, r2, col, sides), [y2, r2]));
  const JAR = [.34, .17, .085], HIDE = [.12, .065, .035], what = HERE.foe.carry;
  if (what === 'sack') { turn([[.14, .02], [.17, .09], [.23, .135], [.31, .150], [.39, .135], [.46, .095], [.51, .050], [.54, .040], [.58, .068]], [.19, .125, .070]); return s.rod(.515, .54, .050, .050, HIDE, 14); }
  if (what === 'bundle') { for (let i = 0; i < 22; i++) { const a = i * 2.4, r = .018 * i ** .62, k = .7 + .5 * (i * 7 % 5) / 5; s.rod(-.38 - .02 * (i % 4), .74 + .04 * (i % 5), .017, .008, [.23 * k, .26 * k, .09 * k], 5, r * cos(a), r * sin(a)); } for (const y of [-.16, .16, .48]) s.rod(y, y + .035, .125, .125, HIDE, 14); return s; }
  turn([[.16, .045], [.20, .09], [.26, .128], [.33, .154], [.41, .165], [.48, .152], [.54, .122], [.585, .086], [.61, .064], [.64, .062], [.665, .086]], JAR);
  return s.rod(.63, .631, .06, .001, [.05, .10, .12], 14).rod(.41, .43, .168, .168, HIDE, 20).bar(JAR, [.066, .63, 0], [.15, .5, 0], .014).bar(JAR, [-.066, .63, 0], [-.15, .5, 0], .014);
}
