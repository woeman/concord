// Concord atmosphere only. Work on Agora's existing native film materials;
// no additional geometry, render passes, game timings or stand-alone changes.
import { filmSet as nativeFilmSet } from '../../Agora/bestiary/js/saga/film.js';

// Target the original motion statements, rather than replacing the entire
// relief shader. This lets a separate static material treatment coexist.
const patch = (src, pairs) => {
  if (!pairs.every(([from]) => src.includes(from))) return null;
  for (const [from, to] of pairs) src = src.replace(from, to);
  return src;
};
const RELIEF = [
  ['vec2 wave=vec2(sin(p.x*3.1+p.y*1.7+hour*1.1)+.6*sin(p.x*7.3-p.y*5.1-hour*1.9),sin(p.y*4.2-p.x*1.3+hour*1.3)+.6*sin(p.y*8.1+p.x*3.7+hour*2.1));',
   'vec2 wave=vec2(sin(p.x*2.4+p.y*1.1-hour*.72)+.28*sin(p.x*5.8+p.y*2.9-hour*1.25),sin(p.x*1.3+p.y*2.6-hour*.81)+.24*sin(p.x*3.9+p.y*5.3-hour*1.42));'],
  ['vec2 sway=vec2(sin(hour*.9+spot.x*.5+spot.y*.35)+.35*sin(hour*2.3+spot.x*1.9),.35*sin(hour*1.3+spot.x*.8));',
   'float gust=.72+.28*sin(hour*.29+spot.x*.21); vec2 sway=gust*vec2(.75*sin(hour*.63+spot.x*.43+spot.y*.27)+.17*sin(hour*1.37+spot.x*1.23),.18*sin(hour*.74+spot.x*.63));'],
  ['vec2 to=uv+move.g*wave*vec2(.00085,.0012)+move.b*sway*vec2(.00130,.0010);',
   'vec2 to=uv+move.g*wave*vec2(.00064,.00086)+move.b*sway*vec2(.0010,.00084);'],
  ['float beat=.55*sin(hour*7.3+p.x*.7)+.30*sin(hour*13.1+p.y*.9)+.15*sin(hour*23.7+p.x);',
   'float beat=.34*sin(hour*3.1+p.x*.69)+.17*sin(hour*5.9+p.y*.81)+.09*sin(hour*9.6+p.x*.57);'],
  ['float glint=sin(p.x*23.+wave.x*2.+hour*1.7)*sin(p.y*31.+wave.y*2.-hour*2.3);',
   'float glint=.65*sin(p.x*17.+p.y*7.+wave.x*1.4-hour*.64)+.35*sin(p.x*9.+p.y*19.+wave.y*.72-hour*.93);'],
  ['c*=1.+move.g*(.10*wave.x*wave.y*.4+.38*smoothstep(-15.,-9.,spot.z)*smoothstep(.92,1.,glint));',
   'c*=1.+move.g*(.024*wave.x*wave.y+.12*smoothstep(-15.,-9.,spot.z)*smoothstep(.62,1.,glint));'],
];
const FLAME = [
  ['float y=q.y+.5, t=hour*1.9+seed;', 'float y=q.y+.5, t=hour*1.18+seed;'],
  ['float drift=(n(vec2(q.x*2.+seed,y*2.2-t*1.3))-.5)*.75*y+(n(vec2(q.x*5.,y*5.-t*2.4+seed))-.5)*.30*y;',
   'float drift=(n(vec2(seed+.12,y*2.8-t*1.09))-.5)*.43*y*y+(n(vec2(seed+8.3,y*5.9-t*1.8))-.5)*.18*y;'],
  ['float width=.62*pow(max(0.,1.-y),.62)*smoothstep(-.06,.20,y);',
   'float width=.60*pow(max(0.,1.-y),.78)*smoothstep(-.082,.16,y);'],
  ['float body=1.-smoothstep(width*.25,width+.02,abs(x));',
   'float body=1.-smoothstep(width*.19,width+.045,abs(x));'],
  ['float lick=n(vec2(x*2.6+seed,y*3.4-t*2.6))*.6+n(vec2(x*6.,y*7.-t*4.1))*.4;',
   'float lick=n(vec2(x*2.4+seed,y*3.8-t*1.8))*.72+n(vec2(x*6.4,y*8.-t*2.4))*.28;'],
  ['vec3 c=mix(vec3(.75,.10,.01),vec3(1.,.42,.06),smoothstep(.05,.45,heat)); c=mix(c,vec3(1.,.83,.42),smoothstep(.45,.95,heat));',
   'vec3 c=mix(vec3(.46,.092,.018),vec3(.88,.31,.075),smoothstep(.05,.45,heat)); c=mix(c,vec3(1.,.78,.40),smoothstep(.45,.95,heat));'],
  ['gl_FragColor=vec4(c*a*1.25,a*.55);','gl_FragColor=vec4(c*a*.95,a*.58);'],
];
const MOTE = [
  ['vec3 p=low+mod(place.xyz*size+vec3(.11*sin(hour*.13+place.w*40.),.05*hour*(place.w-.3),.09*cos(hour*.11+place.w*60.)),size);', null],
  ['gl_PointSize=clamp((.016+.022*place.w)*projectionMatrix[1][1]*tall*.5/-v.z,1.,5.);',
   'gl_PointSize=clamp((.011+.017*place.w)*projectionMatrix[1][1]*tall*.5/-v.z,1.,3.);'],
  ['glow=e.x*e.y*e.z*(.35+.65*pow(.5+.5*sin(hour*(.5+place.w)+place.w*90.),3.));',
   'glow=e.x*e.y*e.z*(.62+.38*(.5+.5*sin(hour*.24+place.w*90.)));'],
];
const MOTE_FRAGMENT = [
  ['gl_FragColor=vec4(tone*glow*smoothstep(.5,.1,d),1.);',
   'gl_FragColor=vec4(tone*glow*.53*(1.-smoothstep(.08,.5,d)),1.);'],
];
function driftFor(id) {
  // Snow falls in the cave; flood silt settles slowly; desert dust is driven
  // laterally. All are still the existing bounded masked particle volumes.
  const v=id==='birkleyn' ? 'vec3(.028*hour+.085*sin(hour*.22+place.w*40.),-.052*hour*(.45+place.w),.016*hour+.06*cos(hour*.19+place.w*60.))'
    : id==='ur-deep' ? 'vec3(.009*hour+.062*sin(hour*.18+place.w*40.),-.013*hour*(.25+place.w),.009*cos(hour*.16+place.w*60.))'
      : id==='hegra' ? 'vec3(.041*hour+.06*sin(hour*.22+place.w*40.),-.018*hour*(.3+place.w),.012*hour+.06*cos(hour*.19+place.w*60.))'
        : 'vec3(.018*hour+.062*sin(hour*.18+place.w*40.),-.017*hour*(.25+place.w),.045*cos(hour*.15+place.w*60.))';
  return 'vec3 p=low+mod(place.xyz*size+'+v+',size);';
}
export function filmSet(set) {
  const native=nativeFilmSet(set);
  return {...native,makeArena(board){
    const room=native.makeArena(board),seen=new WeakSet();
    function refine(){
      room.root.traverse(o=>{
        const m=o.material;if(!m?.isShaderMaterial||seen.has(m))return;
        let frag=null,vert=null;
        if(m.name==='saga-film')frag=patch(m.fragmentShader,RELIEF);
        if(m.name==='saga-flame')frag=patch(m.fragmentShader,FLAME);
        if(m.name==='saga-dust'){
          vert=patch(m.vertexShader,MOTE.map(([a,b])=>[a,b??driftFor(set.id)]));
          frag=patch(m.fragmentShader,MOTE_FRAGMENT);
          if(!vert||!frag)return;
        }
        if(!frag)return;
        if(vert)m.vertexShader=vert;
        m.fragmentShader=frag;
        m.needsUpdate=true;
        seen.add(m);
      });
    }
    refine();
    const update=room.update,paint=room.paint;
    room.update=function(...args){const out=update.apply(this,args);refine();return out;};
    // Resizing the device can instantiate the other native projection. The
    // first paint creates it; refine immediately afterward, then reuse it.
    room.paint=function(...args){refine();const out=paint.apply(this,args);refine();return out;};
    return room;
  }};
}
