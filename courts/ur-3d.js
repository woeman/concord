// Saga I at Ur: the quay before the moon god's ziggurat at first light, with the spring tide coming in, and then, for the second half
// of the match, the same quay with the flood closed over it. The set is courts/build/ur.py.
// Agora holds this match in one arena with two floors ('gate' above, 'shrine' below) and a fall between them. This is that arena,
// with the same calls, so the match, its saves and its philosophers never know. If our pictures can't be reached, Agora's own opens.
import * as T from 'three';
import { filmSet } from './motion-film.js';
import { lift } from './lift.js';
import { reducedMotion } from '../../Agora/bestiary/js/display.js';
import { veil } from '../../Agora/bestiary/js/fight-camera.js';
import { stand } from './framing.js';
import { dressUr } from './ur-materials.js';
import { prepareUrWorld, makeUrWorld } from './ur-world.js';
import { physicalDryGate } from './ur-dry-room.js';

const here = new URL('./', import.meta.url).href;
const FIRES = [[-6.0, 1.34, -7.0, .72], [6.0, 1.34, -7.0, .72], [-7.0, 1.28, 4.9, .70], [7.0, 1.28, 4.9, .70]];                        // in the four copper bowls
const GATE = {
    id: 'ur', name: 'Ur',
    A: { fog: [0xb79aa6, 60, 220], hemi: [0xb9b8dc, 0x8a6650, 1.15], sun: [0xffc893, 2.7, -10, 8, 15.2], exposure: 1, dais: 0x2a2320 }, // the sun stands where ur.py has it
    fires: FIRES, fire: .26, shade: [0x1c1420, .50], motes: { n: 70, low: [-7, .2, -8], size: [14, 4, 14], tone: 0xffd0a0 },
};
const SETS = { gate:filmSet(GATE), shrine: filmSet({
    id: 'ur-deep', name: 'Ur, under the flood',
    A: { fog: [0x0a3a48, 40, 160], hemi: [0x9fe0e2, 0x1c4a50, 1.25], sun: [0xc8fff4, 2.0, 3, 15, 7], exposure: 1, dais: 0x0c2a30 },
    fires: [], fire: 0, shade: [0x03181c, .46], motes: { n: 220, low: [-9, .1, -10], size: [18, 7, 17], tone: 0x8fd8d4 },                // silt, hanging
  }),
};
// The physical gate never samples the dry film. Fetch only its tiny native
// camera calibration in parallel, then fall back to the complete unmodified
// projection if geometry, maps or calibration fails. Wet film stays native.
const dryGate=physicalDryGate(GATE);
let agora=null,worldPacket=null;
try{
  [worldPacket]=await Promise.all([prepareUrWorld(),dryGate.prepare(here)]);
  SETS.gate=dryGate;
}catch(e){
  worldPacket=null;
  console.warn('Concord: Ur full geometry unavailable; original court retained.',e);
  try{await SETS.gate.prepare(here);}catch(e){
    console.warn('Concord: Ur could not be opened, so Agora’s own room is used.',e);
    agora=await import('../../Agora/bestiary/js/sundering/arena.js?own');
  }
}
const below = agora ? null : SETS.shrine.prepare(here).then(() => true, e => { console.warn('Concord: the drowned quay could not be fetched, so the match stays on the dry one.', e); return false; });
let drowned = false; below?.then(ok => { drowned = ok; });
if (!agora && new URLSearchParams(location.search).get('depth') === 'shrine') await below;

const { min, max, sin } = Math, clamp = v => min(1, max(0, v)), ease = (t, a, b) => { t = clamp((t - a) / (b - a)); return t * t * (3 - 2 * t); };
const NOISE = `float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}`;

