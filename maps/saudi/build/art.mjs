// Draws the pictures of the Saudi Arabia map: art/scenes.mjs says what is in each, art/scene.glsl draws the land and the light,
// art/sprites.js the animals and people, and art/paint.glsl gives it all a brush. Needs Playwright.
//   node maps/saudi/build/art.mjs [names, or all] [scale=1] [folder=maps/saudi/art]
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import scenes from './art/scenes.mjs';
const here = path.dirname(fileURLToPath(import.meta.url)), rd = f => fs.readFileSync(path.join(here, 'art', f), 'utf8');
const [who = 'all', scale = 1, out = path.join(here, '../art')] = process.argv.slice(2), names = who === 'all' ? Object.keys(scenes) : who.split(',');
const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await b.newPage(); page.on('console', m => /GPU stall/.test(m.text()) || console.log('page:', m.text())); page.on('pageerror', e => console.log('page error:', e.message));
await page.setContent('<!doctype html>'); await page.addScriptTag({ content: rd('sprites.js') });
await page.evaluate(({ SC, PA }) => {
  window.draw = async (S, k) => {
    const w = Math.round(S.w * k), h = Math.round(S.h * k), cv = new OffscreenCanvas(w, h), gl = cv.getContext('webgl2', { preserveDrawingBuffer: true }); gl.getExtension('EXT_color_buffer_float');
    const prog = fs => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, '#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0,1);}'], [gl.FRAGMENT_SHADER, fs]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); } gl.bindAttribLocation(p, 0, 'a'); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p)); return p; };
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    const norm = v => { const l = Math.hypot(...v); return v.map(x => x / l); }, sun = norm(S.sun), P = prog(SC), U = (n, ...v) => gl[`uniform${v.length}f`](gl.getUniformLocation(P, n), ...v);
    gl.useProgram(P); U('R', w, h); U('Fov', S.fov); U('Sun', ...sun); U('SunCol', ...S.sunCol); U('SkyHi', ...S.hi); U('SkyLo', ...S.lo); U('Fog', ...S.fog); U('Sand', ...S.sand); U('Rock', ...(S.rock || [0.7, 0.4, 0.25])); U('FogK', S.fogK); U('TombAt', ...(S.tombAt || [0, 0, 0, 0])); U('PoolAt', ...(S.poolAt || [0, 0, 0]));
    for (const n of ['Ridge', 'Storm', 'Night', 'Time', 'Dune', 'Cliff', 'Gorge', 'Tomb', 'Sea', 'Pool', 'Town', 'Fire', 'Cloud']) U(n, S[n.toLowerCase()] || 0);
    const target = (W, H) => { const t = gl.createTexture(), f = gl.createFramebuffer(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, W, H, 0, gl.RGBA, gl.FLOAT, null); for (const e of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, e, gl.NEAREST); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); };
    const mode = m => gl.uniform1i(gl.getUniformLocation(P, 'Mode'), m);
    // how high the ground is under each thing
    target(1, 1); gl.viewport(0, 0, 1, 1); mode(1); const one = new Float32Array(4), ground = (x, z) => { U('At', x, z); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.FLOAT, one); return one[0]; };
    if (S.over) S.eye[1] = ground(S.eye[0], S.eye[2]) + S.over;
    // crest: walk this thing along the skyline of the dunes, wherever between z and z+crest that is
    const skyline = (x, z, n) => { let best = -9, bz = z; for (let q = z; q < z + n; q += 0.5) { const e = (ground(x * (q - S.eye[2]) / (z - S.eye[2]), q) - S.eye[1]) / (q - S.eye[2]); if (e > best) { best = e; bz = q; } } return bz; };
    const things = (S.things || []).map(([kind, x, z, o]) => { if (o.crest) { const q = skyline(x, z, o.crest); x *= (q - S.eye[2]) / (z - S.eye[2]); z = q; } return { kind, x, z, o, y: o.y ?? ground(x, z) - 0.04 }; });
    // the land, a tile at a time so that no single draw runs long
    U('Eye', ...S.eye); U('Look', ...S.look); target(w, h); gl.viewport(0, 0, w, h); mode(0); U('At', 0, 0); gl.enable(gl.SCISSOR_TEST); const px = new Float32Array(w * h * 4), T = 160;
    for (let y = 0; y < h; y += T) for (let x = 0; x < w; x += T) { gl.scissor(x, y, T, T); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.FLOAT, one); } gl.disable(gl.SCISSOR_TEST); gl.readPixels(0, 0, w, h, gl.RGBA, gl.FLOAT, px);
    // tone, then the things on top
    const C = new OffscreenCanvas(w, h), g = C.getContext('2d'), im = g.createImageData(w, h), film = v => { v = Math.max(0, v) * 0.86 * (S.exp || 1); v = v * v * (1.5 + v) / (v * v + v * 0.42 + 0.3) ; return Math.pow(Math.min(1, v * (2.51 * v + 0.03) / (v * (2.43 * v + 0.59) + 0.14)), 1 / 2.2) * 255; };
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = (y * w + x) * 4, j = ((h - 1 - y) * w + x) * 4; for (let c = 0; c < 3; c++) im.data[i + c] = film(px[j + c]); im.data[i + 3] = 255; } g.putImageData(im, 0, 0);
    const water = new OffscreenCanvas(w, h); { const m = water.getContext('2d'), wi = m.createImageData(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (px[((h - 1 - y) * w + x) * 4 + 3] < 0) wi.data[(y * w + x) * 4 + 3] = 255; m.putImageData(wi, 0, 0); }
    const sub = (a, b) => a.map((v, i) => v - b[i]), dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
    const F = norm(sub(S.look, S.eye)), Rt = norm(cross([0, 1, 0], F)), Up = cross(F, Rt), at = p => { const d = sub(p, S.eye), z = dot(d, F); return [w / 2 + dot(d, Rt) / z * S.fov * h, h / 2 - dot(d, Up) / z * S.fov * h, S.fov * h / z, z]; };
    const DRAW = { camel, person, palm, dhow, tent, wheel, fountain }, tone = v => film(v) / 255, light = S.night ? [0.3, 0.34, 0.46] : S.sunCol.map((v, i) => 0.32 * S.hi[i] + 0.4 * S.lo[i] + 0.36 * v), back = sun[2] > 0.25 ? 0.62 : 1;
    things.sort((a, b) => b.z - a.z);
    for (const t of things) {
      const [X, Y, q] = at([t.x, t.y, t.z]), dist = Math.hypot(t.x - S.eye[0], t.y - S.eye[1], t.z - S.eye[2]), i = ((h - 1 - Math.round(Y - q * 0.8)) * w + Math.round(X)) * 4; if (px[i + 3] > 0 && px[i + 3] < dist * 0.93) console.log(`${t.kind} at ${t.x},${t.z} is behind something (${px[i + 3].toFixed(0)} m, not ${dist.toFixed(0)})`);
      const glow = t.kind === 'fountain', sp = new OffscreenCanvas(w, h), a = sp.getContext('2d'); a.translate(X, Y); a.scale(t.o.s ? -q : q, q); DRAW[t.kind](a, t.o);
      if (glow) { g.globalCompositeOperation = 'lighter'; g.drawImage(sp, 0, 0); g.globalCompositeOperation = 'source-over'; continue; }
      if (!['dhow'].includes(t.kind) && !S.storm && sun[1] > 0.02) { // its shadow, laid along the ground away from the sun
        const H = 3, L = Math.min(t.kind === 'palm' ? 1.3 : 2, 1 / sun[1]), [sx, sy] = at([t.x - sun[0] * L * H, t.y, t.z - sun[2] * L * H]); const sh = new OffscreenCanvas(w, h), s = sh.getContext('2d'); s.setTransform(t.o.s ? -q : q, 0, -(sx - X) / H, -(sy - Y) / H, X, Y); DRAW[t.kind](s, { ...t.o, lamp: 0 }); s.setTransform(1, 0, 0, 1, 0, 0); s.globalCompositeOperation = 'source-in'; s.fillStyle = S.night ? '#04060c' : '#3a1d18'; s.fillRect(0, 0, w, h); g.save(); g.globalAlpha = S.night ? 0.35 : 0.42; g.filter = `blur(${Math.max(0.5, q * 0.035)}px)`; g.drawImage(sh, 0, 0); g.restore(); }
      if (t.kind === 'dhow') { const rf = new OffscreenCanvas(w, h), m = rf.getContext('2d'); m.filter = `blur(${q * 0.12}px)`; m.translate(0, 2 * Y); m.scale(1, -1); m.drawImage(sp, 0, 0); m.setTransform(1, 0, 0, 1, 0, 0); m.filter = 'none'; m.globalCompositeOperation = 'destination-in'; m.drawImage(water, 0, 0); g.globalAlpha = 0.34; g.drawImage(rf, 0, 0); g.globalAlpha = 1; }
      // light it: colour of the hour, a bright edge towards the sun, then the haze between us
      a.setTransform(1, 0, 0, 1, 0, 0); a.globalCompositeOperation = 'multiply'; if (!t.o.lamp) { const c = new OffscreenCanvas(w, h), m = c.getContext('2d'); m.drawImage(sp, 0, 0); m.globalCompositeOperation = 'source-in'; m.fillStyle = `rgb(${light.map(v => Math.round(Math.min(1, tone(v * back * 1.15)) * 255)).join()})`; m.fillRect(0, 0, w, h); a.drawImage(c, 0, 0);
        const e = new OffscreenCanvas(w, h), r = e.getContext('2d'), off = Math.max(0.7, q * 0.045), side = at([t.x + sun[0], t.y, t.z + sun[2]])[0] > X ? 1 : -1; r.drawImage(sp, 0, 0); r.globalCompositeOperation = 'source-in'; r.fillStyle = `rgb(${S.sunCol.map(v => Math.round(Math.min(1, tone(v)) * 255)).join()})`; r.fillRect(0, 0, w, h); r.globalCompositeOperation = 'destination-out'; r.drawImage(sp, -side * off, off * 0.7); a.globalCompositeOperation = 'source-over'; a.globalAlpha = S.night ? 0.25 : S.storm ? 0.1 : 0.55; a.drawImage(e, 0, 0); a.globalAlpha = 1; }
      a.globalCompositeOperation = 'source-atop'; const fk = 1 - Math.exp(-dist * S.fogK * 2.2 * (S.storm ? 1.3 : 1)); a.fillStyle = `rgba(${S.fog.map(v => Math.round(tone(v) * 255)).join()},${fk})`; a.fillRect(0, 0, w, h); g.drawImage(sp, 0, 0);
    }
    // the brush
    const Q = prog(PA), tx = gl.createTexture(); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, w, h); gl.useProgram(Q); gl.bindTexture(gl.TEXTURE_2D, tx); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, C); for (const e of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, e, gl.LINEAR); for (const e of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, e, gl.CLAMP_TO_EDGE);
    gl.uniform2f(gl.getUniformLocation(Q, 'R'), w, h); gl.uniform1f(gl.getUniformLocation(Q, 'Rad'), (S.rad || 3.2) * h / 1080 * (h < 700 ? 1.35 : 1)); gl.uniform1f(gl.getUniformLocation(Q, 'Vig'), 0.42); gl.drawArrays(gl.TRIANGLES, 0, 3);
    let last = cv; if (S.cut) { // a cut-out: only what stands up off the ground
      last = new OffscreenCanvas(w, h); const m = last.getContext('2d'), k = new OffscreenCanvas(w, h), n = k.getContext('2d'), wi = n.createImageData(w, h);
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const d = norm(F.map((v, i) => v * S.fov + Rt[i] * (x + 0.5 - w / 2) / h + Up[i] * (h / 2 - y - 0.5) / h)), D = px[((h - 1 - y) * w + x) * 4 + 3]; if (D < 200 && S.eye[1] + d[1] * D > 0.12) wi.data[(y * w + x) * 4 + 3] = 255; }
      n.putImageData(wi, 0, 0); m.filter = 'blur(.6px)'; m.drawImage(k, 0, 0); m.filter = 'none'; m.globalCompositeOperation = 'source-in'; m.drawImage(cv, 0, 0); }
    const u = new Uint8Array(await (await last.convertToBlob({ type: 'image/webp', quality: 0.86 })).arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768)); gl.getExtension('WEBGL_lose_context').loseContext(); return btoa(s);
  };
}, { SC: rd('scene.glsl'), PA: rd('paint.glsl') });
fs.mkdirSync(out, { recursive: true });
for (const n of names) { const t = Date.now(), u = await page.evaluate(([S, k]) => draw(S, k), [scenes[n], +scale]).catch(e => (console.log(n, 'failed:', e.message.slice(0, 900)), null)); if (u) { fs.writeFileSync(path.join(out, scenes[n].to || '', n + '.webp'), Buffer.from(u, 'base64')); console.log(n, ((Date.now() - t) / 1000).toFixed(1) + ' s', Math.round(u.length * 0.75 / 1024) + ' KB'); } }
await b.close();
