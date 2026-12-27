// The light, the sky, the wet ground and the last stage of the picture, for all six battles: what they change in Yew's
// own files. `ours` is where yew-short/render lies as the battle sees it. Each battle has a render/land.js that says
// where its sun stands and how its air looks (see docs/YEW-SHORT.md).
export const light = ours => ({
  'render/battle3d.js': [
  // ---- light: our own sky, a sun that stands where the hour wants it, and the last stage of the picture (render/finish.js)
  [`  sky(scene, clock, noise.tex, { eclipse: 0, tone: mood.live });`, `  const over = heavens(scene, renderer, clock, noise.tex, mood.live, SUN, LAND.weather); over.tick(1);`],
  [`corona.position.set(-.25, .54, -1);`, `corona.position.copy(SUN);`],
  [`import { lift, setHill, slope } from './ridge.js';`, `import { lift, setHill, slope } from './ridge.js';\nimport { LAND } from '@/render/land.js';\nimport { heavens } from '${ours}/heavens.js';\nimport { makeFinish } from '${ours}/finish.js';\nimport { SUN } from './ground.js';`],
  [`{ canvas, antialias: true,`, `{ canvas, antialias: false,`],
  [`  await warm(renderer, scene, camera);\n  loadNear()`, `  stage_ = makeFinish(renderer, scene, camera, mood.live, SUN, LAND.finish); stage_.begin(); await warm(renderer, scene, camera); stage_.end();\n  loadNear()`],
  [`    await warm(renderer, wings, camera, scene);`, `    stage_.begin(); const ready = warm(renderer, wings, camera, scene); stage_.end(); await ready;`],
  [`  const pacer = makePacer(() => size());`, `  let stage_ = null; const pacer = makePacer(() => size());`],
  [`    renderer.render(scene, camera);\n  }`, `    over.tick(dt); stage_.render(t, pacer.sharpness);\n  }`],
  ],
  'render/ground.js': [
    [`import { MOAT } from './harfleur.js';`, `import { MOAT } from './harfleur.js';\nimport { LAND } from '@/render/land.js';\nimport { SKY, SKY_GLSL } from '${ours}/heavens.js';\nimport { WATER_GLSL } from '${ours}/water.js';`],
  // The sun stands where the hour of the place wants it, and pools and wet ground hold the sky that is really there.
  [`export const SUN = v3([-.25, .54, -1]).normalize();`, `export const SUN = v3(LAND?.sun || [-.25, .54, -1]).normalize();`],
  [`uniform float day,t,fogNear,fogFar,damp;\${AIR}`, `uniform float day,t,fogNear,fogFar,damp;\${AIR}\${SKY_GLSL}\${WATER_GLSL} uniform float sheen,calmer; uniform vec3 wash;`],
  [`      void main(){\n        vec2 p=xyz.xz, uv=`, `      \${LAND?.close || 'void closeUp(vec2 p,float far,inout vec3 colour,inout vec2 slope,inout float wet,float rise_){}'}\n      void main(){\n        vec2 p=xyz.xz, uv=`],
  // Past the edge of the painting only its general colour carries on, or its last line would be drawn out in stripes.
  [`vec4 A=texture2D(paintA,uv), B=texture2D(paintB,uv);`, `vec4 A=texture2D(paintA,uv), B=texture2D(paintB,uv); { float past=smoothstep(-.012,.004,max(-uv.x,uv.x-1.)); A=mix(A,textureLod(paintA,uv,7.),past); B=mix(B,vec4(.5,.5,0.,.25),past); }`],
  [`{ value: g.damp || 0 }, sun:`, `{ value: g.damp || 0 }, ...SKY, sheen: { value: LAND?.sheen || 0 }, calmer: { value: LAND?.calm ?? .5 }, wash: { value: v3(LAND?.wash || [.03, .05, .05]) }, sun:`],
  [`        colour*=1.-.40*wet;\n`, `        colour*=1.-.40*wet; vec2 finer=vec2(0.); closeUp(p,distance(cameraPosition,xyz),colour,finer,wet,rise);\n`],
  [`vec2 slope=(B.rg-.5)*2.*1.7+near_*1.5+far_*1.3;`, `vec2 slope=(B.rg-.5)*2.*1.7+(near_*1.5+far_*1.3)*(finer==vec2(0.)?1.:.35)+finer;`],
  [`        // Standing water: the sky in it,`, `        // A film of water on wet ground: at a low angle it is a mirror, broken by every ripple in the mud.
        { float film=sheen*wet*(1.-pool)*(1.-.8*green), thin_=1.-max(.02,dot(V,U)); vec3 Q=reflect(-V,normalize(vec3(-slope.x*.55,1.,-slope.y*.55))); Q.y=abs(Q.y); colour=mix(colour,skyAt(Q,2.6)*(1.-.45*B.b),clamp(film*(.17+.83*thin_*thin_*thin_*thin_),0.,.9)); }
        // Standing water: the sky in it,`],
  [`        colour=mix(colour,water,pool);\n`, `        water=waterLook(xyz,deep<.2?.55:max(.03,(deep-.30)*1.9),B.b,calmer,tide>-9000.&&deep>.2?wash:mud*.42,mud*(.62+.5*l2.g),key,shade,sun,t,1.);
        colour=mix(colour,water,pool);\n`],
  ],
  // Shadows of men are as long as the sun is low.
  'render/fx.js': [[`reach = { value: 1.9 };`, `reach = { value: Math.min(4.2, Math.hypot(SUN.x, SUN.z) / SUN.y) };`], [`vec2 u=normalize(vec2(.25,1.));`, `vec2 u=vec2(\${(-SUN.x / Math.hypot(SUN.x, SUN.z)).toFixed(4)},\${(-SUN.z / Math.hypot(SUN.x, SUN.z)).toFixed(4)});`], [`import { bend } from './ridge.js';`, `import { bend } from './ridge.js';\nimport { SUN } from './ground.js';`]],
});