// (Far off it comes in last: the edges of distant palms lie on the ground behind them, and pale water there would ring each one.)
// The flood as it comes over the quay: a sheet that climbs the picture's own relief, so it finds the steps and the walls by itself.
const FLOOD_V = `uniform float level,hour; varying vec3 spot; void main(){ vec4 w=modelMatrix*vec4(position,1.); w.y=level+.05*sin(w.x*.9+hour*1.7)*sin(w.z*.7-hour*1.3)+.02*sin(w.x*2.7-hour*2.9+w.z*1.9); spot=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`;
const FLOOD_F = `uniform float hour,level,deep,here; varying vec3 spot; ${NOISE}
  float swell(vec2 p){ return n(p*.55+vec2(hour*.6,hour*.35))*.55+n(p*1.5-vec2(hour*.7,-hour*.5))*.28+n(p*4.1+vec2(-hour*.9,hour*1.1))*.12+n(p*10.3-hour*1.7)*.05; }
  void main(){ vec2 p=spot.xz; float far=length(cameraPosition-spot), e=.03+far*.004, s=swell(p); vec3 up=normalize(vec3((s-swell(p+vec2(e,0.)))/e*.55,1.,(s-swell(p+vec2(0.,e)))/e*.55)); up=normalize(mix(up,vec3(0.,1.,0.),smoothstep(20.,120.,far)*.8));
    vec3 see=normalize(cameraPosition-spot), back=reflect(-see,up); float sky=.03+.97*pow(1.-clamp(dot(see,up),0.,1.),4.);
    vec3 water=mix(vec3(.010,.045,.062),vec3(.050,.135,.135),s), air=mix(vec3(.62,.40,.40),vec3(.23,.24,.38),clamp(back.y*1.3,0.,1.));
    vec3 c=mix(water,air,clamp(sky,0.,.85)*mix(.62,1.,smoothstep(8.,60.,far))); c+=vec3(1.,.72,.45)*pow(max(dot(back,normalize(vec3(-.50,.40,.76))),0.),60.)*.8;
    float foam=smoothstep(.60,.78,n(p*2.3+hour*.8)*.5+n(p*6.1-hour*1.1)*.3+n(p*17.+hour)*.2)*smoothstep(.55,.75,s); c=mix(c,vec3(.72,.62,.56),foam*.55*(1.-deep*.6));
    gl_FragColor=vec4(c,mix(.70,.97,deep)*here*mix(1.,smoothstep(1.2,5.,level),smoothstep(17.,27.,far)));
    #include <colorspace_fragment>
  }`;
// The line of the water crossing the lens, and the murk behind it.
const LENS_V = 'varying vec2 q; void main(){ q=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }';
const LENS_F = `uniform float line,murk,hour,wide; varying vec2 q; ${NOISE}
  void main(){ vec2 p=vec2(q.x*wide,q.y); float edge=line+.028*sin(p.x*5.+hour*3.1)+.016*sin(p.x*13.-hour*4.7)+.03*(n(vec2(p.x*3.,hour*1.5))-.5);
    float under=1.-smoothstep(-.004,.004,q.y-edge), lip=exp(-abs(q.y-edge)*70.);
    float froth=0.; for(int i=0;i<5;i++){ float k=float(i),z=5.+k*k*1.9; vec2 g=vec2(p.x*z+sin(p.y*5.+hour*2.+k)*.35,(p.y-hour*(.50+.13*k))*z+k*3.7),id=floor(g); vec2 at=vec2(.2+.6*h(id+k*3.1),.2+.6*h(id+k+9.7)); float r=.035+.13*h(id+k+4.3)*h(id+k+23.1),d=length(fract(g)-at); float on=step(.72-.34*murk,h(id+k+17.9));
      froth+=on*(smoothstep(r,r*.82,d)*.16+smoothstep(r*.28,0.,abs(d-r*.86))*.55+smoothstep(r*.32,0.,length(fract(g)-at-vec2(-r*.32,r*.36)))*.9)*(1.-k*.12); }
    froth+=smoothstep(.42,.80,n(vec2(p.x*3.+n(p*7.-hour)*.9,p.y*2.-hour*1.6+n(p*6.+9.)*.7))*.55+n(vec2(p.x*9.+n(p*17.)*.8,p.y*6.-hour*3.))*.45)*.30;
    vec3 c=mix(vec3(.004,.062,.082),vec3(.020,.165,.185),q.y)+froth*vec3(.26,.40,.40)*smoothstep(0.,.8,murk);
    gl_FragColor=vec4(mix(c,vec3(.80,.90,.86),lip*.55),max(under*murk,lip*.75*step(.001,line)*step(line,1.12))); }`;
// Under water: light let down in shafts, and the net of it moving over the bricks.
const SHAFT_F = `uniform float hour; varying vec2 q; ${NOISE} void main(){ float x=q.x*6.+q.y*.9; float a=n(vec2(x*1.3+hour*.10,hour*.07))*.65+n(vec2(x*3.7-hour*.16,3.))*.35; a=smoothstep(.50,.86,a)*smoothstep(.02,.45,q.y)*smoothstep(0.,.18,q.x)*smoothstep(1.,.82,q.x); gl_FragColor=vec4(vec3(.10,.30,.30)*a*.62,1.); }`;
const NET_F = `uniform float hour; varying vec2 q; ${NOISE} void main(){ vec2 p=(q-.5)*19.; vec2 r=p+vec2(.8*n(p*.8+hour*.22),.8*n(p*.9-hour*.19)); float a=n(r*1.1+vec2(hour*.26,-hour*.15)),b=n(r*1.5-vec2(hour*.20,hour*.24)+7.); float web=pow(1.-abs(a-b)*1.7,11.);
    gl_FragColor=vec4(vec3(.070,.125,.115)*web*smoothstep(.5,.30,length(q-.5)),1.); }`;
