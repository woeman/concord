// What the other side is made of in each battle, and what each side carries. The bodies are Yew's own: the cloth and
// flesh are taken off them in the shader and silt, river water, sand, stone or reed put on.
import * as T from '../../../yew/three.module.min.js';
import { HERE } from '../data/index.js';

const { sin, cos, max, min, floor, PI, abs, random } = Math;
// f: how light the body under it was, which keeps the folds. p: a point on the body, in metres, that moves with it.
// each: a number from 0 to 1 that is this man's own. seen: how squarely he is seen. Sets c (colour), R (roughness), G (its own light).
const MADE = {
  // Harbour silt, still wet: dark, sliding, with shell and weed in it and a skin of water that catches the sky.
  silt: `float a=cn(p*2.1), g=cn(p*24.), slide=cn(vec3(p.x*9.,p.y*1.6,p.z*9.)); c=mix(vec3(.040,.040,.036),vec3(.175,.160,.130),.22+.60*f+.22*slide)*(.74+.42*a); c=mix(c,vec3(.050,.075,.030),smoothstep(.60,.78,cn(p*3.3+9.))*.7);
    float shell=smoothstep(.80,.84,cn(p*17.+4.)); c=mix(c,vec3(.62,.58,.50),shell*.8); R=mix(.20,.62,smoothstep(.35,.75,slide))+.12*g; R=mix(R,.5,shell); c*=.72+.40*smoothstep(-.1,1.4,p.y);`,
  // Cold river stone with water running over it, ice where it stands still.
  river: `float a=cn(p*1.8), g=cn(p*21.), v=1.-smoothstep(.0,.045,abs(cn(p*2.7+3.)-.5)); c=mix(vec3(.085,.105,.120),vec3(.330,.375,.395),.20+.62*f)*(.78+.36*a)*(.90+.18*g); c=mix(c,vec3(.55,.60,.62),v*.5); float ice=smoothstep(.56,.72,cn(vec3(p.x*3.,p.y*1.5,p.z*3.)+7.)); c=mix(c,vec3(.44,.60,.68),ice*.55); R=mix(.46,.10,ice)+.10*g; G=vec3(.030,.052,.066)*pow(1.-seen,2.5);`,
  // Desert sand that has kept the beds it was laid in. It blows off at the edges.
  sand: `float y=p.y+.10*cn(p*2.)+.05*p.x, bed=y*15., v=fract(sin(floor(bed)*91.7)*4375.5), g=cn(p*48.); c=mix(vec3(.34,.130,.060),vec3(.66,.36,.170),v); c=mix(c,vec3(.72,.52,.33),step(.86,v)*.8); c*=(.42+.80*f)*(.80+.40*g); float ln=smoothstep(.0,.16,fract(bed))*smoothstep(1.,.84,fract(bed)); c*=.80+.20*ln; R=.96;`,
  // Dressed desert sandstone, darker, cut square, for the guards.
  tomb: `float a=cn(p*1.6), g=cn(p*26.), st=sin((p.x+p.z+p.y*1.2)*150.); c=mix(vec3(.20,.075,.045),vec3(.50,.235,.125),.22+.62*f)*(.80+.34*a)*(.92+.08*st)*(.88+.2*g); float cr=1.-smoothstep(.0,.035,abs(cn(p*4.+9.)-.5)); c*=1.-.55*cr*step(.45,a); c=mix(c,vec3(.10,.045,.035),smoothstep(.58,.8,cn(vec3(p.x*4.,p.y*.8,p.z*4.)+2.))*.6); R=.9;`,
  // Black diorite, polished once, with the law cut into every part of it in small wedges.
  stone: `float a=cn(p*1.9), g=cn(p*30.); c=mix(vec3(.022,.023,.027),vec3(.125,.125,.132),.15+.62*f)*(.80+.40*a); vec2 w=vec2(atan(p.x,p.z)*2.6,p.y*17.), id=floor(vec2(w.x*3.1,w.y)), t=fract(vec2(w.x*3.1,w.y))-.5; float v=fract(sin(dot(id,vec2(12.9,78.2)))*43758.5), k=step(v,.80)*smoothstep(.12,.02,abs(t.x+.3*(v-.4))-.20*smoothstep(-.2,.4,t.y))*step(-.34,t.y)*step(t.y,.34); c=mix(c,vec3(.50,.43,.31),k*.62); float chip=smoothstep(.70,.80,cn(p*5.+3.)); c=mix(c,vec3(.17,.165,.16),chip*.6); R=mix(.26+.2*g,.8,max(k,chip));`,
  // Reeds bound at every hand's breadth, green at the foot and gold at the head.
  reed: `float r=atan(p.x-.02,p.z)*15.+p.x*30., s=fract(r)-.5, v=fract(sin(floor(r)*71.3)*937.1), g=cn(p*30.); c=mix(vec3(.115,.125,.040),vec3(.52,.415,.190),clamp(.12+.45*v+.42*p.y/1.7,0.,1.))*(.36+.80*f)*(.70+.42*(1.-4.*s*s))*(.86+.24*g); float tie=smoothstep(.10,.06,abs(fract(p.y*4.6+.15*sin(each*40.))-.5)); c=mix(c,vec3(.12,.075,.036)*(.7+.6*f),tie*.9); R=.86;`,
  // The others. Your own men, with the colour gone out of them and the mist coming through.
  other: `c=mix(vec3(dot(base,vec3(.3,.59,.11))),base,.42)*vec3(.80,.92,1.02)*1.25; R=.8; G=vec3(.060,.080,.092)*pow(1.-seen,2.)+vec3(.012,.018,.021);`,
};
// Your own spearmen: a linen tunic to the knee with a fringe, bare arms and legs, sandals, a wide belt and a coat of bronze scales.
MADE.guard = `float g=cn(p*60.), y=p.y; vec3 q=vBody; float arm=smoothstep(.235,.27,abs(q.x)), leg=smoothstep(.56,.53,q.y); vec3 flesh=mix(vec3(.36,.195,.120),vec3(.215,.112,.068),each); vec3 tint=dyeOf*(.40+.72*f)*(.96+.04*sin(q.y*520.))*(.88+.16*cn(vec3(q.x*30.,q.y*5.,q.z*30.)))*(.9+.16*g);
    c=mix(tint,flesh*(.42+.80*f),max(leg,arm*step(q.y,1.33))); float fringe=smoothstep(.03,.0,abs(q.y-.575)); c=mix(c,tint*(.5+.7*step(0.,sin(q.x*300.+q.z*300.))),fringe*(1.-arm)); R=.86;
    vec2 sc=vec2(q.x*34.+q.z*20.*sign(q.x),q.y*30.); sc.x+=mod(floor(sc.y),2.)*.5; vec2 t=fract(sc)-.5; float scale_=smoothstep(.52,.36,length(t*vec2(1.,.9)+vec2(0.,-.1))), mail_=smoothstep(1.015,1.03,q.y)*smoothstep(1.46,1.44,q.y)*(1.-arm)*step(.35,each); c=mix(c,vec3(.44,.255,.095)*(.35+.85*scale_)*(.5+.75*f),mail_); R=mix(R,.36,mail_); shine=mail_*.75;
    float shawl=smoothstep(1.455,1.47,q.y); c=mix(c,mix(vec3(.24,.055,.040),vec3(.055,.085,.190),step(.5,fract(each*7.)))*(.35+.9*f),shawl); R=mix(R,.9,shawl); shine*=1.-shawl;
    float belt=smoothstep(.042,.034,abs(q.y-.985))*(1.-arm); c=mix(c,vec3(.12,.060,.032)*(.6+.6*f),belt); float shoe=smoothstep(.085,.06,q.y)+.8*smoothstep(.018,.008,abs(fract(q.y*7.)-.5)*.14)*step(q.y,.34)*leg; c=mix(c,vec3(.13,.070,.036)*(.6+.7*f),clamp(shoe,0.,1.)); float dust=smoothstep(.42,.0,q.y+.1*cn(q*9.)); c=mix(c,vec3(.24,.185,.125),dust*.5);`;
