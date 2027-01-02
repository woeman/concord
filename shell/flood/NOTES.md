# The flood

The picture behind the first page, the opening, the brief and the ending. WebGL 2, no library, about 6 MB in all. The first place loads first; the rest follow.

- `flood.js`: the engine. `WEATHER` holds each place's colours, rain or snow or sand, wind, haze, palms, reeds, and how far back we stand.
- `paint.js`: the sky, sea, stone, reeds, fire, rain, lightning and lens.
- `east.js`: Dhiban, Palmyra and Megiddo (matches 8, 9 and 10): their colours, camel cloths, camp fires, lit windows, tunnel light and leaves.
- `*.bin`: nine places and one surprise, each with a small distance field that gives the lamp its soft shadows. Made by `build/sculpt.py`, the last three by `build/east.py`.
- `grain.webp`, `beasts.webp`: made by `build/textures.py`. `mesha.webp`: the opening of Mesha's inscription in Moabite letters, made by `build/mesha.py`; the end of his father's name is broken on the real stone, so it is left broken here. `still.jpg` is shown where WebGL 2 is missing.
- `lab/flood.html?n=1` to `6`, and `8` to `10`, shows the scene alone. Marib (7) has no carved place; it is a picture (`shell/title-region-art.mjs`).
- The places stand in a ring. `RING` is worked out from how many there are, so the gap between neighbours never changes. To add one: a `.bin`, an entry in `EAST`, a sign in `shell/chart.js`, two loading pictures (`shell/cover/pictures.mjs`).

To change a shape: `python3 -I build/sculpt.py ur` or `python3 -I build/east.py dhiban` (needs numba, scikit-image, fast-simplification).

## Speed

- Dhiban, Palmyra and Megiddo were only compared in a cloud browser without a graphics card, 2 Jan 2027: Dhiban costs the same as Ur, Palmyra and Megiddo about a tenth more than Babylon. The first six cost what they did before. Not timed on a real graphics card.
- Keep a place under about 80,000 triangles. Near places are painted first, so what they hide costs little.
- On an M2 MacBook Air: 9.3 ms a picture at the largest size it uses (1.75 million pixels), 5.9 ms at 0.75 million. Measured 27 Dec 2026 in a pane that was out of sight, waiting for the graphics card each time. The frame rate on screen has not been watched.
- It stops, and gives back its memory, when a match begins. After 25 seconds with nobody moving it halves its pictures.
- If a machine falls behind it paints fewer pixels. If it can't manage four pictures a second it becomes a still, repainted when something is chosen. Reduced motion gets the same still from the start.
- Images are read with `createImageBitmap`. `decode()` never finishes in a page that is out of sight, which left the screen black.