const PLAIN_V = 'varying vec2 q; void main(){ q=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }';

// A rush of water, made on the spot: low noise that swells, then shuts to a rumble as the ears go under.
function rush(up, volume) {
  if (!(volume > 0)) return () => {};
  try {
    const x = new (window.AudioContext || window.webkitAudioContext)(), n = x.sampleRate * 7, buf = x.createBuffer(2, n, x.sampleRate);
    for (let c = 0; c < 2; c++) { const d = buf.getChannelData(c); let b = 0; for (let i = 0; i < n; i++) { b = .985 * b + .10 * (Math.random() * 2 - 1); d[i] = b + .10 * (Math.random() * 2 - 1); } }
    const s = x.createBufferSource(), f = x.createBiquadFilter(), g = x.createGain(), t = x.currentTime; s.buffer = buf; f.type = 'lowpass'; f.Q.value = .8; s.connect(f).connect(g).connect(x.destination);
    const keys = up ? [[0, 180, .0], [1.2, 700, .35], [2.9, 2600, .85], [3.35, 240, .9], [4.4, 170, .45], [6.3, 120, 0]] : [[0, 150, .0], [.8, 260, .55], [1.5, 2300, .85], [3.2, 1200, .5], [5.2, 500, 0]];
    f.frequency.setValueAtTime(keys[0][1], t); g.gain.setValueAtTime(.0001, t); for (const [at, hz, v] of keys.slice(1)) { f.frequency.linearRampToValueAtTime(hz, t + at); g.gain.linearRampToValueAtTime(max(.0001, v * volume * .8), t + at); }
    s.start(); s.stop(t + 6.6); s.onended = () => x.close();
    return () => { try { g.gain.cancelScheduledValues(x.currentTime); g.gain.setTargetAtTime(.0001, x.currentTime, .08); setTimeout(() => x.state !== 'closed' && x.close(), 500); } catch {} };
  } catch { return () => {}; }
}

