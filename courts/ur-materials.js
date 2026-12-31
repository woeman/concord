// Concord / Ur — first light. A material-only refinement of the existing native
// Blender projection, not a second scene, new geometry, screen overlay or animation.
// It operates in scene-linear colour before the original flame/water/veil shader.
// Protected playing tiles and their inlay retain the baked RGB unchanged.
const ANCHOR = 'vec3 c=texture2D(film,to).rgb;';
const DECLARATIONS = `
float urHash(vec2 v){return fract(sin(dot(v,vec2(127.1,311.7)))*43758.5453);}
float urNoise(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*(3.-2.*f);return mix(mix(urHash(i),urHash(i+vec2(1,0)),f.x),mix(urHash(i+vec2(0,1)),urHash(i+vec2(1,1)),f.x),f.y);}
`;
const GRADE = `
    // Distance/colour selective material pass. Do not alter the arena's 7×8
    // surface, its narrow lapis border, or the champion shadows/hit overlays.
    float outside=smoothstep(0.,.30,max(abs(spot.x)-4.06,abs(spot.z)-4.85));
    float fixedSurface=outside*(1.-smoothstep(.15,.72,max(move.g,move.b)))*(1.-smoothstep(.12,.85,move.r));
    float lum=dot(c,vec3(.2126,.7152,.0722));
    float chroma=max(c.r,max(c.g,c.b))-min(c.r,min(c.g,c.b));
    float stone=smoothstep(.090,.180,c.r-c.b)*smoothstep(.018,.056,c.r-c.g)*smoothstep(.025,.105,lum);
    float monument=smoothstep(7.,16.,-spot.z)*smoothstep(.10,1.4,spot.y)*(1.-smoothstep(12.8,22.,abs(spot.x)));
    vec3 softened=texture2D(film,to,1.7).rgb;
    vec3 grain=clamp(c-softened,vec3(-.12),vec3(.12));
    // Sandstone has a cool baked joint and warm sun-facing edge. Vertical
    // mineral variation follows world space, not a moving screen-space noise.
    float strata=urNoise(vec2(spot.x*.8+spot.z*.42,spot.y*.34))-.5;
    float worn=urNoise(vec2(spot.x*5.6+spot.z*.7,spot.y*.76))-.5;
    vec3 limestone=c+grain*(.18+.32*monument);
    limestone*=1.+(.11*strata+.055*worn)*(.50+.50*monument);
    limestone*=mix(.86,1.045,smoothstep(.065,.46,lum));
    limestone=mix(limestone*vec3(.86,.91,1.02),limestone*vec3(1.025,.99,.94),smoothstep(.045,.44,lum));
    c=mix(c,limestone,clamp(stone*fixedSurface*(.48+.42*monument),0.,.95));
    // The four existing copper bowls cast warm, localized light on the
    // nearby masonry; wetter outer edge stone stays cooler. No new light
    // objects, and the board/inlay is excluded from both treatments.
    vec2 nearLamp=vec2(abs(spot.x),spot.z)-vec2(6.,-7.);
    vec2 farLamp=vec2(abs(spot.x),spot.z)-vec2(7.,4.9);
    float lampPool=exp(-.54*min(dot(nearLamp,nearLamp),dot(farLamp,farLamp)));
    float lowStone=stone*fixedSurface*(1.-smoothstep(.25,1.05,spot.y));
    float wetRim=smoothstep(6.1,8.6,abs(spot.x))*(1.-smoothstep(.05,.8,spot.y));
    c=mix(c,c*vec3(.89,.96,1.035),wetRim*lowStone*.46);
    c=mix(c,c*vec3(1.12,1.035,.95),lampPool*lowStone*.72);

    // The existing glazed temple and gilded metal retain their authentic
    // materials but acquire deeper lapis and aged copper highlights.
    float lapis=smoothstep(.05,.14,c.b-c.r)*smoothstep(.025,.09,c.b-c.g)*smoothstep(.015,.08,lum)*(1.-smoothstep(.38,.72,lum))*(1.-smoothstep(35.,43.,length(spot.xz)));
    float gold=smoothstep(.03,.12,c.r-c.g)*smoothstep(.04,.14,c.g-c.b)*smoothstep(.12,.25,lum);
    c=mix(c,c*vec3(.90,.98,1.10),lapis*fixedSurface*.48);
    c=mix(c,mix(c,c*vec3(.96,.89,.79),.36)+grain*.13,gold*fixedSurface*.58);
    // Keep the baked dawn sky exactly intact. Its far relief horizon is a
    // baked projection seam; a screen/UV-selected cloud grade can expose it.
    // The native moving-water, flame and dust treatment remains separate.

`;

// Target only `saga-film` and the exact known insertion point. Since the
// atmosphere wrapper replaces other lines, both modifications compose.
export function dressUr(room){
  if(!room?.root) return room;
  const seen=new WeakSet();
  const refine=()=>{
    for(const o of room.root.children){
      const m=o.material;
      if(!m?.isShaderMaterial || m.name!=='saga-film' || seen.has(m))continue;
      if(!m.fragmentShader.includes(ANCHOR) || !m.fragmentShader.includes('void main(){'))continue;
      m.fragmentShader=m.fragmentShader.replace('void main(){',DECLARATIONS+'\nvoid main(){').replace(ANCHOR,ANCHOR+GRADE);
      m.userData.urDayMaterial=true;
      m.needsUpdate=true;
      seen.add(m);
    }
  };
  refine();
  const paint=room.paint;
  room.paint=function(...args){refine();const out=paint.apply(this,args);refine();return out;};
  return room;
}
