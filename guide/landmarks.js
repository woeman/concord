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
      let s = 5; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
      for (const [rad, v, b] of [[330, .26, 26], [250, .46, 16], [170, .66, 9]]) { soft(b); x.fillStyle = g(v); x.beginPath(); for (let i = 0; i <= 40; i++) { const a = i / 40 * 2 * PI, q = rad * (.82 + .3 * r()); x[i ? 'lineTo' : 'moveTo'](cos(a) * q * 1.15, sin(a) * q * .8 - 60); } x.fill(); }
      const run = pts => { for (const [w, col, b] of [[70, '#000', 6], [34, '#0f0', 5], [22, '#0f0', 1.5]]) { soft(b); x.strokeStyle = col; x.lineCap = 'round'; x.lineWidth = w; x.beginPath(); x.moveTo(pts[0], pts[1]); x.bezierCurveTo(...pts.slice(2)); x.stroke(); } };
      run([150, -330, 110, -280, 160, -250, 105, -205]); run([-6, -20, 40, 70, -110, 150, -118, 318]); // in at the back of the rock, and out at the front
      soft(2); x.fillStyle = '#000'; x.beginPath(); x.ellipse(-6, -34, 40, 30, 0, 0, 7); x.fill();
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