export const makeArena = agora ? agora.makeArena : function makeArena(board, level, volume) {
  const world = worldPacket ? makeUrWorld(worldPacket,board) : null;
  // Only the physical dry gate needs the extended far plane. The original
  // depth-projected shrine retains its native clip distance and fixed camera.
  const formerFar = board.C.far;
  const R = board.R, root = new T.Group(), hour = { value: 0 }, beat = { value: 0 }; root.name = 'Ur';
  if(world) root.add(world.root);
  let now = null, at = level, ended = false, arrived = false, given = 0, cutting = false; const pose = lift(C => SETS[now].cameraPose(C));
  stand.at = pose;
  // The original photographed pose looks beyond the board to frame the
  // temple. When a player explicitly enters full orbit, pivot around the
  // actual board instead of dragging that distant point sideways behind
  // the left/right controls. Home keeps the exact original front view;
  // zoom, pan, unit rays and all subsequent native orbit controls are intact.
  const choices=board.cameraChoices, originalFree=choices?.free;
  const worldFree=world&&originalFree?function(home,look){
    const before=this.orbit,result=originalFree.call(this,home,look);
    if(!before&&this.orbit&&now==='gate'){
      this.orbit.look=[0,1.30,0];
      this.orbit.distance=Math.max(this.orbit.distance,21.0);
    }
    return result;
  }:null;
  if(worldFree)choices.free=worldFree;
  const made = [], keep = o => { made.push(o); return o; };
  const material = (vertexShader, fragmentShader, uniforms, more) => new T.ShaderMaterial({ vertexShader, fragmentShader, uniforms, transparent: true, depthWrite: false, toneMapped: false, ...more });
  const glow = { blending: T.AdditiveBlending };
  // the water's own light, only under the flood
  const under = new T.Group(); root.add(under); under.visible = false;
  const net = keep(new T.Mesh(new T.PlaneGeometry(19, 19).rotateX(-Math.PI / 2), material(PLAIN_V, NET_F, { hour }, { ...glow, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }))); net.position.y = .052; net.renderOrder = -1; under.add(net);
  for (const [x, z, w, turn] of [[-6.5, -8.5, 13, .10], [7, -10.5, 15, -.08], [0, -15, 26, .02]]) { const m = keep(new T.Mesh(new T.PlaneGeometry(w, 13), material(PLAIN_V, SHAFT_F, { hour }, { ...glow, side: T.DoubleSide }))); m.position.set(x, 5.8, z); m.rotation.z = turn; m.renderOrder = 2; under.add(m); }
  // the flood itself, only while it moves
  let flood=null,lens=null;
  function buildCinematic(){
    if(flood)return;
    flood = keep(new T.Mesh(new T.PlaneGeometry(260, 260, 150, 150).rotateX(-Math.PI / 2), material(FLOOD_V, FLOOD_F, { hour: beat, level: { value: -.1 }, deep: { value: 0 }, here: { value: 0 } }, { depthWrite: true }))); flood.position.z = -90; flood.frustumCulled = false; flood.renderOrder = -2; flood.visible = false; root.add(flood);
    lens = keep(new T.Mesh(new T.PlaneGeometry(2, 2), material(LENS_V, LENS_F, { line: { value: -.2 }, murk: { value: 1 }, hour: beat, wide: { value: 1.6 } }, { depthTest: false }))); lens.frustumCulled = false; lens.renderOrder = 1e4; lens.visible = false; root.add(lens);
  }

  function light() {
    const A = worldLight(now); if (!board.sun || !board.arena) return;
    board.S.background?.set?.(A.fog[0]); if (board.S.fog) { board.S.fog.color.set(A.fog[0]); board.S.fog.near = A.fog[1]; board.S.fog.far = A.fog[2]; }
    board.hemi.color.set(A.hemi[0]); board.hemi.groundColor.set(A.hemi[1]); board.hemi.intensity = A.hemi[2]; board.sun.color.set(A.sun[0]); board.sun.intensity = A.sun[1]; board.sun.position.set(A.sun[2], A.sun[3], A.sun[4]); R.toneMappingExposure = A.exposure;
  }
  let room = null; const SETS_A = {}, rooms = {};
  // Native 3D illumination only; the original baked court keeps its
  // unmodified fallback light, camera and gameplay. Muted warmth and true
  // material shading replace the cold fill used to grade the old picture.
  const worldLight=which=>{
    const A=SETS_A[which];
    if(!world||!A||which!=='gate')return A;
    return {...A,fog:[0xb09a96,32,106],hemi:[0xc9c3df,0x725847,.91],sun:[0xffd4ae,3.65,-10,8,15.2],exposure:1.02};
  };
  // Both halves are kept once built. Each remembers the board as it found it, so they are put away last first (dispose).
  const build = which => rooms[which] ??= which === 'gate' && !world ? dressUr(SETS[which].makeArena(board)) : SETS[which].makeArena(board);
  // Prefetch the untouched shrine assets eagerly; compile on the first
  // native visible gate's idle queue, rather than before its first picture.
  // Stagger the other view and cinematic shaders; reduced-motion play skips
  // the flood/lens cinematic, so never warm that unused effect.
  let readyStarted=false;
  const idle=f=>(window.requestIdleCallback||(fn=>setTimeout(fn,120)))(f,{timeout:6000});
  const compile=o=>(R.extensions.has('KHR_parallel_shader_compile')?R.compileAsync(o,board.C,board.S):Promise.resolve(R.compile(o,board.C,board.S)));
  function ready(){
    if(readyStarted)return;readyStarted=true;
    below.then(ok=>{if(!ok)return;
      const warm=()=>idle(async()=>{
        if(gone||cutting)return;
        try{
          const other=build(now==='shrine'?'gate':'shrine');
          await compile(other.root);
          const calm=board.still||reducedMotion();if(!calm)buildCinematic();
          const more=calm?[under]:[under,flood,lens];
          for(const o of more){if(gone||cutting)return;await new Promise(resolve=>idle(resolve));if(!gone&&!cutting)await compile(o);}
        }catch(e){console.warn('Concord: the flood will be made when it comes.',e);}
      });
      // Do not begin a large synchronous shader warm-up in the first-paint
      // task. Direct level transitions still build the original wet room.
      setTimeout(warm,1800);
    });
  }
  function open(which) {
    if (which === 'shrine' && !drowned) { below.then(ok => { if (ok && at === 'shrine' && !ended && !gone && !cutting) open('shrine'); }); which = 'gate'; } // still on its way: the dry quay until it is here
    if (which === now) return;
    if (room) root.remove(room.root);
    now = which; room = build(which); SETS_A[which] = room.A; root.add(room.root); under.visible = which === 'shrine';
    if (world) {
      // The dry reconstruction is not the Drowned/Sundering Depths shrine.
      // Keep the original sleeping-face film room and its native shadow pass
      // intact after the actual submerged transition, and restore the same
      // physical dry gate when the water recedes.
      world.root.visible = which === 'gate';
      if (which === 'gate') world.setWet(false);
      const far = which === 'gate' ? 180 : formerFar;
      if (board.C.far !== far) { board.C.far = far; board.C.updateProjectionMatrix(); }
    }
    light();
  }
  let gone = false; open(level === 'shrine' ? 'shrine' : 'gate');

  // Agora may step the camera back for a wide wing, or in for a notice. A picture is only right from where it was painted, so an
  // untouched view is put back there; one turned by hand is let be, and everything but the floor darkens, as in Agora's own painted rooms.
  const p = new T.Vector3();
  function hold() {
    const C = board.C; if (!C.isPerspectiveCamera || !board.look || !board.home) return; const zoom = C.zoom, { look, home } = pose(C);
    p.subVectors(board.home, board.look); const yaw = Math.atan2(p.x, p.z), pitch = Math.atan2(p.y, Math.hypot(p.x, p.z)), mine = Math.atan2(home[1] - look[1], home[2] - look[2]);
    if (Math.abs(yaw) < .004 && Math.abs(pitch - mine) < .004) { if (Math.abs(C.position.x - home[0]) + Math.abs(C.position.y - home[1]) + Math.abs(C.position.z - home[2]) > .02 && !board.intro) { C.position.fromArray(home); C.lookAt(...look); C.updateMatrixWorld(); } room.veil(given); if(board.councilDesk?.root.visible&&!board.intro&&!board.cameraChoices?.orbit&&!board.cameraChoices?.index&&!board.cameraChoices?.rotating) board.fitCouncilOptical?.(); }
    else { C.zoom = zoom; C.updateProjectionMatrix(); room.veil(max(given, veil({ yaw, pitch }))); }
  }
  function paint() {
    if (!world || now !== 'gate') {
      if (!cutting) hold();
      room.paint();
    } else {
      // The photo's projected meshes are never drawn in this trial. Keep its
      // existing native flames/dust/transition and board overlay functionality.
      // The original set's own dispose() still restores the base tile styles.
      for (const x of room.root.children) if (x.name?.startsWith('film ') || x.material?.isShadowMaterial) x.visible=false;
      for (const x of board.S.children) if (x===board.midline || x===board.disc || x===board.dais || x.material===board.floorTrim) x.visible=false;
      for (const t of board.tiles) {
        const m=t.material; if(!m.transparent){m.transparent=true;m.depthWrite=false;m.needsUpdate=true;}
        const hint=!(m.color.equals(t.userData.base)&&m.emissive.getHex()===0);
        m.opacity=hint?.45:0; m.visible=hint;
      }
      world.prepare(board.C);
      R.render(board.S,board.C);
    }
    if (!arrived) { arrived = true; ready(); if (document.documentElement.dataset.arriving === 'hold') dispatchEvent(new Event('sundering-arrived')); } // the title's last picture may go now
  }
  const seats = () => [board, board.rival].filter(h => h?.terrace?.visible);

  // 'fall': the flood comes over the quay and closes over us. 'grasp', at the end of the match: it draws off again.
  async function play(kind) {
    if (cutting || board.still || reducedMotion()) return; const up = kind === 'fall'; if (!drowned || (up ? now !== 'gate' : now !== 'shrine')) return;
    buildCinematic();
    const cut = document.getElementById('arena3d'), host = board.cv.parentNode, next = board.cv.nextSibling, was = R.getSize(new T.Vector2()), C = board.C, aspect = C.aspect, view = C.view && { ...C.view }, seen = { zoom: C.zoom, at: C.position.clone(), turn: C.quaternion.clone() }, focus = document.activeElement;
    const skip = Object.assign(document.createElement('button'), { className: 'skip-sundering', type: 'button', textContent: up ? 'Skip the flood' : 'Skip ending' }); let stop, quiet = () => {};
    const fit = () => { const r = cut.getBoundingClientRect(); if (!r.width || !r.height) return; R.setSize(r.width, r.height, false); C.aspect = r.width / r.height; lens.material.uniforms.wide.value = C.aspect; };
    const aim = () => { C.clearViewOffset(); const { look, home } = pose(C); C.position.fromArray(home); C.lookAt(...look); C.updateMatrixWorld(); };
    const key = e => { if (['Escape', 'Enter', ' '].includes(e.key)) stop?.(); e.stopImmediatePropagation(); e.preventDefault(); };
    const F = flood.material.uniforms, L = lens.material.uniforms, END = up ? 6.4 : 5.4, CROSS = up ? 3.3 : 1.35; let crossed = false;
    const cross = () => { crossed = true; ended = !up; if (up) at = 'shrine'; open(up ? 'shrine' : 'gate'); aim(); for (const h of seats()) h.settle?.(hour.value, up); };
    function pose_(t) {
      beat.value = t + 3;
      if (up) {
        const k = clamp(t / 3.15); F.level.value = -.12 + 9.2 * k * k * (.35 + .65 * k); F.deep.value = ease(t, .5, 2.4); F.here.value = ease(t, 0, .7); flood.visible = !crossed;
        L.line.value = -.12 + 1.35 * ease(t, 2.75, 3.3); lens.visible = t > 2.7; L.murk.value = t < CROSS ? 1 : 1 - ease(t, CROSS + .25, END - .4);
        if (t >= CROSS && !crossed) cross();
      } else {
        L.murk.value = crossed ? 1 : ease(t, .1, 1.1); L.line.value = crossed ? 1.23 - 1.35 * ease(t, 1.45, 2.1) : 1.23; lens.visible = t < 2.2;
        if (t >= CROSS && !crossed) cross(); const k = 1 - ease(t, 1.5, 4.6); flood.visible = crossed; F.level.value = -.12 + 9.0 * k; F.deep.value = ease(k, .15, .7); F.here.value = ease(k, .004, .10);
      }
    }
    cutting = true;
    try {
      if (host !== cut) cut.prepend(board.cv); cut.dataset.cut = kind; cut.append(skip); skip.focus({ preventScroll: true }); fit(); aim(); addEventListener('resize', fit); addEventListener('keydown', key, true); quiet = rush(up, volume?.() ?? 0);
      await new Promise((done, fail) => {
        let raf, t = 0, last = 0; const end = e => { cancelAnimationFrame(raf); e ? fail(e) : done(); }; stop = () => end(); skip.onclick = stop;
        const tick = time => { try {
          if (reducedMotion() || R.getContext().isContextLost()) return stop();
          if (!document.hidden) { const dt = last ? min(.1, (time - last) / 1000) : 0; last = time; t += dt; hour.value += dt; room.update(hour.value); world?.update(hour.value); pose_(t); aim(); room.veil(0); paint(); if (t >= END) return stop(); } else last = 0;
          raf = requestAnimationFrame(tick);
        } catch (e) { end(e); } };
        raf = requestAnimationFrame(tick);
      });
    } finally {
      quiet(); removeEventListener('resize', fit); removeEventListener('keydown', key, true); if (!crossed) { try { cross(); } catch {} } flood.visible = lens.visible = false;
      skip.remove(); delete cut.dataset.cut; if (host !== cut) host.insertBefore(board.cv, next); R.setSize(was.x, was.y, false);
      C.aspect = aspect; C.zoom = seen.zoom; C.position.copy(seen.at); C.quaternion.copy(seen.turn); C.view = view || null; C.updateProjectionMatrix(); C.updateMatrixWorld(); focus?.focus?.({ preventScroll: true }); cutting = false;
    }
  }
  return {
    get film() { return !world || now !== 'gate'; }, get fullOrbit() { return !!world && now === 'gate'; }, root, nocturne: true, paint, play, get A() { return worldLight(now); }, get level() { return now; },
    update(t) { if (cutting) return; hour.value = t; room.update(t); world?.update(t); },
    veil(k) { given = k; }, unlock() {}, knockout() {}, respond() {},
    align(next) { at = next; if (!ended) open(next === 'shrine' ? 'shrine' : 'gate'); for (const h of seats()) h.settle?.(board.still ? 0 : board.clock?.elapsedTime || 0); },
    dispose() { gone = true; if(worldFree&&choices.free===worldFree)choices.free=originalFree; if (stand.at === pose) stand.at = null; for (const built of Object.values(rooms).reverse()) built.dispose(); world?.dispose(); if (world) { board.C.far = formerFar; board.C.updateProjectionMatrix(); } for (const m of made) { m.geometry.dispose(); m.material.dispose(); } root.clear(); },
  };
};
