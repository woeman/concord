// The three philosophers, each acted out by a creature of the kind he suits. Each loops, and shows the greater gift at its true size.
import { T, ss, stone, model } from './kit.js'; import { makeRelief } from './relief.js';
const M = '/Agora/bestiary/models/', W = 560, H = 840, TAU = Math.PI * 2, bump = (t, at, up, down) => ss(at, at + up, t) * (1 - ss(at + up, at + up + down, t));
const beast = async (R, id, o) => { const g = R.group({ tall: 2.1, near: -.13, far: .2 }), m = await model(`${M}${id}.glb`, { tall: o.tall, turn: o.turn, tip: .05, flat: .3 }); m.root.position.set(o.x || 0, o.y, 0); g.scene.add(m.root); g.high = 46; g.base = 7; g.paint = 1; g.gold = o.gold === false ? 0 : 1; g.metal = [.40, .41, .42, .55]; return { g, m }; };
// a spear thrown from the right
const spears = (R, n) => { const g = R.group({ tall: 2.1, near: -.05, far: .05 }), mat = new T.MeshBasicMaterial({ color: 0xb4b4b4 }); g.high = 12; g.base = 30; g.paint = .6; g.metal = [.62, .63, .65, .8]; g.list = Array.from({ length: n }, () => { const s = new T.Group(), a = new T.Mesh(new T.BoxGeometry(.62, .022, .02), mat), b = new T.Mesh(new T.ConeGeometry(.036, .17, 4).rotateZ(Math.PI / 2).translate(-.38, 0, 0), mat); s.add(a, b); s.visible = false; g.scene.add(s); return s; }); return g; };
const GROUND = 'float gy=.12; H+=5.*(1.-ss(-.004,.004,q.y-gy))-4.*(1.-ss(.0,.006,abs(q.y-gy+.012))); al=.44;';
const make1 = {
  // Al-Farabi. Two of the same creature; the gold one's power comes round a quarter sooner.
  async faster(canvas) {
    const uA = { value: new T.Vector4() }, ring = (y, k, gold) => `{ vec2 c=vec2(${W / H / 2},${y}), d=q-c; float r=length(d), on=1.-ss(.0,.0035,abs(r-.198)-.0065), a=atan(-d.x,-d.y)/6.28318+.5, full=step(a,uA.${k}), lit=uA.${gold ? 'z' : 'w'}; H-=4.5*(1.-ss(.0,.004,abs(r-.198)-.011)); H+=on*full*7.; inlay=mix(inlay,vec4(${gold ? '.80,.50,.19' : '.46,.48,.50'},.95),on*full); al=mix(al,.8,on*full); glow=max(glow,on*full*(${gold ? '.35' : '.08'}+lit*1.5)); }`;
    const R = makeRelief(T, { w: W, h: H, canvas, stone: await stone(), layers: 2, cracks: '1.2', uniforms: { uA }, extra: 'uniform vec4 uA;', shape: `${ring('.735', 'x', false)} ${ring('.275', 'y', true)}` });
    const slow = await beast(R, 'djinn', { tall: .74, turn: .1, y: .12, gold: false }), fast = await beast(R, 'djinn', { tall: .74, turn: .1, y: -.846 }), LOOP = 4.4, A = 3.1, B = A / 1.25;
    return { seconds: LOOP, R, frame(t) {
      const out = 1 - ss(3.95, 4.3, t); uA.value.set(Math.min(1, t / A) * out, Math.min(1, t / B) * out, bump(t, B, .08, .9), bump(t, A, .08, .7));
      for (const [who, at] of [[slow, A], [fast, B]]) { who.m.pose([['cast', (t - at + .25) * 1.2, ss(at - .25, at - .05, t) * (1 - ss(at + .75, at + 1.05, t))], ['idle', t / LOOP * who.m.clips.idle.duration, 1]]); who.g.glow = .02 + .25 * bump(t, at, .08, .8); }
    } };
  },
  // Al-Ghazali. One blow lands. The next goes through a place where nobody is.
  async untouched(canvas) {
    const R = makeRelief(T, { w: W, h: H, canvas, stone: await stone(), layers: 2, cracks: '1.2', shape: `{ ${GROUND} }` }), LOOP = 4;
    const me = await beast(R, 'ghoul', { tall: 1.25, turn: .35, y: -.80 }), s = spears(R, 2);
    return { seconds: LOOP, R, frame(t) {
      const gone = ss(2.0, 2.2, t) * (1 - ss(2.75, 3.15, t)); me.g.sink = gone; me.g.glow = .02 + .35 * bump(t, 2.75, .3, .7);
      me.m.pose([['hit', t - .72, ss(.72, .78, t) * (1 - ss(1.3, 1.6, t))], ['idle', t / LOOP * me.m.clips.idle.duration, 1]]);
      [[.4, -.02, .10, true], [2.0, -.05, .02, false]].forEach(([at, y, , lands], i) => { const u = (t - at) / (lands ? .34 : .75), p = s.list[i]; p.visible = u > 0 && (lands ? t < 1.0 : u < 1); p.position.set(lands ? 1.1 - .75 * Math.min(1, u) : 1.1 - 2.3 * u, y, 0); s.sink = lands || t > 1.5 ? 0 : 0; });
      s.sink = t < 1.5 ? ss(.85, 1.0, t) : 0;
    } };
  },
  // Ibn Sina. The light is there before the first blow, and the blow breaks on it.
  async shielded(canvas) {
    const uA = { value: new T.Vector4() }, uB = { value: new T.Vector4() };
    const R = makeRelief(T, { w: W, h: H, canvas, stone: await stone(), layers: 2, cracks: '1.2', uniforms: { uA, uB }, extra: 'uniform vec4 uA,uB;', shape: `{ ${GROUND} }
      /*then*/ { vec2 c=vec2(${W / H / 2},.12), d=q-c; float r=length(d*vec2(1.,.46)), a=atan(d.y,abs(d.x))/1.5708, up=step(0.,d.y)*ss(a-.02,a+.02,uA.x*1.06); float on=(1.-ss(.0,.003,abs(r-.300)-.004))*up*uA.y; float hit=exp(-dot(q-uB.xy,q-uB.xy)*90.)*uB.z, wave=(1.-ss(0.,.02,abs(length(q-uB.xy)-uB.w)))*uB.z*ss(.31,.29,r);
        H+=on*16.; inlay=mix(inlay,vec4(.86,.72,.50,1.),on); gold*=1.-on; al=mix(al,.9,on); glow=max(glow,on*(.55+2.4*hit)); float veil=up*uA.y*ss(.31,.285,r)*(.05+.30*pow(clamp(r/.3,0.,1.),6.)+.9*hit+.5*wave); H+=veil*2.; inlay=mix(inlay,vec4(mix(inlay.rgb,vec3(.80,.74,.60),.6),max(inlay.a,.5*veil)),veil); glow=max(glow,veil*.75); }` });
    const me = await beast(R, 'kusarikku', { tall: 1.0, turn: .35, x: -.05, y: -.80 }), s = spears(R, 2), LOOP = 4;
    return { seconds: LOOP, R, frame(t) {
      uA.value.set(ss(.1, .9, t), 1 - ss(3.45, 3.9, t), 0, 0); const at = t < 2.2 ? 1.55 : 2.55, y = t < 2.2 ? .02 : -.22, hy = (y + 1.05) / 2.1, hx = W / H / 2 + .30 * Math.sqrt(Math.max(0, 1 - ((hy - .12) * .46 / .3) ** 2)); uB.value.set(hx, hy, bump(t, at, .04, .7), Math.max(0, t - at) * .7);
      s.list.forEach((p, i) => { const b = i ? 2.55 : 1.55, u = (t - b + .32) / .32, yy = i ? -.22 : .02, stop = (hx - W / H / 2) * 2.1 + .47; p.visible = u > 0 && t < b + .32; const back = Math.max(0, t - b); p.position.set(stop + (1 - Math.min(1, u)) * 1.0 + back * 1.1, yy + back * .5 - back * back * 3, 0); p.rotation.z = -back * 5; });
      me.m.pose([['taunt', t - 2.9, ss(2.9, 3.1, t) * (1 - ss(3.6, 3.9, t))], ['idle', t / LOOP * me.m.clips.idle.duration, 1]]); me.g.glow = .02 + .08 * uA.value.x * uA.value.y;
    } };
  },
};
export async function make(canvas, Q) {
  const f = await make1[Q.get('scene')](canvas); f.R.light.uLamp.value.set(.22, .95, .42);
  return { seconds: f.seconds, frame(t) { f.frame(t); f.R.light.uPower.value = 1.12; f.R.draw(t); } };
}
