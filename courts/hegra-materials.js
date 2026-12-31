// Hegra -- a material-only grade on the native baked relief.
// Geometry, camera, floor, motion and rules are not changed.
const ANCHOR = 'vec3 c=texture2D(film,to).rgb;';
const DECLARATIONS = `
float hgHash(vec2 v){return fract(sin(dot(v,vec2(127.1,311.7)))*43758.5453);}
float hgNoise(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*(3.-2.*f);return mix(mix(hgHash(i),hgHash(i+vec2(1,0)),f.x),mix(hgHash(i+vec2(0,1)),hgHash(i+vec2(1,1)),f.x),f.y);}
`;
const GRADE = `
    // Deeply carved stone beyond the playable floor, where the real relief
    // already provides its shape. Its authored relief, lettering and sky stay.
    float outside=smoothstep(0.,.30,max(abs(spot.x)-4.35,abs(spot.z)-5.2));
    float fixedSurface=outside*(1.-smoothstep(.12,.65,max(move.r,max(move.g,move.b))));
    float lum=dot(c,vec3(.2126,.7152,.0722));
    float warm=smoothstep(.035,.16,c.r-c.b)*smoothstep(.005,.045,c.r-c.g)*smoothstep(.023,.105,lum);
    float rockLoc=smoothstep(.2,1.15,spot.y)*smoothstep(5.9,8.0,-spot.z)*(1.-smoothstep(19.,35.,length(spot.xz)));
    float closeStone=(1.-smoothstep(8.4,15.,length(spot.xz)))*(1.-smoothstep(2.0,3.8,spot.y));
    float mask=fixedSurface*warm*max(rockLoc,closeStone*.48);
    vec3 softer=texture2D(film,to,1.65).rgb;
    vec3 detail=clamp(c-softer,vec3(-.10),vec3(.10));
    float beds=hgNoise(vec2(spot.x*.29+spot.z*.11,spot.y*1.55))-.5;
    float grain=hgNoise(vec2(spot.x*4.9+spot.z*.54,spot.y*5.1))-.5;
    float varnish=smoothstep(.55,.86,hgNoise(vec2(spot.x*1.0+spot.z*.16,spot.y*.24)));
    vec3 sand=c+detail*(.22+.30*rockLoc);
    sand*=1.+(.15*beds+.040*grain-.045*varnish)*(.62+.38*rockLoc);
    // Soft violet-brown shadows and honey-colored cut faces, not a global
    // sunset filter. Keep the bright original sky and play surface intact.
    vec3 cooled=sand*vec3(.83,.87,1.08);
    vec3 gilded=sand*vec3(1.065,1.005,.93);
    sand=mix(cooled,gilded,smoothstep(.055,.48,lum));
    c=mix(c,sand,clamp(mask*.93,0.,.93));
    // Local warm cast already near the four fire bowls; no extra lights.
    vec2 a=vec2(abs(spot.x),spot.z)-vec2(1.78,-8.35);
    vec2 b=vec2(abs(spot.x),spot.z)-vec2(5.0,5.1);
    float lamp=exp(-.72*min(dot(a,a),dot(b,b)))*(1.-smoothstep(1.8,2.8,spot.y));
    c=mix(c,c*vec3(1.12,1.035,.94),lamp*mask*.75);
    // Recessed mineral/copper coloration from existing pigment only.
    float cool=smoothstep(.03,.12,c.b-c.r)*smoothstep(.018,.07,c.b-c.g);
    float bronze=smoothstep(.045,.18,c.r-c.g)*smoothstep(.015,.10,c.g-c.b)*smoothstep(.12,.26,lum);
    c=mix(c,c*vec3(.90,.97,1.07),cool*fixedSurface*closeStone*.20);
    c=mix(c,c*vec3(1.01,.965,.87),bronze*fixedSurface*closeStone*.28);
`;

// Only native saga-film material with exact known anchor. If source changes,
// do nothing. New phone/desktop relief created on resize is dressed once.
export function dressHegra(room){
  if(!room?.root)return room;
  const seen=new WeakSet();
  function refine(){
    room.root.traverse(o=>{
      const m=o.material;
      if(!m?.isShaderMaterial||m.name!=='saga-film'||seen.has(m))return;
      if(!m.fragmentShader.includes(ANCHOR)||!m.fragmentShader.includes('void main(){'))return;
      m.fragmentShader=m.fragmentShader.replace('void main(){',DECLARATIONS+'\nvoid main(){').replace(ANCHOR,ANCHOR+GRADE);
      m.userData.hegraDepthMaterial=true;
      m.needsUpdate=true;seen.add(m);
    });
  }
  refine();
  const paint=room.paint;
  room.paint=function(...args){refine();const out=paint.apply(this,args);refine();return out;};
  return room;
}
