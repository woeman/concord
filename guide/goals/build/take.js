// Vassalia: Take. The land of the place you chose, carved as a map. Gold runs out from your seat, province by province, and
// a tower stands up in each. Two rivals do the same in cold metal, and end with less.
import { T, ss, out, picture, stone, model } from './kit.js'; import { makeRelief, SIZE } from './relief.js';
const M = '../../../maps/', SEAT = { 1: ['iraq/models/irq-urziggurat.glb', .3], 2: ['tigris/models/tig-castle.glb', .3], 3: ['saudi/models/sau-farid.glb', 0], 4: ['iran/models/susa.glbz', .25], 5: ['babylon/models/bab-ishtar.glb', .15], 6: ['iraq/models/irq-urziggurat.glb', .3] };
const TOWN = { 1: ['iraq/models/irq-citadel.glb', 'iraq/models/irq-town.glb'], 2: ['tigris/models/tig-town.glb', 'tigris/models/tig-shrine.glb'], 3: ['saudi/models/sau-castle.glb', 'saudi/models/sau-balad.glb'], 4: ['iran/models/castle1.glbz', 'iran/models/town.glbz'], 5: ['babylon/models/bab-town.glb', 'babylon/models/bab-castle.glb'], 6: ['iraq/models/irq-mudhif.glb', 'iraq/models/irq-town.glb'] };
export async function make(canvas, Q) {
  const n = +Q.get('n') || 1, at = Q.get('from') || '/land/', land = await (await fetch(`${at}land-${n}.json`)).json(), pos = await (await fetch(`${at}land-${n}-at.json`)).json(), seconds = 5.6;
  const map = await picture(`${at}land-${n}.png`, { minFilter: T.LinearFilter, magFilter: T.LinearFilter, generateMipmaps: false, premultiplyAlpha: false }), near = map.clone(); near.minFilter = near.magFilter = T.NearestFilter; near.needsUpdate = true;
  // who takes what, and when: everybody spreads to the neighbour nearest home, and you are the quickest
  const own = {}, order = []; land.seats.forEach((p, h) => { own[p] = { h, t: .35 + h * .12, from: pos.at[p] }; order.push(p); });
  const spots = pos.at, dist = (a, b) => Math.hypot(spots[a][0] - spots[b][0], spots[a][1] - spots[b][1]), count = [1, 1, 1], total = Object.keys(spots).length, goal = [Math.round(total * .46), Math.round(total * .22), Math.round(total * .2)];
  const beat = [[.95, 0], [1.25, 1], [1.45, 0], [1.75, 2]]; for (let t = 1.9; t < 4.3; t += .5) beat.push([t, 0], [t + .16, 1], [t + .33, 2], [t + .27, 0]);
  const each = Math.max(1, Math.ceil(goal[0] / beat.filter(b => !b[1]).length));
  for (const [t, h] of beat) for (let k = 0; k < (h ? Math.max(1, each - 1) : each); k++) {
    if (count[h] >= goal[h]) break; const mine = Object.keys(own).filter(p => own[p].h === h).map(Number), can = [...new Set(mine.flatMap(p => land.adj[p]))].filter(p => !own[p] && spots[p]).sort((a, b) => dist(a, land.seats[h]) - dist(b, land.seats[h])); if (!can.length) break;
    const p = can[0], from = mine.filter(q => land.adj[q].includes(p)).sort((a, b) => dist(a, p) - dist(b, p))[0]; own[p] = { h, t: t + k * .09, from: spots[from] }; count[h]++;
  }
  const data = new Float32Array(256 * 4).fill(-1); for (const [p, o] of Object.entries(own)) data.set([o.h, o.t, o.from[0], o.from[1]], 4 * (+p + 1)); const who = new T.DataTexture(data, 256, 1, T.RGBAFormat, T.FloatType); who.needsUpdate = true;
  // the rivers, cut as channels
  const line = document.createElement('canvas'); line.width = line.height = 1620; const x = line.getContext('2d'); x.strokeStyle = '#fff'; x.lineCap = x.lineJoin = 'round'; for (const r of land.rivers) { const pts = r.raw?.p || r.at, w = (r.raw ? r.raw.w * .55 : (r.w[0] + r.w[1]) * .62) * pos.k * 1620; x.lineWidth = Math.max(2.4, w); const c = new T.CatmullRomCurve3(pts.map(([a, b]) => new T.Vector3((a * pos.k + pos.ox) * 1620, (b * pos.k + pos.oy) * 1620, 0)), false, 'centripetal').getPoints(pts.length * 14), bend = r.raw ? 0 : 5; x.beginPath(); c.forEach((q, i) => x[i ? 'lineTo' : 'moveTo'](q.x + bend * Math.sin(i * .31) * Math.sin(i * .083), q.y + bend * Math.cos(i * .27) * Math.sin(i * .071))); x.stroke(); }
  const river = new T.CanvasTexture(line); river.colorSpace = T.NoColorSpace;
  const R = makeRelief(T, { w: SIZE, h: SIZE, canvas, stone: await stone(), layers: 2, uniforms: { uMap: { value: map }, uId: { value: near }, uWho: { value: who }, uRiver: { value: river } },
    extra: 'uniform sampler2D uMap,uId,uWho,uRiver;', shape: `
      { float id=floor(texture(uId,uv).r*255.+.5); vec4 m=texture(uMap,uv); float edge=m.g*255./4., coast=(m.b*255.-128.)*2., rim=(m.a*255.-128.)*.5, off=(127.-m.a*255.)*3., keep=ss(110.,20.,off); bool mine=id>.5&&id<254.5; float wv=sin((q.y*120.+fbm(q*5.)*9.)+sin(q.x*30.)*.7);
        if(mine){ vec4 w=texelFetch(uWho,ivec2(int(id),0),0); float t=w.x<-.5?-9.:uT-w.y, d=length(uv-w.zw), fill=w.x<-.5?0.:ss(-.012,.012,t*.42-d+fbm(q*24.)*.03-.015); fill*=step(0.,t); float lift=ss(0.,.45,t)-.35*ss(.45,.9,t);
          H=15.+grain*.8+6.*ss(0.,11.,edge)+fbm(q*13.)*4.*ss(3.,20.,edge)+lift*5.; H-=5.5*(1.-ss(.6,3.6,edge)); H=mix(H,2.,1.-ss(0.,5.,rim));
          float rv=texture(uRiver,uv).r; H-=rv*4.5; inlay=vec4(.50,.68,.80,rv*.85); if(w.x>-.5){ float plate=fill*ss(1.6,3.4,edge)*(1.-rv); gold=0.; vec3 leaf=w.x<.5?vec3(.50,.275,.075):w.x<1.5?vec3(.066,.145,.135):vec3(.21,.082,.052); inlay=mix(inlay,vec4(leaf,.93),plate); al=mix(.46,.40+.34*fbm(q*7.+3.)-.22*(1.-ss(1.,14.,edge)),plate); glow=gold*(1.2*exp(-abs(t*.42-d)*34.)*ss(2.2,.0,t)+.012); } }
        else if(id<.5){ H=mix(H,grain*.5-2.+2.2*wv*ss(0.,-60.,coast)-2.*ss(-40.,0.,coast),keep); al=.42; }
        else { H=mix(H,1.6+grain*1.3+fbm(q*14.)*3.4,keep); al=.46; } }` });
  // ---- what stands up on the land: your great building at the seat, and a town in the larger provinces
  const mine = R.group({ tall: 2, near: 0, far: .32 }), theirs = R.group({ tall: 2, near: 0, far: .32 }); mine.high = theirs.high = 30; mine.base = theirs.base = 15; mine.far = .10; theirs.far = .07; const stand = [];
  const put = async (p, url, wide, turn, g, t) => { const b = await model(M + url, { wide, turn, tip: .2, flat: .3 }); g.scene.add(b.root); const [px, py] = spots[p]; stand.push({ b, t, y: py * 2 - 1 - wide * .26, x: px * 2 - 1 }); };
  await put(land.seats[0], SEAT[n][0], .30, SEAT[n][1], mine, .55);
  for (const h of [1, 2]) await put(land.seats[h], TOWN[n][0], .19, .3, theirs, .75 + h * .1);
  const taken = [[], [], []]; for (const [p, o] of Object.entries(own)) if (!land.seats.includes(+p)) taken[o.h].push(+p); const clearOf = []; clearOf.push(...land.seats);
  for (const h of [0, 1, 2]) for (const p of taken[h].sort((a, b) => spots[b][2] - spots[a][2])) { if (clearOf.some(q => dist(p, q) < (q === land.seats[0] ? .125 : .085)) || clearOf.filter(q => own[q].h === h).length > (h ? 2 : 5)) continue; clearOf.push(p); await put(p, TOWN[n][1], .145, .4 - .2 * (p % 4), h ? theirs : mine, own[p].t + .28); }
  mine.gold = 1; mine.glow = .02; theirs.metal = [.36, .36, .35, .7];
  return { seconds, frame(t) {
    for (const s of stand) { const k = out((t - s.t) / .5), over = 1 + .10 * Math.sin(Math.min(1, Math.max(0, (t - s.t) / .5)) * Math.PI); s.b.root.visible = k > .01; s.b.root.position.set(s.x, s.y, 0); s.b.root.scale.set(1, k * over, .3); }
    const e = ss(4.3, 5.2, t); R.light.uLamp.value.set(.18 + .5 * ss(0, 5.6, t), .92 - .1 * ss(0, 5.6, t), .34); R.light.uPower.value = .92 * ss(-.3, .6, t) + .2 * e; R.draw(t);
  } };
}
