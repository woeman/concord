// Agora's board, standing in a round arena of our own. play/door.js puts this in place of look/battle-board.mjs for the matches it lists under ROUND
// (or for any match with &round=<name>, to look at one). If the arena's files can't be had, the match stays in Agora's Sapphire court.
import * as T from 'three';
import { Board as Base } from 'concord/board';
import { graphics } from '../../../Agora/bestiary/js/display.js';
import { fetchRound, makeRound } from './engine.mjs';
import { roundCamera } from './camera.mjs';
import { stand } from '../framing.js';
export * from 'concord/board';

const name = new URL(import.meta.url).searchParams.get('place'); // play/door.js says which
const lite = (() => { try { return !!graphics().lite; } catch { return false; } })();
let packet = null;
if (name) try { packet = await Promise.race([fetchRound(name, { lite }), new Promise((_, no) => setTimeout(() => no(Error('too slow')), 45000))]); } catch (e) { console.warn('Concord: the arena could not be fetched, so the match is held in Agora’s own court.', e); }

// The squares, cut lightly into the paving: one sheet, its lines kept one width on screen. The player's half a little warmer
const GRID_F = `varying vec2 q; uniform vec3 ink; void main(){ vec2 p=q; float half_=step(0.,p.y); p.y-=half_>.5?.25:-.25; if((half_>.5&&p.y<0.)||(half_<.5&&p.y>0.))discard; vec2 c=abs(fract(p+vec2(.5,0.))-.5), e=fwidth(q); vec2 d=.5-c; float w=.014; vec2 a=1.-smoothstep(vec2(w),vec2(w)+e*1.2,d); float line=max(a.x,a.y); vec2 b=smoothstep(vec2(w),vec2(w)+e,d)*(1.-smoothstep(vec2(w*2.2),vec2(w*2.2)+e*1.2,d)); float lip=max(b.x,b.y)*(1.-line); float inside=smoothstep(.5,0.,length(fract(p+vec2(.5,0.))-.5));
  float odd=mod(floor(p.x+.5)+floor(p.y),2.); vec4 c4=vec4(ink,line*.42); c4=mix(c4,vec4(1.,.96,.88,.20),lip); if(line+lip<.01)c4=vec4(mix(ink,vec3(1.,.95,.85),odd),.05+.02*half_); gl_FragColor=c4; }`;
function grid() { const g = new T.PlaneGeometry(7, 8.5).rotateX(-Math.PI / 2), m = new T.ShaderMaterial({ vertexShader: 'varying vec2 q; void main(){ q=position.xz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: GRID_F, uniforms: { ink: { value: new T.Color('#3a2418') } }, transparent: true, depthWrite: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }), o = new T.Mesh(g, m); o.position.y = .014; o.renderOrder = 1; o.raycast = () => {}; o.name = 'round squares'; return o; }

function build(board) {
  const place = makeRound(packet, board), C = board.C, had = [C.near, C.far], lines = grid(), hidden = []; place.root.add(lines);
  C.near = Math.max(C.near, .25); C.far = 900; C.updateProjectionMatrix();
  // Agora's own floor goes; its squares stay for the pointer, and show only as hints
  for (const o of board.S.children) if (o === board.midline || o === board.disc || o === board.dais || o.material && o.material === board.floorTrim) hidden.push([o, o.visible]);
  const squares = board.tiles.map(t => { const m = t.material; return [m, m.transparent, m.depthWrite, m.opacity, m.visible]; });
  stand.low = .60; // Agora's own view of the board, from lower down
  const cam = roundCamera({ board, views: place.views, height: place.height }); (window.CONCORD ??= {}).round = { camera: cam, name: place.name };
  let arrived = false;
  return {
    ...place, nocturne: true, fullOrbit: true, film: false, level: 'court', setNocturne() {}, veil() {}, align() {}, unlock() {}, play() { return Promise.resolve(); },
    lighting(b) { const A = place.A; if (!b.S.fog) return; b.S.fog.near = A.fog[1]; b.S.fog.far = A.fog[2]; },
    paint() {
      const { R, S } = board; for (const [o] of hidden) o.visible = false;
      for (const t of board.tiles) { const m = t.material; if (!m.transparent) { m.transparent = true; m.depthWrite = false; m.needsUpdate = true; } const hint = !(m.color.equals(t.userData.base) && m.emissive.getHex() === 0); m.opacity = hint ? .5 : 0; m.visible = hint; }
      R.render(S, C);
      if (!arrived) { arrived = true; if (document.documentElement.dataset.arriving === 'hold') dispatchEvent(new Event('sundering-arrived')); }
    },
    dispose() { stand.low = 0; cam.dispose(); if (window.CONCORD?.round?.camera === cam) delete window.CONCORD.round; for (const [o, v] of hidden) o.visible = v; for (const [m, a, b, c, d] of squares) { m.transparent = a; m.depthWrite = b; m.opacity = c; m.visible = d; m.needsUpdate = true; } [C.near, C.far] = had; C.updateProjectionMatrix(); lines.geometry.dispose(); lines.material.dispose(); place.dispose(); },
  };
}
export class Board extends Base {
  setArena(mode, theme = null, custom = null) {
    if (!packet || custom || mode === 'preview') return super.setArena(mode, theme, custom);
    if (this.roundUp && this.arena === this.roundUp) { this.arenaMode = mode; return; } // one place serves every region
    try { super.setArena(mode, theme, build); this.roundUp = this.arena; }
    catch (e) { console.warn('Concord: the arena could not be built, so the match is held in Agora’s own court.', e); packet = null; this.arenaTheme = null; super.setArena(mode, theme); }
  }
  nocturne(on) { if (!this.roundUp || this.arena !== this.roundUp) return super.nocturne(on); }
}