const done = new WeakSet(), theirs = { value: 0 };
// Called as a wave of the others comes on, and when it has gone.
export const wearFaces = on => { theirs.value = on ? 1 : 0; };
export const isOther = a => !!a.def?.other;
export function skin(root, kind, spent = false) {
  const both = HERE.id === 'confluence';
  root.traverse(o => {
    if (!o.isMesh || !/(far|near|small)$|helm/.test(o.name) || kind === 'guard' && /helm/.test(o.name)) return;
    for (const m of [o.material].flat()) if (!done.has(m)) {
      done.add(m); const own = m.onBeforeCompile, key = m.customProgramCacheKey();
      m.customProgramCacheKey = () => `${key}-short-${kind}-${spent}`;
      m.onBeforeCompile = (s, r) => {
        own.call(m, s, r); s.uniforms.theirs = theirs;
        s.vertexShader = 'varying vec3 vBody; varying float vEach;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vBody=position; vEach=fract(sin(float(gl_InstanceID)*12.9898)*43758.5453);');
        s.fragmentShader = `varying vec3 vBody; varying float vEach; uniform float theirs;
          float ch(vec3 p){ p=fract(p*.3183+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
          float cn(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(ch(i),ch(i+vec3(1,0,0)),f.x),mix(ch(i+vec3(0,1,0)),ch(i+vec3(1,1,0)),f.x),f.y),mix(mix(ch(i+vec3(0,0,1)),ch(i+vec3(1,0,1)),f.x),mix(ch(i+vec3(0,1,1)),ch(i+vec3(1,1,1)),f.x),f.y),f.z); }\n` +
          s.fragmentShader.replace('#include <lights_physical_fragment>', `{
            vec3 base=diffuseColor.rgb, p=vBody+vec3(0.,vEach*.9,0.), c=base, G=vec3(0.); float each=vEach, R=.8, shine=0.;
            #ifdef USE_INSTANCING_COLOR
            vec3 dyeOf=vColor;
            #else
            vec3 dyeOf=vec3(.5);
            #endif
            float f=clamp(sqrt(dot(base,vec3(.3,.59,.11)))*1.9,0.,1.), seen=clamp(dot(normalize(vViewPosition),normal),0.,1.);
            ${both ? `if(theirs>.5){ ${MADE.other} } else { ${MADE[kind]} }` : MADE[kind]}
            c=max(c,vec3(0.)); diffuseColor.rgb=c*(.90+.2*each)${spent ? '*.86' : ''}; totalEmissiveRadiance+=G; metalnessFactor=shine; roughnessFactor=clamp(R,.08,1.); }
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
export const linen = id => { const [r, g, b] = LINEN[id * 7 % LINEN.length], k = .84 + .3 * ((id * 13 % 17) / 17); return tone.setRGB(r * k, g * k, b * k).clone(); };

// ---------------------------------------------------------------- what they carry
// Tall shields on the left arm. Each is a curved board with a face of its own.
const SHIELD = {
  reed: { w: .34, high: 1.18, top: 1.54, round: .12, face: (u, t) => { const k = (t * 7) % 1 < .16 ? .45 : .78 + .3 * abs(sin(u * 24)); return [.34 * k, .27 * k, .13 * k]; } },
  river: { w: .36, high: 1.05, top: 1.48, round: .5, face: (u, t) => { const k = .7 + .4 * abs(sin(u * 3 + t * 9)); return [.24 * k, .28 * k, .30 * k]; } },
  tomb: { w: .35, high: 1.22, top: 1.56, round: 0, steps: true, face: (u, t) => { const k = abs(u) > .8 || t > .94 ? .6 : abs(u) < .28 && t > .5 ? .34 : 1; return [.46 * k, .22 * k, .12 * k]; } },
  slab: { w: .37, high: 1.30, top: 1.60, round: .28, face: (u, t) => { const k = abs(u) > .84 || t > .95 ? 1.6 : (t * 13 % 1 < .5 && abs(sin(u * 31 + floor(t * 13) * 7)) > .5) ? 3.4 : 1; return [.055 * k, .054 * k, .056 * k]; } },
};
export function bigShield(kind) {
  const S = SHIELD[kind] || SHIELD.reed, p = [], c = [], ix = [], rows = 26, cols = 18;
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
  if (what === 'sack') { turn([[.12, .02], [.15, .10], [.22, .155], [.31, .178], [.40, .165], [.48, .115], [.53, .055], [.56, .042], [.60, .075]], [.36, .25, .15]); return s.rod(.535, .56, .050, .050, HIDE, 14); }
  if (what === 'bundle') { for (let i = 0; i < 22; i++) { const a = i * 2.4, r = .018 * i ** .62, k = .7 + .5 * (i * 7 % 5) / 5; s.rod(-.38 - .02 * (i % 4), .74 + .04 * (i % 5), .017, .008, [.23 * k, .26 * k, .09 * k], 5, r * cos(a), r * sin(a)); } for (const y of [-.16, .16, .48]) s.rod(y, y + .035, .125, .125, HIDE, 14); return s; }
  turn([[.16, .045], [.20, .09], [.26, .128], [.33, .154], [.41, .165], [.48, .152], [.54, .122], [.585, .086], [.61, .064], [.64, .062], [.665, .086]], JAR);
  return s.rod(.63, .631, .06, .001, [.05, .10, .12], 14).rod(.41, .43, .168, .168, HIDE, 20).bar(JAR, [.066, .63, 0], [.15, .5, 0], .014).bar(JAR, [-.066, .63, 0], [-.15, .5, 0], .014);
}
