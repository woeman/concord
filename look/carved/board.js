// What stands on Vassalia's 3D land, in the carved look: number stones, a stela for each army, and a standard for each capital.
// Vassalia draws its own first. A second picture is drawn beside each one and shown while the look is on, so turning the look off
// brings back the game's own at once. The number and the house colour are read from what the game drew; the rules are not touched.
(() => {
  if (!window.CONCORD_WEAR || !window.THREE || typeof BOARDFX === 'undefined' || !BOARDFX) return;
  let n = 1; try { n = JSON.parse(localStorage.getItem('concord.' + CONCORD.session)).n; } catch { /* the first place, then */ }
  const on = () => document.documentElement.hasAttribute('data-look'), all = [], art = {}; let P = null;
  // the three pieces, in the material the player has chosen. All of them come before any is shown, so nothing is half changed
  function carve() {
    P = CONCORD_WEAR(n); const mine = P;
    Promise.all(['token', 'badge', 'standard'].map(f => new Promise(ok => { const i = new Image(); i.onload = i.onerror = () => ok([f, i]); i.src = CONCORD_FRAME(mine, f, CONCORD.base); }))).then(got => { if (P !== mine) return; for (const [f, i] of got) art[f] = i; all.forEach(x => x.draw()); });
  }
  carve(); addEventListener('concord-look', e => { if (e.detail.theme !== P.theme) carve(); });
  const canvas = (w, h) => Object.assign(document.createElement('canvas'), { width: w, height: h });
  // the house colour, as an old glaze: the same hue, quieter and deep enough for pale numerals
  function glaze(r, g, b) {
    r /= 255; g /= 255; b /= 255; const x = Math.max(r, g, b), n = Math.min(r, g, b), d = x - n, s = x ? d / x : 0;
    const h = !d ? 0 : x === r ? ((g - b) / d + 6) % 6 * 60 : x === g ? ((b - r) / d + 2) * 60 : ((r - g) / d + 4) * 60;
    return k => `hsl(${h} ${Math.min(44, s * 50)}% ${k}%)`;
  }
  const field = (g, path, c, cx, cy, r) => { const l = g.createRadialGradient(cx - r * .3, cy - r * .5, r * .1, cx, cy, r * 1.2); l.addColorStop(0, c(40)); l.addColorStop(.6, c(29)); l.addColorStop(1, c(17)); g.fillStyle = l; g.beginPath(); path(); g.fill(); };
  function show(x) { const im = on() && x.drawn ? x.mine : x.theirs; if (x.tex.image !== im) { x.tex.dispose(); x.tex.image = im; } // the two differ in size, so the card's copy has to be made afresh
    x.tex.needsUpdate = true; }
  function add(tex, piece, w, h, paint) {
    const mine = canvas(w, h), x = { tex, piece, mine, theirs: tex.image, draw() { if (!art[piece]?.naturalWidth) return; const g = mine.getContext('2d'); g.clearRect(0, 0, w, h); paint(g, art[piece]); x.drawn = true; show(x); } };
    all.push(x); x.draw(); return x;
  }
  const letters = (g, t, size, x, y, fill, edge) => { g.font = `700 ${size}px Cinzel, Georgia, serif`; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; const m = g.measureText(t), b = y + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2; if (edge) { g.lineJoin = 'round'; g.lineWidth = 9; g.strokeStyle = edge; g.strokeText(t, x, b); } g.fillStyle = fill; g.fillText(t, x, b); };

  // the game writes the number on the picture just before it makes a texture of it
  const wrote = new WeakMap(), write = CanvasRenderingContext2D.prototype.fillText;
  CanvasRenderingContext2D.prototype.fillText = function (t, ...a) { const c = this.canvas; if (c && (c.height === 126 || c.height === 128) && c.width < 129) wrote.set(c, String(t)); return write.call(this, t, ...a); };
  const Own = THREE.CanvasTexture;
  THREE.CanvasTexture = function (c, ...a) {
    const t = new Own(c, ...a), n = c && wrote.get(c); if (!n || !/^\d+$/.test(n)) return t;
    if (c.width === 128 && c.height === 128 && +n < 13) add(t, 'token', 256, 256, (g, im) => {
      g.drawImage(im, 0, 0); const hot = +n === 6 || +n === 8, ink = hot ? '#7c2216' : '#23262e', k = 6 - Math.abs(7 - n);
      g.shadowColor = '#fff8'; g.shadowOffsetY = 2; letters(g, n, 118, 128, 116, ink); for (let i = 0; i < k; i++) { g.beginPath(); g.arc(128 + (i - (k - 1) / 2) * 19, 187, 6, 0, 7); g.fill(); } g.shadowColor = 'transparent'; g.shadowOffsetY = 0;
    });
    if (c.width === 124 && c.height === 126) { const c0 = glaze(...c.getContext('2d').getImageData(104, 104, 1, 1).data); add(t, 'badge', 248, 252, (g, im) => {
      field(g, () => { g.moveTo(52, 236); g.lineTo(52, 92); g.ellipse(124, 92, 72, 76, 0, Math.PI, 0); g.lineTo(196, 236); }, c0, 124, 120, 110); g.drawImage(im, 0, 0);
      letters(g, n, n.length > 2 ? 72 : n.length > 1 ? 92 : 112, 124, 128, '#f7efdd', 'rgba(8,9,13,.72)');
    }); }
    return t;
  };
  THREE.CanvasTexture.prototype = Own.prototype;

  const theirs = BOARDFX.capitalTex, draw = CanvasRenderingContext2D.prototype.drawImage;
  BOARDFX.capitalTex = function (f, mid, mine) {
    // the arms come when they have loaded: watch the game draw them
    let arms = null, x = null, mark = null; const seen = im => { arms = im; if (x) x.draw(); };
    CanvasRenderingContext2D.prototype.drawImage = function (im, ...a) { arms = im; return draw.call(this, im, ...a); };
    let t; try { t = theirs.call(this, f, mid, mine); } finally { CanvasRenderingContext2D.prototype.drawImage = draw; }
    const g0 = t.image.getContext('2d'); g0.drawImage = function (im, ...a) { const r = draw.call(this, im, ...a); setTimeout(seen, 0, im); return r; };
    const c0 = glaze(...g0.getImageData(214, 142, 1, 1).data);
    x = add(t, 'standard', 512, 640, (g, im) => {
      if (mine) { const h = g.createRadialGradient(256, 284, 170, 256, 284, 256); h.addColorStop(0, 'rgba(240,178,92,.85)'); h.addColorStop(1, 'rgba(240,178,92,0)'); g.fillStyle = h; g.fillRect(0, 0, 512, 560); }
      field(g, () => g.arc(256, 284, 192, 0, 7), c0, 256, 284, 170);
      if (arms) {
        const w = arms.naturalWidth || arms.width, h = arms.naturalHeight || arms.height; g.save(); g.filter = 'saturate(.42) contrast(1.06) brightness(1.02)';
        if (Math.abs(w - h) < 3 && w > 100) { g.beginPath(); g.arc(256, 284, 142, 0, 7); g.clip(); const s = w * .245; g.drawImage(arms, w * .5 - s, h * .445 - s, s * 2, s * 2, 256 - 142, 284 - 142, 284, 284); } // the emblem alone, without the palms and pillars round it
        else { const k = Math.min(230 / w, 250 / h); g.drawImage(arms, 256 - w * k / 2, 284 - h * k / 2, w * k, h * k); }
        g.restore(); g.lineWidth = 5; g.strokeStyle = CONCORD_PLACES[n].metal; g.beginPath(); g.arc(256, 284, 143, 0, 7); g.stroke();
      }
      g.drawImage(im, 0, 0);
    });
    return t;
  };
  // on and off, and once more when the lettering has arrived
  new MutationObserver(() => all.forEach(show)).observe(document.documentElement, { attributes: true, attributeFilter: ['data-look'] });
  document.fonts?.load('700 60px Cinzel').then(() => all.forEach(x => x.draw()), () => {});
})();
