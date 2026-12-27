// What stands at each place, seen from above and drawn as height in red (black is the ground) and water in green. The picture on the title
// page lights it with the same lamp as the land (shell/relief.js). They are larger than life, as on an old map.
const N = 1024, { PI, cos, sin } = Math;
export function landmark(kind) {
  const c = Object.assign(document.createElement('canvas'), { width: kind ? N : 4, height: kind ? N : 4 }), x = c.getContext('2d');
  x.fillStyle = '#000'; x.fillRect(0, 0, N, N); if (!kind) return c;
  const g = v => { const k = Math.round(v * 255); return `rgb(${k},0,0)`; };
  const soft = b => { x.filter = `blur(${b}px)`; }, box = (w, h, v, cx = 0, cy = 0) => { x.fillStyle = g(v); x.fillRect(cx - w / 2, cy - h / 2, w, h); };
  x.save(); x.translate(N / 2, N / 2);
  ({
    // the ziggurat of Ur: three stages, the long sides set to the north-east, with three stairs that meet at one gate
    ziggurat() {
      x.rotate(-PI / 4); soft(2.4); box(700, 540, .1); soft(1.6); box(660, 500, .03);
      for (const s of [-1, 1]) for (let i = 0; i < 4; i++) box(64, 46, .1, s * 270, -165 + i * 110);
      soft(1.8); box(400, 280, .34); soft(1.5);
      for (let i = -8; i <= 8; i++) for (const s of [-1, 1]) box(9, 8, .4, i * 23, s * 141);
      for (let i = -5; i <= 5; i++) for (const s of [-1, 1]) box(8, 9, .4, s * 201, i * 24);
      soft(1.8); box(262, 176, .6); box(126, 88, .86); soft(1); box(70, 40, .7);
      for (let i = 0; i < 20; i++) { box(40, 8, .6 * (1 - i / 20) + .03, 0, 92 + i * 8.2); for (const s of [-1, 1]) box(8.5, 34, .34 * (1 - i / 20) + .03, s * (24 + i * 8.6), 158); }
      box(70, 52, .44, 0, 158);
    },
    // Birkleyn: the river comes out of the rock
    cave() {
      let s = 5; const r = () => (s = s * 16807 % 2147483647) / 2147483647, rgb = (h, b) => `rgb(${Math.round(h * 255)},0,${Math.round(b * 255)})`;
      const crag = (cx, cy, a, b, n, rough) => { x.beginPath(); for (let i = 0; i < n; i++) { const t = i / n * 2 * PI, q = 1 - rough + 2 * rough * r(); x[i ? 'lineTo' : 'moveTo'](cx + cos(t) * a * q, cy + sin(t) * b * q); } x.closePath(); };
      // the hill, in steps, with bare rock showing where it is steep
      for (const [a, b, v, bare, soften] of [[370, 262, .16, .04, 20], [300, 208, .34, .12, 9], [226, 150, .54, .07, 5], [150, 92, .7, .06, 6]]) { soft(soften); x.fillStyle = rgb(v, bare); crag(-4, -96, a, b, 34, .11); x.fill(); }
      // the gorge below the cave, its two walls standing over the water
      const course = [-4, 6, 34, 96, -104, 168, -118, 318];
      const line = (pts, w, col, b) => { soft(b); x.strokeStyle = col; x.lineWidth = w; x.beginPath(); x.moveTo(pts[0], pts[1]); x.bezierCurveTo(...pts.slice(2)); x.stroke(); };
      const inlet = [156, -352, 118, -310, 170, -276, 112, -226];
x.lineCap = 'butt';
      // broken rock along each bank, thinning out as the ground opens
      const on = ([a, b, c, d, e, f, g2, h], t) => [[a, c, e, g2], [b, d, f, h]].map(([p, q, u, v]) => (1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * q + 3 * (1 - t) * t * t * u + t ** 3 * v);
      for (const [p, n, end] of [[course, 44, .8], [inlet, 22, .75]]) for (let i = 0; i < n; i++) { const t = i / n * end, [px, py] = on(p, t), k = 1 - t / end * .75; for (const q of [-1, 1]) { soft(3); x.fillStyle = rgb((.3 + r() * .4) * k, .3 * k); crag(px + q * (46 + r() * 16), py + r() * 10, (14 + r() * 20) * k + 4, (12 + r() * 14) * k + 4, 9, .25); x.fill(); } }
      soft(6); line(course, 50, rgb(.02, .2), 7); line(inlet, 40, rgb(.02, .2), 6);
      // the brow of rock over the mouth, and the dark under it. The river goes in at the back and comes out here
      const mouth = (px, py, k, turn) => {
        x.save(); x.translate(px, py); x.rotate(turn); x.scale(k, k);
        soft(4); x.fillStyle = rgb(.86, .3); crag(0, -26, 128, 74, 22, .1); x.fill(); soft(2); x.fillStyle = rgb(.98, .22); crag(0, -44, 100, 42, 18, .14); x.fill();
        soft(4); x.fillStyle = rgb(0, 1); x.beginPath(); x.moveTo(-62, 40); x.bezierCurveTo(-70, -22, -34, -52, 2, -50); x.bezierCurveTo(40, -50, 72, -20, 60, 40); x.quadraticCurveTo(0, 22, -62, 40); x.fill();
        x.restore();
      };
      mouth(112, -226, .62, PI + .5); mouth(-2, -10, 1, .04);
      x.globalCompositeOperation = 'lighter'; x.lineCap = 'round'; for (const p of [[-2, -14, ...course.slice(2)], [...inlet.slice(0, 6), 114, -214]]) { line(p, 36, '#0f0', 5); line(p, 24, '#0f0', 1.5); }
    },
    // Hegra: the rocks the tombs are cut in, standing apart on the sand
    rocks() {
      let s = 11; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
      for (const [px, py, rad] of [[-40, -30, 150], [190, -150, 95], [150, 130, 110], [-230, 120, 84], [-250, -170, 66], [20, 290, 62], [330, 40, 54], [-60, -320, 58], [330, 260, 42]]) {
        const turn = r() * PI, pts = Array.from({ length: 13 }, () => .72 + .42 * r());
        for (const [k, v, b] of [[1, .3, 3], [.8, .52, 3], [.52, .74, 6]]) { soft(b); x.fillStyle = g(v); x.beginPath(); pts.forEach((q, i) => { const a = turn + i / 13 * 2 * PI; x[i ? 'lineTo' : 'moveTo'](px + cos(a) * q * rad * k * 1.15, py + sin(a) * q * rad * k * .85); }); x.closePath(); x.fill(); }
        soft(1.2); for (let i = 0; i < 5; i++) { const a = turn + (i * 2.6 + .5) / 13 * 2 * PI; x.save(); x.translate(px + cos(a) * rad * .98, py + sin(a) * rad * .74); x.rotate(a); box(26, 17, .02); x.restore(); }
      }
    },
    // Susa: the hall of columns, six rows of six, with a porch of twelve on three sides
    columns() {
      x.rotate(-.12); soft(2.4); box(620, 620, .1); box(560, 560, .16); soft(1.4);
      for (const s of [-1, 1]) { box(400, 16, .42, 0, s * 146); box(16, 308, .42, s * 200, 0); } box(64, 20, .16, 0, -146); box(64, 20, .16, 0, 146); box(20, 60, .16, -200, 0); box(20, 60, .16, 200, 0);
      const col = (px, py) => { soft(1.6); x.fillStyle = g(.34); x.beginPath(); x.arc(px, py, 12.5, 0, 7); x.fill(); soft(1); x.fillStyle = g(.86); x.beginPath(); x.arc(px, py, 7.5, 0, 7); x.fill(); };
      for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) col((i - 2.5) * 56, (j - 2.5) * 44);
      for (let i = 0; i < 6; i++) for (let j = 0; j < 2; j++) { col((i - 2.5) * 56, -196 - j * 44); col(-(236 + j * 28), (i - 2.5) * 44); col(236 + j * 28, (i - 2.5) * 44); }
      soft(1.6); for (const a of [-1, 1]) for (const b of [-1, 1]) box(66, 66, .5, a * 236, b * 206);
    },
    // Babylon: a double wall and its towers, the Processional Way, the Ishtar Gate at its head and the great ziggurat
    city() {
      x.rotate(.16); soft(1.6);
      for (const [w, h, v] of [[760, 620, .36], [700, 560, .46]]) { x.strokeStyle = g(v); x.lineWidth = 15; x.strokeRect(-w / 2, -h / 2, w, h); for (let i = 0; i <= 18; i++) for (const s of [-1, 1]) { box(17, 25, v + .16, -w / 2 + w * i / 18, s * h / 2); if (i < 16) box(25, 17, v + .16, s * w / 2, -h / 2 + h * i / 15); } }
      let s = 3; const r = () => (s = s * 16807 % 2147483647) / 2147483647; soft(1.2);
      for (let i = 0; i < 13; i++) for (let j = 0; j < 10; j++) { const px = -306 + i * 51, py = -236 + j * 52; if (Math.abs(px + 40) < 40 || (px < -60 && px > -300 && py > -40 && py < 170) || r() < .14) continue; box(28 + r() * 13, 28 + r() * 13, .1 + r() * .16, px, py); box(12, 12, .04, px, py); }
      soft(1.4); box(34, 700, .05, -40, -30); for (const q of [-1, 1]) box(7, 560, .2, -40 + q * 21, -30);
      for (const q of [-1, 1]) { box(34, 66, .86, -40 + q * 34, -296); box(26, 50, .7, -40 + q * 32, -346); } box(40, 24, .6, -40, -300);
      box(226, 196, .08, -180, 66); box(210, 180, .02, -180, 66); [[140, .3], [114, .44], [88, .58], [62, .72], [38, .92]].forEach(([k, v]) => box(k, k, v, -180, 66)); box(14, 60, .3, -180, 160);
    },
    // Qurna: reed islands, with a hall of reeds on the larger ones, and the open water between
    marsh() {
      let s = 23; const r = () => (s = s * 16807 % 2147483647) / 2147483647, blob = (px, py, a, b, turn) => { x.beginPath(); for (let i = 0; i <= 14; i++) { const t = i / 14 * 2 * PI, k = i % 14 ? .8 + .4 * r() : 1; x[i ? 'lineTo' : 'moveTo'](px + cos(t) * a * k * cos(turn) - sin(t) * b * k * sin(turn), py + cos(t) * a * k * sin(turn) + sin(t) * b * k * cos(turn)); } x.closePath(); x.fill(); };
      for (const [cx, cy, n, sx, sy] of [[-280, 90, 60, 250, 170], [-40, -300, 46, 230, 150], [280, -30, 34, 130, 210]]) for (let i = 0; i < n; i++) {
        const px = cx + (r() + r() - 1) * sx, py = cy + (r() + r() - 1) * sy, a = 9 + r() * r() * 44; soft(5); x.fillStyle = '#0f0'; blob(px, py, a, a * (.4 + .3 * r()), r() * 1.2 - .6);
        if (r() < .5) { soft(1.4); x.fillStyle = g(.2); blob(px, py, a * .42, a * .22, 0); if (a > 22) { soft(1); x.save(); x.translate(px, py); x.rotate(r() - .5); box(17, 7, .62); x.restore(); } }
      }
    },
  })[kind]?.();
  x.restore(); return c;
}
